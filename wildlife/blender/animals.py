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

    # body (dark brown keel) — slightly longer so it meets the neck and rump
    add_ellipsoid(md, (0, yb, zb), (p['bodyWidth'] * 0.5, p['body'] * 0.58, p['bodyDepth'] * 0.5),
                  C['body'], 'Body', seg_u=10, seg_v=6)

    # short thick neck, overlapping body and head
    add_cyl(md, (0, st['y_neck_base'] - 0.04, zb + 0.01),
            (0, st['y_neck_top'] + 0.02, zb + 0.05),
            0.055, 0.042, C['body'], 'Neck', segs=8)

    # white head, tucked onto the neck
    y_h = 0.5 * (st['y_head_aft'] + st['y_head_fore']) - 0.01
    z_h = zb + 0.07
    add_ellipsoid(md, (0, y_h, z_h), (p['headWidth'] * 0.5, p['head'] * 0.55, p['headDepth'] * 0.5),
                  C['head'], 'Head', seg_u=10, seg_v=6)

    # yellow bill, hooked
    y_b0 = st['y_head_fore'] - 0.01
    add_box(md, (0, y_b0 + p['bill'] * 0.42, z_h - 0.004),
            (0.032, p['bill'] * 0.95, p['billDepth']), C['bill'], 'Beak',
            taper=(0.35, 1, 0.35))
    # hook at the tip, dropping down
    add_box(md, (0, st['y_bill_tip'] - 0.022, z_h - 0.022),
            (0.018, 0.030, 0.024), C['bill'], 'Beak', rot=(0.5, 0, 0), taper=(0.4, 1, 0.5))
    # cere
    add_box(md, (0, y_b0 + 0.012, z_h + 0.006),
            (0.034, 0.028, 0.022), C['cere'], 'Beak')

    add_eye(md, (0.038, y_h + 0.018, z_h + 0.012), (1, 0.2, 0.15), 0.011,
            C['eyeIris'], C['eyePupil'], 'Head')
    add_eye(md, (-0.038, y_h + 0.018, z_h + 0.012), (-1, 0.2, 0.15), 0.011,
            C['eyeIris'], C['eyePupil'], 'Head')

    # white tail fan, overlapping the rump so it is not a floating slab
    y_t = 0.5 * (st['y_tail_tip'] + st['y_tail_base'])
    fan = [
        _v(-0.04, st['y_tail_base'] + 0.04, zb + 0.02),
        _v( 0.04, st['y_tail_base'] + 0.04, zb + 0.02),
        _v( 0.13, st['y_tail_tip'] + 0.02, zb + 0.01),
        _v( 0.00, st['y_tail_tip'] - 0.01, zb + 0.01),
        _v(-0.13, st['y_tail_tip'] + 0.02, zb + 0.01),
    ]
    add_prism(md, fan, (0, 0, 1), 0.022, C['tail'], 'Tail')

    # wings
    shoulder_l = _v(-p['bodyWidth'] * 0.42, st['y_body_fore'] - 0.06, zb + 0.04)
    add_mirrored_wings(md, shoulder_l, 'raptor', p, C, sweep=-0.10, spec=spec)

    # legs (upper tarsus feathered dark, lower + feet yellow)
    for side, bone_th, bone_sh, bone_ft in (
        (-1, 'Leg.L.Thigh', 'Leg.L.Shin', 'Leg.L.Foot'),
        (1, 'Leg.R.Thigh', 'Leg.R.Shin', 'Leg.R.Foot'),
    ):
        hip = _v(side * 0.05, st['y_body_aft'] + 0.07, zb - p['bodyDepth'] * 0.25)
        knee = hip + _v(0, 0.01, -thigh)
        ankle = _v(side * 0.05, hip.y + 0.01, tarsus * 0.15)
        add_cyl(md, hip, knee, 0.028, 0.018, C['body'], bone_th, segs=6)
        # upper tarsus feathered, lower bare yellow — split the shin
        mid = (knee + ankle) * 0.5
        add_cyl(md, knee, mid, 0.016, 0.014, C['body'], bone_sh, segs=6)
        add_cyl(md, mid, ankle, 0.012, 0.011, C['feet'], bone_sh, segs=6)
        # foot: 4 toes (3 forward, 1 back) with black talons
        ankle_p = ankle
        toes = [
            (0.00, 0.055, 0.0),
            (0.022, 0.048, -0.01),
            (-0.022, 0.048, -0.01),
            (0.0, -0.028, 0.0),
        ]
        for tx, ty, tz in toes:
            tip = ankle_p + _v(side * 0.002 + tx, ty, tz)
            add_cyl(md, ankle_p, tip, 0.007, 0.005, C['feet'], bone_ft, segs=5, cap=True)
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
    # hips
    hip_z = zb - p['bodyDepth'] * 0.25
    hip_y = st['y_body_aft'] + 0.07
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
        hip = _v(s * 0.05, hip_y, hip_z)
        knee = hip + _v(0, 0.01, -thigh)
        ankle = _v(s * 0.05, hip.y + 0.01, tarsus * 0.15)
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
        # belly and lower flanks white; the back is dark, with a checker saddle added on top
        if local.z < -p['bodyDepth'] * 0.05:
            return C['bodyWhite']
        if local.z < 0.0 and abs(local.x) > p['bodyWidth'] * 0.12:
            return C['bodyWhite']
        return C['bodyBlack']

    add_ellipsoid(md, (0, yb, zb), (p['bodyWidth'] * 0.5, p['body'] * 0.56, p['bodyDepth'] * 0.5),
                  C['bodyBlack'], 'Body', seg_u=12, seg_v=8, color_fn=body_color)
    # stylized black-and-white checker saddle (the breeding-plumage field mark)
    nY, nX = 6, 4
    y0, y1 = st['y_body_aft'] + 0.05, st['y_body_fore'] - 0.06
    half = p['bodyWidth'] * 0.30
    for iy in range(nY):
        for ix in range(nX):
            col = C['bodyWhite'] if ((ix + iy) & 1) == 0 else C['bodyBlack']
            yy = y0 + (iy + 0.5) / nY * (y1 - y0)
            xx = -half + (ix + 0.5) / nX * (2 * half)
            add_box(md, (xx, yy, zb + p['bodyDepth'] * 0.46),
                    (2 * half / nX * 0.92, (y1 - y0) / nY * 0.92, 0.010), col, 'Body')

    # neck: black with white necklace + chinstrap
    def neck_color(t_from_base):
        # necklace around mid-upper neck, chinstrap lower front
        return C['head']

    n0 = _v(0, st['y_neck_base'] - 0.05, zb + 0.01)
    n1 = _v(0, st['y_neck_top'] + 0.01, zb + p['bodyDepth'] * 0.35)
    add_cyl(md, n0, n1, 0.038, 0.034, C['head'], 'Neck', segs=10)
    # necklace: a white ring around the upper neck
    mid = n0.lerp(n1, 0.62)
    add_cyl(md, mid + (n1 - n0) * -0.04, mid + (n1 - n0) * 0.04, 0.040, 0.040, C['necklace'], 'Neck', segs=10, cap=False)
    # chinstrap: a thinner white band on the lower front of the neck
    chin = n0.lerp(n1, 0.28)
    add_box(md, (0, chin.y, chin.z - 0.02), (0.055, 0.018, 0.016), C['necklace'], 'Neck')

    # iridescent-black head (we use a very dark green-black)
    y_h = 0.5 * (st['y_head_aft'] + st['y_head_fore'])
    z_h = n1.z + 0.02
    add_ellipsoid(md, (0, y_h, z_h), (p['headWidth'] * 0.5, p['head'] * 0.52, 0.042),
                  C['head'], 'Head', seg_u=10, seg_v=6)

    # dagger bill
    add_box(md, (0, st['y_head_fore'] + p['bill'] * 0.45, z_h - 0.002),
            (0.016, p['bill'], p['billDepth']), C['bill'], 'Beak', taper=(0.25, 1, 0.3))

    add_eye(md, (0.032, y_h + 0.01, z_h + 0.01), (1, 0.15, 0.1), 0.009,
            C['eyeIris'], C['eyePupil'], 'Head')
    add_eye(md, (-0.032, y_h + 0.01, z_h + 0.01), (-1, 0.15, 0.1), 0.009,
            C['eyeIris'], C['eyePupil'], 'Head')

    # short tail
    add_box(md, (0, st['y_tail_base'] - p['tail'] * 0.4, zb + 0.01),
            (0.05, p['tail'], 0.016), C['bodyBlack'], 'Tail', taper=(0.6, 1, 0.5))

    # relatively small, pointed wings
    shoulder_l = _v(-p['bodyWidth'] * 0.40, st['y_body_fore'] - 0.10, zb + 0.04)
    add_mirrored_wings(md, shoulder_l, 'waterfowl', p, C, sweep=-0.16, spec=spec)

    # legs FAR BACK, large webbed feet trailing
    leg_y = st['y_body_aft'] + p['body'] * (1 - p['legSetback'])  # setback 0.85 from bill, i.e. near aft
    # actually legSetback is 0.85 of body-from-bill... use aft + 0.06
    leg_y = st['y_body_aft'] + 0.05
    for side, th, sh, ft in ((-1, 'Leg.L.Thigh', 'Leg.L.Shin', 'Leg.L.Foot'),
                             (1, 'Leg.R.Thigh', 'Leg.R.Shin', 'Leg.R.Foot')):
        hip = _v(side * 0.04, leg_y, zb - 0.03)
        knee = hip + _v(0, -0.03, -0.07)
        ankle = knee + _v(0, -0.04, -0.06)
        add_cyl(md, hip, knee, 0.016, 0.012, C['foot'], th, segs=6)
        add_cyl(md, knee, ankle, 0.011, 0.010, C['foot'], sh, segs=6)
        # webbed foot: three long toes with webbing prism
        tips = [
            ankle + _v(side * 0.01, -0.01, -0.09),
            ankle + _v(side * 0.04, 0.01, -0.08),
            ankle + _v(side * -0.02, 0.00, -0.08),
        ]
        for t in tips:
            add_cyl(md, ankle, t, 0.006, 0.004, C['foot'], ft, segs=5)
        # webbing
        web = [ankle + _v(0, 0, -0.01)] + tips
        add_prism(md, web, (1, 0, 0), 0.004, mix(C['foot'], C['bodyBlack'], 0.3), ft)

    # reuse bone helper but with swimming z and short legs
    # custom bones for loon legs
    bones = _bird_bones(st, z_body, shoulder_l, p, 0.07, 0.06, spec)
    # overwrite foot bones later is hard; _bird_bones already placed perched-style legs.
    # Rebuild leg bones to match the trailing loon legs.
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
        if local.z < -0.002:
            return C['belly']
        if local.x > 0.004 or local.x < -0.004:
            # flanks / sides buff
            if local.z < 0.008:
                return C['side']
        return C['back']

    add_ellipsoid(md, (0, yb, zb), (p['bodyWidth'] * 0.5, p['body'] * 0.52, p['bodyDepth'] * 0.5),
                  C['back'], 'Body', seg_u=10, seg_v=6, color_fn=body_color)

    # almost no neck — a wide collar so the big head sits on the body
    add_cyl(md, (0, st['y_neck_base'] - 0.008, zb + 0.001),
            (0, st['y_neck_top'] + 0.004, zb + 0.006),
            0.011, 0.010, C['back'], 'Neck', segs=6)

    # pull the head back so it overlaps the body (chickadees are big-headed and short-necked)
    y_h = 0.5 * (st['y_head_aft'] + st['y_head_fore']) - 0.004
    z_h = zb + 0.008

    add_ellipsoid(md, (0, y_h, z_h), (p['headWidth'] * 0.5, p['head'] * 0.55, 0.011),
                  C['cheek'], 'Head', seg_u=10, seg_v=6)
    # black cap / helmet: crown and forehead, leaving the cheeks white
    add_ellipsoid(md, (0, y_h + 0.001, z_h + 0.005), (0.009, 0.016, 0.008),
                  C['cap'], 'Head', seg_u=8, seg_v=5)
    # forehead drop of the cap, just past the eye line
    add_box(md, (0, y_h + 0.008, z_h + 0.003), (0.014, 0.012, 0.010), C['cap'], 'Head',
            taper=(0.8, 1, 0.7))
    # white cheek patches, the field mark
    for s in (-1, 1):
        add_ellipsoid(md, (s * 0.009, y_h + 0.001, z_h - 0.001), (0.005, 0.009, 0.007),
                      C['cheek'], 'Head', seg_u=6, seg_v=4)
    # black bib on the throat, flush with the breast (not a protruding box)
    add_box(md, (0, st['y_body_fore'] - 0.002, zb - 0.004),
            (0.012, 0.010, 0.010), C['bib'], 'Body', taper=(0.85, 1, 0.8))

    # short dark bill
    add_box(md, (0, st['y_head_fore'] + p['bill'] * 0.45, z_h - 0.001),
            (0.0035, p['bill'], 0.0032), C['bill'], 'Beak', taper=(0.4, 1, 0.4))

    # dark eye sits in the cap/cheek border
    add_eye(md, (0.009, y_h + 0.003, z_h + 0.001), (1, 0.15, 0.1), 0.0024,
            C['eyeIris'], C['eyePupil'], 'Head', pupil_ratio=0.55)
    add_eye(md, (-0.009, y_h + 0.003, z_h + 0.001), (-1, 0.15, 0.1), 0.0024,
            C['eyeIris'], C['eyePupil'], 'Head', pupil_ratio=0.55)

    # long narrow tail
    add_box(md, (0, 0.5 * (st['y_tail_tip'] + st['y_tail_base']), zb + 0.002),
            (0.014, p['tail'] * 0.98, 0.004), C['back'], 'Tail', taper=(0.7, 1, 0.5))

    shoulder_l = _v(-p['bodyWidth'] * 0.42, st['y_body_fore'] - 0.01, zb + 0.006)
    add_mirrored_wings(md, shoulder_l, 'songbird', p, C, sweep=-0.18, spec=spec)

    # tiny perching feet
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
    # hump sits over the nape / front of the body
    y_hump = y_head_aft - 0.04
    depth = p['humpHeight']

    # Head (olive green), slightly longer lower jaw (kype)
    def head_color(unit, local):
        return C['head']

    add_ellipsoid(md, (0, (y_snout + y_head_aft) * 0.5 - 0.01, 0.0),
                  (p['bodyWidth'] * 0.50, p['head'] * 0.58, depth * 0.32),
                  C['head'], 'Head', seg_u=10, seg_v=6, color_fn=head_color)
    # a green collar so the head meets the red body with no gap
    add_cyl(md, (0, y_head_aft + 0.03, 0.0), (0, y_head_aft - 0.05, 0.02),
            p['bodyWidth'] * 0.48, p['bodyWidth'] * 0.46, C['head'], 'Head', segs=8)

    # kype: pale lower jaw that hooks up at the tip, drawn as a side-view prism so it stays attached
    kype = [
        _v(0, y_snout - 0.07, -0.008),
        _v(0, y_snout - 0.01, -0.012),
        _v(0, y_snout + 0.01, -0.028),
        _v(0, y_snout - 0.01, -0.040),
        _v(0, y_snout - 0.06, -0.028),
    ]
    add_prism(md, kype, (1, 0, 0), 0.022, C['jaw'], 'Jaw')
    # upper snout
    add_box(md, (0, y_snout - 0.018, 0.012),
            (0.024, 0.050, 0.026), C['head'], 'Head', taper=(0.4, 1, 0.5))
    # a few visible teeth along the kype
    for i in range(3):
        add_box(md, (0.0, y_snout - 0.02 - i * 0.012, -0.028 - i * 0.006),
                (0.005, 0.005, 0.008), C['jaw'], 'Jaw', taper=(0.3, 1, 0.3))

    add_eye(md, (0.032, y_snout - 0.055, 0.015), (1, 0.1, 0.05), 0.012,
            C['eyeIris'], C['eyePupil'], 'Head')
    add_eye(md, (-0.032, y_snout - 0.055, 0.015), (-1, 0.1, 0.05), 0.012,
            C['eyeIris'], C['eyePupil'], 'Head')

    # red body with a pronounced dorsal hump just behind the head — no large spots
    def body_color(unit, local):
        if local.z < -depth * 0.28:
            return C['belly']
        return C['body']

    # main body, deeper at the hump (fore) than the peduncle
    y_body_c = 0.5 * (y_head_aft + y_body_aft)
    add_ellipsoid(md, (0, y_body_c + 0.02, 0.01),
                  (p['bodyWidth'] * 0.5, p['body'] * 0.58, depth * 0.42),
                  C['body'], 'Spine1', seg_u=12, seg_v=8, color_fn=body_color)
    # extra hump mass on the nape
    add_ellipsoid(md, (0, y_hump, depth * 0.22),
                  (p['bodyWidth'] * 0.32, 0.10, depth * 0.28),
                  C['body'], 'Spine1', seg_u=8, seg_v=5)

    # peduncle
    y_ped = 0.5 * (y_body_aft + (y_tail_tip + 0.07))
    add_ellipsoid(md, (0, y_ped, 0.0),
                  (p['bodyWidth'] * 0.28, 0.11, depth * 0.18),
                  C['body'], 'Spine2', seg_u=8, seg_v=5)

    # caudal fin: two clean lobes in a fork, no spots
    span = p['caudalSpan']
    for sign in (1, -1):
        lobe = [
            _v(0, y_tail_tip + 0.10, 0.0),
            _v(0, y_tail_tip + 0.05, sign * span * 0.48),
            _v(0, y_tail_tip + 0.005, sign * span * 0.36),
            _v(0, y_tail_tip + 0.055, sign * 0.015),
        ]
        add_prism(md, lobe, (1, 0, 0), 0.010, C['fin'], 'Caudal')

    # dorsal fin on the hump
    dfin = [
        _v(0, y_hump + 0.04, depth * 0.42),
        _v(0, y_hump - 0.02, depth * 0.42 + 0.09),
        _v(0, y_hump - 0.08, depth * 0.38 + 0.05),
        _v(0, y_hump - 0.08, depth * 0.36),
    ]
    add_prism(md, dfin, (1, 0, 0), 0.008, C['fin'], 'Dorsal')

    # adipose fin (salmonid mark): small fleshy tab behind the dorsal, ahead of the caudal
    ad = [
        _v(0, y_body_aft + 0.01, depth * 0.14),
        _v(0, y_body_aft - 0.01, depth * 0.14 + 0.025),
        _v(0, y_body_aft - 0.025, depth * 0.12),
    ]
    add_prism(md, ad, (1, 0, 0), 0.006, C['body'], 'Adipose')

    # anal fin
    anal = [
        _v(0, y_body_aft + 0.02, -depth * 0.16),
        _v(0, y_body_aft - 0.03, -depth * 0.16 - 0.05),
        _v(0, y_body_aft - 0.06, -depth * 0.12),
    ]
    add_prism(md, anal, (1, 0, 0), 0.007, C['fin'], 'Anal')

    # paired pectorals and a pelvic pair
    for side, bone in ((-1, 'Pectoral.L'), (1, 'Pectoral.R')):
        root = _v(side * p['bodyWidth'] * 0.42, y_head_aft - 0.04, -depth * 0.08)
        tip = root + _v(side * 0.04, -0.02, -0.06)
        add_box(md, (root + tip) * 0.5, (0.012, 0.07, 0.045), C['fin'], bone,
                rot=(0.4, 0, side * 0.3), taper=(0.35, 1, 0.4))
    for side, bone in ((-1, 'Pelvic.L'), (1, 'Pelvic.R')):
        root = _v(side * 0.02, y_body_c - 0.04, -depth * 0.32)
        add_box(md, root + _v(0, -0.01, -0.02), (0.01, 0.05, 0.03), C['fin'], bone,
                rot=(0.5, 0, 0), taper=(0.3, 1, 0.4))

    bones = [
        _bone('Root', (0, 0, 0), (0, 0.05, 0), None),
        _bone('Head', (0, y_head_aft, 0), (0, y_snout - 0.02, 0), 'Root'),
        _bone('Jaw', (0, y_snout - 0.06, -0.02), (0, y_snout - 0.01, -0.04), 'Head'),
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
    # nose at +Y, rump at -Y, hooves at z=0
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

    # barrel / rump, slightly lower than the withers
    add_ellipsoid(md, (0, y_body_c - 0.02, z_chest_c - 0.04),
                  (p['bodyWidth'] * 0.48, p['body'] * 0.46, chest * 0.42),
                  C['body'], 'Spine', seg_u=10, seg_v=6)
    # chest, taller, overlapping the barrel
    add_ellipsoid(md, (0, y_shoulder - 0.10, z_chest_c + 0.02),
                  (p['bodyWidth'] * 0.46, 0.55, chest * 0.46),
                  C['body'], 'Chest', seg_u=8, seg_v=6)
    # muscular shoulder hump as an elongated ridge on the withers (not a separate ball)
    add_ellipsoid(md, (0, y_shoulder + 0.02, z_back - 0.14),
                  (p['bodyWidth'] * 0.26, 0.40, 0.20),
                  C['hump'], 'Chest', seg_u=8, seg_v=5)

    # neck, short and thick, overlapping chest and skull
    add_cyl(md, (0, y_neck_aft + 0.12, z_back - 0.22),
            (0, y_head_aft + 0.10, z_back - 0.40),
            0.24, 0.19, C['body'], 'Neck', segs=8)

    # massive head / bulbous snout
    y_head_c = 0.5 * (y_nose + y_head_aft) + 0.04
    z_head = z_back - 0.42
    add_ellipsoid(md, (0, y_head_c - 0.10, z_head),
                  (0.18, 0.26, 0.18),
                  C['body'], 'Head', seg_u=8, seg_v=6)
    # roman / overhanging snout
    add_ellipsoid(md, (0, y_nose - p['snout'] * 0.42, z_head - 0.06),
                  (0.14, p['snout'] * 0.52, 0.14),
                  C['snout'], 'Head', seg_u=8, seg_v=6)
    # nostrils / pale muzzle tip
    add_box(md, (0, y_nose - 0.04, z_head - 0.10),
            (0.12, 0.08, 0.08), mix(C['snout'], (0.15, 0.12, 0.10), 0.4), 'Head', taper=(0.7, 1, 0.7))

    # dewlap / bell hanging from the throat
    bell_root = _v(0, y_head_aft + 0.12, z_head - 0.16)
    add_cyl(md, bell_root, bell_root + _v(0, 0.04, -p['bell']),
            0.045, 0.03, C['bell'], 'Head', segs=6)
    add_ellipsoid(md, bell_root + _v(0, 0.04, -p['bell'] - 0.03),
                  (0.04, 0.04, 0.05), C['bell'], 'Head', seg_u=6, seg_v=4)

    # big ears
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

    # palmate antlers: spread is tip-to-tip. Built as a true left/right pair
    # in the same local frame so both palms read as shovels.
    spread = spec['antlerSpread']
    palm_h = p['antlerPalmHeight']
    for side in (-1, 1):
        bone = 'Antler.L' if side < 0 else 'Antler.R'
        ped = _v(side * 0.10, y_head_aft + 0.10, z_head + 0.16)
        out_v, up_v, fwd_v = _v(side, 0, 0), _v(0, 0, 1), _v(0, 1, 0)
        palm = ped + out_v * (spread * 0.28) + up_v * (palm_h * 0.50) + fwd_v * (-0.08)
        add_cyl(md, ped, palm, 0.05, 0.065, C['antler'], bone, segs=6)
        # shovel outline in the (out, up) plane, thickness fore-aft
        pts_uv = [
            (-0.08, -0.22), (0.05, -0.18), (0.16, -0.06), (0.22, 0.10),
            (0.16, 0.26), (0.04, 0.32), (-0.06, 0.22), (-0.12, 0.04),
        ]
        outline = [palm + out_v * u + up_v * v + fwd_v * (-0.02 * max(u, 0)) for u, v in pts_uv]
        if side < 0:
            outline = list(reversed(outline))
        add_prism(md, outline, (0, 1, 0), 0.050, C['antler'], bone)
        tine_uv = [(0.18, 0.16, 0.20), (0.12, 0.30, 0.18), (0.00, 0.36, 0.16), (-0.06, 0.26, 0.12)]
        for u, v, length in tine_uv:
            root = palm + out_v * u + up_v * v
            tip = root + up_v * length + out_v * 0.04
            add_cyl(md, root, tip, 0.022, 0.010, C['antler'], bone, segs=5)
        # brow palm pointing toward the nose
        brow = ped + out_v * 0.10 + fwd_v * 0.28 + up_v * 0.12
        add_cyl(md, ped + out_v * 0.04 + up_v * 0.06, brow, 0.040, 0.045, C['antler'], bone, segs=5)
        brow_pts = [
            brow + fwd_v * -0.04 + out_v * -0.04,
            brow + fwd_v *  0.10 + out_v * -0.02,
            brow + fwd_v *  0.16 + out_v *  0.08,
            brow + fwd_v *  0.04 + out_v *  0.12,
            brow + fwd_v * -0.06 + out_v *  0.04,
        ]
        if side < 0:
            brow_pts = list(reversed(brow_pts))
        add_prism(md, brow_pts, (0, 0, 1), 0.040, C['antler'], bone)

    # legs: long, paler 'stockings'
    # shoulders / hips
    fore_y = y_shoulder - 0.05
    hind_y = y_rump + 0.28
    # knee / hock split: upper dark, lower pale from mid-cannon
    def add_leg(side, y, fore, names):
        thigh_n, calf_n, hoof_n = names
        # hip / shoulder
        z_hip = z_belly + 0.15
        hip = _v(side * 0.22, y, z_hip)
        # knee roughly halfway down
        knee = _v(side * 0.24, y + (0.04 if fore else -0.06), 0.62)
        ankle = _v(side * 0.22, y + (0.05 if fore else -0.08), 0.18)
        hoof_tip = _v(side * 0.22, y + (0.08 if fore else -0.02), 0.0)
        add_cyl(md, hip, knee, 0.09 if not fore else 0.08, 0.06, C['body'], thigh_n, segs=6)
        # upper cannon dark, lower stocking pale
        mid = knee.lerp(ankle, 0.45)
        add_cyl(md, knee, mid, 0.055, 0.042, C['body'], calf_n, segs=6)
        add_cyl(md, mid, ankle, 0.040, 0.034, C['leg'], calf_n, segs=6)
        # dewclaws
        add_box(md, ankle + _v(0, -0.03, 0.02), (0.04, 0.04, 0.04), C['hoof'], hoof_n)
        # hoof
        add_box(md, (ankle + hoof_tip) * 0.5 + _v(0, 0.02, 0),
                (0.07, 0.12, 0.16), C['hoof'], hoof_n, taper=(0.8, 1, 0.5))
        return hip, knee, ankle, hoof_tip

    legs = {}
    for side, tag in ((-1, 'L'), (1, 'R')):
        legs[f'F{tag}'] = add_leg(side, fore_y, True,
                                  (f'Shoulder.{tag}', f'Forearm.{tag}', f'ForeHoof.{tag}'))
        legs[f'H{tag}'] = add_leg(side, hind_y, False,
                                 (f'Thigh.{tag}', f'Calf.{tag}', f'HindHoof.{tag}'))

    # slight shoulder blades / upper arm already in shoulder bone
    # a short tail is omitted (NPS: moose have no tail)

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
        _bone('Antler.L', (-0.10, y_head_aft + 0.10, z_head + 0.16),
              (-spread * 0.32, y_head_aft - 0.05, z_head + 0.16 + palm_h * 0.55), 'Head'),
        _bone('Antler.R', (0.10, y_head_aft + 0.10, z_head + 0.16),
              (spread * 0.32, y_head_aft - 0.05, z_head + 0.16 + palm_h * 0.55), 'Head'),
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
