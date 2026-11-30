"""Species builders. Import meshkit from the same folder. Units: metres, Z-up, +Y forward."""
from __future__ import annotations

import math
import sys
from pathlib import Path

from mathutils import Vector, Euler, Matrix

sys.path.insert(0, str(Path(__file__).resolve().parent))
from meshkit import (
    MeshData, BoneSpec, hex_rgb, mix, add_box, add_cyl, add_ellipsoid, add_disc,
    add_prism, add_eye, add_box as _box, xform, mirror_x, bbox_of,
)

# ---------------------------------------------------------------------------
# Shared bird layout
# ---------------------------------------------------------------------------

def _cols(spec):
    return {k: hex_rgb(v) for k, v in spec['colors'].items()}


def bird_stations(spec):
    """Return y-stations along the length, bill tip at +Y, tail tip at -Y, feet at z=0 for perched birds."""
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


def _bone(name, head, tail, parent=None):
    return BoneSpec(name, tuple(head), tuple(tail), parent)


def _v(x, y, z):
    return Vector((x, y, z))


# ---------------------------------------------------------------------------
# Wings — one continuous lofted surface per side, optional fingered primaries
# ---------------------------------------------------------------------------

def _wing_lengths(spec, p):
    """Scale arm segments so tip-to-tip span matches the canonical wingspan."""
    hum, ulna, hand = p['humerus'], p['ulna'], p['hand']
    span = spec.get('wingspan')
    if not span:
        return hum, ulna, hand
    # shoulder is inset by ~0.42 of body width each side
    target_half = span * 0.5 - p['bodyWidth'] * 0.42
    natural = hum + ulna + hand
    s = target_half / natural
    return hum * s, ulna * s, hand * s


def add_left_wing(md, shoulder, style, p, colors, sweep=-0.10, spec=None):
    """Left wing, outboard = -X. A single lofted sheet, no gaps between segments."""
    if spec is not None:
        hum, ulna, hand = _wing_lengths(spec, p)
    else:
        hum, ulna, hand = p['humerus'], p['ulna'], p['hand']

    if style == 'raptor':
        # station: (frac_along_total, chord, thick)
        # chords are wide at the secondaries, tapering to the hand
        # last loft station stops short; slotted primaries complete the span
        layout = [
            (0.00, 0.20, 0.040, 'Wing.L.Upper'),
            (hum / (hum + ulna + hand), 0.30, 0.032, 'Wing.L.Upper'),
            ((hum + ulna) / (hum + ulna + hand), 0.26, 0.022, 'Wing.L.Fore'),
            (0.78, 0.16, 0.016, 'Wing.L.Hand'),
            (0.88, 0.10, 0.011, 'Wing.L.Hand'),
        ]
        col = colors['wing']
        fingers = 6
    elif style == 'waterfowl':
        layout = [
            (0.00, 0.10, 0.022, 'Wing.L.Upper'),
            (hum / (hum + ulna + hand), 0.14, 0.018, 'Wing.L.Upper'),
            ((hum + ulna) / (hum + ulna + hand), 0.12, 0.014, 'Wing.L.Fore'),
            (1.00, 0.05, 0.008, 'Wing.L.Hand'),
        ]
        col = colors.get('bodyBlack', colors.get('wing'))
        fingers = 0
    else:
        layout = [
            (0.00, 0.016, 0.007, 'Wing.L.Upper'),
            (hum / (hum + ulna + hand), 0.024, 0.006, 'Wing.L.Upper'),
            ((hum + ulna) / (hum + ulna + hand), 0.020, 0.005, 'Wing.L.Fore'),
            (1.00, 0.010, 0.003, 'Wing.L.Hand'),
        ]
        col = colors['wing']
        fingers = 0

    total = hum + ulna + hand
    # path along the span: slight sweep back and a tiny droop
    def along(frac):
        # piecewise so elbow / wrist sit at the right distances
        if frac * total <= hum:
            t = (frac * total) / hum if hum else 0
            d = Vector((-math.cos(sweep), math.sin(sweep), -0.03)).normalized()
            return shoulder + d * (t * hum), d
        if frac * total <= hum + ulna:
            t = (frac * total - hum) / ulna if ulna else 0
            d0 = Vector((-math.cos(sweep), math.sin(sweep), -0.03)).normalized()
            d1 = Vector((-math.cos(sweep * 1.25), math.sin(sweep * 1.25), -0.01)).normalized()
            elbow = shoulder + d0 * hum
            return elbow + d1 * (t * ulna), d1
        t = (frac * total - hum - ulna) / hand if hand else 0
        d0 = Vector((-math.cos(sweep), math.sin(sweep), -0.03)).normalized()
        d1 = Vector((-math.cos(sweep * 1.25), math.sin(sweep * 1.25), -0.01)).normalized()
        d2 = Vector((-math.cos(sweep * 1.45), math.sin(sweep * 1.45), 0.0)).normalized()
        wrist = shoulder + d0 * hum + d1 * ulna
        return wrist + d2 * (t * hand), d2

    # ring of 4 verts at each station: lead-up, trail-up, trail-dn, lead-dn
    rings = []
    for frac, chord, thick, bone in layout:
        pos, tangent = along(frac)
        # forward is +Y, up is +Z, adjusted to stay perpendicular to the span tangent
        up = Vector((0, 0, 1))
        if abs(tangent.dot(up)) > 0.85:
            up = Vector((0, 1, 0))
        fwd = tangent.cross(up).normalized()
        # keep leading edge roughly +Y
        if fwd.y < 0:
            fwd = -fwd
        up = fwd.cross(tangent).normalized()
        lead = pos + fwd * (chord * 0.38)
        trail = pos - fwd * (chord * 0.62)
        lu = md.add_vert(lead + up * (thick * 0.5), col, bone)
        tu = md.add_vert(trail + up * (thick * 0.35), col, bone)
        td = md.add_vert(trail - up * (thick * 0.35), col, bone)
        ld = md.add_vert(lead - up * (thick * 0.5), col, bone)
        rings.append((lu, tu, td, ld, pos, tangent, fwd, up, trail, bone))

    def quad(a, b, c, d):
        md.add_face(a, b, c, d)

    for i in range(len(rings) - 1):
        A, B = rings[i], rings[i + 1]
        # upper, trailing, lower, leading
        quad(A[0], B[0], B[1], A[1])
        quad(A[1], B[1], B[2], A[2])
        quad(A[3], A[2], B[2], B[3])
        quad(A[0], A[3], B[3], B[0])
    # cap the tip
    T = rings[-1]
    md.add_face(T[0], T[1], T[2], T[3])
    # cap the root
    R = rings[0]
    md.add_face(R[0], R[3], R[2], R[1])



    if fingers:
        # six primaries attached to the last two stations' trailing edge, fanned
        # and still connected at their bases
        wrist_pos = rings[2][4] if len(rings) > 2 else rings[-2][4]
        tip_pos, tip_tan, tip_fwd, tip_up = rings[-1][4], rings[-1][5], rings[-1][6], rings[-1][7]
        n = fingers
        for i in range(n):
            t = i / (n - 1)
            # outer primaries slightly longer; a small slot between tips
            fan = (t - 0.15) * 0.55
            # primaries complete the remaining ~12% of the span, outer ones a little longer
            length = hand * (0.18 + 0.14 * t)
            width = 0.036 * (1.05 - 0.35 * t)
            thick = 0.010
            # rotate the tip tangent in the wing plane
            d = (tip_tan * math.cos(fan) + tip_fwd * math.sin(fan) * 0.85 + tip_up * 0.02).normalized()
            # base sits on the hand, slightly inset from the last loft station
            base = tip_pos - tip_tan * 0.02 - tip_fwd * (0.02 + t * 0.01)
            end = base + d * length
            mid = (base + end) * 0.5
            # local yaw in XY
            yaw = math.atan2(d.y, -d.x)
            add_box(md, mid, (width, length, thick), col, 'Wing.L.Hand',
                    rot=(0, math.atan2(-d.z, math.hypot(d.x, d.y)), -yaw),
                    taper=(0.30, 1, 0.35))
    return shoulder


