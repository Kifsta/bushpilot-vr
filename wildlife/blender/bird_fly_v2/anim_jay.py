#!/usr/bin/env python3
"""Prepare, rig and animate Rodin Steller's jays (fly + perched). No credit spend."""
from __future__ import annotations

import json
import math
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector, Matrix, Euler, Quaternion

FLY_SRC = Path("/workspace/qa-wild1/ai3d/rodin_jay_fly_v1.glb")
FLY_DST = Path("/workspace/qa-wild1/ai3d/rodin_jay_fly_v1_anim.glb")
PERCH_SRC = Path("/workspace/qa-wild1/ai3d/rodin_jay_v1_game.glb")
PERCH_DST = Path("/workspace/qa-wild1/ai3d/rodin_jay_v1_anim.glb")
QA = Path("/workspace/qa-wild1/jay-anim")
QA.mkdir(parents=True, exist_ok=True)

TARGET_LEN = 0.30
TARGET_SPAN = 0.45
FPS = 30
FLAP_FRAMES = 9          # 0.30 s
GLIDE_FRAMES = 120       # 4.0 s
IDLE_FRAMES = 120        # 4.0 s


def log(m):
    print(m, flush=True)


def reset():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.cameras, bpy.data.lights,
                 bpy.data.images, bpy.data.armatures, bpy.data.actions):
        for item in list(coll):
            if item.name in {"Render Result", "Viewer Node"}:
                continue
            try:
                coll.remove(item)
            except Exception:
                pass


def tri_count(obj):
    return sum(len(p.vertices) - 2 for p in obj.data.polygons)


def bounds_world(obj):
    mw = obj.matrix_world
    xs, ys, zs = [], [], []
    for v in obj.data.vertices:
        p = mw @ v.co
        xs.append(p.x); ys.append(p.y); zs.append(p.z)
    mn = Vector((min(xs), min(ys), min(zs)))
    mx = Vector((max(xs), max(ys), max(zs)))
    return mn, mx


def apply_all(obj):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)


def island_stats(obj):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.verts.ensure_lookup_table()
    seen, sizes = set(), []
    for v in bm.verts:
        if v.index in seen:
            continue
        stack = [v]
        seen.add(v.index)
        n = 1
        while stack:
            cur = stack.pop()
            for e in cur.link_edges:
                oth = e.other_vert(cur)
                if oth.index not in seen:
                    seen.add(oth.index)
                    stack.append(oth)
                    n += 1
        sizes.append(n)
    bound = sum(1 for e in bm.edges if len(e.link_faces) == 1)
    bm.free()
    sizes.sort(reverse=True)
    return {
        "islands": len(sizes),
        "tiny_lt_12": sum(1 for n in sizes if n < 12),
        "boundary_edges": bound,
        "top5": sizes[:5],
        "verts": len(obj.data.vertices),
        "tris": tri_count(obj),
        "closed": bound == 0,
    }


def extents(obj):
    mn, mx = bounds_world(obj)
    return {
        "size": list(mx - mn),
        "min": list(mn),
        "max": list(mx),
        "length": float(mx.y - mn.y),
        "height": float(mx.z - mn.z),
        "width": float(mx.x - mn.x),
    }


def force_flat(obj):
    for p in obj.data.polygons:
        p.use_smooth = False
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    try:
        bpy.ops.mesh.customdata_custom_splitnormals_clear()
    except Exception as e:
        log(f"clear split normals: {e}")
    try:
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.mark_sharp()
        bpy.ops.object.mode_set(mode="OBJECT")
    except Exception as e:
        log(f"mark sharp: {e}")
        try:
            bpy.ops.object.mode_set(mode="OBJECT")
        except Exception:
            pass


def texture_report():
    out = []
    for im in bpy.data.images:
        if im.name in {"Render Result", "Viewer Node"}:
            continue
        out.append({"name": im.name, "size": list(im.size), "packed": bool(im.packed_file)})
    return out


def vertex_com(obj):
    com = Vector((0, 0, 0))
    n = len(obj.data.vertices)
    for v in obj.data.vertices:
        com += obj.matrix_world @ v.co
    return com / max(n, 1)


def prepare_fly(obj):
    raw = island_stats(obj)
    raw_ext = extents(obj)
    raw_tex = texture_report()
    log(f"RAW_FLY {raw}")
    log(f"RAW_FLY extents {raw_ext}")
    log(f"RAW_FLY textures {raw_tex}")
    mn, mx = bounds_world(obj)
    length = mx.y - mn.y
    span = mx.x - mn.x
    scale = TARGET_LEN / max(length, 1e-6)
    span_after = span * scale
    log(f"uniform scale {scale:.4f} for length {length:.3f}->0.30; wingspan {span:.3f}->{span_after:.3f} (target ~0.45, source ratio forbids both)")
    obj.scale = (scale, scale, scale)
    apply_all(obj)
    com = vertex_com(obj)
    obj.location -= com
    apply_all(obj)
    n = tri_count(obj)
    if n > 2500:
        log(f"WARNING over 2500 ({n}); leaving geometry as requested only-if-over policy would reduce, but unexpected")
    else:
        log(f"tris={n} <= 2500, geometry untouched")
    force_flat(obj)
    obj.name = "jay_fly"
    after = island_stats(obj)
    after_ext = extents(obj)
    log(f"FLY_PREP {after}")
    log(f"FLY_PREP extents {after_ext} com={list(vertex_com(obj))}")
    return {"raw": raw, "raw_extents": raw_ext, "raw_textures": raw_tex,
            "after": after, "after_extents": after_ext, "scale": scale,
            "wingspan": after_ext["width"], "length": after_ext["length"]}


