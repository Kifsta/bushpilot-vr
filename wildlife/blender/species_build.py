"""Species hooks on top of the organic pipeline: colour, wings, tails, fins, antlers."""
from __future__ import annotations

import math
import sys
from pathlib import Path

# blender scripts are executed with this folder on sys.path by build_animals
from mathutils import Vector

from meshkit import (
    MeshData, hex_rgb, mix, to_blender_mesh, make_flat_material, add_eye,
    bbox_of,
)
from organic import (
    CLOSE_BUDGET, MID_BUDGET, FAR_BUDGET,
    derive_skeleton, bones_from_skeleton, build_skin_object, build_limb_skins, build_profile_cage,
    shrinkwrap_to_cage, scripted_shape, decimate_to, bind_nearest, clean_mesh,
    paint_vertex_colors, duplicate_decimated, destroy_helper, join_meshes,
    copy_colors, _scaled_wing_lengths, _v,
)
from animals import (
    add_mirrored_wings, add_tail_fan, add_leaf_fin, add_prism, add_cyl, add_box,
    _cols, _wing_lengths,
)
import bpy
from meshkit import make_armature, bind_mesh


def _shoulder(spec, info):
    p = spec['parts']
    bt = spec['bodyType']
    zb = info['z_spine']
    sh_x = p['bodyWidth'] * 0.42
    sh_y = info['y_body_fore'] - p['body'] * 0.15
    if bt == 'waterfowl':
        sh_z = zb - p['bodyDepth'] * 0.08
    else:
        sh_z = zb + p['bodyDepth'] * 0.05
    return _v(-sh_x, sh_y, sh_z)


def make_bird_appendages(spec, info) -> list:
    C = _cols(spec)
    p = spec['parts']
    bt = spec['bodyType']
    md = MeshData()
    style = bt  # raptor / songbird / waterfowl
    shoulder_l = _shoulder(spec, info)
    sweep = -0.16 if bt == 'waterfowl' else -0.18 if bt == 'songbird' else -0.12
    add_mirrored_wings(md, shoulder_l, style, p, C, sweep=sweep, spec=spec)
    # fanned tail
    z_mid = info['z_spine'] - p['bodyDepth'] * 0.05
    if bt == 'raptor':
        add_tail_fan(md, _v(0, info['y_tail_base'] + 0.03, z_mid),
                     info['y_tail_tip'], z_mid, C['tail'], 'Tail',
                     spread=0.24, chord=0.085, n=5, droop=0.025)
    elif bt == 'songbird':
        add_tail_fan(md, _v(0, info['y_tail_base'] + 0.004, z_mid),
                     info['y_tail_tip'] - 0.006, z_mid, C['back'], 'Tail',
                     spread=0.022, chord=0.011, n=5, droop=0.0018)
    else:
        add_tail_fan(md, _v(0, info['y_tail_base'] + 0.01, z_mid),
                     info['y_tail_tip'], z_mid, C['bodyBlack'], 'Tail',
                     spread=0.06, chord=0.025, n=5, droop=0.008)
    obj = to_blender_mesh(spec['id'] + "_app", md)
    return [obj]