def add_mirrored_wings(md, shoulder_l, style, p, colors, sweep=-0.10, spec=None):
    left = MeshData()
    add_left_wing(left, shoulder_l, style, p, colors, sweep, spec=spec)
    md.merge(left)
    bone_map = {k: k.replace('.L.', '.R.') for k in left.groups}
    md.merge(mirror_x(left, bone_map))

def add_leaf_fin(md, root, tip, half_width, color, bone, thick=0.008, normal=None):
    """Rounded kite / leaf fin from root to tip. half_width is at mid-span."""
    root, tip = Vector(root), Vector(tip)
    span = tip - root
    if span.length < 1e-6:
        return
    if normal is None:
        normal = Vector((1, 0, 0))
        if abs(span.normalized().dot(normal)) > 0.85:
            normal = Vector((0, 1, 0))
    side = span.cross(Vector(normal)).normalized()
    if side.length < 0.5:
        side = Vector((0, 0, 1))
        side = span.cross(side).normalized()
    def pt(t, w):
        return root + span * t + side * w
    outline = [
        pt(0.00, 0.0),
        pt(0.20, half_width * 0.70),
        pt(0.48, half_width),
        pt(0.80, half_width * 0.50),
        pt(1.00, 0.0),
        pt(0.80, -half_width * 0.50),
        pt(0.48, -half_width),
        pt(0.20, -half_width * 0.70),
    ]
    add_prism(md, outline, normal, thick, color, bone)




def add_tail_fan(md, base, tip_y, z_mid, color, bone, *, spread, chord, n=5, droop=0.02):
    """Volumetric tail fan, visible from the side.

    The previous tails were thin slabs in the XY plane (thickness along Z of
    only a few centimetres), so a side view read as a long grey rod. Each
    feather here is a YZ blade with real chord, arranged in a spread.
    `base` is the rump attachment, `tip_y` the sheet tail tip (central feather).
    """
    base = Vector(base)
    length = abs(base.y - tip_y)
    sign = -1.0 if tip_y < base.y else 1.0
    n = max(3, n)
    thick = max(0.0035, spread * 0.06)
    for i in range(n):
        t = i / (n - 1)
        x = (t - 0.5) * spread
        # outer feathers a little shorter and more drooped
        k = abs(t - 0.5) * 2.0
        shorten = 1.0 - 0.10 * k
        tip_z = z_mid - droop - 0.35 * chord * k
        y_tip = base.y + sign * length * shorten
        half = chord * (0.92 - 0.12 * k) * 0.5
        outline = [
            _v(x * 0.12, base.y + sign * length * 0.02, z_mid + half * 0.85),
            _v(x * 0.12, base.y + sign * length * 0.02, z_mid - half * 0.45),
            _v(x, y_tip, tip_z - half * 0.35),
            _v(x, y_tip, tip_z + half * 0.90),
        ]
        add_prism(md, outline, (1, 0, 0), thick, color, bone)


def add_fuselage(md, stations, color, bone, segs=12, color_fn=None):
    """Loft elliptical rings into a smooth fuselage.

    Each station is (y, z_center, half_height, half_width) or the same plus a
    bone name as a fifth item. color_fn(pos, angle) -> rgb or None.
    """
    rings = []
    for st in stations:
        y, z, hh, hw = st[:4]
        bone_s = st[4] if len(st) > 4 else bone
        ring = []
        for i in range(segs):
            a = 2 * math.pi * i / segs
            pos = _v(math.cos(a) * hw, y, z + math.sin(a) * hh)
            col = color
            if color_fn is not None:
                c2 = color_fn(pos, a)
                if c2 is not None:
                    col = c2
            ring.append(md.add_vert(pos, col, bone_s))
        rings.append(ring)
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(segs):
            j = (i + 1) % segs
            md.add_face(r0[i], r0[j], r1[j], r1[i])
    # caps
    for ring, st, flip in ((rings[0], stations[0], True), (rings[-1], stations[-1], False)):
        y, z, hh, hw = st[:4]
        bone_s = st[4] if len(st) > 4 else bone
        mid = md.add_vert(_v(0, y, z), color, bone_s)
        for i in range(segs):
            j = (i + 1) % segs
            if flip:
                md.add_face(mid, ring[j], ring[i])
            else:
                md.add_face(mid, ring[i], ring[j])
    return rings


# ---------------------------------------------------------------------------
# Bald eagle
# ---------------------------------------------------------------------------