def fly_landmarks(obj):
    pts = [v.co.copy() for v in obj.data.vertices]
    mn, mx = bounds_world(obj)
    half_span = 0.5 * (mx.x - mn.x)
    body_w = 0.28 * half_span
    body = [p for p in pts if abs(p.x) < max(body_w, 0.025)]
    if len(body) < 30:
        body = [p for p in pts if abs(p.x) < 0.40 * half_span]
    bill = min(body, key=lambda p: p.y)
    tail = max(body, key=lambda p: p.y)
    crest = max(body, key=lambda p: p.z)
    # neck: body verts around 30th percentile of y
    ys = sorted(p.y for p in body)
    neck_y = ys[int(0.28 * len(ys))]
    rump_y = ys[int(0.72 * len(ys))]
    neck_pts = [p for p in body if abs(p.y - neck_y) < 0.02]
    rump_pts = [p for p in body if abs(p.y - rump_y) < 0.02]
    def avg(ps, fallback):
        if not ps:
            return fallback
        s = Vector((0, 0, 0))
        for p in ps:
            s += p
        return s / len(ps)
    neck = avg(neck_pts, Vector((0.0, neck_y, 0.02)))
    rump = avg(rump_pts, Vector((0.0, rump_y, 0.0)))
    chest = avg([p for p in body if abs(p.y) < 0.03], Vector((0, 0, 0.0)))
    left_tip = min(pts, key=lambda p: p.x)
    right_tip = max(pts, key=lambda p: p.x)
    # shoulder: inner wing verts
    def shoulder(sign):
        cands = [p for p in pts
                 if 0.16 * half_span < sign * p.x < 0.38 * half_span
                 and (neck.y - 0.02) < p.y < (chest.y + 0.03)]
        if len(cands) < 8:
            cands = [p for p in pts if 0.12 * half_span < sign * p.x < 0.45 * half_span
                     and p.y < rump.y]
        if cands:
            zcut = sorted(q.z for q in cands)[int(0.55 * len(cands))]
            cands = [q for q in cands if q.z >= zcut] or cands
        return avg(cands, Vector((sign * 0.04, neck.y * 0.4, 0.02)))
    sh_l = shoulder(-1)
    sh_r = shoulder(1)
    # symmetrize so L/R flap the same
    mid_y = 0.5 * (sh_l.y + sh_r.y)
    mid_z = 0.5 * (sh_l.z + sh_r.z)
    ax = 0.5 * (abs(sh_l.x) + abs(sh_r.x))
    sh_l = Vector((-ax, mid_y, mid_z))
    sh_r = Vector(( ax, mid_y, mid_z))
    mid_l = 0.5 * (sh_l + left_tip)
    mid_r = 0.5 * (sh_r + right_tip)
    # feet hang under the belly, not the drooping tail
    feet_cands = [p for p in pts if abs(p.x) < 0.035 and (neck.y) < p.y < (rump.y + 0.02)]
    feet = avg(sorted(feet_cands or body, key=lambda p: p.z)[:25], Vector((0, chest.y, mn.z)))
    lm = {
        "bill": bill, "tail": tail, "crest": crest, "neck": neck, "rump": rump,
        "chest": chest, "left_tip": left_tip, "right_tip": right_tip,
        "sh_l": sh_l, "sh_r": sh_r, "mid_l": mid_l, "mid_r": mid_r, "feet": feet,
        "half_span": half_span, "mn": mn, "mx": mx,
    }
    log("LANDMARKS " + ", ".join(f"{k}={list(v) if isinstance(v, Vector) else v}" for k, v in lm.items() if k not in ("mn", "mx")))
    return lm


def perch_landmarks(obj):
    pts = [v.co.copy() for v in obj.data.vertices]
    mn, mx = bounds_world(obj)
    half_w = 0.5 * (mx.x - mn.x)
    body = [p for p in pts if abs(p.x) < max(0.45 * half_w, 0.02)]
    if len(body) < 20:
        body = pts
    bill = min(body, key=lambda p: p.y)
    tail = max(body, key=lambda p: p.y)
    crest = max(body, key=lambda p: p.z)
    ys = sorted(p.y for p in body)
    neck_y = ys[int(0.28 * len(ys))]
    rump_y = ys[int(0.70 * len(ys))]
    def avg_band(y0, tol=0.02):
        ps = [p for p in body if abs(p.y - y0) < tol]
        if not ps:
            return Vector((0, y0, 0.5 * (mn.z + mx.z)))
        s = Vector((0, 0, 0))
        for p in ps:
            s += p
        return s / len(ps)
    neck = avg_band(neck_y)
    rump = avg_band(rump_y)
    chest = avg_band(0.5 * (neck_y + rump_y), 0.03)
    feet = Vector((0.0, 0.0, mn.z))
    lm = {"bill": bill, "tail": tail, "crest": crest, "neck": neck, "rump": rump,
          "chest": chest, "feet": feet, "mn": mn, "mx": mx}
    log("PERCH_LM " + ", ".join(f"{k}={list(v)}" for k, v in lm.items() if k not in ("mn", "mx")))
    return lm