def make_fish_appendages(spec, info) -> list:
    C = _cols(spec)
    p = spec['parts']
    md = MeshData()
    y_tail_tip = info['y_tail_tip']
    y_hump = info['y_hump']
    y_body_aft = info['y_body_aft']
    depth = info['depth']
    span = p['caudalSpan']
    for sign in (1, -1):
        root = _v(0, y_tail_tip + 0.095, 0.0)
        tip = _v(0, y_tail_tip + 0.008, sign * span * 0.46)
        add_leaf_fin(md, root, tip, 0.022, C['fin'], 'Caudal', thick=0.008, normal=(1, 0, 0))
    hump_back = info.get('hump_back', depth * 0.72)
    belly_z = info.get('belly_z', -0.042)
    add_leaf_fin(md, _v(0, y_hump, hump_back - 0.004), _v(0, y_hump - 0.014, hump_back + 0.055),
                 0.026, C['fin'], 'Dorsal', thick=0.007, normal=(1, 0, 0))
    aft_back = belly_z + depth * 0.38
    add_leaf_fin(md, _v(0, y_body_aft + 0.005, aft_back - 0.002),
                 _v(0, y_body_aft - 0.018, aft_back + 0.022),
                 0.008, C['body'], 'Adipose', thick=0.005, normal=(1, 0, 0))
    add_leaf_fin(md, _v(0, y_body_aft + 0.010, belly_z + 0.004),
                 _v(0, y_body_aft - 0.025, belly_z - 0.032),
                 0.014, C['fin'], 'Anal', thick=0.006, normal=(1, 0, 0))
    for side, bone in ((-1, 'Pectoral.L'), (1, 'Pectoral.R')):
        root = _v(side * p['bodyWidth'] * 0.42, info['y_head_aft'] - 0.03, -depth * 0.06)
        tip = root + _v(side * 0.018, -0.028, -0.030)
        add_leaf_fin(md, root, tip, 0.012, C['fin'], bone, thick=0.005, normal=(0, 1, 0))
    for side, bone in ((-1, 'Pelvic.L'), (1, 'Pelvic.R')):
        root = _v(side * 0.016, info['y_body_c'] - 0.03, -0.040)
        tip = root + _v(0, -0.016, -0.018)
        add_leaf_fin(md, root, tip, 0.008, C['fin'], bone, thick=0.004, normal=(0, 1, 0))
    return [to_blender_mesh(spec['id'] + "_app", md)]


def make_moose_appendages(spec, info) -> list:
    C = _cols(spec)
    p = spec['parts']
    md = MeshData()
    spread = info['spread']
    palm_h = info['palm_h']
    z_head = info['z_head']
    y_head_aft = info['y_head_aft']
    for side in (-1, 1):
        bone = 'Antler.L' if side < 0 else 'Antler.R'
        ped = _v(side * 0.11, y_head_aft + 0.12, z_head + 0.18)
        out_v, up_v, fwd_v = _v(side, 0, 0), _v(0, 0, 1), _v(0, 1, 0)
        tilt = 0.42
        face_out = (out_v * math.cos(tilt) + fwd_v * math.sin(tilt)).normalized()
        face_thick = (fwd_v * math.cos(tilt) - out_v * math.sin(tilt)).normalized()
        palm = ped + out_v * (spread * 0.30) + up_v * (palm_h * 0.48) + fwd_v * (-0.02)
        add_cyl(md, ped, palm, 0.050, 0.070, C['antler'], bone, segs=7)
        pts_uv = [
            (-0.10, -0.24), (0.04, -0.20), (0.18, -0.08), (0.26, 0.08),
            (0.22, 0.26), (0.08, 0.36), (-0.06, 0.28), (-0.14, 0.08),
        ]
        outline = [palm + face_out * u + up_v * v for u, v in pts_uv]
        if side < 0:
            outline = list(reversed(outline))
        add_prism(md, outline, face_thick, 0.095, C['antler'], bone)
        tine_uv = [
            (0.24, 0.10, 0.18), (0.22, 0.22, 0.20), (0.14, 0.34, 0.20),
            (0.02, 0.40, 0.18), (-0.08, 0.32, 0.14),
        ]
        for u, v, length in tine_uv:
            root = palm + out_v * u + up_v * v
            tip = root + up_v * length + out_v * 0.05 + fwd_v * (-0.02)
            add_cyl(md, root, tip, 0.020, 0.008, C['antler'], bone, segs=5)
        brow = ped + out_v * 0.10 + fwd_v * 0.30 + up_v * 0.14
        add_cyl(md, ped + out_v * 0.04 + up_v * 0.06, brow, 0.038, 0.042, C['antler'], bone, segs=5)
        brow_pts = [
            brow + fwd_v * -0.04 + out_v * -0.05,
            brow + fwd_v *  0.12 + out_v * -0.03,
            brow + fwd_v *  0.18 + out_v *  0.08,
            brow + fwd_v *  0.06 + out_v *  0.14,
            brow + fwd_v * -0.06 + out_v *  0.05,
        ]
        if side < 0:
            brow_pts = list(reversed(brow_pts))
        add_prism(md, brow_pts, (0, 0, 1), 0.036, C['antler'], bone)
        add_cyl(md, brow, brow + fwd_v * 0.14 + up_v * 0.08, 0.018, 0.008, C['antler'], bone, segs=5)
    return [to_blender_mesh(spec['id'] + "_app", md)]