def build_bald_eagle(spec):
    C = _cols(spec)
    st = bird_stations(spec)
    p = st['p']
    md = MeshData()

    thigh, tarsus = p['thigh'], p['tarsus']
    z_body = thigh + tarsus + p['bodyDepth'] * 0.38
    yb, zb = st['y_body'], z_body

    # dark brown keel, enough segments that the outline is smooth
    add_ellipsoid(md, (0, yb, zb), (p['bodyWidth'] * 0.5, p['body'] * 0.58, p['bodyDepth'] * 0.5),
                  C['body'], 'Body', seg_u=12, seg_v=7)

    # short thick brown neck, overlapping body and the white head
    add_cyl(md, (0, st['y_neck_base'] - 0.04, zb + 0.01),
            (0, st['y_neck_top'] + 0.02, zb + 0.06),
            0.058, 0.044, C['body'], 'Neck', segs=8)

    # white head: flatter crown, a brow ridge, not a sphere
    y_h = 0.5 * (st['y_head_aft'] + st['y_head_fore']) - 0.006
    z_h = zb + 0.070
    # main skull, longer than it is tall, flattened on top
    add_ellipsoid(md, (0, y_h, z_h - 0.004),
                  (p['headWidth'] * 0.50, p['head'] * 0.58, p['headDepth'] * 0.36),
                  C['head'], 'Head', seg_u=12, seg_v=7)
    # slightly flattened crown plate
    add_ellipsoid(md, (0, y_h - 0.004, z_h + 0.018),
                  (0.040, 0.048, 0.016),
                  C['head'], 'Head', seg_u=10, seg_v=5)
    # brow ridge over the eyes, a raptor hallmark
    add_box(md, (0, y_h + 0.016, z_h + 0.020),
            (0.078, 0.028, 0.016), C['head'], 'Head', taper=(0.75, 1, 0.70))

    # deeper hooked yellow bill
    y_b0 = st['y_head_fore'] - 0.016
    bill = [
        _v(0, y_b0, z_h + 0.004),
        _v(0, y_b0 + 0.024, z_h + 0.022),
        _v(0, st['y_bill_tip'] - 0.012, z_h + 0.006),
        _v(0, st['y_bill_tip'] + 0.006, z_h - 0.010),
        _v(0, st['y_bill_tip'] - 0.014, z_h - 0.048),
        _v(0, y_b0 + 0.022, z_h - 0.020),
        _v(0, y_b0 - 0.002, z_h - 0.008),
    ]
    add_prism(md, bill, (1, 0, 0), 0.028, C['bill'], 'Beak')
    add_box(md, (0, y_b0 + 0.008, z_h + 0.006),
            (0.034, 0.024, 0.022), C['cere'], 'Beak')

    add_eye(md, (0.038, y_h + 0.014, z_h + 0.004), (1, 0.28, 0.05), 0.011,
            C['eyeIris'], C['eyePupil'], 'Head')
    add_eye(md, (-0.038, y_h + 0.014, z_h + 0.004), (-1, 0.28, 0.05), 0.011,
            C['eyeIris'], C['eyePupil'], 'Head')

    # white fanned tail, real chord so it does not read as a rod in side view
    add_tail_fan(md, _v(0, st['y_tail_base'] + 0.03, zb + 0.01),
                 st['y_tail_tip'], zb + 0.01, C['tail'], 'Tail',
                 spread=0.24, chord=0.085, n=5, droop=0.025)

    shoulder_l = _v(-p['bodyWidth'] * 0.42, st['y_body_fore'] - 0.06, zb + 0.04)
    add_mirrored_wings(md, shoulder_l, 'raptor', p, C, sweep=-0.10, spec=spec)

    # legs: feathered thigh, bare yellow tarsus and feet
    for side, bone_th, bone_sh, bone_ft in (
        (-1, 'Leg.L.Thigh', 'Leg.L.Shin', 'Leg.L.Foot'),
        (1, 'Leg.R.Thigh', 'Leg.R.Shin', 'Leg.R.Foot'),
    ):
        hip = _v(side * 0.05, st['y_body_aft'] + 0.07, zb - p['bodyDepth'] * 0.25)
        knee = hip + _v(0, 0.01, -thigh)
        ankle = _v(side * 0.05, hip.y + 0.01, tarsus * 0.15)
        add_cyl(md, hip, knee, 0.028, 0.018, C['body'], bone_th, segs=6)
        mid = (knee + ankle) * 0.5
        add_cyl(md, knee, mid, 0.016, 0.014, C['body'], bone_sh, segs=6)
        add_cyl(md, mid, ankle, 0.013, 0.012, C['feet'], bone_sh, segs=6)
        toes = [
            (0.00, 0.055, 0.0),
            (0.022, 0.048, -0.01),
            (-0.022, 0.048, -0.01),
            (0.0, -0.028, 0.0),
        ]
        for tx, ty, tz in toes:
            tip = ankle + _v(side * 0.002 + tx, ty, tz)
            add_cyl(md, ankle, tip, 0.0075, 0.0055, C['feet'], bone_ft, segs=5, cap=True)
            add_box(md, tip + _v(0, 0.006 if ty > 0 else -0.006, -0.004),
                    (0.005, 0.014, 0.005), C['talon'], bone_ft, taper=(0.3, 1, 0.3))

    bones = _bird_bones(st, z_body, shoulder_l, p, thigh, tarsus, spec)
    meta = _bird_meta(spec, md, st, z_body)
    return md, bones, meta

def _bird_bones(st, z_body, shoulder_l, p, thigh, tarsus, spec=None):
    yb = st['y_body']
    zb = z_body
    sh = shoulder_l
    hum, ulna, hand = _wing_lengths(spec, p) if spec is not None else (p['humerus'], p['ulna'], p['hand'])
    sweep = -0.10
    def wing_chain(side):
        s = 1 if side == 'R' else -1
        shoulder = _v(s * abs(sh.x), sh.y, sh.z)
        d1 = _v(s * math.cos(sweep), math.sin(sweep), -0.04).normalized()
        elbow = shoulder + d1 * hum
        d2 = _v(s * math.cos(sweep * 1.4), math.sin(sweep * 1.4), -0.02).normalized()
        wrist = elbow + d2 * ulna
        d3 = _v(s * math.cos(sweep * 1.6), math.sin(sweep * 1.6), 0.0).normalized()
        tip = wrist + d3 * (hand * 0.6)
        tag = 'R' if s > 0 else 'L'
        return [
            _bone(f'Wing.{tag}.Shoulder', shoulder, elbow, 'Body'),
            _bone(f'Wing.{tag}.Upper', shoulder, elbow, f'Wing.{tag}.Shoulder'),
            _bone(f'Wing.{tag}.Fore', elbow, wrist, f'Wing.{tag}.Upper'),
            _bone(f'Wing.{tag}.Hand', wrist, tip, f'Wing.{tag}.Fore'),
        ]
    # hips — scale to the body so a chickadee does not inherit a 7 cm eagle hip
    hip_z = zb - p['bodyDepth'] * 0.25
    hip_y = st['y_body_aft'] + min(0.07, max(0.008, p['body'] * 0.18))
    hip_x = min(0.05, max(0.004, p['bodyWidth'] * 0.22))
    bones = [
        _bone('Root', (0, 0, 0), (0, 0, 0.08), None),
        _bone('Body', (0, st['y_body_aft'], zb), (0, st['y_body_fore'], zb), 'Root'),
        _bone('Neck', (0, st['y_neck_base'], zb + 0.02), (0, st['y_neck_top'], zb + 0.06), 'Body'),
        _bone('Head', (0, st['y_head_aft'], zb + 0.08), (0, st['y_head_fore'], zb + 0.08), 'Neck'),
        _bone('Beak', (0, st['y_head_fore'], zb + 0.076), (0, st['y_bill_tip'], zb + 0.07), 'Head'),
        _bone('Tail', (0, st['y_tail_base'], zb + 0.01), (0, st['y_tail_tip'], zb + 0.01), 'Body'),
    ]
    bones += wing_chain('L')
    bones += wing_chain('R')
    for s, tag in ((-1, 'L'), (1, 'R')):
        hip = _v(s * hip_x, hip_y, hip_z)
        knee = hip + _v(0, min(0.01, thigh * 0.3), -thigh)
        ankle = _v(s * hip_x, hip.y + min(0.01, thigh * 0.3), tarsus * 0.15)
        toe = ankle + _v(0, 0.05, 0)
        bones += [
            _bone(f'Leg.{tag}.Thigh', hip, knee, 'Body'),
            _bone(f'Leg.{tag}.Shin', knee, ankle, f'Leg.{tag}.Thigh'),
            _bone(f'Leg.{tag}.Foot', ankle, toe, f'Leg.{tag}.Shin'),
        ]
    return bones


def _bird_meta(spec, md, st, z_body):
    mn, mx, size = bbox_of(md)
    return {
        'id': spec['id'],
        'bodyType': spec['bodyType'],
        'targetLength': spec['length'],
        'targetWingspan': spec.get('wingspan'),
        'measuredBBox': [size.x, size.y, size.z],
        'measuredLengthY': size.y,
        'measuredSpanX': size.x,
        'measuredHeightZ': size.z,
        'bboxMin': [mn.x, mn.y, mn.z],
        'bboxMax': [mx.x, mx.y, mx.z],
        'triCount': md.tri_count(),
        'zBody': z_body,
        'stations': {k: (float(v) if not isinstance(v, dict) else v) for k, v in st.items() if k != 'p'},
    }


# ---------------------------------------------------------------------------
# Common loon
# ---------------------------------------------------------------------------