def new_armature(name):
    arm_data = bpy.data.armatures.new(name + "_data")
    arm_data.display_type = "OCTAHEDRAL"
    arm = bpy.data.objects.new(name, arm_data)
    bpy.context.scene.collection.objects.link(arm)
    arm.show_in_front = True
    return arm


def add_bone(arm, name, head, tail, parent=None, deform=True):
    eb = arm.data.edit_bones
    b = eb.new(name)
    b.head = Vector(head)
    b.tail = Vector(tail)
    if (b.tail - b.head).length < 0.008:
        b.tail = b.head + Vector((0, 0.012, 0))
    b.use_deform = deform
    if parent is not None:
        b.parent = eb[parent]
        b.use_connect = False
    return b


def build_fly_armature(lm):
    arm = new_armature("jay_fly_arm")
    bpy.ops.object.select_all(action="DESELECT")
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    origin = Vector((0, 0, 0))
    add_bone(arm, "root", origin + Vector((0, 0, -0.01)), origin + Vector((0, 0, 0.03)), deform=False)
    add_bone(arm, "body", lm["neck"] * 0.3 + lm["chest"] * 0.7, lm["rump"] * 0.6 + lm["chest"] * 0.4, parent="root")
    # head: neck toward bill, slightly up toward crest
    head_tail = lm["bill"] * 0.65 + lm["crest"] * 0.35
    add_bone(arm, "head", lm["neck"], head_tail, parent="body")
    add_bone(arm, "tail", lm["rump"], lm["tail"], parent="body")
    add_bone(arm, "wing_L_upper", lm["sh_l"], lm["mid_l"], parent="body")
    add_bone(arm, "wing_L_tip", lm["mid_l"], lm["left_tip"], parent="wing_L_upper")
    add_bone(arm, "wing_R_upper", lm["sh_r"], lm["mid_r"], parent="body")
    add_bone(arm, "wing_R_tip", lm["mid_r"], lm["right_tip"], parent="wing_R_upper")
    add_bone(arm, "legs", lm["chest"] * 0.5 + Vector((0, 0, lm["feet"].z * 0.2)), lm["feet"] + Vector((0, 0, 0.005)), parent="body")
    # Align rolls: Z-up helps a bit; then we'll rotate in world space anyway
    bpy.ops.armature.select_all(action="SELECT")
    try:
        bpy.ops.armature.calculate_roll(type="GLOBAL_POS_Z")
    except Exception as e:
        log(f"roll: {e}")
    bpy.ops.object.mode_set(mode="OBJECT")
    return arm


def build_perch_armature(lm):
    arm = new_armature("jay_perch_arm")
    bpy.ops.object.select_all(action="DESELECT")
    arm.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.mode_set(mode="EDIT")
    # root at feet / world origin so planted feet stay put
    add_bone(arm, "root", Vector((0, 0, 0.0)), Vector((0, 0, 0.04)), deform=True)
    add_bone(arm, "body", lm["chest"] + Vector((0, 0, -0.02)), lm["chest"] + Vector((0, 0.01, 0.04)), parent="root")
    add_bone(arm, "head", lm["neck"], lm["bill"] * 0.6 + lm["crest"] * 0.4, parent="body")
    add_bone(arm, "tail", lm["rump"], lm["tail"], parent="body")
    bpy.ops.armature.select_all(action="SELECT")
    try:
        bpy.ops.armature.calculate_roll(type="GLOBAL_POS_Z")
    except Exception as e:
        log(f"roll: {e}")
    bpy.ops.object.mode_set(mode="OBJECT")
    return arm


def dist_seg(p, a, b):
    ab = b - a
    denom = ab.length_squared
    if denom < 1e-12:
        return (p - a).length, 0.0
    t = max(0.0, min(1.0, (p - a).dot(ab) / denom))
    return (p - (a + ab * t)).length, t


def fade(val, lo, hi):
    if hi == lo:
        return 1.0 if val >= lo else 0.0
    return max(0.0, min(1.0, (val - lo) / (hi - lo)))



def smooth_weights(obj, group_names, radius=0.004, passes=2):
    """Average vertex-group weights among nearby verts so UV-split islands deform together."""
    from mathutils.kdtree import KDTree
    verts = obj.data.vertices
    tree = KDTree(len(verts))
    for i, v in enumerate(verts):
        tree.insert(v.co, i)
    tree.balance()
    gmap = {g.name: g for g in obj.vertex_groups if g.name in group_names}
    for _ in range(passes):
        # snapshot
        snap = []
        for i, v in enumerate(verts):
            d = {}
            for gn, g in gmap.items():
                try:
                    d[gn] = g.weight(i)
                except RuntimeError:
                    d[gn] = 0.0
            snap.append(d)
        for i, v in enumerate(verts):
            nbs = tree.find_range(v.co, radius)
            acc = {gn: 0.0 for gn in gmap}
            wsum = 0.0
            for _co, idx, dist in nbs:
                accw = 1.0 if dist < 1e-8 else max(0.0, 1.0 - dist / radius)
                wsum += accw
                for gn in gmap:
                    acc[gn] += snap[idx][gn] * accw
            if wsum <= 1e-12:
                continue
            total = 0.0
            for gn in gmap:
                acc[gn] /= wsum
                total += acc[gn]
            if total <= 1e-12:
                continue
            for gn, g in gmap.items():
                g.add([i], acc[gn] / total, "REPLACE")
    log(f"smoothed weights radius={radius} passes={passes}")


