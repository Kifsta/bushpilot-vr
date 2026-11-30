"""Data-driven organic mesh pipeline for Bush Pilot VR wildlife.

Every species is built the same way, from the measurement sheet:

  1. Derive a vertex skeleton (centerline + limb branches) and per-vertex
     radii from ``species-spec.json`` parts + bodyType. Optional ``organic``
     overrides on the species entry are applied on top.
  2. Blender Skin modifier on that skeleton, then Subdivision.
  3. Shrinkwrap the fuselage to a curve-loft cage whose side and top
     profiles are taken from the same sheet stations (so the head, bill or
     muzzle, and neck are one surface with the body — no ball-on-tube).
  4. Scripted displacement for hooks, brows, humps, cloven hooves, etc.
  5. Decimate (planar dissolve, then collapse) to the close-mesh budget.
  6. Appendages (feathered wings, tail fan, fins, antlers, eyes) are joined
     as already-budgeted geometry.
  7. Flat vertex / palette colour painted on the final surface.
  8. Mid LOD (~500 tris) and far LOD (~80 tris) by further decimate.

The close mesh budget is 3,000 triangles. This module is the path for the
remaining 42 species: fill in parts, colours and bodyType, plus optional
organic overrides, and call ``build_species``.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import bpy
from mathutils import Vector, Matrix, kdtree

from meshkit import (
    MeshData, BoneSpec, hex_rgb, mix, to_blender_mesh, make_armature,
    bind_mesh, make_flat_material, bbox_of, add_eye,
)

CLOSE_BUDGET = 3000
MID_BUDGET = 520
FAR_BUDGET = 90


# ---------------------------------------------------------------------------
# Skeleton
# ---------------------------------------------------------------------------

@dataclass
class SkinNode:
    name: str
    pos: Vector
    radius: tuple  # (lateral, vertical) in metres
    bone: str
    parent: str | None = None
    root: bool = False
    axial: bool = True  # False for limb / horn / kype branches


def _v(x, y, z):
    return Vector((float(x), float(y), float(z)))


def _lerp(a, b, t):
    return a + (b - a) * t


def _lerp_r(r0, r1, t):
    return (_lerp(r0[0], r1[0], t), _lerp(r0[1], r1[1], t))


def densify_axial(nodes: list[SkinNode], steps: int = 2) -> list[SkinNode]:
    """Insert interpolated axial nodes so the Skin modifier tapers smoothly."""
    by_name = {n.name: n for n in nodes}
    out: list[SkinNode] = []
    seen = set()
    # preserve branches as-is; densify only parent→child axial edges
    children = {}
    for n in nodes:
        children.setdefault(n.parent, []).append(n)
    # walk so parents are emitted before children
    def emit(n: SkinNode, parent_emitted: SkinNode | None):
        if n.name in seen:
            return
        if n.axial and parent_emitted is not None and parent_emitted.axial and steps > 0:
            p = parent_emitted
            # Parent mid nodes to the real parent chain, not out[-1]. After a
            # sibling subtree has been emitted, out[-1] is some leaf (a hoof,
            # kype tip, ...) and using it glued moose hindquarters onto a
            # foreleg and split the sockeye aft-body off the jaw.
            prev = p.name
            for i in range(1, steps + 1):
                t = i / (steps + 1)
                mid = SkinNode(
                    name=f"{p.name}~{n.name}:{i}",
                    pos=_lerp(p.pos, n.pos, t),
                    radius=_lerp_r(p.radius, n.radius, t),
                    bone=p.bone if t < 0.5 else n.bone,
                    parent=prev,
                    axial=True,
                )
                out.append(mid)
                seen.add(mid.name)
                prev = mid.name
            n = SkinNode(n.name, n.pos, n.radius, n.bone, prev, n.root, n.axial)
        else:
            if parent_emitted is not None:
                n = SkinNode(n.name, n.pos, n.radius, n.bone,
                             parent_emitted.name if n.parent == parent_emitted.name else n.parent,
                             n.root, n.axial)
        out.append(n)
        seen.add(n.name)
        for ch in children.get(n.name, []):
            emit(ch, n)
    roots = [n for n in nodes if n.parent is None]
    for r in roots:
        emit(r, None)
    # any orphan (shouldn't happen)
    for n in nodes:
        if n.name not in seen:
            out.append(n)
    return out


# ---------------------------------------------------------------------------
# Body-type skeletons, derived from the sheet
# ---------------------------------------------------------------------------


def _scaled_wing_lengths(spec, p):
    """Scale arm segments so tip-to-tip span matches the canonical wingspan."""
    hum, ulna, hand = p['humerus'], p['ulna'], p['hand']
    span = spec.get('wingspan')
    if not span:
        return hum, ulna, hand
    target_half = span * 0.5 - p['bodyWidth'] * 0.42
    natural = hum + ulna + hand
    s = target_half / natural
    return hum * s, ulna * s, hand * s


def bird_stations(spec):
    p = spec['parts']
    L = spec['length']
    y_tail_tip = -L / 2
    y_tail_base = y_tail_tip + p['tail']
    y_body_aft = y_tail_base
    y_body_fore = y_body_aft + p['body']
    y_neck_base = y_body_fore
    y_neck_top = y_neck_base + p['neck']
    y_head_aft = y_neck_top
    y_head_fore = y_head_aft + p['head']
    y_bill_tip = y_head_fore + p['bill']
    y_body = 0.5 * (y_body_aft + y_body_fore)
    return {
        'y_tail_tip': y_tail_tip, 'y_tail_base': y_tail_base,
        'y_body_aft': y_body_aft, 'y_body_fore': y_body_fore, 'y_body': y_body,
        'y_neck_base': y_neck_base, 'y_neck_top': y_neck_top,
        'y_head_aft': y_head_aft, 'y_head_fore': y_head_fore,
        'y_bill_tip': y_bill_tip, 'L': L, 'p': p,
    }


def _organic(spec):
    return spec.get('organic') or {}


def derive_bird_skeleton(spec) -> tuple[list[SkinNode], dict]:
    st = bird_stations(spec)
    p = st['p']
    org = _organic(spec)
    kind = spec['bodyType']
    hook = org.get('billHook', 0.70 if kind == 'raptor' else 0.12 if kind == 'waterfowl' else 0.05)
    # standing height: feet at z=0 for perched birds; loon belly near the waterline
    thigh = p.get('thigh', p['bodyDepth'] * 0.35)
    tarsus = p.get('tarsus', p['bodyDepth'] * 0.30)
    if kind == 'waterfowl':
        z_spine = p['bodyDepth'] * 0.38
        z_belly = z_spine - p['bodyDepth'] * 0.50
    else:
        z_stand = thigh + tarsus * 0.85 + max(0.008, p['bodyDepth'] * 0.06)
        z_spine = z_stand + p['bodyDepth'] * 0.22
        z_belly = z_stand - p['bodyDepth'] * 0.28
        if z_belly < 0.01:
            # lift the whole bird so the belly clears the feet
            lift = 0.01 - z_belly
            z_spine += lift
            z_belly += lift
            z_stand += lift

    hw, hd = p['bodyWidth'] * 0.50, p['bodyDepth'] * 0.50
    hhw = p['headWidth'] * 0.50
    hhd = p.get('headDepth', p['headWidth'] * 0.85) * 0.50
    bd = p.get('billDepth', p['bill'] * 0.45)

    # neck radius: songbirds almost no constriction; loon slimmer; raptor medium
    if kind == 'songbird':
        neck_r = (hhw * 0.95, hhd * 0.85)
    elif kind == 'waterfowl':
        neck_r = (hhw * 0.55, hhd * 0.55)
    else:
        neck_r = (hhw * 0.70, hhd * 0.65)
    neck_r = (neck_r[0] * org.get('neckRadiusScale', 1.0),
              neck_r[1] * org.get('neckRadiusScale', 1.0))

    # head sits on the neck, slightly above the spine
    z_nape = z_spine + (0.04 if kind != 'songbird' else 0.006)
    z_crown = z_nape + hhd * (0.55 if kind == 'raptor' else 0.35)
    z_eye = z_crown - hhd * 0.25
    # hooked bill: tip drops below the gape
    hook_drop = math.sin(hook) * p['bill'] * (1.15 if kind == 'raptor' else 0.4)
    z_gape = z_eye - hhd * 0.15
    z_bill_tip = z_gape - hook_drop
    z_bill_mid = z_gape - hook_drop * 0.35

    def N(name, pos, radius, bone, parent=None, root=False, axial=True):
        return SkinNode(name, _v(*pos) if not isinstance(pos, Vector) else pos,
                        radius, bone, parent, root, axial)

    nodes = [
        N('body_mid', (0, st['y_body'], z_spine), (hw * 1.02, hd * 1.05), 'Body', None, root=True),
        N('chest', (0, st['y_body_fore'] - p['body'] * 0.08, z_spine + hd * 0.08),
          (hw * 0.98, hd * 1.00), 'Body', 'body_mid'),
        N('chest_front', (0, st['y_neck_base'] - p['neck'] * 0.15, z_spine + hd * 0.05),
          (hw * 0.72, hd * 0.78), 'Body', 'chest'),
        N('neck_base', (0, st['y_neck_base'] + p['neck'] * 0.15, _lerp(z_spine, z_nape, 0.35)),
          neck_r, 'Neck', 'chest_front'),
        N('neck_mid', (0, st['y_neck_top'] - p['neck'] * 0.20, _lerp(z_spine, z_nape, 0.75)),
          neck_r if kind != 'songbird' else (neck_r[0] * 1.05, neck_r[1] * 1.05),
          'Neck', 'neck_base'),
        N('nape', (0, st['y_head_aft'] + p['head'] * 0.10, z_nape),
          (hhw * 0.95, hhd * 0.90), 'Head', 'neck_mid'),
        N('crown', (0, 0.5 * (st['y_head_aft'] + st['y_head_fore']), z_crown),
          (hhw * 1.05, hhd * 0.85 if kind == 'raptor' else hhd * 1.05),
          'Head', 'nape'),
        N('forehead', (0, st['y_head_fore'] - p['head'] * 0.15, z_crown - hhd * (0.20 if kind == 'raptor' else 0.05)),
          (hhw * 0.85, hhd * 0.70), 'Head', 'crown'),
        N('cere', (0, st['y_head_fore'] + p['bill'] * 0.12, z_gape + bd * 0.15),
          (bd * 0.35, bd * 0.40), 'Beak', 'forehead'),
        N('bill_mid', (0, st['y_head_fore'] + p['bill'] * 0.55, z_bill_mid),
          (bd * 0.18, bd * 0.28), 'Beak', 'cere'),
        N('bill_tip', (0, st['y_bill_tip'], z_bill_tip),
          (bd * 0.06, bd * 0.08), 'Beak', 'bill_mid'),
        # aft body
        N('belly', (0, st['y_body'] - p['body'] * 0.12, z_spine - hd * 0.05),
          (hw * 0.95, hd * 0.95), 'Body', 'body_mid'),
        N('rump', (0, st['y_body_aft'] + p['body'] * 0.12, z_spine - hd * 0.02),
          (hw * 0.72, hd * 0.70), 'Body', 'belly'),
        N('tail_base', (0, st['y_tail_base'] + p['tail'] * 0.08, z_spine - hd * 0.05),
          (hw * 0.28, hd * 0.22), 'Tail', 'rump'),
    ]
    # raptor brow as a short upward branch so the ridge is in the skin
    if kind == 'raptor':
        brow_h = org.get('brow', 0.016)
        nodes.append(N('brow', (0, st['y_head_fore'] - p['head'] * 0.05,
                                z_crown + brow_h),
                       (hhw * 0.55, brow_h * 0.7), 'Head', 'forehead', axial=False))

    # legs
    hip_y = st['y_body_aft'] + min(0.07, max(0.008, p['body'] * 0.18))
    hip_x = min(0.05, max(0.004, p['bodyWidth'] * 0.22))
    hip_z = z_spine - hd * 0.35
    if kind == 'waterfowl':
        # set far back, trailing
        hip_y = st['y_body_aft'] + 0.04
        hip_x = 0.04
        hip_z = z_spine - hd * 0.45
        thigh_len = p['bodyDepth'] * 0.55
        shin_len = p['bodyDepth'] * 0.50
        for s, tag in ((-1, 'L'), (1, 'R')):
            hip = _v(s * hip_x, hip_y, hip_z)
            knee = hip + _v(0, -0.03, -thigh_len)
            ankle = knee + _v(0, -0.04, -shin_len * 0.7)
            nodes += [
                N(f'hip_{tag}', hip, (0.018, 0.018), f'Leg.{tag}.Thigh', 'rump', axial=False),
                N(f'knee_{tag}', knee, (0.012, 0.012), f'Leg.{tag}.Thigh', f'hip_{tag}', axial=False),
                N(f'ankle_{tag}', ankle, (0.010, 0.010), f'Leg.{tag}.Shin', f'knee_{tag}', axial=False),
                N(f'toe_{tag}', ankle + _v(0, -0.02, -0.08), (0.006, 0.005), f'Leg.{tag}.Foot', f'ankle_{tag}', axial=False),
            ]
    else:
        for s, tag in ((-1, 'L'), (1, 'R')):
            hip = _v(s * hip_x, hip_y, hip_z)
            knee = hip + _v(0, thigh * 0.12, -thigh * 0.90)
            ankle = _v(s * hip_x, hip.y + tarsus * 0.08, 0.016)
            # toes: 3 forward, 1 hallux back (raptor); songbird 3 short
            toe_len = 0.045 if kind == 'raptor' else max(0.007, p['body'] * 0.12)
            r_hip = max(0.006, hw * 0.18)
            r_ank = max(0.003, hw * 0.08)
            nodes += [
                N(f'hip_{tag}', hip, (r_hip, r_hip), f'Leg.{tag}.Thigh', 'rump', axial=False),
                N(f'knee_{tag}', knee, (r_hip * 0.7, r_hip * 0.7), f'Leg.{tag}.Thigh', f'hip_{tag}', axial=False),
                N(f'ankle_{tag}', ankle, (r_ank, r_ank), f'Leg.{tag}.Shin', f'knee_{tag}', axial=False),
            ]
            # forward toes and a back hallux
            for i, (dx, dy) in enumerate(((0.0, 1.0), (0.45, 0.85), (-0.45, 0.85), (0.0, -0.7))):
                if kind != 'raptor' and i == 3:
                    # songbird: small hind toe
                    pass
                tip = ankle + _v(s * abs(dx) * toe_len * 0.35, dy * toe_len, -0.016)
                nodes.append(N(f'toe{i}_{tag}', tip, (r_ank * 0.4, r_ank * 0.35),
                               f'Leg.{tag}.Foot', f'ankle_{tag}', axial=False))

    info = dict(st)
    info.update(dict(z_spine=z_spine, z_belly=z_belly, z_crown=z_crown,
                     z_bill_tip=z_bill_tip, z_gape=z_gape, kind=kind,
                     hip_y=hip_y, hip_x=hip_x, hip_z=hip_z,
                     thigh=thigh, tarsus=tarsus))
    return nodes, info


def derive_fish_skeleton(spec) -> tuple[list[SkinNode], dict]:
    p = spec['parts']
    org = _organic(spec)
    L = spec['length']
    y_snout = L / 2
    y_head_aft = y_snout - p['head']
    y_body_aft = y_head_aft - p['body']
    y_tail_tip = -L / 2
    y_hump = y_head_aft - 0.05
    y_body_c = 0.5 * (y_head_aft + y_body_aft)
    y_ped = 0.5 * (y_body_aft + (y_tail_tip + 0.07))
    depth = p['humpHeight']
    hw = p['bodyWidth'] * 0.50
    hook = p['kypeHook']

    def N(name, pos, radius, bone, parent=None, root=False, axial=True):
        return SkinNode(name, _v(*pos) if not isinstance(pos, Vector) else pos,
                        radius, bone, parent, root, axial)

    # Belly stays near a flat waterline; the nuptial hump is a gradual rise
    # of the back (humpHeight is total body depth at the peak, not extra).
    belly = -0.042
    hump_back = belly + depth
    mid_back = belly + depth * 0.70
    head_back = belly + depth * 0.50
    ped_back = belly + depth * 0.30

    def sta(name, y, back, half_w, bone, parent, root=False):
        zc = 0.5 * (back + belly)
        rz = max(0.006, 0.5 * (back - belly))
        return N(name, (0, y, zc), (half_w, rz), bone, parent, root=root)

    nodes = [
        sta('body_mid', y_body_c, mid_back, hw * 0.95, 'Spine1', None, root=True),
        sta('pre_hump', _lerp(y_body_c, y_hump, 0.55), _lerp(mid_back, hump_back, 0.72),
            hw * 0.96, 'Spine1', 'body_mid'),
        sta('hump', y_hump, hump_back, hw * 0.92, 'Spine1', 'pre_hump'),
        sta('nape', y_head_aft - 0.01, _lerp(hump_back, head_back, 0.40),
            hw * 0.80, 'Spine1', 'hump'),
        sta('head', y_head_aft + p['head'] * 0.35, head_back * 0.90, hw * 0.62, 'Head', 'nape'),
        N('snout', (0, y_snout - 0.02, 0.000), (0.010, 0.012), 'Head', 'head'),
        N('snout_tip', (0, y_snout, 0.000), (0.006, 0.007), 'Head', 'snout'),
        sta('aft', y_body_aft + 0.04, _lerp(mid_back, ped_back, 0.45), hw * 0.70, 'Spine2', 'body_mid'),
        sta('ped', y_ped, ped_back, hw * 0.40, 'Spine2', 'aft'),
        N('caudal_root', (0, y_tail_tip + 0.090, 0.000), (0.010, 0.016), 'Caudal', 'ped'),
        # kype / lower jaw hook
        N('kype_base', (0, y_snout - 0.04, -0.016), (0.010, 0.010), 'Jaw', 'head', axial=False),
        N('kype_low', (0, y_snout + hook * 0.45, -0.040), (0.008, 0.008), 'Jaw', 'kype_base', axial=False),
        N('kype_tip', (0, y_snout + hook * 0.15, -0.048), (0.005, 0.005), 'Jaw', 'kype_low', axial=False),
    ]
    info = dict(y_snout=y_snout, y_head_aft=y_head_aft, y_body_aft=y_body_aft,
                y_tail_tip=y_tail_tip, y_hump=y_hump, y_body_c=y_body_c,
                y_ped=y_ped, depth=depth, hook=hook, L=L, p=p,
                hump_back=hump_back, belly_z=belly, mid_back=mid_back)
    return nodes, info


def derive_cervid_skeleton(spec) -> tuple[list[SkinNode], dict]:
    p = spec['parts']
    org = _organic(spec)
    L = spec['noseToRump']
    shoulder_z = spec['shoulderHeight']
    chest = p['chestDepth']
    belly = p['bellyClearance']
    y_nose = L / 2
    y_head_aft = y_nose - p['head']
    y_neck_aft = y_head_aft - p['neck']
    y_rump = -L / 2
    y_shoulder = y_neck_aft - 0.08
    y_body_c = 0.5 * (y_neck_aft + y_rump)
    z_back = shoulder_z
    z_belly = belly
    z_c = 0.5 * (z_back + z_belly)
    bw = p['bodyWidth'] * 0.50
    half_h = chest * 0.46

    def N(name, pos, radius, bone, parent=None, root=False, axial=True):
        return SkinNode(name, _v(*pos) if not isinstance(pos, Vector) else pos,
                        radius, bone, parent, root, axial)

    z_head = z_back - 0.44
    z_muzzle = z_head - 0.12
    nodes = [
        N('barrel', (0, y_body_c, z_c), (bw * 0.98, half_h * 1.02), 'Spine', None, root=True),
        N('withers', (0, y_shoulder + 0.02, z_c + half_h * 0.12),
          (bw * 0.90, half_h * 1.08), 'Chest', 'barrel'),
        N('chest', (0, y_shoulder - 0.06, z_c + 0.02),
          (bw * 0.95, half_h * 1.02), 'Chest', 'withers'),
        N('neck_base', (0, y_neck_aft + 0.10, z_back - 0.22),
          (0.24, 0.22), 'Neck', 'chest'),
        N('neck_mid', (0, _lerp(y_neck_aft, y_head_aft, 0.45), z_back - 0.32),
          (0.20, 0.18), 'Neck', 'neck_base'),
        N('skull', (0, y_head_aft + 0.10, z_head + 0.02),
          (0.17, 0.18), 'Head', 'neck_mid'),
        N('muzzle', (0, y_nose - p['snout'] * 0.38, z_muzzle + 0.02),
          (0.12, 0.12), 'Head', 'skull'),
        N('muzzle_tip', (0, y_nose - 0.02, z_muzzle - 0.02),
          (0.07, 0.065), 'Head', 'muzzle'),
        N('loin', (0, _lerp(y_body_c, y_rump, 0.45), z_c - 0.02),
          (bw * 0.90, half_h * 0.95), 'Spine', 'barrel'),
        N('rump', (0, y_rump + 0.16, z_c - 0.04),
          (bw * 0.72, half_h * 0.80), 'Pelvis', 'loin'),
        # dewlap / bell hanging from the throat
        N('bell_root', (0, y_head_aft + 0.16, z_head - 0.14),
          (0.04, 0.04), 'Head', 'skull', axial=False),
        N('bell_mid', (0, y_head_aft + 0.20, z_head - 0.14 - p['bell'] * 0.55),
          (0.035, 0.045), 'Head', 'bell_root', axial=False),
        N('bell_tip', (0, y_head_aft + 0.18, z_head - 0.14 - p['bell'] - 0.02),
          (0.028, 0.040), 'Head', 'bell_mid', axial=False),
    ]
    # ears
    for s, tag in ((-1, 'L'), (1, 'R')):
        root = _v(s * 0.14, y_head_aft + 0.06, z_head + 0.12)
        tip = root + _v(s * 0.06, -0.03, p['ear'] * 0.85)
        nodes += [
            N(f'ear_root_{tag}', root, (0.04, 0.03), f'Ear.{tag}', 'skull', axial=False),
            N(f'ear_tip_{tag}', tip, (0.018, 0.012), f'Ear.{tag}', f'ear_root_{tag}', axial=False),
        ]

    # legs: real joints, tapering to shaped hooves
    fore_y = y_shoulder - 0.05
    hind_y = y_rump + 0.28
    # fore: shoulder → elbow (slightly back) → fetlock → hoof
    # hind: hip → stifle (forward) → hock (back) → fetlock → hoof
    for s, tag in ((-1, 'L'), (1, 'R')):
        # FORE
        hip = _v(s * 0.22, fore_y, z_belly + 0.18)
        elbow = _v(s * 0.24, fore_y - 0.08, 0.95)
        fet = _v(s * 0.22, fore_y + 0.02, 0.18)
        hoof = _v(s * 0.22, fore_y + 0.11, 0.02)
        nodes += [
            N(f'fhip_{tag}', hip, (0.085, 0.085), f'Shoulder.{tag}', 'chest', axial=False),
            N(f'felbow_{tag}', elbow, (0.058, 0.062), f'Shoulder.{tag}', f'fhip_{tag}', axial=False),
            N(f'ffet_{tag}', fet, (0.032, 0.032), f'Forearm.{tag}', f'felbow_{tag}', axial=False),
            N(f'fhoof_{tag}', hoof, (0.038, 0.022), f'ForeHoof.{tag}', f'ffet_{tag}', axial=False),
        ]
        # HIND
        hhip = _v(s * 0.22, hind_y, z_belly + 0.18)
        stifle = _v(s * 0.24, hind_y + 0.10, 1.02)
        hock = _v(s * 0.22, hind_y - 0.18, 0.50)
        hfet = _v(s * 0.22, hind_y - 0.04, 0.18)
        hhoof = _v(s * 0.22, hind_y + 0.06, 0.02)
        nodes += [
            N(f'hhip_{tag}', hhip, (0.095, 0.095), f'Thigh.{tag}', 'rump', axial=False),
            N(f'stifle_{tag}', stifle, (0.062, 0.065), f'Thigh.{tag}', f'hhip_{tag}', axial=False),
            N(f'hock_{tag}', hock, (0.048, 0.055), f'Calf.{tag}', f'stifle_{tag}', axial=False),
            N(f'hfet_{tag}', hfet, (0.030, 0.030), f'HindCannon.{tag}', f'hock_{tag}', axial=False),
            N(f'hhoof_{tag}', hhoof, (0.038, 0.022), f'HindHoof.{tag}', f'hfet_{tag}', axial=False),
        ]

    info = dict(y_nose=y_nose, y_head_aft=y_head_aft, y_neck_aft=y_neck_aft,
                y_rump=y_rump, y_shoulder=y_shoulder, y_body_c=y_body_c,
                z_back=z_back, z_belly=z_belly, z_c=z_c, z_head=z_head,
                shoulder_z=shoulder_z, L=L, p=p, chest=chest,
                fore_y=fore_y, hind_y=hind_y, spread=spec['antlerSpread'],
                palm_h=p['antlerPalmHeight'])
    return nodes, info


def derive_skeleton(spec) -> tuple[list[SkinNode], dict]:
    bt = spec['bodyType']
    if bt in ('raptor', 'songbird', 'waterfowl'):
        nodes, info = derive_bird_skeleton(spec)
    elif bt == 'fish':
        nodes, info = derive_fish_skeleton(spec)
    elif bt == 'cervid':
        nodes, info = derive_cervid_skeleton(spec)
    else:
        raise ValueError(f'unsupported bodyType {bt}')
    nodes = densify_axial(nodes, steps=2)
    info['bodyType'] = bt
    info['id'] = spec['id']
    return nodes, info


# ---------------------------------------------------------------------------
# Armature from the (undensified-enough) named nodes
# ---------------------------------------------------------------------------

def _node_map(nodes):
    return {n.name: n for n in nodes}


def _find(nodes, name):
    for n in nodes:
        if n.name == name:
            return n
    return None


def bones_from_skeleton(spec, nodes, info) -> list[BoneSpec]:
    """Shared bone names with the lab / earlier GLBs, placed on the new skeleton."""
    bt = spec['bodyType']
    M = _node_map(nodes)

    def B(name, head, tail, parent=None):
        return BoneSpec(name, tuple(head), tuple(tail), parent)

    def P(name, fallback=None):
        n = M.get(name) or (M.get(fallback) if fallback else None)
        return n.pos if n else None

    if bt in ('raptor', 'songbird', 'waterfowl'):
        st = info
        zb = info['z_spine']
        bones = [
            B('Root', (0, 0, 0), (0, 0, 0.08), None),
            B('Body', P('rump', 'belly'), P('chest', 'chest_front'), 'Root'),
            B('Neck', P('neck_base'), P('neck_mid', 'nape'), 'Body'),
            B('Head', P('nape'), P('forehead', 'crown'), 'Neck'),
            B('Beak', P('cere', 'forehead'), P('bill_tip'), 'Head'),
            B('Tail', P('tail_base', 'rump'),
              _v(0, info['y_tail_tip'], zb - 0.01), 'Body'),
        ]
        # wing chains from the sheet so the lab can fold them
        p = spec['parts']
        hum, ulna, hand = _scaled_wing_lengths(spec, p)
        sh_x = p['bodyWidth'] * 0.42
        sh_y = info['y_body_fore'] - p['body'] * 0.15
        sh_z = zb + info['p']['bodyDepth'] * (0.05 if bt != 'waterfowl' else -0.08)
        sweep = -0.12
        for s, tag in ((-1, 'L'), (1, 'R')):
            # Short shoulder stub so bind_nearest does not assign the humerus
            # to Shoulder (the lab / QA fold poses Upper, Fore, Hand only).
            body_attach = _v(s * p['bodyWidth'] * 0.22, sh_y, sh_z)
            shoulder = _v(s * sh_x, sh_y, sh_z)
            d1 = _v(s * math.cos(sweep), math.sin(sweep), -0.04).normalized()
            elbow = shoulder + d1 * hum
            d2 = _v(s * math.cos(sweep * 1.4), math.sin(sweep * 1.4), -0.02).normalized()
            wrist = elbow + d2 * ulna
            d3 = _v(s * math.cos(sweep * 1.6), math.sin(sweep * 1.6), 0.0).normalized()
            tip = wrist + d3 * (hand * 0.6)
            bones += [
                B(f'Wing.{tag}.Shoulder', body_attach, shoulder, 'Body'),
                B(f'Wing.{tag}.Upper', shoulder, elbow, f'Wing.{tag}.Shoulder'),
                B(f'Wing.{tag}.Fore', elbow, wrist, f'Wing.{tag}.Upper'),
                B(f'Wing.{tag}.Hand', wrist, tip, f'Wing.{tag}.Fore'),
            ]
        for tag in ('L', 'R'):
            hip = P(f'hip_{tag}')
            knee = P(f'knee_{tag}')
            ankle = P(f'ankle_{tag}')
            toe = P(f'toe0_{tag}') or P(f'toe_{tag}')
            if hip and knee:
                bones.append(B(f'Leg.{tag}.Thigh', hip, knee, 'Body'))
                bones.append(B(f'Leg.{tag}.Shin', knee, ankle or (knee + Vector((0, 0, -0.05))), f'Leg.{tag}.Thigh'))
                if ankle and toe:
                    bones.append(B(f'Leg.{tag}.Foot', ankle, toe, f'Leg.{tag}.Shin'))
        return bones

    if bt == 'fish':
        bones = [
            B('Root', (0, 0, 0), (0, 0.05, 0), None),
            B('Head', P('nape'), P('snout_tip', 'snout'), 'Root'),
            B('Jaw', P('kype_base'), P('kype_tip', 'kype_low'), 'Head'),
            B('Spine1', P('nape'), P('body_mid'), 'Root'),
            B('Spine2', P('body_mid'), P('aft', 'ped'), 'Spine1'),
            B('Spine3', P('aft', 'ped'), P('ped', 'caudal_root'), 'Spine2'),
            B('Caudal', P('caudal_root', 'ped'),
              _v(0, info['y_tail_tip'] + 0.02, 0), 'Spine3'),
            B('Dorsal', (0, info['y_hump'], info['depth'] * 0.3),
              (0, info['y_hump'], info['depth'] * 0.5), 'Spine1'),
            B('Adipose', (0, info['y_body_aft'], info['depth'] * 0.1),
              (0, info['y_body_aft'], info['depth'] * 0.16), 'Spine2'),
            B('Anal', (0, info['y_body_aft'], -info['depth'] * 0.12),
              (0, info['y_body_aft'], -info['depth'] * 0.22), 'Spine2'),
            B('Pectoral.L', (-info['p']['bodyWidth'] * 0.42, info['y_head_aft'] - 0.04, -info['depth'] * 0.08),
              (-info['p']['bodyWidth'] * 0.42 - 0.04, info['y_head_aft'] - 0.06, -info['depth'] * 0.14), 'Spine1'),
            B('Pectoral.R', (info['p']['bodyWidth'] * 0.42, info['y_head_aft'] - 0.04, -info['depth'] * 0.08),
              (info['p']['bodyWidth'] * 0.42 + 0.04, info['y_head_aft'] - 0.06, -info['depth'] * 0.14), 'Spine1'),
            B('Pelvic.L', (-0.02, info['y_body_c'] - 0.04, -info['depth'] * 0.32),
              (-0.02, info['y_body_c'] - 0.06, -info['depth'] * 0.38), 'Spine2'),
            B('Pelvic.R', (0.02, info['y_body_c'] - 0.04, -info['depth'] * 0.32),
              (0.02, info['y_body_c'] - 0.06, -info['depth'] * 0.38), 'Spine2'),
        ]
        return bones

    # cervid
    spread = info['spread']
    palm_h = info['palm_h']
    z_head = info['z_head']
    bones = [
        B('Root', (0, 0, 0), (0, 0, 0.2), None),
        B('Pelvis', P('rump'), P('loin', 'barrel'), 'Root'),
        B('Spine', P('loin', 'barrel'), P('withers', 'chest'), 'Pelvis'),
        B('Chest', P('withers', 'chest'), P('neck_base'), 'Spine'),
        B('Neck', P('neck_base'), P('neck_mid', 'skull'), 'Chest'),
        B('Head', P('skull'), P('muzzle_tip', 'muzzle'), 'Neck'),
        B('Ear.L', P('ear_root_L'), P('ear_tip_L'), 'Head'),
        B('Ear.R', P('ear_root_R'), P('ear_tip_R'), 'Head'),
        B('Antler.L', (-0.11, info['y_head_aft'] + 0.12, z_head + 0.18),
          (-spread * 0.32, info['y_head_aft'] - 0.05, z_head + 0.18 + palm_h * 0.55), 'Head'),
        B('Antler.R', (0.11, info['y_head_aft'] + 0.12, z_head + 0.18),
          (spread * 0.32, info['y_head_aft'] - 0.05, z_head + 0.18 + palm_h * 0.55), 'Head'),
    ]
    bones += [
        B('Shoulder.L', P('fhip_L'), P('felbow_L'), 'Chest'),
        B('Forearm.L', P('felbow_L'), P('ffet_L'), 'Shoulder.L'),
        B('ForeHoof.L', P('ffet_L'), P('fhoof_L'), 'Forearm.L'),
        B('Shoulder.R', P('fhip_R'), P('felbow_R'), 'Chest'),
        B('Forearm.R', P('felbow_R'), P('ffet_R'), 'Shoulder.R'),
        B('ForeHoof.R', P('ffet_R'), P('fhoof_R'), 'Forearm.R'),
        B('Thigh.L', P('hhip_L'), P('stifle_L'), 'Pelvis'),
        B('Calf.L', P('stifle_L'), P('hock_L'), 'Thigh.L'),
        B('HindCannon.L', P('hock_L'), P('hfet_L'), 'Calf.L'),
        B('HindHoof.L', P('hfet_L'), P('hhoof_L'), 'HindCannon.L'),
        B('Thigh.R', P('hhip_R'), P('stifle_R'), 'Pelvis'),
        B('Calf.R', P('stifle_R'), P('hock_R'), 'Thigh.R'),
        B('HindCannon.R', P('hock_R'), P('hfet_R'), 'Calf.R'),
        B('HindHoof.R', P('hfet_R'), P('hhoof_R'), 'HindCannon.R'),
    ]
    return bones


# ---------------------------------------------------------------------------
# Skin + loft cage + shrinkwrap + decimate
# ---------------------------------------------------------------------------

def _active(obj):
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


def _object_mode():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _apply(obj, name):
    _active(obj)
    _object_mode()
    if name not in obj.modifiers:
        return False
    try:
        bpy.ops.object.modifier_apply(modifier=name)
        return True
    except Exception as e:
        print(f"    warn: apply {name} on {obj.name} failed: {e}")
        try:
            obj.modifiers.remove(obj.modifiers[name])
        except Exception:
            pass
        return False


def clean_mesh(obj):
    """Drop Skin custom data, merge doubles, delete loose, fix normals."""
    _active(obj)
    _object_mode()
    try:
        bpy.ops.object.mode_set(mode='EDIT')
        try:
            bpy.ops.mesh.customdata_skin_clear()
        except Exception:
            pass
        bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.mesh.remove_doubles(threshold=1e-5)
        bpy.ops.mesh.delete_loose()
        try:
            bpy.ops.mesh.dissolve_degenerate(threshold=1e-5)
        except Exception:
            pass
        bpy.ops.mesh.normals_make_consistent(inside=False)
        bpy.ops.object.mode_set(mode='OBJECT')
    except Exception as e:
        if bpy.context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        print(f"    warn: clean {obj.name}: {e}")


def build_skin_object(name, nodes: list[SkinNode]):
    """Vertex+edge skeleton → Skin → Subdivision, applied."""
    index = {n.name: i for i, n in enumerate(nodes)}
    verts = [tuple(n.pos) for n in nodes]
    edges = []
    for n in nodes:
        if n.parent and n.parent in index:
            edges.append((index[n.parent], index[n.name]))
    mesh = bpy.data.meshes.new(name + "_skel")
    mesh.from_pydata(verts, edges, [])
    obj = bpy.data.objects.new(name + "_skel", mesh)
    bpy.context.collection.objects.link(obj)
    _active(obj)
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.customdata_skin_add()
    bpy.ops.object.mode_set(mode='OBJECT')
    layer = obj.data.skin_vertices[0].data
    for i, n in enumerate(nodes):
        # Skin radii are half-extents
        layer[i].radius = (max(0.0015, n.radius[0]), max(0.0015, n.radius[1]))
        layer[i].use_root = bool(n.root)
        layer[i].use_loose = False
    skin = obj.modifiers.new("Skin", "SKIN")
    skin.use_smooth_shade = False
    skin.branch_smoothing = 0.85
    skin.use_x_symmetry = False
    sub = obj.modifiers.new("Sub", "SUBSURF")
    sub.levels = 1
    sub.render_levels = 1
    sub.subdivision_type = 'CATMULL_CLARK'
    _apply(obj, "Skin")
    _apply(obj, "Sub")
    clean_mesh(obj)
    obj.name = name + "_body"
    return obj


def build_limb_skins(name, nodes: list[SkinNode]):
    """Skin each limb subtree separately so branches are not swallowed by the body."""
    by = {n.name: n for n in nodes}
    children = {}
    for n in nodes:
        children.setdefault(n.parent, []).append(n)
    roots = [n for n in nodes if not n.axial and (n.parent is None or (n.parent in by and by[n.parent].axial))]
    objs = []
    for i, r in enumerate(roots):
        sub = []
        def walk(n, parent_name):
            sub.append(SkinNode(n.name, n.pos, n.radius, n.bone, parent_name, False, False))
            for ch in children.get(n.name, []):
                walk(ch, n.name)
        parent = by.get(r.parent)
        if parent is not None:
            # Attach next to the limb root, not at the parent centre, and keep
            # the limb's own radius. A chest-centred stub with body radii turned
            # moose forelegs into one giant cone.
            toward = parent.pos - r.pos
            dist = toward.length
            attach = r.pos + toward.normalized() * min(0.035, dist * 0.20) if dist > 1e-6 else r.pos.copy()
            stub_r = (r.radius[0] * 1.05, r.radius[1] * 1.05)
            stub = SkinNode(f"_stub_{r.name}", attach, stub_r, r.bone, None, True, False)
            sub.append(stub)
            walk(r, stub.name)
        else:
            sub.append(SkinNode(r.name, r.pos, r.radius, r.bone, None, True, False))
            for ch in children.get(r.name, []):
                walk(ch, r.name)
        if len(sub) < 2:
            continue
        objs.append(build_skin_object(f"{name}_limb{i}", sub))
    return objs


def build_profile_cage(name, nodes: list[SkinNode], segs: int = 16):
    """Loft a high-res fuselage cage from the axial nodes (side + top radii)."""
    axial = []
    # keep only axial nodes in parent-chain order
    by = {n.name: n for n in nodes}
    # collect unique axial chain starting at root, following axial children
    children = {}
    for n in nodes:
        children.setdefault(n.parent, []).append(n)
    root = next(n for n in nodes if n.root)
    # BFS along axial, but loft wants a single chain from bill/snout to tail.
    # We instead loft the longest axial path that includes the root, plus every
    # axial node, by sorting along the body's main axis (Y).
    axial = [n for n in nodes if n.axial]
    axial.sort(key=lambda n: n.pos.y, reverse=True)  # tip (+Y) to tail (−Y)
    # drop near-duplicates
    cleaned = []
    for n in axial:
        if not cleaned or (cleaned[-1].pos - n.pos).length > 0.004:
            cleaned.append(n)
    axial = cleaned
    if len(axial) < 3:
        raise RuntimeError('profile cage needs at least 3 axial nodes')
    verts = []
    faces = []
    rings = []
    for n in axial:
        ring = []
        rx, rz = n.radius
        for i in range(segs):
            a = 2 * math.pi * i / segs
            # ellipse: X = lateral, Z = vertical
            pos = n.pos + Vector((math.cos(a) * rx, 0.0, math.sin(a) * rz))
            ring.append(len(verts))
            verts.append(tuple(pos))
        rings.append(ring)
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(segs):
            j = (i + 1) % segs
            faces.append((r0[i], r0[j], r1[j], r1[i]))
    # caps
    for ring, n, flip in ((rings[0], axial[0], True), (rings[-1], axial[-1], False)):
        mid = len(verts)
        verts.append(tuple(n.pos))
        for i in range(segs):
            j = (i + 1) % segs
            if flip:
                faces.append((mid, ring[j], ring[i]))
            else:
                faces.append((mid, ring[i], ring[j]))
    mesh = bpy.data.meshes.new(name + "_cage")
    # triangulate quads
    tris = []
    for f in faces:
        if len(f) == 4:
            a, b, c, d = f
            tris.append((a, b, c))
            tris.append((a, c, d))
        else:
            tris.append(f)
    mesh.from_pydata(verts, [], tris)
    obj = bpy.data.objects.new(name + "_cage", mesh)
    bpy.context.collection.objects.link(obj)
    obj.hide_render = True
    obj.hide_viewport = True
    return obj, axial


def _assign_fuselage_group(body, nodes):
    """Tag only verts that sit in the axial envelope, never limbs."""
    axial = [n for n in nodes if n.axial]
    branch_pts = [n.pos for n in nodes if not n.axial]
    vg = body.vertex_groups.new(name="Fuselage")
    if not axial:
        return vg

    def nearest_axial(p):
        best, bd, rad = None, 1e9, 0.0
        for n in axial:
            d = (p - n.pos).length
            if d < bd:
                bd, best, rad = d, n, max(n.radius)
        return bd, rad

    def nearest_branch(p):
        bd = 1e9
        for q in branch_pts:
            d = (p - q).length
            if d < bd:
                bd = d
        return bd

    ids = []
    for i, v in enumerate(body.data.vertices):
        da, rad = nearest_axial(v.co)
        db = nearest_branch(v.co) if branch_pts else 1e9
        # inside the enlarged axial envelope AND closer to the spine than a limb
        if da <= rad * 1.7 and da < db * 0.85:
            ids.append(i)
    if ids:
        vg.add(ids, 1.0, 'REPLACE')
    return vg


def shrinkwrap_to_cage(body, cage, nodes):
    vg = _assign_fuselage_group(body, nodes)
    sw = body.modifiers.new("SW", "SHRINKWRAP")
    sw.target = cage
    sw.wrap_method = 'NEAREST_SURFACEPOINT'
    sw.wrap_mode = 'ON_SURFACE'
    sw.vertex_group = vg.name
    # don't let it pull too hard — keep 15% of the skin shape
    if hasattr(sw, 'offset'):
        sw.offset = 0.0
    _apply(body, "SW")
    return body


def scripted_shape(body, spec, nodes, info):
    """Light, species-aware displacement on the applied body mesh."""
    bt = spec['bodyType']
    mesh = body.data
    org = _organic(spec)
    # work on a copy of coordinates
    # raptor: flatten the crown slightly, deepen the bill hook, raise brows
    if bt == 'raptor':
        crown_z = info['z_crown']
        y_fore = info['y_head_fore']
        y_aft = info['y_head_aft']
        z_tip = info['z_bill_tip']
        y_tip = info['y_bill_tip']
        for v in mesh.vertices:
            p = v.co
            # flatten crown: pull the top of the head down a little, keep the brow
            if y_aft - 0.02 <= p.y <= y_fore + 0.02 and p.z > crown_z - 0.01:
                v.co.z -= 0.012 * max(0.0, (p.z - (crown_z - 0.01)) / 0.04)
            # hook: verts near the bill tip get pulled down and slightly aft
            if p.y > y_fore + spec['parts']['bill'] * 0.35:
                t = (p.y - y_fore) / max(1e-4, spec['parts']['bill'])
                v.co.z -= 0.018 * t * t
                v.co.y -= 0.008 * t
            # brow: verts just above the eye / forehead go slightly up and forward
            if y_fore - 0.04 <= p.y <= y_fore + 0.01 and p.z > crown_z - 0.03 and abs(p.x) < 0.06:
                v.co.z += 0.010
    elif bt == 'fish':
        # already in the centerline; lightly smooth any remaining kype kink is enough
        pass
    elif bt == 'cervid':
        # cloven hooves: split the tip of each hoof along X
        hoof_nodes = [n for n in nodes if 'hoof' in n.name]
        for n in hoof_nodes:
            for v in mesh.vertices:
                if (v.co - n.pos).length < 0.06 and v.co.z < n.pos.z + 0.04:
                    # push the midline up (cleft) and widen the sides
                    if abs(v.co.x - n.pos.x) < 0.012:
                        v.co.z += 0.012
                        v.co.y -= 0.004
                    else:
                        v.co.x += 0.008 * (1 if v.co.x > n.pos.x else -1)
                        v.co.z = min(v.co.z, n.pos.z + 0.02)
        # droop the muzzle a little more
        y_nose = info['y_nose']
        z_head = info['z_head']
        for v in mesh.vertices:
            if v.co.y > y_nose - spec['parts']['snout'] * 0.5 and v.co.z < z_head:
                t = (v.co.y - (y_nose - spec['parts']['snout'] * 0.5)) / spec['parts']['snout']
                v.co.z -= 0.04 * t * t
    mesh.update()


def _collapse_faces(obj, target_tris):
    """Collapse toward target_tris; edit-mode decimate is the fallback."""
    current = len(obj.data.polygons)
    if current <= target_tris:
        return current
    ratio = max(0.02, min(1.0, float(target_tris) / max(1, current)))
    d = obj.modifiers.new("DecCollapse", "DECIMATE")
    d.decimate_type = 'COLLAPSE'
    d.ratio = ratio
    ok = _apply(obj, "DecCollapse")
    current = len(obj.data.polygons)
    if (not ok) or current > target_tris * 1.12:
        _active(obj)
        _object_mode()
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='SELECT')
        ratio = max(0.02, min(1.0, float(target_tris) / max(1, current)))
        try:
            bpy.ops.mesh.decimate(ratio=ratio)
        except Exception as e:
            print(f"    warn: mesh.decimate failed: {e}")
        bpy.ops.object.mode_set(mode='OBJECT')
    return len(obj.data.polygons)


def decimate_to(obj, target_tris, planar_deg=6.0):
    """Planar dissolve, then collapse, to about target_tris. Flat-shade after."""
    clean_mesh(obj)
    current = len(obj.data.polygons)
    if current <= target_tris:
        for p in obj.data.polygons:
            p.use_smooth = False
        print(f"    decimate {obj.name} -> {current} faces (target {target_tris})")
        return current
    _active(obj)
    d1 = obj.modifiers.new("DecPlanar", "DECIMATE")
    d1.decimate_type = 'DISSOLVE'
    d1.angle_limit = math.radians(planar_deg)
    if hasattr(d1, 'use_dissolve_boundaries'):
        d1.use_dissolve_boundaries = False
    _apply(obj, "DecPlanar")
    current = _collapse_faces(obj, target_tris)
    if current > target_tris * 1.15:
        current = _collapse_faces(obj, target_tris)
    clean_mesh(obj)
    for p in obj.data.polygons:
        p.use_smooth = False
    obj.data.update()
    n = len(obj.data.polygons)
    print(f"    decimate {obj.name} -> {n} faces (target {target_tris})")
    return n


def blender_to_meshdata(obj, default_bone='Body') -> MeshData:
    """Read an applied Blender mesh into MeshData (no colours yet)."""
    md = MeshData()
    mesh = obj.data
    # groups
    group_names = {g.index: g.name for g in obj.vertex_groups}
    # we'll assign bones later; for now default
    for v in mesh.vertices:
        bone = default_bone
        # pick the highest-weight group if any
        if v.groups:
            best = max(v.groups, key=lambda g: g.weight)
            bone = group_names.get(best.group, default_bone)
        md.add_vert(v.co, (0.5, 0.5, 0.5), bone)
    for p in mesh.polygons:
        idx = list(p.vertices)
        if len(idx) == 3:
            md.add_face(*idx)
        elif len(idx) == 4:
            md.add_face(idx[0], idx[1], idx[2], idx[3])
        else:
            # fan
            for i in range(1, len(idx) - 1):
                md.add_face(idx[0], idx[i], idx[i + 1])
    return md


def bind_nearest(mesh_obj, bones: list[BoneSpec]):
    """Hard-assign every vertex to the nearest bone segment.

    Appendage groups (wings, tail, fins, antlers, bill) already authored on
    the MeshData are kept so a fold pose and feathered tips stay attached.
    """
    preserve_prefixes = (
        'Wing.', 'Tail', 'Antler', 'Ear', 'Dorsal', 'Anal', 'Adipose', 'Caudal',
        'Pectoral', 'Pelvic', 'Beak', 'Jaw',
    )
    bone_names = {b.name for b in bones}
    name_by = {g.index: g.name for g in mesh_obj.vertex_groups}
    preserved = {}
    for i, v in enumerate(mesh_obj.data.vertices):
        if not v.groups:
            continue
        best = max(v.groups, key=lambda g: g.weight)
        gname = name_by.get(best.group, '')
        if gname in bone_names and any(gname == p or gname.startswith(p) for p in preserve_prefixes):
            preserved[i] = gname
    segs = []
    for b in bones:
        if b.name == 'Root':
            continue
        h, t = Vector(b.head), Vector(b.tail)
        segs.append((b.name, h, t, (t - h)))
    # clear and rebuild groups
    mesh_obj.vertex_groups.clear()
    vgs = {b.name: mesh_obj.vertex_groups.new(name=b.name) for b in bones}
    buckets = {b.name: [] for b in bones}
    for i, v in enumerate(mesh_obj.data.vertices):
        if i in preserved:
            buckets[preserved[i]].append(i)
            continue
        best_name, best_d = 'Root', 1e9
        for name, h, t, dvec in segs:
            length = dvec.length
            if length < 1e-8:
                d = (v.co - h).length_squared
            else:
                w = max(0.0, min(1.0, (v.co - h).dot(dvec) / (length * length)))
                proj = h + dvec * w
                d = (v.co - proj).length_squared
            if d < best_d:
                best_d, best_name = d, name
        buckets[best_name].append(i)
    for name, ids in buckets.items():
        if ids:
            vgs[name].add(ids, 1.0, 'REPLACE')
    return mesh_obj


def paint_vertex_colors(mesh_obj, color_fn):
    """color_fn(Vector) -> (r,g,b) in 0-1. Writes the active Color attribute."""
    mesh = mesh_obj.data
    # drop any previous colour layers (join can leave a corner-domain one)
    for attr in list(mesh.color_attributes):
        mesh.color_attributes.remove(attr)
    attr = mesh.color_attributes.new(name="Color", type='FLOAT_COLOR', domain='POINT')
    colors = []
    for i, v in enumerate(mesh.vertices):
        try:
            rgb = color_fn(v.co, i)
        except TypeError:
            rgb = color_fn(v.co)
        r, g, b = rgb
        colors.extend((r, g, b, 1.0))
    if hasattr(attr.data, 'foreach_set'):
        attr.data.foreach_set('color', colors)
    else:
        for i in range(len(mesh.vertices)):
            attr.data[i].color = colors[i*4:(i+1)*4]
    # Workbench and the material both use the *active* colour layer
    try:
        mesh.color_attributes.active_color = attr
    except Exception:
        pass
    if hasattr(mesh.color_attributes, 'active_color_index'):
        try:
            mesh.color_attributes.active_color_index = mesh.color_attributes.find(attr.name)
        except Exception:
            pass
    mesh.update()
    # sanity: count distinct colours
    uniq = len({(round(colors[i], 3), round(colors[i+1], 3), round(colors[i+2], 3))
                for i in range(0, len(colors), 4)})
    print(f"    painted {len(mesh.vertices)} verts, {uniq} colours")


def duplicate_decimated(obj, name, target_tris):
    dup = obj.copy()
    dup.data = obj.data.copy()
    dup.name = name
    bpy.context.collection.objects.link(dup)
    decimate_to(dup, target_tris, planar_deg=8.0)
    return dup


def destroy_helper(*objs):
    for o in objs:
        if o is None:
            continue
        mesh = o.data if o.type == 'MESH' else None
        bpy.data.objects.remove(o, do_unlink=True)
        if mesh and mesh.users == 0:
            bpy.data.meshes.remove(mesh)


def join_meshes(target, others):
    """Join other mesh objects into target, keeping vertex groups."""
    others = [o for o in others if o is not None]
    if not others:
        return target
    _active(target)
    for o in others:
        o.select_set(True)
    bpy.ops.object.join()
    return target


def copy_colors(src, dst):
    """Transfer vertex colours by nearest vertex (for LODs)."""
    src_attr = src.data.color_attributes.get("Color")
    if src_attr is None:
        return
    kd = kdtree.KDTree(len(src.data.vertices))
    for i, v in enumerate(src.data.vertices):
        kd.insert(v.co, i)
    kd.balance()
    dst_attr = dst.data.color_attributes.get("Color")
    if dst_attr is None:
        dst_attr = dst.data.color_attributes.new(name="Color", type='FLOAT_COLOR', domain='POINT')
    for i, v in enumerate(dst.data.vertices):
        _co, idx, _d = kd.find(v.co)
        dst_attr.data[i].color = src_attr.data[idx].color
    dst.data.update()