def build_common_loon(spec):
    C = _cols(spec)
    st = bird_stations(spec)
    p = st['p']
    md = MeshData()
    # swimming pose: belly just under z=0 (waterline)
    z_body = p['bodyDepth'] * 0.18
    yb, zb = st['y_body'], z_body

    def body_color(unit, local):
        # white belly and lower flanks
        if local.z < -p['bodyDepth'] * 0.05:
            return C['bodyWhite']
        if local.z < 0.0 and abs(local.x) > p['bodyWidth'] * 0.10:
            return C['bodyWhite']
        # crisper checker saddle (smaller cells, more segments)
        if local.z > 0.006 and abs(local.x) < p['bodyWidth'] * 0.50:
            gy = int(math.floor((local.y + p['body'] * 0.55) / 0.018))
            gx = int(math.floor((local.x + p['bodyWidth'] * 0.50) / 0.012))
            if (gx + gy) & 1:
                return C['bodyWhite']
        return C['bodyBlack']

    add_ellipsoid(md, (0, yb, zb), (p['bodyWidth'] * 0.5, p['body'] * 0.56, p['bodyDepth'] * 0.5),
                  C['bodyBlack'], 'Body', seg_u=24, seg_v=14, color_fn=body_color)

    # neck: black, with a streaked white necklace and a lower chinstrap
    n0 = _v(0, st['y_neck_base'] - 0.05, zb + 0.01)
    n1 = _v(0, st['y_neck_top'] + 0.01, zb + p['bodyDepth'] * 0.35)

    def neck_color(t, angle, pos):
        # cylinder from n0 to n1, slightly up and forward. Use t along the neck
        # and the lateral/front position of `pos`.
        mid_y = (n0.y + n1.y) * 0.5
        mid_z = (n0.z + n1.z) * 0.5
        # "front" of the neck faces somewhat +Y and a little -Z (throat)
        forward = Vector((0, n1.y - n0.y, n1.z - n0.z)).normalized()
        # a vector from the axis to this vertex
        axis_pt = n0.lerp(n1, t)
        radial = pos - axis_pt
        # throat is the lower-front quadrant
        throat = radial.z < -0.004 or (radial.y > 0 and radial.z < 0.002)
        # strong streaked necklace around the upper neck, broken only at the nape
        if 0.50 <= t <= 0.80:
            nape = radial.y < -0.010 and radial.z > 0.002
            if not nape:
                ang = math.atan2(radial.x, radial.z + 1e-6)
                dash = int(math.floor(ang / (math.pi / 10.0)))
                # mostly white, thin dark gaps so it reads as a collar of streaks
                if dash % 3 != 0:
                    return C['necklace']
        # clear white chinstrap on the lower front
        if 0.16 <= t <= 0.40 and throat:
            return C['necklace']
        return C['head']

    add_cyl(md, n0, n1, 0.038, 0.033, C['head'], 'Neck', segs=16, color_fn=neck_color)
    # a slightly raised white collar so the necklace holds up at a distance
    mid_n = n0.lerp(n1, 0.64)
    add_cyl(md, mid_n + (n1 - n0) * -0.05, mid_n + (n1 - n0) * 0.05,
            0.041, 0.036, C['necklace'], 'Neck', segs=16, cap=False)

    # iridescent-black head, smooth with the neck
    y_h = 0.5 * (st['y_head_aft'] + st['y_head_fore'])
    z_h = n1.z + 0.018
    add_ellipsoid(md, (0, y_h, z_h), (p['headWidth'] * 0.50, p['head'] * 0.54, 0.044),
                  C['head'], 'Head', seg_u=12, seg_v=7)

    # long slender dagger bill, slightly heavier at the base
    bill = [
        _v(0, st['y_head_fore'] - 0.008, z_h + 0.008),
        _v(0, st['y_head_fore'] + p['bill'] * 0.45, z_h + 0.006),
        _v(0, st['y_bill_tip'], z_h + 0.001),
        _v(0, st['y_bill_tip'], z_h - 0.004),
        _v(0, st['y_head_fore'] + p['bill'] * 0.45, z_h - 0.010),
        _v(0, st['y_head_fore'] - 0.006, z_h - 0.012),
    ]
    add_prism(md, bill, (1, 0, 0), 0.014, C['bill'], 'Beak')

    add_eye(md, (0.032, y_h + 0.010, z_h + 0.010), (1, 0.15, 0.1), 0.009,
            C['eyeIris'], C['eyePupil'], 'Head')
    add_eye(md, (-0.032, y_h + 0.010, z_h + 0.010), (-1, 0.15, 0.1), 0.009,
            C['eyeIris'], C['eyePupil'], 'Head')

    add_box(md, (0, st['y_tail_base'] - p['tail'] * 0.4, zb + 0.01),
            (0.05, p['tail'], 0.016), C['bodyBlack'], 'Tail', taper=(0.6, 1, 0.5))

    # attach at the flank, not the saddle, so a folded wing can lie hidden
    shoulder_l = _v(-p['bodyWidth'] * 0.46, st['y_body_fore'] - 0.08, zb - 0.010)
    add_mirrored_wings(md, shoulder_l, 'waterfowl', p, C, sweep=-0.16, spec=spec)

    # legs FAR BACK, large webbed feet trailing
    leg_y = st['y_body_aft'] + 0.05
    for side, th, sh, ft in ((-1, 'Leg.L.Thigh', 'Leg.L.Shin', 'Leg.L.Foot'),
                             (1, 'Leg.R.Thigh', 'Leg.R.Shin', 'Leg.R.Foot')):
        hip = _v(side * 0.04, leg_y, zb - 0.03)
        knee = hip + _v(0, -0.03, -0.07)
        ankle = knee + _v(0, -0.04, -0.06)
        add_cyl(md, hip, knee, 0.016, 0.012, C['foot'], th, segs=6)
        add_cyl(md, knee, ankle, 0.011, 0.010, C['foot'], sh, segs=6)
        tips = [
            ankle + _v(side * 0.01, -0.01, -0.09),
            ankle + _v(side * 0.04, 0.01, -0.08),
            ankle + _v(side * -0.02, 0.00, -0.08),
        ]
        for tip in tips:
            add_cyl(md, ankle, tip, 0.006, 0.004, C['foot'], ft, segs=5)
        web = [ankle + _v(0, 0, -0.01)] + tips
        add_prism(md, web, (1, 0, 0), 0.004, mix(C['foot'], C['bodyBlack'], 0.3), ft)

    bones = _bird_bones(st, z_body, shoulder_l, p, 0.07, 0.06, spec)
    bones = [b for b in bones if not b.name.startswith('Leg.')]
    for s, tag in ((-1, 'L'), (1, 'R')):
        hip = _v(s * 0.04, leg_y, zb - 0.03)
        knee = hip + _v(0, -0.03, -0.07)
        ankle = knee + _v(0, -0.04, -0.06)
        toe = ankle + _v(0, -0.01, -0.09)
        bones += [
            _bone(f'Leg.{tag}.Thigh', hip, knee, 'Body'),
            _bone(f'Leg.{tag}.Shin', knee, ankle, f'Leg.{tag}.Thigh'),
            _bone(f'Leg.{tag}.Foot', ankle, toe, f'Leg.{tag}.Shin'),
        ]
    meta = _bird_meta(spec, md, st, z_body)
    meta['waterlineZ'] = 0.0
    return md, bones, meta

# ---------------------------------------------------------------------------
# Black-capped chickadee
# ---------------------------------------------------------------------------