def assign_fly_weights(obj, arm, lm):
    deform = ["body", "head", "tail", "wing_L_upper", "wing_L_tip",
              "wing_R_upper", "wing_R_tip", "legs"]
    # clear existing groups
    for vg in list(obj.vertex_groups):
        obj.vertex_groups.remove(vg)
    groups = {n: obj.vertex_groups.new(name=n) for n in deform}
    # bone rest segments in object/armature space (armature at origin)
    segs = {}
    for b in arm.data.bones:
        if b.name in deform:
            segs[b.name] = (b.head_local.copy(), b.tail_local.copy())
    half = lm["half_span"]
    neck_y = lm["neck"].y
    rump_y = lm["rump"].y
    chest_z = lm["chest"].z
    sig = {
        "body": 0.032,
        "head": 0.028,
        "tail": 0.028,
        "wing_L_upper": 0.038,
        "wing_L_tip": 0.032,
        "wing_R_upper": 0.038,
        "wing_R_tip": 0.032,
        "legs": 0.020,
    }
    for v in obj.data.vertices:
        p = v.co
        w = {n: 0.0 for n in deform}
        # base distances
        for n, (a, b) in segs.items():
            d, t = dist_seg(p, a, b)
            s = sig[n]
            w[n] = math.exp(-0.5 * (d / s) ** 2)
            if n.endswith("_tip"):
                # tip influence grows along the wing
                w[n] *= fade(t, 0.05, 0.45)
            if n.endswith("_upper"):
                w[n] *= fade(1.0 - t, 0.0, 0.35) * 0.5 + 0.5
        # side gates for wings
        left_gate = fade(-p.x, 0.008, 0.030)
        right_gate = fade(p.x, 0.008, 0.030)
        w["wing_L_upper"] *= left_gate
        w["wing_L_tip"] *= left_gate
        w["wing_R_upper"] *= right_gate
        w["wing_R_tip"] *= right_gate
        # keep core body off the wings
        body_core = fade(0.22 * half - abs(p.x), 0.0, 0.02)
        w["wing_L_upper"] *= (1.0 - 0.85 * body_core)
        w["wing_L_tip"] *= (1.0 - 0.95 * body_core)
        w["wing_R_upper"] *= (1.0 - 0.85 * body_core)
        w["wing_R_tip"] *= (1.0 - 0.95 * body_core)
        # head / tail / legs region
        w["head"] *= fade(neck_y + 0.02 - p.y, 0.0, 0.04)
        w["tail"] *= fade(p.y - (rump_y - 0.01), 0.0, 0.04)
        w["legs"] *= fade(chest_z - 0.01 - p.z, 0.0, 0.03) * fade(0.04 - abs(p.x), 0.0, 0.02) * fade(rump_y + 0.01 - p.y, 0.0, 0.03)
        # body always has a floor in the torso
        torso = (1.0 - fade(neck_y - 0.01 - p.y, 0.0, 0.04)) * (1.0 - fade(p.y - rump_y, 0.0, 0.04))
        w["body"] = max(w["body"], 0.25 * torso)
        # drop tiny
        items = [(n, wt) for n, wt in w.items() if wt > 0.02]
        items.sort(key=lambda x: x[1], reverse=True)
        items = items[:4]
        total = sum(wt for _, wt in items)
        if total <= 1e-8:
            groups["body"].add([v.index], 1.0, "REPLACE")
            continue
        for n, wt in items:
            groups[n].add([v.index], wt / total, "REPLACE")
    smooth_weights(obj, deform, radius=0.004)
    # armature modifier
    for m in list(obj.modifiers):
        obj.modifiers.remove(m)
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    mod.use_vertex_groups = True
    mod.use_deform_preserve_volume = False
    obj.parent = arm
    log(f"fly weights assigned on {len(obj.data.vertices)} verts")


def assign_perch_weights(obj, arm, lm):
    deform = ["root", "body", "head", "tail"]
    for vg in list(obj.vertex_groups):
        obj.vertex_groups.remove(vg)
    groups = {n: obj.vertex_groups.new(name=n) for n in deform}
    segs = {}
    for b in arm.data.bones:
        if b.name in deform:
            segs[b.name] = (b.head_local.copy(), b.tail_local.copy())
    neck_y = lm["neck"].y
    rump_y = lm["rump"].y
    mn, mx = lm["mn"], lm["mx"]
    height = mx.z - mn.z
    hip_z = mn.z + 0.28 * height
    sig = {"root": 0.03, "body": 0.04, "head": 0.03, "tail": 0.03}
    for v in obj.data.vertices:
        p = v.co
        w = {n: 0.0 for n in deform}
        for n, (a, b) in segs.items():
            d, t = dist_seg(p, a, b)
            w[n] = math.exp(-0.5 * (d / sig[n]) ** 2)
        w["head"] *= fade(neck_y + 0.02 - p.y, 0.0, 0.04) * fade(p.z - (mn.z + 0.45 * height), 0.0, 0.04)
        w["tail"] *= fade(p.y - (rump_y - 0.01), 0.0, 0.05)
        # legs/feet stay on root so idle bob doesn't plant-slide
        foot = fade(hip_z - p.z, 0.0, 0.04)
        w["root"] = max(w["root"] * 0.3, 1.1 * foot)
        w["body"] *= (1.0 - 0.85 * foot)
        torso = (1.0 - fade(neck_y - p.y, 0.0, 0.04)) * (1.0 - fade(p.y - rump_y, 0.0, 0.04)) * (1.0 - foot)
        w["body"] = max(w["body"], 0.3 * torso)
        items = [(n, wt) for n, wt in w.items() if wt > 0.02]
        items.sort(key=lambda x: x[1], reverse=True)
        items = items[:4]
        total = sum(wt for _, wt in items)
        if total <= 1e-8:
            groups["body"].add([v.index], 1.0, "REPLACE")
            continue
        for n, wt in items:
            groups[n].add([v.index], wt / total, "REPLACE")
    for m in list(obj.modifiers):
        obj.modifiers.remove(m)
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    mod.use_vertex_groups = True
    mod.use_deform_preserve_volume = False
    obj.parent = arm
    log(f"perch weights assigned on {len(obj.data.vertices)} verts")


