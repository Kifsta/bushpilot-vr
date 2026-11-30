#!/usr/bin/env python3
"""Bald eagle v2 — one-animal method test.

Fit a stick skeleton to the traced ortho outlines in wildlife/refs/eagle/outlines/,
grow a continuous body with the Skin modifier, then add a hooked beak, a tapered
planform wing with fingered primaries, and a tail fan. Flat vertex colour,
Quaternius-like facets, ~1.5–3k tris, armature-ready.

Run (headless, official binary):

    /home/box/bin/blender -b -P wildlife/blender/eagle_v2.py

Writes wildlife/glb/bald_eagle_v2.glb (does not replace the pass-4 bald_eagle.glb)
and QA tiles under /workspace/qa-wild1/eagle-test/. Then run:

    python3 wildlife/blender/compose_eagle_test.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector, Euler, Matrix

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPO = ROOT.parent
OUTLINE_PATH = ROOT / "refs" / "eagle" / "outlines" / "outlines.json"
GLB_PATH = ROOT / "glb" / "bald_eagle_v2.glb"
QA = Path("/workspace/qa-wild1/eagle-test")
PASS4 = Path("/workspace/qa-wild1/pass4/bald_eagle.glb")
Q_WOLF = Path("/workspace/wild-libs/quaternius/Wolf.glb")
Q_FOX = Path("/workspace/wild-libs/quaternius/Fox.glb")

sys.path.insert(0, str(HERE))
from meshkit import (  # noqa: E402
    MeshData, hex_rgb, add_cyl, add_ellipsoid, add_prism, add_eye, add_disc,
    to_blender_mesh, make_flat_material, make_armature, bind_mesh, clear_scene,
    bbox_of, BoneSpec,
)

LENGTH = 0.90
SPAN = 2.20
BILL, HEAD, NECK, BODY, TAIL = 0.075, 0.105, 0.08, 0.32, 0.32
Y_BILL = BODY / 2 + NECK + HEAD + BILL
Y_CERE = BODY / 2 + NECK + HEAD
Y_NAPE = BODY / 2 + NECK
Y_CHEST = BODY / 2
Y_RUMP = -BODY / 2
Y_TAIL = -BODY / 2 - TAIL

# Field-mark palette (same sheet as pass 4, slightly crisper whites)
C = {
    "body": hex_rgb("3A2A1C"),
    "wing": hex_rgb("2A1E14"),
    "head": hex_rgb("F4F0E6"),
    "tail": hex_rgb("F4F0E6"),
    "bill": hex_rgb("E8B423"),
    "cere": hex_rgb("E0A81A"),
    "feet": hex_rgb("E8B423"),
    "talon": hex_rgb("1A1A1A"),
    "iris": hex_rgb("F0D020"),
    "pupil": hex_rgb("1A1408"),
}


def load_outlines():
    return json.loads(OUTLINE_PATH.read_text())


# ---------------------------------------------------------------------------
# Outline queries: half-width / top-bottom at a station
# ---------------------------------------------------------------------------

def _crossings(poly, axis_val, axis=0):
    """Intersections of the infinite line coord[axis] = axis_val with a closed poly.
    Returns sorted values of the other coordinate."""
    other = 1 - axis
    hits = []
    n = len(poly)
    for i in range(n - 1):
        a, b = poly[i], poly[i + 1]
        a0, b0, a1, b1 = a[axis], b[axis], a[other], b[other]
        if (a0 <= axis_val <= b0) or (b0 <= axis_val <= a0):
            if abs(b0 - a0) < 1e-12:
                hits.append(a1)
            else:
                t = (axis_val - a0) / (b0 - a0)
                hits.append(a1 + t * (b1 - a1))
    return sorted(hits)


def halfwidth_x(top_poly, y):
    """Body half-width at station y. Uses the innermost crossing pair so
    the wings (outer crossings) are not mistaken for the fuselage."""
    hits = _crossings(top_poly, y, axis=1)  # poly is (x,y), station on y
    if not hits:
        return 0.02
    pos = [h for h in hits if h >= 0]
    neg = [h for h in hits if h < 0]
    if pos and neg:
        return max(0.008, 0.5 * (min(pos) - max(neg)))
    if len(hits) >= 2:
        return max(0.008, 0.5 * (max(hits) - min(hits)))
    return 0.02


def z_bounds(side_poly, y):
    hits = _crossings(side_poly, y, axis=0)  # poly is (y,z), station on y
    if len(hits) < 2:
        return -0.05, 0.05
    return min(hits), max(hits)


# ---------------------------------------------------------------------------
# Stick skeleton + Skin body
# ---------------------------------------------------------------------------

def build_loft_body(outlines):
    """Single continuous body fitted to the side and top outlines.

    A stick skeleton is built from outline stations; a lofted elliptical
    fuselage (cere through tail root) is grown from the same radii. Skin was
    tried first but default radii ballooned the hood, so the loft is the
    reliable single-mesh body for this test. The hooked bill is a separate
    custom mesh so it can stay sharp.
    """
    top = outlines["outlines"]["top_soar"]["coords"]
    side = outlines["outlines"]["side_soar"]["coords"]
    md = MeshData()
    ys = [
        Y_CERE + 0.002,
        Y_CERE - 0.020,
        Y_NAPE + 0.055,
        Y_NAPE + 0.04,
        Y_NAPE + 0.015,
        Y_NAPE,
        (Y_NAPE + Y_CHEST) * 0.5,
        Y_CHEST,
        0.08,
        0.00,
        -0.08,
        Y_RUMP,
        Y_RUMP - 0.05,
    ]
    segs = 10
    rings = []
    for y in ys:
        z0, z1 = z_bounds(side, y)
        zc = 0.5 * (z0 + z1)
        hz = max(0.010, 0.5 * (z1 - z0))
        hx = max(0.010, halfwidth_x(top, y))
        if Y_NAPE - 0.015 <= y <= Y_CERE:
            hx = max(hx, 0.046)
            hz = max(hz, 0.048)
        bone = "Head" if y >= Y_NAPE - 0.005 else ("Neck" if y >= Y_CHEST - 0.01 else "Body")
        col = C["head"] if y >= Y_NAPE - 0.012 else C["body"]
        ids = []
        for i in range(segs):
            a = 2 * math.pi * i / segs
            x = hx * math.cos(a)
            z = zc + hz * math.sin(a)
            ids.append(md.add_vert((x, y, z), col, bone))
        rings.append(ids)
    for i in range(len(rings) - 1):
        a, b = rings[i], rings[i + 1]
        for k in range(segs):
            k2 = (k + 1) % segs
            md.add_face(a[k], a[k2], b[k2], b[k])
    # close the tail-root end
    mid = md.add_vert((0.0, ys[-1] - 0.004, 0.5 * (z_bounds(side, ys[-1])[0] + z_bounds(side, ys[-1])[1])),
                      C["body"], "Body")
    for k in range(segs):
        md.add_face(mid, rings[-1][(k + 1) % segs], rings[-1][k])
    # close the cere end (beak attaches here)
    z0, z1 = z_bounds(side, ys[0])
    mid = md.add_vert((0.0, ys[0] + 0.002, 0.5 * (z0 + z1)), C["head"], "Head")
    for k in range(segs):
        md.add_face(mid, rings[0][k], rings[0][(k + 1) % segs])
    return md


# ---------------------------------------------------------------------------
# Hooked beak (the recognition feature)
# ---------------------------------------------------------------------------

def build_beak():
    md = MeshData()
    # Side profile of the upper + lower mandible, YZ, then lofted with an
    # elliptical cross-section that tapers to the tip and hook.
    # Upper culmen (back to tip) then hook, then lower, then cere.
    profile = [
        # cere top -> culmen -> tip
        (Y_CERE, 0.052, 0.022),
        (Y_CERE + 0.030, 0.036, 0.016),
        (Y_BILL - 0.018, 0.022, 0.009),
        (Y_BILL, 0.010, 0.0045),           # tip
        (Y_BILL - 0.008, -0.034, 0.0032),  # hook point — drops below the gape
        (Y_BILL - 0.030, -0.016, 0.005),
        (Y_CERE + 0.010, -0.008, 0.010),   # lower mandible tip area
        (Y_CERE, -0.014, 0.018),           # cere bottom
    ]
    segs = 8
    rings = []
    for y, z, rx in profile:
        ids = []
        for i in range(segs):
            a = 2 * math.pi * i / segs
            # slightly flattened ellipse (deeper than wide at the cere, rounder at the tip)
            x = math.cos(a) * rx
            zz = z + math.sin(a) * rx * 0.85
            col = C["cere"] if y <= Y_CERE + 0.012 else C["bill"]
            ids.append(md.add_vert((x, y, zz), col, "Beak"))
        rings.append(ids)
    for i in range(len(rings) - 1):
        a, b = rings[i], rings[i + 1]
        for k in range(segs):
            k2 = (k + 1) % segs
            md.add_face(a[k], a[k2], b[k2], b[k])
    # close the cere end
    cere_ids = rings[0]
    mid = md.add_vert((0.0, Y_CERE - 0.002, 0.018), C["cere"], "Beak")
    for k in range(segs):
        md.add_face(mid, cere_ids[(k + 1) % segs], cere_ids[k])
    # cap the hook (already small)
    return md


# ---------------------------------------------------------------------------
# Planform wings with fingered primaries
# ---------------------------------------------------------------------------

# Right-wing planform (x, y), z = 0 is the wing plane. Matches top_soar.
def _right_wing_planform():
    primaries = [
        dict(x=0.90, y=0.150, xw=0.70, yw_t=0.100),
        dict(x=1.00, y=0.135, xw=0.76, yw_t=0.080),
        dict(x=1.07, y=0.105, xw=0.81, yw_t=0.050),
        dict(x=1.10, y=0.055, xw=0.85, yw_t=0.010),
        dict(x=1.085, y=0.000, xw=0.85, yw_t=-0.040),
        dict(x=1.03, y=-0.055, xw=0.81, yw_t=-0.090),
    ]
    # Arm + secondaries outline (no fingers) — used as the solid inner wing
    arm = [
        (0.105, 0.120),
        (0.24, 0.148),
        (0.42, 0.158),
        (0.60, 0.162),
        (0.70, 0.135),
        (0.70, 0.100),
        (0.62, -0.150),
        (0.44, -0.205),
        (0.26, -0.235),
        (0.105, -0.220),
    ]
    return arm, primaries


def _thickness(x):
    # Root ~4.5 cm, wrist ~2.2 cm, tip ~0.8 cm
    t = 0.048 * max(0.0, 1.0 - (x - 0.10) / 1.05)
    return max(0.007, t)


def build_wings():
    md = MeshData()
    arm, primaries = _right_wing_planform()
    # Slight dihedral: raise the wing plane a little toward the tip (bald eagles
    # soar almost flat; a tiny dihedral reads better in 3/4).
    dihedral = math.radians(1.0)
    z_body = 0.02  # wing sits a little above mid-body

    def lift(x, y):
        z = z_body + math.sin(dihedral) * max(0.0, x - 0.10)
        return Vector((x, y, z))

    def add_one(sign, bone_arm, bone_hand):
        # Inner arm as a thick prism, outline lifted
        outline = [lift(x, y) for x, y in arm]
        if sign < 0:
            outline = [Vector((-p.x, p.y, p.z)) for p in outline]
        # Thickness along a local normal (approx +Z, slight)
        add_prism(md, outline, (0, 0, 1), _thickness(0.30), C["wing"], bone_arm)

        # Six tapered primaries. Each is a long thin prism from the web to the tip.
        for i, p in enumerate(primaries):
            x0, y0 = p["xw"], 0.5 * (p["y"] + p["yw_t"])
            x1, y1 = p["x"], p["y"]
            # width of the feather at the web and at the tip
            w0, w1 = 0.028, 0.011
            # direction in XY
            d = Vector((x1 - x0, y1 - y0, 0))
            if d.length < 1e-6:
                continue
            dn = d.normalized()
            side = Vector((-dn.y, dn.x, 0))
            z0 = lift(x0, y0).z
            z1 = lift(x1, y1).z
            # four-point outline of the feather (quad in the wing plane), then prism
            c0 = Vector((sign * x0, y0, z0))
            c1 = Vector((sign * x1, y1, z1))
            s0 = side * w0
            s1 = side * w1
            if sign < 0:
                s0, s1 = -s0, -s1
            outline = [c0 + s0, c1 + s1, c1 - s1, c0 - s0]
            add_prism(md, outline, (0, 0, 1), max(0.006, _thickness(x1) * 0.7), C["wing"], bone_hand)
        return

    add_one(+1, "Wing.R.Fore", "Wing.R.Hand")
    add_one(-1, "Wing.L.Fore", "Wing.L.Hand")
    return md


# ---------------------------------------------------------------------------
# Tail fan (wedge of rectrices)
# ---------------------------------------------------------------------------

def build_tail():
    md = MeshData()
    # One solid wedge so the side silhouette has real thickness, then shallow
    # grooves as slightly inset rectrices (no gaps).
    base_y = Y_RUMP - 0.02
    tip_y = Y_TAIL
    outline = [
        Vector((-0.055, base_y, 0.018)),
        Vector(( 0.055, base_y, 0.018)),
        Vector(( 0.165, tip_y, 0.013)),
        Vector((-0.165, tip_y, 0.013)),
    ]
    add_prism(md, outline, (0, 0, 1), 0.052, C["tail"], "Tail")
    n = 8
    for i in range(1, n):
        tt = i / n
        x0 = -0.055 + 0.110 * tt
        x1 = -0.165 + 0.330 * tt
        add_cyl(md, Vector((x0, base_y, 0.044)), Vector((x1, tip_y, 0.038)),
                0.0015, 0.0012, C["head"], "Tail", segs=3, cap=True)
    return md

def build_legs():
    md = MeshData()
    # Soar: tarsi stream back under the tail base
    for sign, bone_th, bone_sh, bone_ft in (
        (+1, "Leg.R.Thigh", "Leg.R.Shin", "Leg.R.Foot"),
        (-1, "Leg.L.Thigh", "Leg.L.Shin", "Leg.L.Foot"),
    ):
        hip = Vector((sign * 0.04, -0.04, -0.04))
        knee = Vector((sign * 0.045, -0.09, -0.09))
        ankle = Vector((sign * 0.04, -0.13, -0.125))
        add_cyl(md, hip, knee, 0.018, 0.014, C["body"], bone_th, segs=6)
        add_cyl(md, knee, ankle, 0.012, 0.010, C["feet"], bone_sh, segs=6)
        # toes: 3 forward (toward -Y in soar, actually slightly aft), 1 hallux
        # In soar they trail. In perch they'll be posed.
        fwd = Vector((0, -0.045, -0.008))
        for k, off in enumerate(((-0.012, 0, 0), (0, 0, 0), (0.012, 0, 0))):
            tip = ankle + fwd + Vector((sign * off[0], 0, off[2]))
            add_cyl(md, ankle, tip, 0.005, 0.0035, C["feet"], bone_ft, segs=4, cap=True)
            # talon
            talon = tip + Vector((0, -0.012, -0.008))
            add_cyl(md, tip, talon, 0.0025, 0.001, C["talon"], bone_ft, segs=3, cap=True)
        hallux = ankle + Vector((0, 0.028, -0.006))
        add_cyl(md, ankle, hallux, 0.0045, 0.003, C["feet"], bone_ft, segs=4, cap=True)
        add_cyl(md, hallux, hallux + Vector((0, 0.010, -0.007)), 0.002, 0.001, C["talon"], bone_ft, segs=3, cap=True)
    return md


def build_eyes():
    md = MeshData()
    # Under the brow, slightly forward-facing
    for sign in (+1, -1):
        center = Vector((sign * 0.038, Y_NAPE + 0.045, 0.070))
        normal = Vector((sign * 0.35, 0.85, 0.15)).normalized()
        add_eye(md, center, normal, 0.011, C["iris"], C["pupil"], "Head", pupil_ratio=0.45)
    return md


# ---------------------------------------------------------------------------
# Armature
# ---------------------------------------------------------------------------

def build_armature():
    hum, ulna, hand = 0.28, 0.32, 0.40  # sheet, already sums to a 2.20 span with body
    # Place the shoulder just outside the body at chest
    sh_x, sh_y, sh_z = 0.11, 0.10, 0.03
    def wing_chain(tag, sign):
        sh = Vector((sign * sh_x, sh_y, sh_z))
        el = sh + Vector((sign * hum, 0.04, 0.01))
        wr = el + Vector((sign * ulna, 0.02, 0.005))
        tip = wr + Vector((sign * hand, -0.08, 0.0))
        return [
            BoneSpec(f"Wing.{tag}.Shoulder", (sign * 0.05, sh_y, 0.02), tuple(sh), "Body"),
            BoneSpec(f"Wing.{tag}.Upper", tuple(sh), tuple(el), f"Wing.{tag}.Shoulder"),
            BoneSpec(f"Wing.{tag}.Fore", tuple(el), tuple(wr), f"Wing.{tag}.Upper"),
            BoneSpec(f"Wing.{tag}.Hand", tuple(wr), tuple(tip), f"Wing.{tag}.Fore"),
        ]
    bones = [
        BoneSpec("Root", (0, 0, 0), (0, 0, 0.08), None),
        BoneSpec("Body", (0, Y_RUMP, 0.0), (0, Y_CHEST, 0.02), "Root"),
        BoneSpec("Neck", (0, Y_CHEST, 0.02), (0, Y_NAPE, 0.04), "Body"),
        BoneSpec("Head", (0, Y_NAPE, 0.04), (0, Y_CERE, 0.05), "Neck"),
        BoneSpec("Beak", (0, Y_CERE, 0.02), (0, Y_BILL, 0.00), "Head"),
        BoneSpec("Tail", (0, Y_RUMP, 0.02), (0, Y_TAIL, 0.02), "Body"),
    ]
    bones += wing_chain("L", -1)
    bones += wing_chain("R", +1)
    # Legs
    for tag, sign in (("L", -1), ("R", +1)):
        hip = (sign * 0.04, -0.04, -0.04)
        knee = (sign * 0.045, -0.09, -0.09)
        ankle = (sign * 0.04, -0.13, -0.125)
        toe = (sign * 0.04, -0.175, -0.133)
        bones += [
            BoneSpec(f"Leg.{tag}.Thigh", hip, knee, "Body"),
            BoneSpec(f"Leg.{tag}.Shin", knee, ankle, f"Leg.{tag}.Thigh"),
            BoneSpec(f"Leg.{tag}.Foot", ankle, toe, f"Leg.{tag}.Shin"),
        ]
    return make_armature("bald_eagle_v2", bones)


# ---------------------------------------------------------------------------
# Colour the skinned body by position (hood, tail root, etc.)
# ---------------------------------------------------------------------------

def paint_body(obj):
    mesh = obj.data
    # replace any existing colour
    for attr in list(mesh.color_attributes):
        mesh.color_attributes.remove(attr)
    attr = mesh.color_attributes.new(name="Color", type="FLOAT_COLOR", domain="POINT")
    for i, v in enumerate(mesh.vertices):
        y, z = v.co.y, v.co.z
        # hood: white from the nape forward, including the crown
        if y >= Y_NAPE - 0.01:
            col = C["head"]
        elif y <= Y_RUMP - 0.02 and abs(v.co.x) < 0.18:
            col = C["tail"]  # shouldn't really be on the body
        else:
            col = C["body"]
        attr.data[i].color = (*col, 1.0)
    mesh.color_attributes.active_color = attr
    for p in mesh.polygons:
        p.use_smooth = False


def join_objects(objects, name):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objects:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.object.join()
    obj = bpy.context.active_object
    obj.name = name
    # merge close verts
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.remove_doubles(threshold=0.0015)
    bpy.ops.object.mode_set(mode="OBJECT")
    for p in obj.data.polygons:
        p.use_smooth = False
    return obj


def decimate(obj, ratio=None, target=None):
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    if target:
        tris = sum(len(p.vertices) - 2 for p in obj.data.polygons)
        if tris <= target:
            return tris
        ratio = max(0.25, min(0.95, target / max(1, tris)))
    mod = obj.modifiers.new("dec", "DECIMATE")
    mod.ratio = ratio
    bpy.ops.object.modifier_apply(modifier="dec")
    for p in obj.data.polygons:
        p.use_smooth = False
    return sum(len(p.vertices) - 2 for p in obj.data.polygons)


def tri_count(obj):
    return sum(len(p.vertices) - 2 for p in obj.data.polygons)


def measured(obj):
    xs = [v.co.x for v in obj.data.vertices]
    ys = [v.co.y for v in obj.data.vertices]
    zs = [v.co.z for v in obj.data.vertices]
    return {
        "span": max(xs) - min(xs),
        "length": max(ys) - min(ys),
        "height": max(zs) - min(zs),
        "min": [min(xs), min(ys), min(zs)],
        "max": [max(xs), max(ys), max(zs)],
        "tris": tri_count(obj),
    }


# ---------------------------------------------------------------------------
# Poses
# ---------------------------------------------------------------------------

def _pb(arm, name):
    return arm.pose.bones.get(name)


def reset_pose(arm):
    for pb in arm.pose.bones:
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (0, 0, 0)
        pb.location = (0, 0, 0)


def pose_perch(arm):
    """Fold the wings, pitch the body up, drop the feet — QA perch."""
    reset_pose(arm)
    def rot(name, e):
        pb = _pb(arm, name)
        if not pb:
            return
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = Euler(e)
    # Body pitches up ~40° (tail down, chest up) and a slight settle
    rot("Body", (math.radians(38), 0, 0))
    rot("Neck", (math.radians(-8), 0, 0))
    rot("Head", (math.radians(-18), 0, 0))  # keep the bill roughly level
    rot("Tail", (math.radians(20), 0, 0))
    # Fold wings back along the body (local Z / X, matching pass-4 fold idea)
    # Wings extend along ±X; a Z-rotation folds them aft toward -Y.
    for tag, sign in (("L", -1), ("R", +1)):
        rot(f"Wing.{tag}.Shoulder", (math.radians(10), math.radians(sign * -8), math.radians(sign * 70)))
        rot(f"Wing.{tag}.Upper", (math.radians(8), 0, math.radians(sign * 55)))
        rot(f"Wing.{tag}.Fore", (math.radians(-12), 0, math.radians(sign * -95)))
        rot(f"Wing.{tag}.Hand", (math.radians(6), 0, math.radians(sign * -25)))
    # Legs down toward z=0
    for tag in ("L", "R"):
        rot(f"Leg.{tag}.Thigh", (math.radians(-70), 0, 0))
        rot(f"Leg.{tag}.Shin", (math.radians(35), 0, 0))
        rot(f"Leg.{tag}.Foot", (math.radians(20), 0, 0))
    bpy.context.view_layer.update()


def pose_soar(arm):
    reset_pose(arm)
    bpy.context.view_layer.update()


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

def _setup_beauty_world(scene):
    scene.render.engine = "BLENDER_EEVEE"
    ee = scene.eevee
    if hasattr(ee, "taa_render_samples"):
        ee.taa_render_samples = 24
    if hasattr(ee, "use_shadows"):
        ee.use_shadows = True
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    world = scene.world or bpy.data.worlds.new("w")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (0.87, 0.94, 1.0, 1.0)
    bg.inputs["Strength"].default_value = 0.70
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])
    # lights
    for o in list(bpy.data.objects):
        if o.name.startswith("game_"):
            bpy.data.objects.remove(o, do_unlink=True)
    sun_dir = Vector((300, 200, 500)).normalized()
    sun = bpy.data.lights.new("game_sun", "SUN")
    sun.energy = 4.5
    sun.color = (1.0, 0.945, 0.863)
    if hasattr(sun, "angle"):
        sun.angle = math.radians(2.2)
    so = bpy.data.objects.new("game_sun", sun)
    so.location = sun_dir * 40
    so.rotation_euler = (-sun_dir).to_track_quat("-Z", "Y").to_euler()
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
    # pale ground
    if "game_ground" not in bpy.data.objects:
        bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, -1.8))
        ground = bpy.context.active_object
        ground.name = "game_ground"
        mat = bpy.data.materials.new("ground")
        mat.use_nodes = True
        nt = mat.node_tree
        bsdf = nt.nodes.get("Principled BSDF") or nt.nodes.new("ShaderNodeBsdfPrincipled")
        bsdf.inputs["Base Color"].default_value = (0.82, 0.84, 0.78, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.95
        ground.data.materials.append(mat)


def _eval_bbox(obj):
    deps = bpy.context.evaluated_depsgraph_get()
    ev = obj.evaluated_get(deps)
    xs, ys, zs = [], [], []
    mesh = ev.to_mesh()
    mw = ev.matrix_world
    for v in mesh.vertices:
        p = mw @ v.co
        xs.append(p.x); ys.append(p.y); zs.append(p.z)
    ev.to_mesh_clear()
    return Vector((min(xs), min(ys), min(zs))), Vector((max(xs), max(ys), max(zs)))


def render_beauty(obj, arm, path, view, pose="soar", res=900):
    scene = bpy.context.scene
    _setup_beauty_world(scene)
    scene.render.resolution_x = res
    scene.render.resolution_y = res
    if pose == "perch":
        pose_perch(arm)
    else:
        pose_soar(arm)
    mn, mx = _eval_bbox(obj)
    centre = 0.5 * (mn + mx)
    size = mx - mn
    if view == "side":
        extent = max(size.y, size.z, 0.2)
    elif view == "front":
        extent = max(size.x, size.z, 0.2)
    elif view == "top":
        extent = max(size.x, size.y, 0.2)
    else:
        extent = max(size.x, size.y, size.z, 0.2) * 0.88
    cam_data = bpy.data.cameras.new("beauty")
    cam = bpy.data.objects.new("beauty", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam_data.lens = 50
    cam_data.sensor_width = 36
    cam_data.clip_start = 0.02
    cam_data.clip_end = 80
    dist = (extent * 0.62) / math.tan(math.radians(19.8))
    def look_at(loc, target):
        cam.location = loc
        forward = (target - loc).normalized()
        right = forward.cross(Vector((0, 0, 1)))
        if right.length < 1e-6:
            cam.rotation_euler = (0, 0, 0) if loc.z > target.z else (math.pi, 0, 0)
            return
        right.normalize()
        up = right.cross(forward).normalized()
        rot = Matrix((right, up, -forward)).transposed()
        cam.rotation_euler = rot.to_euler()
    if view == "threequarter":
        look_at(centre + Vector((dist * 0.62, -dist * 0.80, dist * 0.40)), centre)
    elif view == "side":
        cam.location = (centre.x + dist, centre.y, centre.z)
        cam.rotation_euler = (math.pi / 2, 0, math.pi / 2)
    elif view == "front":
        cam.location = (centre.x, centre.y + dist, centre.z)
        cam.rotation_euler = (math.pi / 2, 0, math.pi)
    elif view == "top":
        cam.location = (centre.x, centre.y, centre.z + dist)
        cam.rotation_euler = (0, 0, 0)
    else:
        look_at(centre + Vector((dist * 0.7, -dist * 0.8, dist * 0.4)), centre)
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    # cleanup cam
    bpy.data.objects.remove(cam, do_unlink=True)
    bpy.data.cameras.remove(cam_data)
    return path


def render_silhouette(obj, arm, rec, plane, pose, path):
    """Ortho silhouette at the same scale as a construction outline."""
    scene = bpy.context.scene
    if pose == "perch":
        pose_perch(arm)
    else:
        pose_soar(arm)
    # emission white, black world, no lights
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "BW"
    world = scene.world or bpy.data.worlds.new("sil_w")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = (0, 0, 0, 1)
    bg.inputs["Strength"].default_value = 0.0
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])
    # hide ground / lights / anything that isn't this mesh
    for o in scene.objects:
        if o.type == "LIGHT" or o.name.startswith("game_") or (o.type == "MESH" and o.name != obj.name):
            o.hide_render = True
    # emission override
    mat = bpy.data.materials.new("sil_emit")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    emit = nt.nodes.new("ShaderNodeEmission")
    emit.inputs["Color"].default_value = (1, 1, 1, 1)
    emit.inputs["Strength"].default_value = 8.0
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(emit.outputs[0], out.inputs["Surface"])
    # stash and replace materials
    saved = list(obj.data.materials)
    obj.data.materials.clear()
    obj.data.materials.append(mat)

    mn, mx = rec["world_min"], rec["world_max"]
    w, h = rec["img_size"]
    scene.render.resolution_x = int(w)
    scene.render.resolution_y = int(h)
    scene.render.resolution_percentage = 100
    cx, cy = 0.5 * (mn[0] + mx[0]), 0.5 * (mn[1] + mx[1])
    width = mx[0] - mn[0]

    cam_data = bpy.data.cameras.new("sil")
    cam_data.type = "ORTHO"
    cam_data.sensor_fit = "HORIZONTAL"
    cam_data.ortho_scale = width
    cam_data.clip_start = 0.01
    cam_data.clip_end = 40
    cam = bpy.data.objects.new("sil", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    if plane == "XY":  # top: x horizontal, y vertical (image up = +Y)
        cam.location = (cx, cy, 8.0)
        cam.rotation_euler = (0, 0, 0)
    elif plane == "YZ":  # side: y horizontal, z vertical; look from +X
        cam.location = (8.0, cx, cy)
        cam.rotation_euler = (math.pi / 2, 0, math.pi / 2)
    elif plane == "XZ":  # front: x horizontal, z vertical; look from +Y
        cam.location = (cx, 8.0, cy)
        cam.rotation_euler = (math.pi / 2, 0, math.pi)
    else:
        raise ValueError(plane)

    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)

    bpy.data.objects.remove(cam, do_unlink=True)
    bpy.data.cameras.remove(cam_data)
    obj.data.materials.clear()
    for m in saved:
        obj.data.materials.append(m)
    bpy.data.materials.remove(mat)
    for o in scene.objects:
        if o.name.startswith("game_"):
            o.hide_render = False
    return path


def export_glb(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.object.select_all(action="DESELECT")
    for obj in bpy.context.scene.objects:
        if obj.type in {"ARMATURE", "MESH"} and not obj.name.startswith("game_"):
            obj.select_set(True)
    bpy.ops.export_scene.gltf(
        filepath=str(path),
        export_format="GLB",
        use_selection=True,
        export_vertex_color="MATERIAL",
        export_materials="EXPORT",
        export_skins=True,
        export_yup=True,
        export_apply=True,
        export_texcoords=False,
        export_normals=True,
        export_animations=False,
        export_cameras=False,
        export_lights=False,
        export_extras=True,
    )
    return path.stat().st_size


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    QA.mkdir(parents=True, exist_ok=True)
    outlines = load_outlines()
    clear_scene()

    md = MeshData()
    md.merge(build_loft_body(outlines))
    md.merge(build_beak())
    md.merge(build_wings())
    md.merge(build_tail())
    md.merge(build_legs())
    md.merge(build_eyes())
    obj = to_blender_mesh("bald_eagle_v2", md)
    mat = make_flat_material("eagle_v2_flat")
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)

    # Target 1.5–3k tris. Skin+subdiv can be heavy; decimate toward ~2400.
    before = tri_count(obj)
    after = decimate(obj, target=2400)
    print(f"TRIS before={before} after={after}")

    arm = build_armature()
    bind_mesh(obj, arm, mat=mat)

    meas = measured(obj)
    print(f"MEASURED span={meas['span']:.3f} length={meas['length']:.3f} "
          f"height={meas['height']:.3f} tris={meas['tris']}")

    # Export bind pose (soar)
    pose_soar(arm)
    size = export_glb(GLB_PATH)
    print(f"WROTE {GLB_PATH} ({size} bytes)")

    # Silhouettes for IoU
    sil = {}
    for key, pose in (("top_soar", "soar"), ("side_soar", "soar"),
                      ("side_perch", "perch"), ("front_perch", "perch")):
        rec = outlines["outlines"][key]
        path = QA / f"sil_{key}.png"
        render_silhouette(obj, arm, rec, rec["plane"], pose, path)
        sil[key] = str(path)
        print("SIL", key, path)

    # Beauty shots of the NEW eagle
    shots = {}
    for view, pose in (("threequarter", "soar"), ("top", "soar"),
                       ("side", "soar"), ("side", "perch"),
                       ("front", "perch"), ("threequarter", "perch")):
        path = QA / f"new_{pose}_{view}.png"
        render_beauty(obj, arm, path, view, pose, res=900)
        shots[f"{pose}_{view}"] = str(path)
        print("SHOT", path)

    # A binocular-ish crop: soaring eagle at ~80 m, 8x (equiv. 10 m, 70° HFOV)
    # We fake it with a tighter framing at a longer distance.
    pose_soar(arm)
    path = QA / "new_binoc_soar.png"
    scene = bpy.context.scene
    _setup_beauty_world(scene)
    scene.render.resolution_x = 900
    scene.render.resolution_y = 900
    cam_data = bpy.data.cameras.new("binoc")
    # 70° HFOV at 8x is ~8.75° HFOV. sensor 36 mm, lens = 36/(2*tan(4.375°))
    cam_data.lens = 36.0 / (2.0 * math.tan(math.radians(8.75) / 2.0))
    cam_data.sensor_width = 36
    cam = bpy.data.objects.new("binoc", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    # place 80 m in front, slightly below, looking up a little
    cam.location = (0.0, -80.0, 0.3)
    cam.rotation_euler = (math.pi / 2, 0, 0)
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    print("SHOT", path)
    shots["binoc_soar"] = str(path)

    meta = {
        "id": "bald_eagle_v2",
        "glb": str(GLB_PATH),
        "glbBytes": size,
        "tris": after,
        "trisBeforeDecimate": before,
        "measured": meas,
        "targets": {"length": LENGTH, "wingspan": SPAN},
        "silhouettes": sil,
        "shots": shots,
        "lengthError": (meas["length"] - LENGTH) / LENGTH,
        "spanError": (meas["span"] - SPAN) / SPAN,
    }
    (QA / "meta.json").write_text(json.dumps(meta, indent=2, default=str))
    print("META", json.dumps({k: meta[k] for k in ("tris", "measured", "lengthError", "spanError")}))
    print("EAGLE_V2_DONE")


if __name__ == "__main__":
    main()