def build_chickadee(spec):
    C = _cols(spec)
    st = bird_stations(spec)
    p = st['p']
    md = MeshData()
    # perched, tiny: feet at z=0
    z_body = 0.028
    yb, zb = st['y_body'], z_body

    def body_color(unit, local):
        # front lower of the body continues the bib so it is not a separate slab
        if local.y > p['body'] * 0.18 and local.z < 0.002:
            return C['bib']
        if local.z < -0.002:
            return C['belly']
        if abs(local.x) > 0.004 and local.z < 0.008:
            return C['side']
        return C['back']

    add_ellipsoid(md, (0, yb, zb), (p['bodyWidth'] * 0.52, p['body'] * 0.55, p['bodyDepth'] * 0.52),
                  C['back'], 'Body', seg_u=12, seg_v=8, color_fn=body_color)

    # almost no neck — a short wide collar so head and body are one silhouette
    add_cyl(md, (0, st['y_neck_base'] - 0.010, zb + 0.002),
            (0, st['y_neck_top'] + 0.006, zb + 0.006),
            0.012, 0.011, C['back'], 'Neck', segs=8)

    # big head pulled back and down onto the body
    y_h = 0.5 * (st['y_head_aft'] + st['y_head_fore']) - 0.006
    z_h = zb + 0.007

    def head_color(unit, local):
        # black cap is only the crown and a narrow forehead stripe. The earlier
        # cap came too far down the front, so the face read as a black ball.
        if local.z > 0.0068:
            return C['cap']
        if local.y > 0.0070 and local.z > 0.0045 and abs(local.x) < 0.0028:
            return C['cap']
        if local.y < -0.0075 and local.z > 0.0040:
            return C['cap']
        # black bib / throat, midline only, well under the cheeks
        if local.z < -0.0055 and local.y > 0.0000 and abs(local.x) < 0.0032:
            return C['bib']
        return C['cheek']

    add_ellipsoid(md, (0, y_h, z_h), (p['headWidth'] * 0.55, p['head'] * 0.58, 0.012),
                  C['cheek'], 'Head', seg_u=12, seg_v=8, color_fn=head_color)
    # slightly proud white cheek patches so they catch light from the front
    for sx in (1, -1):
        add_ellipsoid(md, (sx * 0.0088, y_h + 0.001, z_h - 0.0005),
                      (0.0050, 0.0085, 0.0070), C['cheek'], 'Head', seg_u=8, seg_v=6)

    # short dark bill, overlapping the front of the head so it is not a detached dash
    bill_c = y_h + p['head'] * 0.52 + p['bill'] * 0.35
    add_box(md, (0, bill_c, z_h - 0.001),
            (0.0034, p['bill'] * 1.15, 0.0030), C['bill'], 'Beak', taper=(0.4, 1, 0.4))

    add_eye(md, (0.009, y_h + 0.003, z_h + 0.001), (1, 0.15, 0.1), 0.0024,
            C['eyeIris'], C['eyePupil'], 'Head', pupil_ratio=0.55)
    add_eye(md, (-0.009, y_h + 0.003, z_h + 0.001), (-1, 0.15, 0.1), 0.0024,
            C['eyeIris'], C['eyePupil'], 'Head', pupil_ratio=0.55)

    # grey fanned tail (not a 4 mm rod), length from the sheet
    add_tail_fan(md, _v(0, st['y_tail_base'] + 0.004, zb + 0.002),
                 st['y_tail_tip'] - 0.006, zb + 0.002, C['back'], 'Tail',
                 spread=0.022, chord=0.011, n=5, droop=0.0018)

    shoulder_l = _v(-p['bodyWidth'] * 0.42, st['y_body_fore'] - 0.01, zb + 0.006)
    add_mirrored_wings(md, shoulder_l, 'songbird', p, C, sweep=-0.18, spec=spec)

    for side, th, sh, ft in ((-1, 'Leg.L.Thigh', 'Leg.L.Shin', 'Leg.L.Foot'),
                             (1, 'Leg.R.Thigh', 'Leg.R.Shin', 'Leg.R.Foot')):
        hip = _v(side * 0.005, st['y_body_aft'] + 0.01, zb - 0.008)
        knee = hip + _v(0, 0.001, -0.010)
        ankle = _v(side * 0.005, hip.y + 0.001, 0.003)
        add_cyl(md, hip, knee, 0.0022, 0.0016, C['leg'], th, segs=5)
        add_cyl(md, knee, ankle, 0.0015, 0.0012, C['leg'], sh, segs=5)
        for tx, ty in ((0.0, 0.008), (0.003, 0.007), (-0.003, 0.007), (0.0, -0.004)):
            add_cyl(md, ankle, ankle + _v(tx, ty, -0.002), 0.0008, 0.0005, C['leg'], ft, segs=4)

    bones = _bird_bones(st, z_body, shoulder_l, p, 0.010, 0.012, spec)
    meta = _bird_meta(spec, md, st, z_body)
    return md, bones, meta

# ---------------------------------------------------------------------------
# Sockeye salmon (spawning male)
# ---------------------------------------------------------------------------