def rot_around_world(pb, axis, angle):
    """Pose-space rotation that applies `angle` around a world/armature axis from rest."""
    axis = Vector(axis).normalized()
    rest_arm = pb.bone.matrix_local.copy()
    head = rest_arm.to_translation()
    R = Matrix.Rotation(angle, 4, axis)
    T = Matrix.Translation(head)
    new_arm = T @ R @ T.inverted() @ rest_arm
    if pb.parent:
        rest_parent = pb.parent.bone.matrix_local.inverted() @ rest_arm
        new_parent = pb.parent.bone.matrix_local.inverted() @ new_arm
        delta = rest_parent.inverted() @ new_parent
    else:
        delta = rest_arm.inverted() @ new_arm
    pb.rotation_mode = "QUATERNION"
    pb.rotation_quaternion = delta.to_quaternion()


def zero_pose(arm):
    for pb in arm.pose.bones:
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = Quaternion((1, 0, 0, 0))
        pb.location = Vector((0, 0, 0))
        pb.scale = Vector((1, 1, 1))


def insert_keys(arm, frame):
    for pb in arm.pose.bones:
        pb.keyframe_insert(data_path="rotation_quaternion", frame=frame)
        pb.keyframe_insert(data_path="location", frame=frame)


def set_action_range(act, start, end):
    act.use_frame_range = True
    act.frame_start = start
    act.frame_end = end
    act.use_cyclic = True
    act.use_fake_user = True
    # interpolation + constant extrapolation for clean loops
    try:
        for ly in act.layers:
            for st in ly.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        fc.extrapolation = "CONSTANT"
                        for kp in fc.keyframe_points:
                            kp.interpolation = "BEZIER"
                            kp.handle_left_type = "AUTO_CLAMPED"
                            kp.handle_right_type = "AUTO_CLAMPED"
    except Exception as e:
        log(f"fcurve tweak: {e}")


def new_action(arm, name):
    if arm.animation_data is None:
        arm.animation_data_create()
    act = bpy.data.actions.new(name)
    arm.animation_data.action = act
    # reset pose before keying a new clip
    zero_pose(arm)
    return act


def animate_flap(arm):
    act = new_action(arm, "flap")
    # signs: +Y rotation lowers the right wing, raises the left. Use opposite signs.
    # up: L +, R - ; down: L -, R +
    keys = [
        # frame, up_amount (1=full up, -1=full down), tip_extra, body_z, body_pitch, tail
        (0,  1.0,  0.35, -0.004, -0.04,  0.06),
        (2,  0.15, 0.05,  0.000,  0.00,  0.00),
        (4, -1.0, -0.25,  0.007,  0.06, -0.08),
        (7,  0.10, 0.05,  0.000,  0.00,  0.00),
        (9,  1.0,  0.35, -0.004, -0.04,  0.06),
    ]
    up_ang = math.radians(34)
    tip_ang = math.radians(12)
    for frame, amt, tip_a, bz, pitch, tail in keys:
        zero_pose(arm)
        rot_around_world(arm.pose.bones["wing_L_upper"], (0, 1, 0),  amt * up_ang)
        rot_around_world(arm.pose.bones["wing_R_upper"], (0, 1, 0), -amt * up_ang)
        rot_around_world(arm.pose.bones["wing_L_tip"],   (0, 1, 0),  tip_a * tip_ang)
        rot_around_world(arm.pose.bones["wing_R_tip"],   (0, 1, 0), -tip_a * tip_ang)
        arm.pose.bones["body"].location = Vector((0, 0, bz))
        rot_around_world(arm.pose.bones["body"], (1, 0, 0), pitch)
        rot_around_world(arm.pose.bones["head"], (1, 0, 0), -0.7 * pitch)
        rot_around_world(arm.pose.bones["tail"], (1, 0, 0), tail)
        # slight legs tuck on upstroke
        rot_around_world(arm.pose.bones["legs"], (1, 0, 0), -0.15 * amt)
        insert_keys(arm, frame)
    set_action_range(act, 0, FLAP_FRAMES)
    log(f"action flap 0-{FLAP_FRAMES} ({FLAP_FRAMES/FPS:.3f}s)")
    return act