def make_eyes(spec, info) -> list:
    C = _cols(spec)
    md = MeshData()
    bt = spec['bodyType']
    if bt == 'raptor':
        y = 0.5 * (info['y_head_aft'] + info['y_head_fore'])
        z = info['z_crown'] - spec['parts'].get('headDepth', 0.09) * 0.20
        add_eye(md, (0.038, y + 0.012, z), (1, 0.2, 0.15), 0.011,
                C['eyeIris'], C['eyePupil'], 'Head')
        add_eye(md, (-0.038, y + 0.012, z), (-1, 0.2, 0.15), 0.011,
                C['eyeIris'], C['eyePupil'], 'Head')
    elif bt == 'waterfowl':
        y = 0.5 * (info['y_head_aft'] + info['y_head_fore'])
        z = info['z_crown'] - 0.012
        add_eye(md, (0.032, y + 0.010, z), (1, 0.15, 0.1), 0.009,
                C['eyeIris'], C['eyePupil'], 'Head')
        add_eye(md, (-0.032, y + 0.010, z), (-1, 0.15, 0.1), 0.009,
                C['eyeIris'], C['eyePupil'], 'Head')
    elif bt == 'songbird':
        y = 0.5 * (info['y_head_aft'] + info['y_head_fore']) - 0.002
        z = info['z_crown'] - 0.004
        add_eye(md, (0.009, y + 0.003, z), (1, 0.15, 0.1), 0.0024,
                C['eyeIris'], C['eyePupil'], 'Head', pupil_ratio=0.55)
        add_eye(md, (-0.009, y + 0.003, z), (-1, 0.15, 0.1), 0.0024,
                C['eyeIris'], C['eyePupil'], 'Head', pupil_ratio=0.55)
    elif bt == 'fish':
        add_eye(md, (0.030, info['y_snout'] - 0.055, 0.014), (1, 0.1, 0.05), 0.011,
                C['eyeIris'], C['eyePupil'], 'Head')
        add_eye(md, (-0.030, info['y_snout'] - 0.055, 0.014), (-1, 0.1, 0.05), 0.011,
                C['eyeIris'], C['eyePupil'], 'Head')
    else:
        add_eye(md, (0.12, info['y_head_aft'] + 0.22, info['z_head'] + 0.04),
                (1, 0.3, 0.1), 0.028, C['eyeIris'], C['eyePupil'], 'Head')
        add_eye(md, (-0.12, info['y_head_aft'] + 0.22, info['z_head'] + 0.04),
                (-1, 0.3, 0.1), 0.028, C['eyeIris'], C['eyePupil'], 'Head')
    if not md.verts:
        return []
    return [to_blender_mesh(spec['id'] + "_eyes", md)]