def build_sockeye(spec):
    C = _cols(spec)
    p = spec['parts']
    md = MeshData()
    L = spec['length']
    # centerline along +Y, snout at +L/2, caudal tip at -L/2, z=0 mid-body
    y_snout = L / 2
    y_head_aft = y_snout - p['head']
    y_body_aft = y_head_aft - p['body']
    y_tail_tip = -L / 2
    y_hump = y_head_aft - 0.05
    depth = p['humpHeight']

    # green upper snout on the lofted head (the fuselage carries the rest)
    add_box(md, (0, y_snout - 0.016, 0.010),
            (0.020, 0.042, 0.022), C['head'], 'Head', taper=(0.40, 1, 0.50))

    # hooked kype: pale lower jaw that projects past the snout and turns up
    hook = p['kypeHook']
    kype = [
        _v(0, y_snout - 0.085, -0.004),
        _v(0, y_snout - 0.020, -0.010),
        _v(0, y_snout + hook * 0.35, -0.022),
        _v(0, y_snout + hook * 0.55, -0.038),   # lowest point of the hook
        _v(0, y_snout + hook * 0.15, -0.048),   # upturned tip
        _v(0, y_snout - 0.030, -0.034),
        _v(0, y_snout - 0.080, -0.018),
    ]
    add_prism(md, kype, (1, 0, 0), 0.020, C['jaw'], 'Jaw')

    add_eye(md, (0.030, y_snout - 0.055, 0.014), (1, 0.1, 0.05), 0.011,
            C['eyeIris'], C['eyePupil'], 'Head')
    add_eye(md, (-0.030, y_snout - 0.055, 0.014), (-1, 0.1, 0.05), 0.011,
            C['eyeIris'], C['eyePupil'], 'Head')

    y_body_c = 0.5 * (y_head_aft + y_body_aft)
    y_ped = 0.5 * (y_body_aft + (y_tail_tip + 0.07))

    def fuse_color(pos, angle):
        # green head through the nape, red body, slightly darker belly
        if pos.y > y_head_aft - 0.01:
            return C['head']
        if pos.z < -0.04:
            return C['belly']
        return C['body']

    # one lofted fuselage so the nuptial hump is a smooth arch, not a backpack
    # stations: (y, z_center, half_height, half_width, bone)
    # peak depth ~ humpHeight (0.18), belly a little below mid-line
    hw = p['bodyWidth'] * 0.5
    stations = [
        (y_snout - 0.008,  0.000, 0.011, 0.009, 'Head'),
        (y_snout - 0.045,  0.002, 0.026, 0.026, 'Head'),
        (y_head_aft + 0.02, 0.008, 0.042, 0.034, 'Head'),
        (y_head_aft - 0.02, 0.022, 0.062, 0.037, 'Spine1'),
        (y_hump,            0.028, 0.080, 0.036, 'Spine1'),  # arch peak
        (y_hump - 0.08,     0.012, 0.062, 0.036, 'Spine1'),
        (y_body_aft + 0.04, 0.000, 0.040, 0.028, 'Spine2'),
        (y_ped,             0.000, 0.026, 0.018, 'Spine2'),
        (y_tail_tip + 0.090, 0.000, 0.016, 0.010, 'Caudal'),
    ]
    add_fuselage(md, stations, C['body'], 'Spine1', segs=14, color_fn=fuse_color)

    # caudal: two rounded lobes, modest fork, span from the sheet, flush with the peduncle
    span = p['caudalSpan']
    for sign in (1, -1):
        root = _v(0, y_tail_tip + 0.095, 0.0)
        tip = _v(0, y_tail_tip + 0.008, sign * span * 0.46)
        add_leaf_fin(md, root, tip, 0.022, C['fin'], 'Caudal', thick=0.008, normal=(1, 0, 0))

    # dorsal sitting on the arch peak (top of the loft at y_hump is ~0.108)
    d_root = _v(0, y_hump, 0.100)
    d_tip = _v(0, y_hump - 0.018, 0.152)
    add_leaf_fin(md, d_root, d_tip, 0.026, C['fin'], 'Dorsal', thick=0.007, normal=(1, 0, 0))

    # small fleshy adipose
    ad_root = _v(0, y_body_aft + 0.005, depth * 0.13)
    ad_tip = _v(0, y_body_aft - 0.018, depth * 0.13 + 0.022)
    add_leaf_fin(md, ad_root, ad_tip, 0.008, C['body'], 'Adipose', thick=0.005, normal=(1, 0, 0))

    # modest rounded anal
    a_root = _v(0, y_body_aft + 0.010, -depth * 0.14)
    a_tip = _v(0, y_body_aft - 0.025, -depth * 0.14 - 0.032)
    add_leaf_fin(md, a_root, a_tip, 0.014, C['fin'], 'Anal', thick=0.006, normal=(1, 0, 0))

    # paired pectorals and pelvics, leaf-shaped and in scale
    for side, bone in ((-1, 'Pectoral.L'), (1, 'Pectoral.R')):
        root = _v(side * p['bodyWidth'] * 0.42, y_head_aft - 0.03, -depth * 0.06)
        tip = root + _v(side * 0.018, -0.028, -0.030)
        add_leaf_fin(md, root, tip, 0.012, C['fin'], bone, thick=0.005, normal=(0, 1, 0))
    for side, bone in ((-1, 'Pelvic.L'), (1, 'Pelvic.R')):
        # sit the root on the belly (loft belly at this Y is about -0.046)
        root = _v(side * 0.016, y_body_c - 0.03, -0.040)
        tip = root + _v(0, -0.016, -0.018)
        add_leaf_fin(md, root, tip, 0.008, C['fin'], bone, thick=0.004, normal=(0, 1, 0))

    bones = [
        _bone('Root', (0, 0, 0), (0, 0.05, 0), None),
        _bone('Head', (0, y_head_aft, 0), (0, y_snout - 0.02, 0), 'Root'),
        _bone('Jaw', (0, y_snout - 0.06, -0.02), (0, y_snout + hook * 0.2, -0.04), 'Head'),
        _bone('Spine1', (0, y_head_aft, 0), (0, y_body_c, 0), 'Root'),
        _bone('Spine2', (0, y_body_c, 0), (0, y_body_aft, 0), 'Spine1'),
        _bone('Spine3', (0, y_body_aft, 0), (0, y_ped, 0), 'Spine2'),
        _bone('Caudal', (0, y_ped, 0), (0, y_tail_tip + 0.02, 0), 'Spine3'),
        _bone('Dorsal', (0, y_hump, depth * 0.3), (0, y_hump, depth * 0.5), 'Spine1'),
        _bone('Adipose', (0, y_body_aft, depth * 0.1), (0, y_body_aft, depth * 0.16), 'Spine2'),
        _bone('Anal', (0, y_body_aft, -depth * 0.12), (0, y_body_aft, -depth * 0.22), 'Spine2'),
        _bone('Pectoral.L', (-p['bodyWidth'] * 0.42, y_head_aft - 0.04, -depth * 0.08),
              (-p['bodyWidth'] * 0.42 - 0.04, y_head_aft - 0.06, -depth * 0.14), 'Spine1'),
        _bone('Pectoral.R', (p['bodyWidth'] * 0.42, y_head_aft - 0.04, -depth * 0.08),
              (p['bodyWidth'] * 0.42 + 0.04, y_head_aft - 0.06, -depth * 0.14), 'Spine1'),
        _bone('Pelvic.L', (-0.02, y_body_c - 0.04, -depth * 0.32),
              (-0.02, y_body_c - 0.06, -depth * 0.38), 'Spine2'),
        _bone('Pelvic.R', (0.02, y_body_c - 0.04, -depth * 0.32),
              (0.02, y_body_c - 0.06, -depth * 0.38), 'Spine2'),
    ]
    mn, mx, size = bbox_of(md)
    meta = {
        'id': spec['id'], 'bodyType': spec['bodyType'],
        'targetLength': L, 'targetDepth': depth,
        'measuredBBox': [size.x, size.y, size.z],
        'measuredLengthY': size.y, 'measuredHeightZ': size.z,
        'bboxMin': [mn.x, mn.y, mn.z], 'bboxMax': [mx.x, mx.y, mx.z],
        'triCount': md.tri_count(),
        'ySnout': y_snout, 'yTail': y_tail_tip,
    }
    return md, bones, meta

# ---------------------------------------------------------------------------
# Alaska moose (bull)
# ---------------------------------------------------------------------------