def animate_glide(arm):
    act = new_action(arm, "glide")
    hold = math.radians(8)  # slight held dihedral
    frames = [0, 30, 60, 90, 120]
    for i, frame in enumerate(frames):
        zero_pose(arm)
        phase = (frame / GLIDE_FRAMES) * 2 * math.pi
        bank = math.radians(7) * math.sin(phase)
        pitch = math.radians(2.5) * math.sin(phase * 0.5 + 0.4)
        yaw = math.radians(3) * math.sin(phase * 0.5)
        z = 0.004 * math.sin(phase)
        rot_around_world(arm.pose.bones["wing_L_upper"], (0, 1, 0),  hold)
        rot_around_world(arm.pose.bones["wing_R_upper"], (0, 1, 0), -hold)
        # very slight tip droop
        rot_around_world(arm.pose.bones["wing_L_tip"], (0, 1, 0),  math.radians(4))
        rot_around_world(arm.pose.bones["wing_R_tip"], (0, 1, 0), -math.radians(4))
        rot_around_world(arm.pose.bones["root"], (0, 1, 0), bank)
        rot_around_world(arm.pose.bones["body"], (1, 0, 0), pitch)
        arm.pose.bones["root"].location = Vector((0, 0, z))
        rot_around_world(arm.pose.bones["head"], (0, 0, 1), yaw * 0.5)
        rot_around_world(arm.pose.bones["tail"], (0, 1, 0), -0.6 * bank)
        insert_keys(arm, frame)
    set_action_range(act, 0, GLIDE_FRAMES)
    log(f"action glide 0-{GLIDE_FRAMES} ({GLIDE_FRAMES/FPS:.3f}s)")
    return act


def animate_idle(arm):
    act = new_action(arm, "idle")
    # 4 s loop: head looks, tail flick, small body bob. Feet stay on root.
    # frames at 0, 20, 35, 50, 70, 85, 100, 120
    poses = [
        # fr, head_yaw, head_pitch, head_roll, tail_yaw, tail_flick, bob_z, body_pitch
        (0,    0.0,  0.00, 0.00,  0.00, 0.00,  0.000, 0.00),
        (20,   0.38, -0.04, 0.05,  0.04, 0.00,  0.003, 0.02),
        (35,   0.48,  0.02, 0.08,  0.00, 0.00,  0.000, 0.00),
        (50,   0.00,  0.00, 0.00,  0.00, 0.00,  0.003, 0.02),
        (68,  -0.05,  0.05, 0.00,  0.00, 0.00,  0.000, 0.00),
        (76,  -0.05,  0.05, 0.00, -0.18, 0.35,  0.001, 0.01),  # tail flick
        (84,  -0.08,  0.02, 0.00,  0.05, 0.00,  0.003, 0.02),
        (100, -0.40, -0.03,-0.06,  0.00, 0.00,  0.000, 0.00),
        (120,  0.00,  0.00, 0.00,  0.00, 0.00,  0.000, 0.00),
    ]
    for fr, hy, hp, hr, ty, tf, bz, bp in poses:
        zero_pose(arm)
        rot_around_world(arm.pose.bones["head"], (0, 0, 1), hy)  # yaw around up
        rot_around_world(arm.pose.bones["head"], (1, 0, 0), hp)
        rot_around_world(arm.pose.bones["head"], (0, 1, 0), hr)
        # combining three sequential world rotations overwrites - need combined
        # Fix: build a combined rotation. We'll set a combined matrix instead.
        insert_keys(arm, fr)  # placeholder, overwritten below
    # redo with combined head / tail rotations
    act  # already current
    # Clear and re-key properly
    # (the overwrite issue: rot_around_world sets absolute from rest, last call wins)
    # Re-key all frames with a combined helper:
    def set_euler_world(pb, rx, ry, rz):
        # apply world X then Y then Z from rest, combined
        rest_arm = pb.bone.matrix_local.copy()
        head = rest_arm.to_translation()
        R = Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(ry, 4, "Y") @ Matrix.Rotation(rx, 4, "X")
        T = Matrix.Translation(head)
        new_arm = T @ R @ T.inverted() @ rest_arm
        if pb.parent:
            rest_parent = pb.parent.bone.matrix_local.inverted() @ rest_arm
            new_parent = pb.parent.bone.matrix_local.inverted() @ new_arm
            delta = rest_parent.inverted() @ new_parent
        else:
            delta = rest_arm.inverted() @ new_arm
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = delta.to_quaternion()

    # Remove existing keys by starting a fresh action
    arm.animation_data.action = None
    bpy.data.actions.remove(act)
    act = new_action(arm, "idle")
    for fr, hy, hp, hr, ty, tf, bz, bp in poses:
        zero_pose(arm)
        set_euler_world(arm.pose.bones["head"], hp, hr, hy)
        set_euler_world(arm.pose.bones["tail"], tf, ty, 0.0)
        set_euler_world(arm.pose.bones["body"], bp, 0.0, 0.0)
        arm.pose.bones["body"].location = Vector((0, 0, bz))
        insert_keys(arm, fr)
    set_action_range(act, 0, IDLE_FRAMES)
    log(f"action idle 0-{IDLE_FRAMES} ({IDLE_FRAMES/FPS:.3f}s)")
    return act


