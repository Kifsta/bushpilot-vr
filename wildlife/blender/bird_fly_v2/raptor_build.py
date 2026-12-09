#!/usr/bin/env python3
"""Osprey + golden eagle (Rodin 2.5 GLBs) -> game GLBs. Free, Blender only (jay pipeline, parametrised for size).

  /home/box/bin/blender -b -P raptor_build.py -- --species osprey|golden_eagle --what perch|fly|both [--qa]

perch: flat-shade, scale bill-to-tail to LEN, feet z=0, face -Y, idle rig + 'idle' clip.
fly:   mirror-symmetrise, scale bill-to-tail to the SAME LEN, lengthen the wings to a real span, flat-shade, rig (body/head/tail/2-bone wings/legs),
       'flap' (stronger stroke, lagged tip) and 'glide' clips.
No decimation (all four are <= 2500 tris). Origin: perch = feet at z=0 centred; fly = centre of mass.
"""
from __future__ import annotations
import argparse, json, math, sys
from pathlib import Path
import bpy
from mathutils import Vector, Matrix, Quaternion
sys.path.insert(0, str(Path(__file__).resolve().parent))
import anim_jay as aj
import bq

SRC = Path('/workspace/bird-rodin'); OUT = Path('/workspace/bird-work/out'); QA = Path('/workspace/bird-qa')
FPS = 30
SP = {
    'osprey':      {'src': 'osprey', 'len': 0.58, 'span': 1.55, 'flap_frames': 12, 'glide_frames': 120, 'glide_deg': 14.0, 'flap_c': 12.0, 'flap_up': 42.0, 'flap_dn': 38.0, 'core': 0.16, 'kmax': 1.5},
    'golden_eagle': {'src': 'goldeneagle', 'len': 0.85, 'span': 1.95, 'flap_frames': 15, 'glide_frames': 120, 'glide_deg': 7.0, 'flap_c': 8.0, 'flap_up': 40.0, 'flap_dn': 36.0, 'core': 0.14, 'kmax': 1.6},
}
IDLE_FRAMES = 120
def log(m): print(m, flush=True)
def smoothstep(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# ---------------------------------------------------------------- common
def load_raw(path):
    aj.reset(); before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    bq.drop_stray()
    ms = [o for o in bpy.data.objects if o not in before and o.type == 'MESH']
    ms.sort(key=aj.tri_count, reverse=True); m = ms[0]
    for o in ms[1:]: bpy.data.objects.remove(o, do_unlink=True)
    m.rotation_mode = 'XYZ'; aj.apply_all(m)
    return m

def face_minus_y(m, kind):
    """the head (highest z for perched; the bill is the -Y end of the body slice) must be at -Y"""
    pts = [v.co.copy() for v in m.data.vertices]
    if kind == 'perch':
        top = sorted(pts, key=lambda p: -p.z)[:max(20, len(pts) // 40)]
        hy = sum(p.y for p in top) / len(top); cy = sum(p.y for p in pts) / len(pts)
        front_is_minus = hy < cy
    else:
        body = [p for p in pts if abs(p.x) < 0.10]
        # head end: the end whose z extent is smaller and which carries the bill - use the shorter wide section: the tail end is wider (fanned) -> compare x-spread of the last 12 %
        ys = sorted(p.y for p in body); lo, hi = ys[int(0.1 * len(ys))], ys[int(0.9 * len(ys))]
        wlo = max((abs(p.x) for p in pts if abs(p.y) > 0 and p.y < lo), default=0); whi = max((abs(p.x) for p in pts if p.y > hi and abs(p.x) < 0.25), default=0)
        wl = max((abs(p.x) for p in body if p.y < lo), default=0); wh = max((abs(p.x) for p in body if p.y > hi), default=0)
        front_is_minus = wl < wh   # the fanned tail is the wider end
    log(f'orientation: head at -Y = {front_is_minus}')
    if not front_is_minus:
        m.matrix_world = Matrix.Rotation(math.pi, 4, 'Z') @ m.matrix_world; aj.apply_all(m); log('rotated 180 about Z')
    return front_is_minus

def downscale_and_strip(m, size=1024):
    """keep only the diffuse map at 1024 px (the game uses the colour map only)"""
    for mat in m.data.materials:
        if not mat or not mat.use_nodes: continue
        nt = mat.node_tree; bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        for n in list(nt.nodes):
            if n.type == 'TEX_IMAGE' and n.image and not aj._is_albedo_name(n.image.name):
                nt.nodes.remove(n)
            elif n.type in ('NORMAL_MAP', 'SEPARATE_COLOR', 'SEPARATE_RGB'):
                nt.nodes.remove(n)
        if bsdf:
            bsdf.inputs['Metallic'].default_value = 0.0; bsdf.inputs['Roughness'].default_value = 0.9
    for img in list(bpy.data.images):
        if img.name in ('Render Result', 'Viewer Node'): continue
        if not aj._is_albedo_name(img.name) and not any(n.image == img for mat in m.data.materials if mat and mat.use_nodes for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE'):
            bpy.data.images.remove(img)
        elif max(img.size) > size:
            img.scale(size, size)
    log('images: ' + str([(i.name, tuple(i.size)) for i in bpy.data.images if i.name not in ('Render Result', 'Viewer Node')]))

def flat(m):
    aj.force_flat(m)

# ---------------------------------------------------------------- perched
def perch_build(key):
    c = SP[key]; m = load_raw(SRC / f"{c['src']}_perch.glb")
    face_minus_y(m, 'perch')
    mn, mx = aj.bounds_world(m); length = mx.y - mn.y; s = c['len'] / length
    m.scale = (s, s, s); aj.apply_all(m)
    mn, mx = aj.bounds_world(m); mid = 0.5 * (mn + mx)
    m.location = Vector((-mid.x, -mid.y, -mn.z)); aj.apply_all(m)
    flat(m); m.name = key + '_perch'
    mn, mx = aj.bounds_world(m)
    tris = aj.tri_count(m)
    log(f'PERCH {key}: scale x{s:.4f} tris {tris} extents ({mx.x-mn.x:.3f},{mx.y-mn.y:.3f},{mx.z-mn.z:.3f}) bill-to-tail {mx.y-mn.y:.3f}')
    return m, {'tris': tris, 'scale': s, 'extents': [mx.x - mn.x, mx.y - mn.y, mx.z - mn.z]}

def build_perch_rig(m, key):
    S = SP[key]['len'] / 0.30
    lm = aj.perch_landmarks(m)
    arm = aj.new_armature(key + '_perch_arm')
    bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT')
    aj.add_bone(arm, 'root', Vector((0, 0, 0)), Vector((0, 0, 0.04 * S)), deform=True)
    aj.add_bone(arm, 'body', lm['chest'] + Vector((0, 0, -0.02 * S)), lm['chest'] + Vector((0, 0.01 * S, 0.04 * S)), parent='root')
    aj.add_bone(arm, 'head', lm['neck'], lm['bill'] * 0.6 + lm['crest'] * 0.4, parent='body')
    aj.add_bone(arm, 'tail', lm['rump'], lm['tail'], parent='body')
    bpy.ops.armature.select_all(action='SELECT')
    try: bpy.ops.armature.calculate_roll(type='GLOBAL_POS_Z')
    except Exception as e: log(f'roll: {e}')
    bpy.ops.object.mode_set(mode='OBJECT')
    # weights (jay recipe, distances scaled by S)
    deform = ['root', 'body', 'head', 'tail']
    for vg in list(m.vertex_groups): m.vertex_groups.remove(vg)
    groups = {n: m.vertex_groups.new(name=n) for n in deform}
    segs = {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in arm.data.bones if b.name in deform}
    neck_y, rump_y = lm['neck'].y, lm['rump'].y; mn, mx = lm['mn'], lm['mx']; height = mx.z - mn.z; hip_z = mn.z + 0.28 * height
    sig = {'root': 0.03 * S, 'body': 0.04 * S, 'head': 0.03 * S, 'tail': 0.03 * S}
    for v in m.data.vertices:
        p = v.co; w = {n: 0.0 for n in deform}
        for n, (a, b) in segs.items():
            d, t = aj.dist_seg(p, a, b); w[n] = math.exp(-0.5 * (d / sig[n]) ** 2)
        w['head'] *= aj.fade(neck_y + 0.02 * S - p.y, 0.0, 0.04 * S) * aj.fade(p.z - (mn.z + 0.45 * height), 0.0, 0.04 * S)
        w['tail'] *= aj.fade(p.y - (rump_y - 0.01 * S), 0.0, 0.05 * S)
        foot = aj.fade(hip_z - p.z, 0.0, 0.04 * S)
        w['root'] = max(w['root'] * 0.3, 1.1 * foot); w['body'] *= (1.0 - 0.85 * foot)
        torso = (1.0 - aj.fade(neck_y - p.y, 0.0, 0.04 * S)) * (1.0 - aj.fade(p.y - rump_y, 0.0, 0.04 * S)) * (1.0 - foot)
        w['body'] = max(w['body'], 0.3 * torso)
        items = sorted([(n, wt) for n, wt in w.items() if wt > 0.02], key=lambda x: -x[1])[:4]; tot = sum(wt for _, wt in items)
        if tot <= 1e-8: groups['body'].add([v.index], 1.0, 'REPLACE'); continue
        for n, wt in items: groups[n].add([v.index], wt / tot, 'REPLACE')
    for mod in list(m.modifiers): m.modifiers.remove(mod)
    mod = m.modifiers.new('Armature', 'ARMATURE'); mod.object = arm; mod.use_vertex_groups = True; mod.use_deform_preserve_volume = False
    m.parent = arm
    return arm

def set_euler_world(pb, rx, ry, rz):
    rest_arm = pb.bone.matrix_local.copy(); head = rest_arm.to_translation()
    R = Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X'); T = Matrix.Translation(head)
    new_arm = T @ R @ T.inverted() @ rest_arm
    if pb.parent:
        rp = pb.parent.bone.matrix_local.inverted() @ rest_arm; npar = pb.parent.bone.matrix_local.inverted() @ new_arm; delta = rp.inverted() @ npar
    else: delta = rest_arm.inverted() @ new_arm
    pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = delta.to_quaternion()

def animate_idle_raptor(arm, S):
    act = aj.new_action(arm, 'idle')
    # slow raptor idle (4 s): steady scan left/right, a rouse (body lift + tail wag), almost no bob
    poses = [  # fr, head_yaw, head_pitch, head_roll, tail_yaw, tail_pitch, bob_z, body_pitch
        (0, 0.00, 0.00, 0.00, 0.00, 0.00, 0.000, 0.00),
        (22, 0.55, -0.03, 0.06, 0.00, 0.00, 0.002, 0.01),
        (44, 0.60, 0.02, 0.08, 0.00, 0.00, 0.000, 0.00),
        (62, 0.05, 0.04, 0.00, 0.00, 0.00, 0.003, 0.02),
        (74, -0.05, 0.05, 0.00, -0.10, 0.18, 0.004, 0.025),   # rouse: lift + tail wag
        (84, -0.10, 0.02, 0.00, 0.10, 0.05, 0.002, 0.012),
        (100, -0.55, -0.04, -0.07, 0.00, 0.00, 0.000, 0.00),
        (120, 0.00, 0.00, 0.00, 0.00, 0.00, 0.000, 0.00)]
    for fr, hy, hp, hr, ty, tp, bz, bp in poses:
        aj.zero_pose(arm)
        set_euler_world(arm.pose.bones['head'], hp, hr, hy); set_euler_world(arm.pose.bones['tail'], tp, ty, 0.0); set_euler_world(arm.pose.bones['body'], bp, 0.0, 0.0)
        arm.pose.bones['body'].location = Vector((0, 0, bz * S)); aj.insert_keys(arm, fr)
    aj.set_action_range(act, 0, IDLE_FRAMES); return act

# ---------------------------------------------------------------- flying
def symmetrise(m, tol=0.06):
    """average each vertex with its mirror partner (x -> -x) so the wings are exact mirrors (topology / UVs untouched)"""
    from mathutils.kdtree import KDTree
    vs = m.data.vertices; kd = KDTree(len(vs))
    for i, v in enumerate(vs): kd.insert(v.co, i)
    kd.balance(); new = {}; moved = 0; worst = 0.0
    for i, v in enumerate(vs):
        co, j, d = kd.find(Vector((-v.co.x, v.co.y, v.co.z)))
        if d < tol and j != i:
            pj = vs[j].co; mx = 0.5 * (v.co.x - pj.x); my = 0.5 * (v.co.y + pj.y); mz = 0.5 * (v.co.z + pj.z)
            new[i] = Vector((mx, my, mz)); worst = max(worst, d)
    for i, p in new.items(): vs[i].co = p; moved += 1
    m.data.update(); log(f'symmetrised {moved}/{len(vs)} verts (worst partner distance {worst:.4f})')
    return moved

def body_slice(pts, half):
    return [p for p in pts if abs(p.x) < max(0.12 * half, 0.04)]

def stretch_wings(m, target_span, kmax, c):
    """lengthen each wing along its own shoulder->tip axis so the real wingspan is reached (the Rodin fly models have short, steeply raised wings)"""
    pts = [v.co.copy() for v in m.data.vertices]; mn, mx = aj.bounds_world(m); half = 0.5 * (mx.x - mn.x)
    shoulder_x = 0.13 * half
    out = {}
    lens = {}
    for sgn in (-1, 1):
        tip = max((p for p in pts if sgn * p.x > 0), key=lambda p: sgn * p.x)
        sh = Vector((sgn * shoulder_x, 0.5 * (min(p.y for p in pts) + max(p.y for p in pts)) * 0.0, 0.0))
        # shoulder: wing verts at |x| ~ shoulder_x, average z of the upper surface
        near = [p for p in pts if abs(abs(p.x) - shoulder_x) < 0.04 * half and sgn * p.x > 0]
        sh = Vector((sgn * shoulder_x, sum(p.y for p in near) / len(near), max(p.z for p in near) * 0.5 + sum(p.z for p in near) / len(near) * 0.5))
        ax = tip - sh; L = ax.length; out[sgn] = (sh, ax.normalized(), L)
        lens[sgn] = L
    wing_len = 0.5 * (lens[-1] + lens[1]); dih = math.degrees(math.atan2(0.5 * ((out[-1][1].z) + (out[1][1].z)), 0.5 * (abs(out[-1][1].x) + abs(out[1][1].x))))
    # horizontal half-span in the glide pose = shoulder_x + k * wing_len * cos(glide dihedral)
    gd = math.radians(c['glide_deg']); k = (0.5 * target_span - shoulder_x) / max(wing_len * math.cos(gd), 1e-6)
    k = max(1.0, min(kmax, k))
    for v in m.data.vertices:
        p = v.co; sgn = -1 if p.x < 0 else 1; sh, u, L = out[sgn]; t = (p - sh).dot(u)
        if t > 0: v.co = p + u * ((k - 1.0) * t * smoothstep(t / (0.25 * L)) ) if False else p + u * ((k - 1.0) * t)
    m.data.update(); mn2, mx2 = aj.bounds_world(m)
    log(f'wing stretch k={k:.3f} (wing length {wing_len:.3f}, rest dihedral {dih:.1f} deg, target span {target_span:.2f}); rest span now {mx2.x-mn2.x:.3f}')
    return k, dih

def fly_build(key):
    c = SP[key]; m = load_raw(SRC / f"{c['src']}_fly.glb")
    face_minus_y(m, 'fly'); symmetrise(m)
    pts = [v.co.copy() for v in m.data.vertices]; mn, mx = aj.bounds_world(m); half = 0.5 * (mx.x - mn.x)
    body = body_slice(pts, half); bl = max(p.y for p in body) - min(p.y for p in body)
    s = c['len'] / bl
    m.scale = (s, s, s); aj.apply_all(m)
    log(f'FLY {key}: bill-to-tail {bl:.3f} -> {c["len"]:.2f} (scale x{s:.4f}); span before stretch {(mx.x-mn.x)*s:.3f}')
    k, dih = stretch_wings(m, c['span'], c['kmax'], c)
    com = aj.vertex_com(m); m.location -= com; aj.apply_all(m)
    flat(m); m.name = key + '_fly'
    mn, mx = aj.bounds_world(m); tris = aj.tri_count(m)
    log(f'FLY {key}: tris {tris} extents ({mx.x-mn.x:.3f},{mx.y-mn.y:.3f},{mx.z-mn.z:.3f})')
    return m, {'tris': tris, 'scale': s, 'stretch': k, 'rest_dihedral_deg': dih, 'extents': [mx.x - mn.x, mx.y - mn.y, mx.z - mn.z]}

def fly_landmarks(m, S):
    pts = [v.co.copy() for v in m.data.vertices]; mn, mx = aj.bounds_world(m); half = 0.5 * (mx.x - mn.x)
    body = [p for p in pts if abs(p.x) < max(0.10 * half, 0.025 * S)]
    bill = min(body, key=lambda p: p.y); tail = max(body, key=lambda p: p.y); crest = max(body, key=lambda p: p.z)
    ys = sorted(p.y for p in body); neck_y = ys[int(0.28 * len(ys))]; rump_y = ys[int(0.72 * len(ys))]
    def avg(ps, fb):
        if not ps: return fb
        s = Vector((0, 0, 0))
        for p in ps: s += p
        return s / len(ps)
    neck = avg([p for p in body if abs(p.y - neck_y) < 0.02 * S], Vector((0, neck_y, 0.02 * S)))
    rump = avg([p for p in body if abs(p.y - rump_y) < 0.02 * S], Vector((0, rump_y, 0)))
    chest = avg([p for p in body if abs(p.y) < 0.03 * S], Vector((0, 0, 0)))
    left_tip = min(pts, key=lambda p: p.x); right_tip = max(pts, key=lambda p: p.x)
    sx = 0.13 * half
    def shoulder(sg):
        c = [p for p in pts if abs(sg * p.x - sx) < 0.05 * half and (neck.y - 0.02 * S) < p.y < (chest.y + 0.03 * S)]
        if len(c) < 6: c = [p for p in pts if abs(sg * p.x - sx) < 0.08 * half]
        zc = sorted(q.z for q in c)[int(0.55 * len(c))]; c = [q for q in c if q.z >= zc] or c
        return avg(c, Vector((sg * sx, neck.y * 0.4, 0.02 * S)))
    shl, shr = shoulder(-1), shoulder(1)
    my, mz, ax = 0.5 * (shl.y + shr.y), 0.5 * (shl.z + shr.z), 0.5 * (abs(shl.x) + abs(shr.x))
    shl, shr = Vector((-ax, my, mz)), Vector((ax, my, mz))
    mid_l, mid_r = 0.5 * (shl + left_tip), 0.5 * (shr + right_tip)
    fc = [p for p in pts if abs(p.x) < 0.04 * S and neck.y < p.y < rump.y + 0.02 * S]
    feet = avg(sorted(fc or body, key=lambda p: p.z)[:25], Vector((0, chest.y, mn.z)))
    lm = dict(bill=bill, tail=tail, crest=crest, neck=neck, rump=rump, chest=chest, left_tip=left_tip, right_tip=right_tip, sh_l=shl, sh_r=shr, mid_l=mid_l, mid_r=mid_r, feet=feet, half_span=half, mn=mn, mx=mx)
    log('LM ' + ', '.join(f'{k}={[round(x,3) for x in v]}' for k, v in lm.items() if isinstance(v, Vector)))
    return lm

def build_fly_rig(m, key, lm):
    S = SP[key]['len'] / 0.30
    arm = aj.new_armature(key + '_fly_arm')
    bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode='EDIT'); o = Vector((0, 0, 0))
    aj.add_bone(arm, 'root', o + Vector((0, 0, -0.01 * S)), o + Vector((0, 0, 0.03 * S)), deform=False)
    aj.add_bone(arm, 'body', lm['neck'] * 0.3 + lm['chest'] * 0.7, lm['rump'] * 0.6 + lm['chest'] * 0.4, parent='root')
    aj.add_bone(arm, 'head', lm['neck'], lm['bill'] * 0.65 + lm['crest'] * 0.35, parent='body')
    aj.add_bone(arm, 'tail', lm['rump'], lm['tail'], parent='body')
    aj.add_bone(arm, 'wing_L_upper', lm['sh_l'], lm['mid_l'], parent='body'); aj.add_bone(arm, 'wing_L_tip', lm['mid_l'], lm['left_tip'], parent='wing_L_upper')
    aj.add_bone(arm, 'wing_R_upper', lm['sh_r'], lm['mid_r'], parent='body'); aj.add_bone(arm, 'wing_R_tip', lm['mid_r'], lm['right_tip'], parent='wing_R_upper')
    aj.add_bone(arm, 'legs', lm['chest'] * 0.5 + Vector((0, 0, lm['feet'].z * 0.2)), lm['feet'] + Vector((0, 0, 0.005 * S)), parent='body')
    bpy.ops.armature.select_all(action='SELECT')
    try: bpy.ops.armature.calculate_roll(type='GLOBAL_POS_Z')
    except Exception as e: log(f'roll: {e}')
    bpy.ops.object.mode_set(mode='OBJECT')
    deform = ['body', 'head', 'tail', 'wing_L_upper', 'wing_L_tip', 'wing_R_upper', 'wing_R_tip', 'legs']
    for vg in list(m.vertex_groups): m.vertex_groups.remove(vg)
    groups = {n: m.vertex_groups.new(name=n) for n in deform}
    segs = {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in arm.data.bones if b.name in deform}
    half = lm['half_span']; neck_y, rump_y, chest_z = lm['neck'].y, lm['rump'].y, lm['chest'].z
    sig = {'body': 0.032, 'head': 0.028, 'tail': 0.028, 'wing_L_upper': 0.038, 'wing_L_tip': 0.032, 'wing_R_upper': 0.038, 'wing_R_tip': 0.032, 'legs': 0.020}
    sig = {k: v * S for k, v in sig.items()}
    core = SP[key]['core']; rx = lm['sh_r'].x
    if SP[key].get('w2', W2_DEFAULT):
        weights_v2(m, key, lm, S, groups, deform); 
        aj.smooth_weights(m, deform, radius=0.004 * S)
        for mod in list(m.modifiers): m.modifiers.remove(mod)
        mod = m.modifiers.new('Armature', 'ARMATURE'); mod.object = arm; mod.use_vertex_groups = True; mod.use_deform_preserve_volume = False
        m.parent = arm
        return arm
    for v in m.data.vertices:
        p = v.co; w = {n: 0.0 for n in deform}
        for n, (a, b) in segs.items():
            d, t = aj.dist_seg(p, a, b); w[n] = math.exp(-0.5 * (d / sig[n]) ** 2)
            if n.endswith('_tip'): w[n] *= aj.fade(t, 0.05, 0.45)
            if n.endswith('_upper'): w[n] *= aj.fade(1.0 - t, 0.0, 0.35) * 0.5 + 0.5
        # outboard of the elbow everything (finger feathers included) belongs to the tip bone, whatever its distance from the bone line
        ox = aj.fade(abs(p.x) - (abs(lm['mid_r'].x) - 0.06 * half), 0.0, 0.12 * half)
        if p.x > 0: w['wing_R_tip'] = max(w['wing_R_tip'], ox)
        else: w['wing_L_tip'] = max(w['wing_L_tip'], ox)
        if ox > 0.5: w['wing_L_upper'] *= 0.2; w['wing_R_upper'] *= 0.2
        lg, rg = aj.fade(-p.x, 0.008 * S, 0.030 * S), aj.fade(p.x, 0.008 * S, 0.030 * S)
        w['wing_L_upper'] *= lg; w['wing_L_tip'] *= lg; w['wing_R_upper'] *= rg; w['wing_R_tip'] *= rg
        bc = aj.fade(core * half - abs(p.x), 0.0, 0.02 * S)
        w['wing_L_upper'] *= (1 - 0.85 * bc); w['wing_L_tip'] *= (1 - 0.95 * bc); w['wing_R_upper'] *= (1 - 0.85 * bc); w['wing_R_tip'] *= (1 - 0.95 * bc)
        w['head'] *= aj.fade(neck_y + 0.02 * S - p.y, 0.0, 0.04 * S); w['tail'] *= aj.fade(p.y - (rump_y - 0.01 * S), 0.0, 0.04 * S)
        w['legs'] *= aj.fade(chest_z - 0.01 * S - p.z, 0.0, 0.03 * S) * aj.fade(0.04 * S - abs(p.x), 0.0, 0.02 * S) * aj.fade(rump_y + 0.01 * S - p.y, 0.0, 0.03 * S)
        torso = (1.0 - aj.fade(neck_y - 0.01 * S - p.y, 0.0, 0.04 * S)) * (1.0 - aj.fade(p.y - rump_y, 0.0, 0.04 * S))
        w['body'] = max(w['body'], 0.25 * torso)
        items = sorted([(n, wt) for n, wt in w.items() if wt > 0.02], key=lambda x: -x[1])[:4]; tot = sum(wt for _, wt in items)
        if tot <= 1e-8: groups['body'].add([v.index], 1.0, 'REPLACE'); continue
        for n, wt in items: groups[n].add([v.index], wt / tot, 'REPLACE')
    aj.smooth_weights(m, deform, radius=0.004 * S)
    for mod in list(m.modifiers): m.modifiers.remove(mod)
    mod = m.modifiers.new('Armature', 'ARMATURE'); mod.object = arm; mod.use_vertex_groups = True; mod.use_deform_preserve_volume = False
    m.parent = arm
    return arm


import os
W2_DEFAULT = os.environ.get('W2','0')=='1'
def weights_v2(m, key, lm, S, groups, deform):
    """v2 skin weights: a partition of unity where the WING share is decided first from where the vertex sits (lateral distance beyond the body envelope,
    never on the head or the tail), and only the remainder is split between body / head / tail / legs. The v1 recipe multiplied Gaussians together then
    normalised, so a face / chest vertex far from every bone but slightly inside a wing Gaussian ended up 100 % wing (the great horned owl's face was dragged into
    a V by the wing, the raven grew long spikes)."""
    cfg = SP[key]; half = lm['half_span']
    shx = abs(lm['sh_r'].x); midx = abs(lm['mid_r'].x); neck_y, rump_y, chest_z = lm['neck'].y, lm['rump'].y, lm['chest'].z
    E = lambda k, d: float(os.environ.get('W2_' + k.upper(), cfg.get(k, d)))
    x_in = E('x_in', 1.6) * shx; x_out = E('x_out', 2.6) * shx
    head_r = E('head_r', 1.6) * shx
    log(f'weights_v2 {key}: shx={shx:.3f} half={half:.3f} x_in={x_in:.3f} x_out={x_out:.3f} head_r={head_r:.3f} neck_y={neck_y:.3f} rump_y={rump_y:.3f}')
    segs = {b.name: (b.head_local.copy(), b.tail_local.copy()) for b in aj.bpy.data.armatures[0].bones} if False else None
    arm = m.parent
    neck_z = lm['neck'].z
    zlow = min((v.co.z for v in m.data.vertices if abs(v.co.x) < 1.5 * shx and neck_y - 0.02 * S < v.co.y < rump_y), default=lm['mn'].z)
    leg_h = E('leg_h', 0.07) * S; head_dz = E('head_dz', 0.14) * S
    log(f'weights_v2: zlow={zlow:.3f} neck_z={neck_z:.3f} leg_h={leg_h:.3f} head_dz={head_dz:.3f}')
    for v in m.data.vertices:
        p = v.co; ax = abs(p.x)
        yb = max(0.0, p.y - lm['sh_r'].y) * E('ytaper', 0.0)
        lat = aj.fade(ax, x_in + yb, x_out + yb)
        # the head: in front of the neck line and inside the head radius (generous behind the eyes); wings never reach it
        hm = aj.fade(neck_y + 0.03 * S - p.y, 0.0, 0.05 * S) * aj.fade(head_r + 0.02 * S - ax, 0.0, 0.03 * S) * (1.0 - aj.fade(neck_z - p.z - head_dz, 0.0, 0.04 * S))
        # the tail: behind the rump line, narrow
        tm = aj.fade(p.y - (rump_y - 0.01 * S), 0.0, 0.05 * S) * aj.fade(0.8 * shx + 0.02 * S - ax, 0.0, 0.03 * S)
        wing = lat * (1.0 - hm) * (1.0 - tm)
        # outboard of the elbow -> tip bone, ramped
        tipf = aj.fade(ax - (midx - cfg.get('elbow_ramp', 0.06) * half), 0.0, 0.14 * half)
        # legs / belly under the body
        lg = aj.fade(zlow + leg_h - p.z, 0.0, 0.03 * S) * aj.fade(max(0.04 * S, E('leg_x', 3.5) * shx) - ax, 0.0, 0.03 * S) * aj.fade(rump_y + 0.01 * S - p.y, 0.0, 0.03 * S)
        lg_all = lg; lg *= E('legs_on', 1.0)
        hm *= (1.0 - lg_all); wing = lat * (1.0 - hm) * (1.0 - tm) * (1.0 - lg_all)   # feet / toes hanging under the body belong to the legs bone, not the head or a wing
        rest = 1.0 - wing
        wl = {n: 0.0 for n in deform}
        side = 'R' if p.x > 0 else 'L'
        wl['wing_%s_upper' % side] = wing * (1.0 - tipf); wl['wing_%s_tip' % side] = wing * tipf
        h = rest * hm; t = rest * tm * (1 - hm); l = rest * lg * (1 - tm)
        wl['head'] = h; wl['tail'] = t; wl['legs'] = l; wl['body'] = max(0.0, rest - h - t - l)
        tot = sum(wl.values())
        if tot <= 1e-8: groups['body'].add([v.index], 1.0, 'REPLACE'); continue
        for n, wt in wl.items():
            if wt > 0.01: groups[n].add([v.index], wt / tot, 'REPLACE')

def dihedrals(lm):
    def d(a, b): v = b - a; return math.atan2(v.z, abs(v.x))
    return {'upper': 0.5 * (d(lm['sh_l'], lm['mid_l']) + d(lm['sh_r'], lm['mid_r'])), 'tip': 0.5 * (d(lm['mid_l'], lm['left_tip']) + d(lm['mid_r'], lm['right_tip']))}

TIPFIX = 1.0
def pose_wings(arm, upper_deg, tip_rel_deg, D0):
    """absolute dihedral for the inner wing (upper_deg above horizontal) plus an extra bend of the tip bone (tip_rel_deg, + = up)"""
    du = math.radians(upper_deg) - D0['upper']
    aj.rot_around_world(arm.pose.bones['wing_L_upper'], (0, 1, 0), du); aj.rot_around_world(arm.pose.bones['wing_R_upper'], (0, 1, 0), -du)
    tr = math.radians(tip_rel_deg) - TIPFIX * (D0['tip'] - D0['upper'])   # undo the rest-pose bend of the tip so it follows the wing line
    aj.rot_around_world(arm.pose.bones['wing_L_tip'], (0, 1, 0), tr); aj.rot_around_world(arm.pose.bones['wing_R_tip'], (0, 1, 0), -tr)

def animate_flap_raptor(arm, c, S, D0):
    n = c['flap_frames']; act = aj.new_action(arm, 'flap')
    C, UP, DN = c['flap_c'], c['flap_up'], c['flap_dn']; tipA = 22.0
    # the stronger jay-v2 stroke (lagged tip, bob, tail), phases as fractions of the beat: (t, upper amt [+1 top, -1 bottom], tip lag, body_z, pitch, tail)
    keys = [(0.00, 1.00, 0.90, -0.008, -0.07, 0.10), (0.11, 0.45, 1.05, -0.002, -0.02, 0.04), (0.33, -0.65, -0.10, 0.006, 0.05, -0.06), (0.44, -1.00, -0.55, 0.012, 0.10, -0.12),
            (0.56, -0.50, -1.15, 0.011, 0.08, -0.10), (0.78, 0.50, -0.05, 0.000, 0.00, 0.02), (1.00, 1.00, 0.90, -0.008, -0.07, 0.10)]
    for t, amt, tip_a, bz, pitch, tail in keys:
        fr = round(t * n); aj.zero_pose(arm)
        up = C + (UP if amt > 0 else DN) * amt
        pose_wings(arm, up, tip_a * tipA, D0)
        arm.pose.bones['body'].location = Vector((0, 0, bz * S)); aj.rot_around_world(arm.pose.bones['body'], (1, 0, 0), pitch)
        aj.rot_around_world(arm.pose.bones['head'], (1, 0, 0), -0.7 * pitch); aj.rot_around_world(arm.pose.bones['tail'], (1, 0, 0), tail)
        aj.rot_around_world(arm.pose.bones['legs'], (1, 0, 0), -0.18 * amt); aj.insert_keys(arm, fr)
    aj.set_action_range(act, 0, n); log(f'flap: {n} frames ({n/FPS:.2f} s, {FPS/n:.1f} Hz) upper {C-DN:.0f}..{C+UP:.0f} deg'); return act

def animate_glide_raptor(arm, c, S, D0):
    n = c['glide_frames']; act = aj.new_action(arm, 'glide'); G = c['glide_deg']
    for frame in (0, 30, 60, 90, 120):
        aj.zero_pose(arm); ph = frame / n * 2 * math.pi
        bank = math.radians(7) * math.sin(ph); pitch = math.radians(2.0) * math.sin(ph * 0.5 + 0.4); yaw = math.radians(3) * math.sin(ph * 0.5); z = 0.004 * S * math.sin(ph)
        pose_wings(arm, G + 2.0 * math.sin(ph * 2), -5.0 + 2.0 * math.sin(ph), D0)   # held span, the finger-tips drooping a touch
        aj.rot_around_world(arm.pose.bones['root'], (0, 1, 0), bank); aj.rot_around_world(arm.pose.bones['body'], (1, 0, 0), pitch)
        arm.pose.bones['root'].location = Vector((0, 0, z)); aj.rot_around_world(arm.pose.bones['head'], (0, 0, 1), yaw * 0.5); aj.rot_around_world(arm.pose.bones['tail'], (0, 1, 0), -0.6 * bank)
        aj.insert_keys(arm, frame)
    aj.set_action_range(act, 0, n); log(f'glide: {n} frames'); return act

# ---------------------------------------------------------------- QA + export
def health(arm, mesh, act, frame):
    aj.activate_action(arm, act, frame); deps = bpy.context.evaluated_depsgraph_get(); ev = mesh.evaluated_get(deps); me = ev.to_mesh(); mw = ev.matrix_world
    xs, ys, zs = [], [], []; amin = 1e9; col = 0
    for p in me.polygons:
        vv = [mw @ me.vertices[i].co for i in p.vertices]
        for v in vv: xs.append(v.x); ys.append(v.y); zs.append(v.z)
        a = ((vv[1] - vv[0]).cross(vv[2] - vv[0])).length * 0.5; amin = min(amin, a); col += a < 1e-9
    ev.to_mesh_clear(); return {'extents': [max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)], 'min_tri_area': amin, 'collapsed': col}

def run(key, what, qa):
    c = SP[key]; S = c['len'] / 0.30; meta = {}
    bpy.context.scene.render.fps = FPS; bpy.context.scene.render.fps_base = 1
    if what in ('perch', 'both'):
        m, meta['perch'] = perch_build(key); downscale_and_strip(m)
        arm = build_perch_rig(m, key); animate_idle_raptor(arm, S)
        aj.export_rigged(arm, m, OUT / f'{key}_perch.glb')
        if qa:
            for fr in (0, 44, 74, 100):
                aj.activate_action(arm, 'idle', fr)
                for az, el, tag in ((90, 8, 'side'), (0, 8, 'front'), (40, 18, 'q34'), (200, 20, 'rear')):
                    bq.render(m, QA / f'{key}_perch_idle{fr:03d}_{tag}.png', az, el, 480)
    if what in ('fly', 'both'):
        m, meta['fly'] = fly_build(key); downscale_and_strip(m)
        lm = fly_landmarks(m, S); arm = build_fly_rig(m, key, lm); D0 = dihedrals(lm); log(f'rest dihedral upper {math.degrees(D0["upper"]):.1f} tip {math.degrees(D0["tip"]):.1f}')
        animate_flap_raptor(arm, c, S, D0); animate_glide_raptor(arm, c, S, D0)
        meta['fly']['health'] = {f'flap{f}': health(arm, m, 'flap', f) for f in (0, round(0.44 * c['flap_frames']), round(0.78 * c['flap_frames']))}
        meta['fly']['health']['glide'] = health(arm, m, 'glide', 0)
        n = c['flap_frames']; log('health ' + json.dumps(meta['fly']['health'], default=str))
        aj.export_rigged(arm, m, OUT / f'{key}_fly.glb')
        if qa:
            for act, fr, tag in (('flap', 0, 'up'), ('flap', round(0.2 * n), 'mid'), ('flap', round(0.44 * n), 'down'), ('glide', 0, 'glide')):
                aj.activate_action(arm, act, fr)
                for az, el, vt in ((90, 5, 'side'), (0, 8, 'front'), (35, 22, 'q34'), (180, 15, 'rear'), (0, 62, 'top'), (60, -10, 'under')):
                    bq.render(m, QA / f'{key}_fly_{tag}_{vt}.png', az, el, 480)
    (OUT / f'{key}_{what}_meta.json').write_text(json.dumps(meta, indent=2, default=str)); log('DONE ' + key + ' ' + what)

if __name__ == '__main__':
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    ap = argparse.ArgumentParser(); ap.add_argument('--species', required=True); ap.add_argument('--what', default='both'); ap.add_argument('--qa', action='store_true')
    a = ap.parse_args(argv); QA.mkdir(parents=True, exist_ok=True); run(a.species, a.what, a.qa)
