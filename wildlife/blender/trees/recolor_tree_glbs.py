#!/usr/bin/env python3
"""usage: python3 recolor_glb.py SRC_DIR DST_DIR
Flat bark colour per species (trunk + branches identical), foliage kept green; split mixed bark/foliage triangles
so no orange gradient streaks across leaves. Reads glb_orig, writes wildlife/glb (same geometry)."""
import sys, json, struct, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import glbio
SRC = (sys.argv[1] if len(sys.argv) > 1 else 'wildlife/glb_src') .rstrip('/') + '/'   # the v1.31.3 trunk / branch GLBs (git show e9ecc0c:wildlife/glb/...)
DST = (sys.argv[2] if len(sys.argv) > 2 else 'wildlife/glb').rstrip('/') + '/'
# sRGB-ish values as stored in COLOR_0 (the shader runs toLinear on them, like the old assets)
BARK = {
    'conifer':  (0.330, 0.265, 0.210),
    'conifer2': (0.360, 0.290, 0.230),
    'birch':    (0.660, 0.635, 0.580),
    'snag':     (0.420, 0.400, 0.375),
}
def write_glb(path, pos, nrm, col16, idx16, name):
    n = len(pos)
    P = pos.astype('<f4').tobytes(); N = nrm.astype('<f4').tobytes()
    C = col16.astype('<u2').tobytes(); I = idx16.astype('<u2').tobytes()
    if len(I) % 4: I += b'\0' * (4 - len(I) % 4)
    bin_ = P + N + C + I
    js = {"asset": {"generator": "bp-trees recolor (from Khronos glTF Blender I/O v5.3.43 assets)", "version": "2.0"},
          "scene": 0, "scenes": [{"name": "Scene", "nodes": [0]}], "nodes": [{"mesh": 0, "name": name}],
          "meshes": [{"name": name, "primitives": [{"attributes": {"POSITION": 0, "NORMAL": 1, "COLOR_0": 2}, "indices": 3}]}],
          "accessors": [
              {"bufferView": 0, "componentType": 5126, "count": n, "max": pos.max(0).astype(float).tolist(), "min": pos.min(0).astype(float).tolist(), "type": "VEC3"},
              {"bufferView": 1, "componentType": 5126, "count": n, "type": "VEC3"},
              {"bufferView": 2, "componentType": 5123, "count": n, "normalized": True, "type": "VEC4"},
              {"bufferView": 3, "componentType": 5123, "count": int(len(idx16)), "type": "SCALAR"}],
          "bufferViews": [
              {"buffer": 0, "byteLength": len(P), "byteOffset": 0, "target": 34962},
              {"buffer": 0, "byteLength": len(N), "byteOffset": len(P), "target": 34962},
              {"buffer": 0, "byteLength": len(C), "byteOffset": len(P) + len(N), "target": 34962},
              {"buffer": 0, "byteLength": len(I), "byteOffset": len(P) + len(N) + len(C), "target": 34963}],
          "buffers": [{"byteLength": len(bin_)}]}
    j = json.dumps(js, separators=(',', ':')).encode()
    j += b' ' * ((4 - len(j) % 4) % 4)
    total = 12 + 8 + len(j) + 8 + len(bin_)
    with open(path, 'wb') as f:
        f.write(struct.pack('<III', 0x46546C67, 2, total))
        f.write(struct.pack('<II', len(j), 0x4E4F534A)); f.write(j)
        f.write(struct.pack('<II', len(bin_), 0x004E4942)); f.write(bin_)

def process(sp, l):
    js, b = glbio.load(f'{SRC}{sp}_lod{l}.glb'); p = glbio.prims(js, b)[0]
    pos = p['POSITION'][0].astype(np.float32); nrm = p['NORMAL'][0].astype(np.float32)
    col = p['COLOR_0'][0].astype(np.float32) / 65535.0
    idx = p['idx'][0].astype(np.int64).reshape(-1, 3)
    bark_c = (col[:, 1] - col[:, 0]) < 0.03          # bark-coloured in the old asset (trunk / branches)
    bark_v = bark_c.copy()
    if sp == 'conifer2':                              # its trunk was painted leaf green: take it from the geometry (thin + low)
        rr = np.hypot(pos[:, 0], pos[:, 2]); bark_v |= (rr < 0.72) & (pos[:, 1] < 2.05)
    k = bark_c[idx].sum(1)
    tri_bark = (k >= 2) | bark_v[idx].all(1)         # majority of old bark colour, or all three verts in the trunk
    if sp == 'snag': tri_bark[:] = True
    fol = col[~bark_v]
    fol_mean = fol[:, :3].mean(0) if len(fol) else np.array([0.12, 0.25, 0.14])
    newmap = {}; P2 = []; N2 = []; C2 = []; I2 = np.zeros_like(idx)
    bc = np.array(BARK[sp] + (1.0,), np.float32)
    for t in range(len(idx)):
        for j in range(3):
            v = int(idx[t, j]); cls = bool(tri_bark[t]); key = (v, cls)
            if key not in newmap:
                newmap[key] = len(P2); P2.append(pos[v]); N2.append(nrm[v])
                if cls: C2.append(bc)
                else:
                    c = col[v].copy()
                    if bark_v[v]: c = np.array(list(fol_mean) + [1.0], np.float32)   # a stray bark vertex in a leaf triangle: mean leaf green
                    C2.append(c)
            I2[t, j] = newmap[key]
    P2 = np.array(P2); N2 = np.array(N2); C2 = np.array(C2)
    # clean trunk shading: the old trunk vertex normals were ragged (mean 17-36 deg off the radial direction, caps and flares mixed in),
    # which reads as blotchy light/dark facets on a plain-coloured trunk. The lower trunk gets radial normals (leaning slightly up).
    if sp != 'snag':
        isbark = np.array([k[1] for k, _ in sorted(newmap.items(), key=lambda kv: kv[1])])
        rr = np.hypot(P2[:, 0], P2[:, 2]); sel = isbark & (rr > 0.05) & (rr < 0.8) & (P2[:, 1] < 3.0)
        rad = np.stack([P2[sel, 0] / rr[sel], np.full(sel.sum(), 0.12), P2[sel, 2] / rr[sel]], 1)
        N2[sel] = rad / np.linalg.norm(rad, axis=1, keepdims=True)
    c16 = np.clip(np.round(C2 * 65535.0), 0, 65535).astype(np.uint16)
    write_glb(f'{DST}{sp}_lod{l}.glb', P2, N2, c16, I2.reshape(-1).astype(np.uint16), f'{sp}_lod{l}')
    return len(pos), len(P2), int(len(idx)), int(tri_bark.sum()), int(((k > 0) & (k < 3)).sum())

if __name__ == '__main__':
    for sp in ['conifer', 'conifer2', 'birch', 'snag']:
        for l in range(5):
            print(sp, l, 'verts %d -> %d, tris %d, bark tris %d, mixed %d' % process(sp, l))