def group_aware_color_fn(obj, spec, info):
    """Prefer bone groups (wings, tail, legs, antlers, fins) over position."""
    C = _cols(spec)
    bt = spec['bodyType']
    base = color_fn_for(spec, info)
    name_by = {g.index: g.name for g in obj.vertex_groups}
    bone_of = {}
    for i, v in enumerate(obj.data.vertices):
        if v.groups:
            bone_of[i] = name_by.get(max(v.groups, key=lambda g: g.weight).group, '')
        else:
            bone_of[i] = ''

    def fn(pos, i=None):
        b = bone_of.get(i, '') if i is not None else ''
        if b.startswith('Wing'):
            return C.get('wing') or C.get('bodyBlack') or C['body']
        if b == 'Tail':
            return C.get('tail') or C.get('bodyBlack') or C.get('back') or C['body']
        if (b.startswith('Leg') or 'Hoof' in b or b.startswith('Forearm') or b.startswith('Thigh')
                or b.startswith('Calf') or b.startswith('Shoulder.') or b.startswith('Hind')):
            if 'Hoof' in b or (bt != 'cervid' and 'Foot' in b and pos.z < 0.025):
                return C.get('talon') or C.get('hoof') or C.get('foot') or C.get('leg')
            if bt == 'cervid' and pos.z < 0.55:
                return C.get('hoof') if pos.z < 0.14 else C['leg']
            if bt == 'raptor':
                # feathered thighs stay body brown; only tarsus/toes are yellow.
                # also stops belly verts nearest a thigh from going yellow.
                if 'Shin' in b or 'Foot' in b:
                    return C.get('feet') or C.get('foot') or C.get('leg')
                return C['body']
            if bt != 'cervid':
                return C.get('feet') or C.get('foot') or C.get('leg')
            return C.get('body')
        if b.startswith('Antler'):
            return C['antler']
        if b.startswith('Ear'):
            return C.get('ear') or C['body']
        if b in ('Dorsal', 'Anal', 'Adipose', 'Caudal') or b.startswith('Pectoral') or b.startswith('Pelvic'):
            return C.get('fin') or C['body']
        if b == 'Jaw':
            return C.get('jaw') or C.get('bill')
        if b == 'Beak':
            return C.get('bill')
        return base(pos)
    return fn