def export_rigged(arm, mesh, path: Path):
    zero_pose(arm)
    bpy.context.scene.frame_set(0)
    bpy.ops.object.select_all(action="DESELECT")
    arm.select_set(True)
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = arm
    bpy.ops.export_scene.gltf(
        filepath=str(path),
        export_format="GLB",
        export_yup=True,
        use_selection=True,
        export_apply=False,
        export_texcoords=True,
        export_normals=True,
        export_materials="EXPORT",
        export_cameras=False,
        export_extras=False,
        export_skins=True,
        export_all_influences=False,
        export_influence_nb=4,
        export_animations=True,
        export_animation_mode="ACTIONS",
        export_merge_animation="ACTION",
        export_force_sampling=True,
        export_anim_slide_to_zero=True,
        export_anim_single_armature=True,
        export_reset_pose_bones=True,
        export_rest_position_armature=True,
        export_optimize_animation_size=True,
        export_optimize_animation_keep_anim_armature=True,
        export_def_bones=False,
        export_leaf_bone=False,
        export_morph=False,
        export_lights=False,
        export_current_frame=False,
        export_nla_strips=False,
        export_extra_animations=True,
    )
    log(f"exported {path} ({path.stat().st_size} bytes)")


# ---------- rendering ----------
def setup_beauty(res=720):
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    if hasattr(scene.eevee, "taa_render_samples"):
        scene.eevee.taa_render_samples = 12
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.resolution_x = scene.render.resolution_y = res
    world = scene.world or bpy.data.worlds.new("w")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (0.72, 0.75, 0.76, 1)
    bg.inputs["Strength"].default_value = 0.70
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])
    for o in list(bpy.data.objects):
        if o.name.startswith("game_"):
            bpy.data.objects.remove(o, do_unlink=True)
    sun = bpy.data.lights.new("game_sun", "SUN")
    sun.energy = 4.5
    sun.color = (1.0, 0.945, 0.863)
    so = bpy.data.objects.new("game_sun", sun)
    so.rotation_euler = (-Vector((300, 200, 500)).normalized()).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(so)
    bounce = bpy.data.lights.new("game_bounce", "AREA")
    bounce.energy = 250
    bounce.color = (0.337, 0.376, 0.227)
    if hasattr(bounce, "size"):
        bounce.size = 60
    bo = bpy.data.objects.new("game_bounce", bounce)
    bo.location = (0, 0, -4)
    bo.rotation_euler = (math.pi, 0, 0)
    scene.collection.objects.link(bo)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, -0.15))
    ground = bpy.context.active_object
    ground.name = "game_ground"
    gmat = bpy.data.materials.new("ground")
    gmat.use_nodes = True
    bsdf = gmat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.82, 0.84, 0.78, 1)
    bsdf.inputs["Roughness"].default_value = 0.95
    ground.data.materials.append(gmat)


def _is_albedo_name(name: str) -> bool:
    n = name.lower()
    if any(k in n for k in ("normal", "orm", "rough", "metal", "spec", "ao")):
        return False
    return any(k in n for k in ("color", "diffuse", "albedo", "basecolor", "base_color"))


def albedo_only(obj):
    src = None
    for mat in obj.data.materials:
        if mat:
            src = mat
            break
    img = None
    if src and src.use_nodes:
        for n in src.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image and _is_albedo_name(n.image.name):
                img = n.image
                break
    mat = bpy.data.materials.new("albedo_flat")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Roughness"].default_value = 0.82
    if img:
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = img
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    return mat


def look_at(cam, loc, target):
    cam.location = loc
    forward = (target - loc).normalized()
    right = forward.cross(Vector((0, 0, 1)))
    if right.length < 1e-6:
        cam.rotation_euler = (0, 0, 0) if loc.z > target.z else (math.pi, 0, 0)
        return
    right.normalize()
    up = right.cross(forward).normalized()
    cam.rotation_euler = Matrix((right, up, -forward)).transposed().to_euler()


def mesh_centre(obj):
    # evaluated bounds so posed mesh is framed
    deps = bpy.context.evaluated_depsgraph_get()
    ev = obj.evaluated_get(deps)
    me = ev.to_mesh()
    xs, ys, zs = [], [], []
    mw = ev.matrix_world
    for v in me.vertices:
        p = mw @ v.co
        xs.append(p.x); ys.append(p.y); zs.append(p.z)
    ev.to_mesh_clear()
    mn = Vector((min(xs), min(ys), min(zs)))
    mx = Vector((max(xs), max(ys), max(zs)))
    return 0.5 * (mn + mx), (mx - mn)


def activate_action(arm, name, frame):
    act = bpy.data.actions.get(name)
    if arm.animation_data is None:
        arm.animation_data_create()
    arm.animation_data.action = act
    # slot
    if act and arm.animation_data.action_suitable_slots:
        arm.animation_data.action_slot = arm.animation_data.action_suitable_slots[0]
    elif act and act.slots:
        try:
            arm.animation_data.action_slot = act.slots[0]
        except Exception:
            pass
    bpy.context.scene.frame_set(int(frame))
    bpy.context.view_layer.update()