def build_moose(spec):
    C = _cols(spec)
    p = spec['parts']
    md = MeshData()
    shoulder_z = spec['shoulderHeight']
    chest = p['chestDepth']
    belly = p['bellyClearance']
    L = spec['noseToRump']
    y_nose = L / 2
    y_head_aft = y_nose - p['head']
    y_neck_aft = y_head_aft - p['neck']
    y_rump = -L / 2
    y_shoulder = y_neck_aft - 0.08
    y_body_c = 0.5 * (y_neck_aft + y_rump)
    z_back = shoulder_z
    z_belly = belly
    z_chest_c = 0.5 * (z_back + z_belly)

    # one continuous barrel fitted between rump and withers (do not overshoot the rump)
    y0, y1 = y_rump + 0.12, y_shoulder + 0.08
    yc = 0.5 * (y0 + y1)
    ry = 0.5 * (y1 - y0) + 0.08
    add_ellipsoid(md, (0, yc, z_chest_c),
                  (p['bodyWidth'] * 0.48, ry, chest * 0.46),
                  C['body'], 'Spine', seg_u=14, seg_v=8)
    # chest just thickens the front of the same barrel, almost the same radius
    add_ellipsoid(md, (0, y_shoulder - 0.04, z_chest_c + 0.03),
                  (p['bodyWidth'] * 0.47, 0.38, chest * 0.47),
                  C['body'], 'Chest', seg_u=12, seg_v=7)
    # low withers ridge, blended, not a second lobe
    add_ellipsoid(md, (0, y_shoulder + 0.02, z_back - 0.16),
                  (p['bodyWidth'] * 0.20, 0.32, 0.14),
                  C['hump'], 'Chest', seg_u=8, seg_v=5)

    # neck, short and thick, overlapping chest and skull
    add_cyl(md, (0, y_neck_aft + 0.14, z_back - 0.20),
            (0, y_head_aft + 0.12, z_back - 0.42),
            0.26, 0.18, C['body'], 'Neck', segs=10)

    # skull + long overhanging muzzle that droops past the mouth
    y_head_c = 0.5 * (y_nose + y_head_aft) + 0.04
    z_head = z_back - 0.44
    add_ellipsoid(md, (0, y_head_c - 0.12, z_head + 0.02),
                  (0.17, 0.24, 0.18),
                  C['body'], 'Head', seg_u=10, seg_v=7)
    # roman / hanging snout, longer and slightly drooped
    add_ellipsoid(md, (0, y_nose - p['snout'] * 0.38, z_head - 0.08),
                  (0.13, p['snout'] * 0.58, 0.13),
                  C['snout'], 'Head', seg_u=10, seg_v=6)
    # pale overhanging muzzle tip
    add_ellipsoid(md, (0, y_nose - 0.04, z_head - 0.12),
                  (0.09, 0.08, 0.07),
                  mix(C['snout'], (0.15, 0.12, 0.10), 0.4), 'Head', seg_u=8, seg_v=5)

    # dewlap / bell: a laterally flattened flap hanging from the throat, plus a small bulb
    bell_root = _v(0, y_head_aft + 0.16, z_head - 0.14)
    bell_pts = [
        bell_root + _v(0,  0.04,  0.02),
        bell_root + _v(0,  0.08, -p['bell'] * 0.45),
        bell_root + _v(0,  0.04, -p['bell'] - 0.02),
        bell_root + _v(0, -0.02, -p['bell'] * 0.70),
        bell_root + _v(0, -0.04, -0.04),
    ]
    add_prism(md, bell_pts, (1, 0, 0), 0.055, C['bell'], 'Head')
    add_ellipsoid(md, bell_root + _v(0, 0.04, -p['bell'] - 0.03),
                  (0.035, 0.04, 0.05), C['bell'], 'Head', seg_u=6, seg_v=4)

    for side in (-1, 1):
        bone = 'Ear.L' if side < 0 else 'Ear.R'
        root = _v(side * 0.14, y_head_aft + 0.06, z_head + 0.12)
        tip = root + _v(side * 0.08, -0.04, p['ear'] * 0.85)
        add_box(md, (root + tip) * 0.5, (0.06, 0.08, p['ear']), C['ear'], bone,
                rot=(0.2, 0, side * 0.4), taper=(0.45, 1, 0.5))

    add_eye(md, (0.12, y_head_aft + 0.22, z_head + 0.04), (1, 0.3, 0.1), 0.028,
            C['eyeIris'], C['eyePupil'], 'Head')
    add_eye(md, (-0.12, y_head_aft + 0.22, z_head + 0.04), (-1, 0.3, 0.1), 0.028,
            C['eyeIris'], C['eyePupil'], 'Head')

    # palmate antlers: larger shovels, tines along the outer rim, brow palms
    spread = spec['antlerSpread']
    palm_h = p['antlerPalmHeight']
    for side in (-1, 1):
        bone = 'Antler.L' if side < 0 else 'Antler.R'
        ped = _v(side * 0.11, y_head_aft + 0.12, z_head + 0.18)
        out_v, up_v, fwd_v = _v(side, 0, 0), _v(0, 0, 1), _v(0, 1, 0)
        # tilt the shovel slightly forward so the palm reads from the side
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
        # tines along the outer / top rim of the palm
        tine_uv = [
            (0.24, 0.10, 0.18), (0.22, 0.22, 0.20), (0.14, 0.34, 0.20),
            (0.02, 0.40, 0.18), (-0.08, 0.32, 0.14),
        ]
        for u, v, length in tine_uv:
            root = palm + out_v * u + up_v * v
            tip = root + up_v * length + out_v * 0.05 + fwd_v * (-0.02)
            add_cyl(md, root, tip, 0.020, 0.008, C['antler'], bone, segs=5)
        # brow palm pointing toward the nose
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
        # short brow tine
        add_cyl(md, brow, brow + fwd_v * 0.14 + up_v * 0.08, 0.018, 0.008, C['antler'], bone, segs=5)

    # legs: long, with visible joints and paler stockings
    fore_y = y_shoulder - 0.05
    hind_y = y_rump + 0.28

    def add_leg(side, y, fore, names):
        thigh_n, calf_n, hoof_n = names
        z_hip = z_belly + 0.18
        hip = _v(side * 0.22, y, z_hip)
        if fore:
            # shoulder -> elbow slightly back -> cannon -> hoof slightly forward
            knee = _v(side * 0.24, y - 0.06, 0.95)
            ankle = _v(side * 0.22, y + 0.03, 0.16)
            hoof_tip = _v(side * 0.22, y + 0.10, 0.0)
            add_cyl(md, hip, knee, 0.080, 0.062, C['body'], thigh_n, segs=7)
            add_ellipsoid(md, knee, (0.052, 0.055, 0.065), C['body'], thigh_n, seg_u=5, seg_v=3)
            mid = knee.lerp(ankle, 0.40)
            add_cyl(md, knee, mid, 0.052, 0.042, C['body'], calf_n, segs=7)
            add_cyl(md, mid, ankle, 0.038, 0.032, C['leg'], calf_n, segs=7)
        else:
            # hip -> stifle slightly forward -> hock back -> long cannon to fetlock
            knee = _v(side * 0.24, y + 0.08, 1.00)
            hock = _v(side * 0.22, y - 0.16, 0.48)
            ankle = _v(side * 0.22, y - 0.05, 0.16)
            hoof_tip = _v(side * 0.22, y + 0.02, 0.0)
            add_cyl(md, hip, knee, 0.090, 0.062, C['body'], thigh_n, segs=7)
            add_ellipsoid(md, knee, (0.052, 0.055, 0.065), C['body'], thigh_n, seg_u=5, seg_v=3)
            add_cyl(md, knee, hock, 0.052, 0.044, C['body'], calf_n, segs=7)
            add_ellipsoid(md, hock, (0.040, 0.048, 0.055), C['body'], calf_n, seg_u=5, seg_v=3)
            add_cyl(md, hock, ankle, 0.036, 0.030, C['leg'], calf_n, segs=7)
        # hoof overlaps the fetlock so it does not float
        add_box(md, ankle + _v(0, -0.02, 0.01), (0.035, 0.035, 0.03), C['hoof'], hoof_n)
        add_box(md, _v(hoof_tip.x, (ankle.y + hoof_tip.y) * 0.5 + 0.02, 0.07),
                (0.07, 0.12, 0.16), C['hoof'], hoof_n, taper=(0.85, 1, 0.75))
        return hip, knee, ankle, hoof_tip

    legs = {}
    for side, tag in ((-1, 'L'), (1, 'R')):
        legs[f'F{tag}'] = add_leg(side, fore_y, True,
                                  (f'Shoulder.{tag}', f'Forearm.{tag}', f'ForeHoof.{tag}'))
        legs[f'H{tag}'] = add_leg(side, hind_y, False,
                                 (f'Thigh.{tag}', f'Calf.{tag}', f'HindHoof.{tag}'))

    def b_from_leg(tag, pts, parent, names):
        hip, knee, ankle, hoof = pts
        return [
            _bone(names[0], hip, knee, parent),
            _bone(names[1], knee, ankle, names[0]),
            _bone(names[2], ankle, hoof, names[1]),
        ]

    bones = [
        _bone('Root', (0, 0, 0), (0, 0, 0.2), None),
        _bone('Pelvis', (0, hind_y, z_chest_c), (0, y_body_c, z_chest_c), 'Root'),
        _bone('Spine', (0, y_body_c, z_chest_c), (0, y_shoulder, z_chest_c + 0.05), 'Pelvis'),
        _bone('Chest', (0, y_shoulder, z_chest_c + 0.05), (0, y_neck_aft, z_back - 0.15), 'Spine'),
        _bone('Neck', (0, y_neck_aft + 0.05, z_back - 0.25), (0, y_head_aft + 0.05, z_back - 0.38), 'Chest'),
        _bone('Head', (0, y_head_aft, z_head), (0, y_nose - 0.1, z_head - 0.04), 'Neck'),
        _bone('Ear.L', (-0.14, y_head_aft + 0.06, z_head + 0.12),
              (-0.22, y_head_aft + 0.02, z_head + 0.12 + p['ear'] * 0.85), 'Head'),
        _bone('Ear.R', (0.14, y_head_aft + 0.06, z_head + 0.12),
              (0.22, y_head_aft + 0.02, z_head + 0.12 + p['ear'] * 0.85), 'Head'),
        _bone('Antler.L', (-0.11, y_head_aft + 0.12, z_head + 0.18),
              (-spread * 0.32, y_head_aft - 0.05, z_head + 0.18 + palm_h * 0.55), 'Head'),
        _bone('Antler.R', (0.11, y_head_aft + 0.12, z_head + 0.18),
              (spread * 0.32, y_head_aft - 0.05, z_head + 0.18 + palm_h * 0.55), 'Head'),
    ]
    bones += b_from_leg('FL', legs['FL'], 'Chest', ('Shoulder.L', 'Forearm.L', 'ForeHoof.L'))
    bones += b_from_leg('FR', legs['FR'], 'Chest', ('Shoulder.R', 'Forearm.R', 'ForeHoof.R'))
    bones += b_from_leg('HL', legs['HL'], 'Pelvis', ('Thigh.L', 'Calf.L', 'HindHoof.L'))
    bones += b_from_leg('HR', legs['HR'], 'Pelvis', ('Thigh.R', 'Calf.R', 'HindHoof.R'))

    mn, mx, size = bbox_of(md)
    meta = {
        'id': spec['id'], 'bodyType': spec['bodyType'],
        'targetShoulderHeight': shoulder_z, 'targetNoseToRump': L, 'targetAntlerSpread': spread,
        'measuredBBox': [size.x, size.y, size.z],
        'measuredLengthY': size.y, 'measuredSpanX': size.x, 'measuredHeightZ': size.z,
        'bboxMin': [mn.x, mn.y, mn.z], 'bboxMax': [mx.x, mx.y, mx.z],
        'triCount': md.tri_count(),
        'yNose': y_nose, 'yRump': y_rump, 'zShoulder': z_back,
    }
    return md, bones, meta

