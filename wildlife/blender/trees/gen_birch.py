#!/usr/bin/env python3
"""Procedural low-poly birch, 5 LODs -> GLB (Y up, base at y=0, height 9.0).
Trunk: pale cream bark with a few regular dark horizontal marks; branches: the SAME cream (no marks); leaves: flat-shaded green clumps
(icosahedra squashed a little), per-clump shade, lighter on top / darker underneath. No textures, no downloads."""
import sys, math, numpy as np
sys.path.insert(0, '/workspace/bp-trees-qa')
from recolor_tree_glbs import write_glb
BARK = np.array([0.76, 0.74, 0.68])
MARK = np.array([0.22, 0.20, 0.18])
LEAF = [np.array(c) for c in [(0.255, 0.425, 0.175), (0.285, 0.455, 0.195), (0.235, 0.395, 0.165), (0.27, 0.44, 0.22)]]
H = 9.0
rng = np.random.RandomState(7)

def ico(sub):
    t = (1 + 5 ** 0.5) / 2
    v = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    v = [np.array(x, float) / np.linalg.norm(x) for x in v]
    for _ in range(sub):
        cache = {}; nf = []
        def mid(a, b):
            k = (min(a, b), max(a, b))
            if k not in cache:
                m = v[a] + v[b]; v.append(m / np.linalg.norm(m)); cache[k] = len(v) - 1
            return cache[k]
        for a, b, c in f:
            ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
            nf += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        f = nf
    return np.array(v), f

class Mesh:
    def __init__(s): s.P = []; s.N = []; s.C = []; s.I = []
    def tri(s, a, b, c, col, na=None):
        n = np.cross(b - a, c - a); l = np.linalg.norm(n)
        if l < 1e-12: return
        n = n / l; base = len(s.P)
        for p, nn in zip((a, b, c), (na or (n, n, n))): s.P.append(p); s.N.append(nn); s.C.append(col)
        s.I += [base, base + 1, base + 2]
    def count(s): return len(s.I) // 3

def tube(m, pts, radii, sides, colfun, smooth=True, cap_top=True):
    """pts: ring centres along a path, radii per ring. colfun(seg, side)->rgb. Smooth radial normals."""
    n = len(pts); rings = []
    for i in range(n):
        d = pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]; d = d / np.linalg.norm(d)
        a = np.cross(d, [0, 0, 1.0]) if abs(d[2]) < 0.9 else np.cross(d, [1.0, 0, 0]); a /= np.linalg.norm(a); b = np.cross(d, a)
        rings.append([(pts[i] + radii[i] * (math.cos(2 * math.pi * k / sides) * a + math.sin(2 * math.pi * k / sides) * b), math.cos(2 * math.pi * k / sides) * a + math.sin(2 * math.pi * k / sides) * b) for k in range(sides)])
    for i in range(n - 1):
        for k in range(sides):
            k2 = (k + 1) % sides
            p00, n00 = rings[i][k]; p01, n01 = rings[i][k2]; p10, n10 = rings[i + 1][k]; p11, n11 = rings[i + 1][k2]
            col = colfun(i, k)
            m.tri(p00, p10, p11, col, (n00, n10, n11)); m.tri(p00, p11, p01, col, (n00, n11, n01))
    if cap_top:
        c = pts[-1]
        for k in range(sides):
            k2 = (k + 1) % sides
            m.tri(c, rings[-1][k][0], rings[-1][k2][0], colfun(n - 2, k))

def clump(m, c, r, sub, shade, yaw):
    v, f = ico(sub)
    sq = np.array([1.0, 0.78, 1.0])
    ca, sa = math.cos(yaw), math.sin(yaw)
    jit = 0.10 if sub == 0 else 0.07
    rj = np.array([1 + jit * (hash((round(x, 3), round(y, 3), round(z, 3), int(yaw * 100))) % 1000 / 1000 - 0.5) for x, y, z in v])
    for a, b, d in f:
        P = []
        for i in (a, b, d):
            q = v[i] * rj[i] * sq * r; P.append(np.array([ca * q[0] - sa * q[2], q[1], sa * q[0] + ca * q[2]]) + c)
        n = np.cross(P[1] - P[0], P[2] - P[0]); n /= (np.linalg.norm(n) + 1e-12)
        if np.dot(n, (P[0] + P[1] + P[2]) / 3 - c) < 0: P[1], P[2] = P[2], P[1]; n = -n
        lt = 1.0 + 0.10 * n[1] - 0.04 * (1 - n[1])        # lighter on top, a touch darker underneath (flat, baked)
        m.tri(P[0], P[1], P[2], np.clip(shade * lt, 0, 1))

def trunk_path(y):
    return np.array([0.16 * math.sin(y * 0.55 + 0.4), y, 0.12 * math.sin(y * 0.43 + 1.7)])