def color_fn_for(spec, info):
    C = _cols(spec)
    bt = spec['bodyType']
    p = spec['parts']

    if bt == 'raptor':
        y_head_aft, y_fore = info['y_head_aft'], info['y_head_fore']
        y_tail_base = info['y_tail_base']
        z_gape = info['z_gape']
        z_spine = info['z_spine']
        hip_z = info['hip_z']

        def fn(pos):
            if pos.y > y_fore - 0.005 and pos.z < z_gape + p['billDepth'] * 0.55:
                # cere is slightly behind the hook and a touch darker
                if pos.y < y_fore + p['bill'] * 0.22:
                    return C['cere']
                return C['bill']
            if pos.y > y_head_aft - 0.02 and pos.z > z_gape - 0.04:
                return C['head']
            if pos.y < y_tail_base + 0.04:
                return C['tail']
            # legs are painted from bone groups; do not tint the belly yellow
            if abs(pos.x) > p['bodyWidth'] * 0.70:
                return C['wing']
            return C['body']
        return fn

    if bt == 'waterfowl':
        y_neck_base, y_neck_top = info['y_neck_base'], info['y_neck_top']
        y_head_aft, y_fore = info['y_head_aft'], info['y_head_fore']
        z_spine = info['z_spine']
        depth = p['bodyDepth']

        def fn(pos):
            if pos.y > y_fore - 0.01:
                return C['bill']
            if pos.y > y_head_aft - 0.01:
                return C['head']
            # necklace around the upper neck
            if y_neck_base + p['neck'] * 0.45 <= pos.y <= y_neck_top + 0.02:
                # break at the nape (back, high)
                nape = pos.y < y_neck_top - 0.01 and pos.z > z_spine + 0.04
                if not nape:
                    return C['necklace']
            # chinstrap
            if y_neck_base <= pos.y <= y_neck_base + p['neck'] * 0.45 and pos.z < z_spine:
                return C['necklace']
            if pos.z < z_spine - depth * 0.08:
                return C['bodyWhite']
            # checker on the saddle
            if pos.z > z_spine - depth * 0.02 and abs(pos.x) < p['bodyWidth'] * 0.50:
                gy = int(math.floor((pos.y + p['body'] * 0.55) / 0.016))
                gx = int(math.floor((pos.x + p['bodyWidth'] * 0.50) / 0.010))
                if (gx + gy) & 1:
                    return C['bodyWhite']
            return C['bodyBlack']
        return fn

    if bt == 'songbird':
        y_aft, y_fore = info['y_head_aft'], info['y_head_fore']
        z_crown = info['z_crown']
        y_body = info['y_body']

        def fn(pos):
            on_head = pos.y > y_aft - 0.004
            if on_head and pos.y > y_fore - 0.002 and abs(pos.z - info.get('z_gape', z_crown - 0.006)) < 0.006 and abs(pos.x) < 0.004:
                return C['bill']
            if on_head and pos.z > z_crown - 0.0035:
                return C['cap']
            if on_head and pos.y < y_aft + p['head'] * 0.25 and pos.z > z_crown - 0.006:
                return C['cap']
            if on_head and pos.z < z_crown - 0.010 and pos.y > y_aft + p['head'] * 0.2 and abs(pos.x) < 0.004:
                return C['bib']
            if on_head:
                return C['cheek']
            if pos.z < info['z_spine'] - p['bodyDepth'] * 0.15:
                return C['belly']
            if abs(pos.x) > p['bodyWidth'] * 0.20 and pos.z < info['z_spine']:
                return C['side']
            if abs(pos.x) > p['bodyWidth'] * 0.45:
                return C['wing']
            return C['back']
        return fn

    if bt == 'fish':
        def fn(pos):
            if pos.z < -0.04 and pos.y < info['y_snout'] - 0.02 and pos.y > info['y_head_aft'] - 0.05:
                # kype region
                if pos.z < -0.02:
                    return C['jaw']
            if pos.y > info['y_head_aft'] - 0.01:
                return C['head']
            if pos.z < -0.04:
                return C['belly']
            # fins sit off the body
            if abs(pos.x) > p['bodyWidth'] * 0.55 or pos.z > 0.10 or pos.y < info['y_tail_tip'] + 0.09:
                return C['fin']
            return C['body']
        return fn

    # cervid
    def fn(pos):
        if pos.z < 0.14 and abs(pos.x) > 0.12:
            return C['hoof']
        if pos.z < 0.55 and abs(pos.x) > 0.12:
            return C['leg']
        if pos.y > info['y_nose'] - p['snout'] * 0.85 and pos.z < info['z_head'] + 0.05:
            return C['snout']
        # antlers: high and outboard above the skull
        if pos.z > info['z_head'] + 0.16 and abs(pos.x) > 0.10:
            return C['antler']
        if pos.z > info['z_back'] - 0.12 and info['y_shoulder'] - 0.15 < pos.y < info['y_shoulder'] + 0.2:
            return C['hump']
        return C['body']
    return fn


def _meta_from_obj(spec, obj, info, bones, mid=None, far=None):
    xs = [v.co.x for v in obj.data.vertices]
    ys = [v.co.y for v in obj.data.vertices]
    zs = [v.co.z for v in obj.data.vertices]
    mn = Vector((min(xs), min(ys), min(zs)))
    mx = Vector((max(xs), max(ys), max(zs)))
    size = mx - mn
    meta = {
        'id': spec['id'],
        'bodyType': spec['bodyType'],
        'pipeline': 'organic-skin-loft-decimate',
        'measuredBBox': [size.x, size.y, size.z],
        'measuredLengthY': size.y,
        'measuredSpanX': size.x,
        'measuredHeightZ': size.z,
        'bboxMin': [mn.x, mn.y, mn.z],
        'bboxMax': [mx.x, mx.y, mx.z],
        'triCount': len(obj.data.polygons),
        'bones': [b.name for b in bones],
    }
    if spec.get('length'):
        meta['targetLength'] = spec['length']
    if spec.get('wingspan'):
        meta['targetWingspan'] = spec['wingspan']
    if spec.get('shoulderHeight'):
        meta['targetShoulderHeight'] = spec['shoulderHeight']
        meta['targetNoseToRump'] = spec['noseToRump']
    if mid is not None:
        meta['lodMidTriCount'] = len(mid.data.polygons)
    if far is not None:
        meta['lodTriCount'] = len(far.data.polygons)
    # stash a few stations for posing
    meta['zBody'] = info.get('z_spine') or info.get('z_c') or 0.0
    return meta, mn, mx, size