# ---------------------------------------------------------------------------
# LOD stand-ins (cheap 3D hulls, same bounding mass and colour, no pop-in)
# ---------------------------------------------------------------------------

def build_lod_from_meta(spec, kind, color=None):
    md = MeshData()
    C = _cols(spec)
    if kind == 'bald_eagle':
        L, S, H = spec['length'], spec['wingspan'], 0.28
        col = C['body']
        add_box(md, (0, 0, 0.12), (0.18, L * 0.5, 0.16), col, 'Body')
        add_box(md, (0, L * 0.32, 0.20), (0.08, 0.16, 0.08), C['head'], 'Head')
        add_box(md, (0, L * 0.44, 0.18), (0.03, 0.10, 0.04), C['bill'], 'Head')
        add_box(md, (0, -L * 0.32, 0.12), (0.16, 0.28, 0.03), C['tail'], 'Body')
        add_box(md, (0, 0.04, 0.16), (S * 0.96, 0.22, 0.03), C['wing'], 'Body')
    elif kind == 'common_loon':
        L, S = spec['length'], spec['wingspan']
        add_box(md, (0, 0, 0.04), (0.14, L * 0.55, 0.12), C['bodyBlack'], 'Body', taper=(0.7, 1, 0.8))
        add_box(md, (0, L * 0.28, 0.10), (0.06, 0.22, 0.06), C['head'], 'Head')
        add_box(md, (0, L * 0.42, 0.10), (0.02, 0.10, 0.03), C['bill'], 'Head')
        add_box(md, (0, 0.02, 0.10), (S * 0.9, 0.12, 0.02), C['bodyBlack'], 'Body')
    elif kind == 'black_capped_chickadee':
        L, S = spec['length'], spec['wingspan']
        add_box(md, (0, 0, 0.02), (0.024, L * 0.4, 0.026), C['back'], 'Body')
        add_box(md, (0, L * 0.22, 0.028), (0.02, 0.028, 0.02), C['cap'], 'Head')
        add_box(md, (0, -L * 0.28, 0.02), (0.012, 0.04, 0.004), C['back'], 'Body')
        add_box(md, (0, 0.0, 0.024), (S * 0.9, 0.02, 0.006), C['wing'], 'Body')
    elif kind == 'sockeye_salmon':
        L, D = spec['length'], spec['parts']['humpHeight']
        add_box(md, (0, 0, 0.02), (0.06, L * 0.7, D * 0.7), C['body'], 'Spine1', taper=(0.5, 1, 0.6))
        add_box(md, (0, L * 0.32, 0.0), (0.05, 0.14, D * 0.4), C['head'], 'Head', taper=(0.4, 1, 0.5))
        add_box(md, (0, -L * 0.42, 0.0), (0.01, 0.08, 0.12), C['fin'], 'Caudal', taper=(1, 1, 0.3))
    else:  # moose
        H, L, S = spec['shoulderHeight'], spec['noseToRump'], spec['antlerSpread']
        add_box(md, (0, 0, H * 0.72), (0.6, L * 0.5, 0.8), C['body'], 'Spine')
        add_box(md, (0, L * 0.32, H * 0.72), (0.28, 0.55, 0.32), C['snout'], 'Head', taper=(0.6, 1, 0.7))
        add_box(md, (0, L * 0.05, H + 0.15), (S * 0.9, 0.35, 0.12), C['antler'], 'Head')
        for x, y in ((-0.22, 0.4), (0.22, 0.4), (-0.22, -0.55), (0.22, -0.55)):
            add_box(md, (x, y, H * 0.28), (0.12, 0.12, H * 0.55), C['leg'] if True else C['body'], 'Spine')
    mn, mx, size = bbox_of(md)
    return md, {
        'id': spec['id'] + '_lod',
        'triCount': md.tri_count(),
        'measuredBBox': [size.x, size.y, size.z],
        'bboxMin': [mn.x, mn.y, mn.z], 'bboxMax': [mx.x, mx.y, mx.z],
    }


BUILDERS = {
    'bald_eagle': build_bald_eagle,
    'common_loon': build_common_loon,
    'black_capped_chickadee': build_chickadee,
    'sockeye_salmon': build_sockeye,
    'moose': build_moose,
}