def trunk_r(y):
    return (0.30 + 0.10 * max(0, 1 - y / 0.5)) * (1 - y / 7.7) + 0.06 * (y / 7.7)

TOP = 7.7
MARKS = [(0.55, 0.16), (1.35, 0.14), (2.2, 0.16), (3.1, 0.14), (4.0, 0.15), (5.0, 0.14), (6.0, 0.13)]
# branch plan: (height on trunk, azimuth, length, clump radius)
BR = []
ga = 2.399963
for i in range(9):
    hb = 4.2 + i * 0.36
    BR.append((hb, 0.7 + i * ga, 1.5 - i * 0.06, 0.95 - 0.02 * i))
CL_EXTRA = [(0.0, 8.35, 0.0, 1.0), (0.45, 7.35, -0.25, 0.9), (-0.45, 7.6, 0.3, 0.85), (0.1, 6.55, 0.5, 0.8), (-0.3, 6.1, -0.4, 0.75), (0.5, 8.0, 0.5, 0.75)]

def build(cfg):
    m = Mesh()
    nseg, sides = cfg['tseg'], cfg['tsides']
    MK = MARKS[:cfg['nmarks']]
    ys = sorted(set([0.0, TOP] + [y for y, h in MK for y in (y, y + h)] + list(np.linspace(0, TOP, nseg))))
    # merge close ring heights so tiny segments do not appear
    out = [ys[0]]
    for y in ys[1:]:
        if y - out[-1] > 0.07 or y == TOP: out.append(y)
    ys = out
    if cfg['marks']:
        mk = lambda i, k: MARK if any(abs(ys[i] - y0) < 1e-6 and (k + 3 * j) % 8 < 5 for j, (y0, h) in enumerate(MK)) else BARK
    else:
        mk = lambda i, k: BARK
    tube(m, [trunk_path(y) for y in ys], [trunk_r(y) for y in ys], sides, mk)
    rmin = cfg['rmin']
    cl = []
    for j, (hb, az, ln, cr) in enumerate(BR[:cfg['nbr']]):
        p0 = trunk_path(hb); d = np.array([math.cos(az) * 0.8, 0.62, math.sin(az) * 0.8]); d /= np.linalg.norm(d)
        pts = [p0 + d * ln * t + np.array([0, -0.12 * math.sin(math.pi * t), 0]) for t in np.linspace(0, 1, cfg['bseg'] + 1)]
        rad = [max(rmin, 0.075 * (1 - 0.55 * t)) for t in np.linspace(0, 1, cfg['bseg'] + 1)]
        tube(m, pts, rad, cfg['bsides'], lambda i, k: BARK)
        cl.append((pts[-1] + d * 0.15, cr))
    for dx, y, dz, cr in CL_EXTRA[:cfg['nextra']]:
        cl.append((np.array([dx, y, dz]) + trunk_path(y) * np.array([1, 0, 1]), cr))
    # pad extents like the old tree's footprint (3.45 x 3.76)
    for j, (c, cr) in enumerate(cl):
        shade = LEAF[(j * 7 + 1) % len(LEAF)]
        clump(m, c, cr * cfg['rs'], cfg['sub'], shade, j * 1.3)
    return m

CFG = [
    dict(tseg=6,  tsides=8, nmarks=7, marks=True,  nbr=8, bseg=3, bsides=5, rmin=0.035, nextra=4, sub=1, rs=0.93),
    dict(tseg=4,  tsides=6, nmarks=4, marks=True,  nbr=5, bseg=2, bsides=4, rmin=0.045, nextra=2, sub=1, rs=1.0),
    dict(tseg=3,  tsides=5, nmarks=3, marks=True,  nbr=9, bseg=1, bsides=4, rmin=0.06,  nextra=4, sub=0, rs=1.05),
    dict(tseg=2,  tsides=4, nmarks=2, marks=True,  nbr=5, bseg=1, bsides=3, rmin=0.08,  nextra=3, sub=0, rs=1.12),
    dict(tseg=2,  tsides=3, nmarks=0, marks=False, nbr=2, bseg=1, bsides=3, rmin=0.10,  nextra=3, sub=0, rs=1.25),
]
if __name__ == '__main__':
    out = sys.argv[1]
    allP = []
    for l, cfg in enumerate(CFG):
        m = build(cfg)
        P = np.array(m.P, np.float32); P[:, 1] -= P[:, 1].min() if P[:, 1].min() < 0 else 0; N = np.array(m.N, np.float32); C = np.array(m.C, np.float32)
        col16 = np.round(np.concatenate([C, np.ones((len(C), 1))], 1) * 65535).astype('<u2')
        write_glb(f'{out}/birch_lod{l}.glb', P, N, col16, np.array(m.I, np.uint16), f'birch_lod{l}')
        print('lod', l, 'tris', m.count(), 'verts', len(P), 'bbox', P.min(0).round(2), P.max(0).round(2))