def build_species(spec):
    """Build one species with the organic pipeline. Leaves objects in the scene."""
    sid = spec['id']
    bt = spec['bodyType']
    print(f"  organic skeleton for {sid} ({bt})")
    nodes, info = derive_skeleton(spec)
    bones = bones_from_skeleton(spec, nodes, info)
    axial = [n for n in nodes if n.axial]
    body = build_skin_object(sid, axial)
    print(f"    skin faces={len(body.data.polygons)}")
    cage, _axial = build_profile_cage(sid, axial)
    shrinkwrap_to_cage(body, cage, axial)
    scripted_shape(body, spec, nodes, info)
    destroy_helper(cage)
    limbs = build_limb_skins(sid, nodes)
    print(f"    limb objects={len(limbs)}")
    body = join_meshes(body, limbs)
    clean_mesh(body)
    # leave room for appendages
    n = decimate_to(body, 2200, planar_deg=5.5)
    print(f"    body after decimate={n}")
    extras = []
    if bt in ('raptor', 'songbird', 'waterfowl'):
        extras += make_bird_appendages(spec, info)
    elif bt == 'fish':
        # snap fin roots to the skinned back / belly so they do not float
        yh, ya = info['y_hump'], info['y_body_aft']
        back, belly = [], []
        for v in body.data.vertices:
            if abs(v.co.x) > 0.03:
                continue
            if abs(v.co.y - yh) < 0.05:
                back.append(v.co.z)
            if abs(v.co.y - ya) < 0.05:
                belly.append(v.co.z)
        if back:
            info['hump_back'] = max(back)
        if belly:
            info['belly_z'] = min(belly)
        extras += make_fish_appendages(spec, info)
    elif bt == 'cervid':
        extras += make_moose_appendages(spec, info)
    body = join_meshes(body, extras)
    if len(body.data.polygons) > CLOSE_BUDGET - 80:
        decimate_to(body, CLOSE_BUDGET - 80, planar_deg=4.0)
    eyes = make_eyes(spec, info)
    body = join_meshes(body, eyes)
    if len(body.data.polygons) > CLOSE_BUDGET:
        decimate_to(body, CLOSE_BUDGET, planar_deg=3.5)
    body.name = sid
    body.data.name = sid
    for poly in body.data.polygons:
        poly.use_smooth = False
    arm = make_armature(sid, bones)
    bind_nearest(body, bones)
    paint_vertex_colors(body, group_aware_color_fn(body, spec, info))
    mat = make_flat_material(sid + "_flat")
    # mid / far from the close mesh (groups + colours already on it)
    mid = duplicate_decimated(body, sid + "_MID", MID_BUDGET)
    far = duplicate_decimated(body, sid + "_LOD", FAR_BUDGET)
    mid.data.name = sid + "_MID"
    far.data.name = sid + "_LOD"
    copy_colors(body, mid)
    copy_colors(body, far)
    bind_mesh(body, arm, mat)
    bind_mesh(mid, arm, mat)
    far.parent = arm
    if far.data.materials:
        far.data.materials[0] = mat
    else:
        far.data.materials.append(mat)
    meta, mn, mx, size = _meta_from_obj(spec, body, info, bones, mid, far)
    meta['organicInfo'] = {
        k: v for k, v in info.items()
        if isinstance(v, (int, float, str, bool))
    }
    print(f"    close={meta['triCount']} mid={meta.get('lodMidTriCount')} far={meta.get('lodTriCount')}")
    return meta, arm, body, mid, far, info