def render_shot(mesh, path, view="threequarter", res=720):
    scene = bpy.context.scene
    setup_beauty(res)
    centre, size = mesh_centre(mesh)
    for o in scene.objects:
        if o.type == "MESH" and o.name != mesh.name and not o.name.startswith("game_"):
            o.hide_render = True
        elif o.name == mesh.name:
            o.hide_render = False
        if o.type == "LIGHT" or o.name.startswith("game_"):
            o.hide_render = False
    # swap to albedo-only for a clear QA look (drop normal map)
    old = list(mesh.data.materials)
    slot = albedo_only(mesh)
    mesh.data.materials.clear()
    mesh.data.materials.append(slot)
    camd = bpy.data.cameras.new("beauty")
    camd.lens = 50
    camd.sensor_width = 36
    camd.clip_start = 0.01
    camd.clip_end = 200
    cam = bpy.data.objects.new("beauty", camd)
    scene.collection.objects.link(cam)
    scene.camera = cam
    if view == "side":
        extent = max(size.y, size.z, size.x * 0.55, 0.08)
        dist = (extent * 0.68) / math.tan(math.radians(19.8))
        cam.location = (centre.x + dist, centre.y, centre.z)
        cam.rotation_euler = (math.pi / 2, 0, math.pi / 2)
    elif view == "front":
        extent = max(size.x, size.z, 0.08)
        dist = (extent * 0.68) / math.tan(math.radians(19.8))
        cam.location = (centre.x, centre.y - dist, centre.z)
        cam.rotation_euler = (math.pi / 2, 0, 0)
    else:
        extent = max(size.x, size.y, size.z, 0.08) * 0.95
        dist = (extent * 0.68) / math.tan(math.radians(19.8))
        look_at(cam, centre + Vector((dist * 0.62, -dist * 0.80, dist * 0.42)), centre)
    # ground under the posed mesh
    g = bpy.data.objects.get("game_ground")
    if g:
        g.location.z = centre.z - 0.5 * size.z - 0.01
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    mesh.data.materials.clear()
    for m in old:
        mesh.data.materials.append(m)
    bpy.data.objects.remove(cam, do_unlink=True)
    bpy.data.cameras.remove(camd)
    log(f"  render {path.name}")


def main():
    scene = bpy.context.scene
    scene.render.fps = FPS
    scene.frame_start = 0
    scene.frame_end = 120

    meta = {}

    # ----- FLY -----
    reset()
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(FLY_SRC))
    fly = next(o for o in bpy.data.objects if o not in before and o.type == "MESH")
    meta["fly"] = prepare_fly(fly)
    lm = fly_landmarks(fly)
    arm = build_fly_armature(lm)
    assign_fly_weights(fly, arm, lm)
    animate_flap(arm)
    animate_glide(arm)
    export_rigged(arm, fly, FLY_DST)

    # render fly poses + flap frames from the live scene
    shots = {}
    for pose_name, act_name, frame in (
        ("flap_up", "flap", 0),
        ("flap_down", "flap", 4),
        ("glide", "glide", 0),
        ("glide_bank", "glide", 30),
    ):
        activate_action(arm, act_name, frame)
        shots[pose_name] = {}
        for view in ("side", "front", "threequarter"):
            p = QA / f"fly_{pose_name}_{view}.png"
            render_shot(fly, p, view, 720)
            shots[pose_name][view] = str(p)
    # flap gif frames (3/4)
    activate_action(arm, "flap", 0)
    gif_dir = QA / "flap_frames"
    gif_dir.mkdir(exist_ok=True)
    for i in range(FLAP_FRAMES):
        activate_action(arm, "flap", i)
        render_shot(fly, gif_dir / f"frame_{i:03d}.png", "threequarter", 512)
    meta["fly_shots"] = shots

    # ----- PERCH -----
    # keep fly objects? we already exported and rendered. Reset for a clean perch import.
    fly_actions = {a.name: a for a in bpy.data.actions}
    # don't delete yet — export already done
    reset()
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(PERCH_SRC))
    perch = next(o for o in bpy.data.objects if o not in before and o.type == "MESH")
    perch.name = "jay_perch"
    # already flat-shaded in rodin_jay_v1_game.glb — do not mark-sharp again (that splits every tri)
    log(f"PERCH {island_stats(perch)} extents={extents(perch)}")
    plm = perch_landmarks(perch)
    parm = build_perch_armature(plm)
    assign_perch_weights(perch, parm, plm)
    animate_idle(parm)
    export_rigged(parm, perch, PERCH_DST)

    pshots = {}
    for pose_name, frame in (
        ("idle_rest", 0),
        ("idle_look_left", 35),
        ("idle_tail_flick", 76),
        ("idle_look_right", 100),
    ):
        activate_action(parm, "idle", frame)
        pshots[pose_name] = {}
        for view in ("side", "front", "threequarter"):
            p = QA / f"perch_{pose_name}_{view}.png"
            render_shot(perch, p, view, 720)
            pshots[pose_name][view] = str(p)
    idle_dir = QA / "idle_frames"
    idle_dir.mkdir(exist_ok=True)
    # 16 frames over 4s for a cheap idle gif
    for i, fr in enumerate(range(0, IDLE_FRAMES, 8)):
        activate_action(parm, "idle", fr)
        render_shot(perch, idle_dir / f"frame_{i:03d}.png", "threequarter", 512)
    meta["perch"] = island_stats(perch)
    meta["perch_extents"] = extents(perch)
    meta["perch_shots"] = pshots
    meta["clips"] = {
        "flap": {"frames": FLAP_FRAMES, "seconds": FLAP_FRAMES / FPS},
        "glide": {"frames": GLIDE_FRAMES, "seconds": GLIDE_FRAMES / FPS},
        "idle": {"frames": IDLE_FRAMES, "seconds": IDLE_FRAMES / FPS},
    }
    (QA / "meta.json").write_text(json.dumps(meta, indent=2, default=str))
    log("ANIM_JAY_DONE")


if __name__ == "__main__":
    main()
