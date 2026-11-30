#!/usr/bin/env python3
"""Build the wildlife test-batch GLBs, LOD meshes, metadata and turntable renders.

Run (headless):
    blender -b -P wildlife/blender/build_animals.py
or, from this file's directory, with BLENDER pointing at the official binary.
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

# This file is executed inside Blender, so bpy is available.
import bpy
from mathutils import Vector, Euler, Matrix

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent  # wildlife/
REPO = ROOT.parent  # worktree root
SPEC_PATH = ROOT / "species-spec.json"
GLB_DIR = ROOT / "glb"
META_PATH = ROOT / "glb" / "metadata.json"
SHOT_DIR = Path("/workspace/qa-wild1/shots")

sys.path.insert(0, str(HERE))
from meshkit import (  # noqa: E402
    to_blender_mesh, make_flat_material, make_armature, bind_mesh, clear_scene, bbox_of,
)
from animals import BUILDERS, build_lod_from_meta  # noqa: E402


def load_spec():
    return json.loads(SPEC_PATH.read_text())


def export_glb(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Only the armature + its meshes
    bpy.ops.object.select_all(action='DESELECT')
    for obj in bpy.context.scene.objects:
        if obj.type in {'ARMATURE', 'MESH'}:
            obj.select_set(True)
    bpy.ops.export_scene.gltf(
        filepath=str(path),
        export_format='GLB',
        use_selection=True,
        export_vertex_color='MATERIAL',
        export_materials='EXPORT',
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


def build_one(spec, with_lod=True):
    clear_scene()
    sid = spec['id']
    md, bones, meta = BUILDERS[sid](spec)
    mat = make_flat_material(sid + "_flat")
    arm = make_armature(sid, bones)
    mesh_obj = to_blender_mesh(sid, md)
    bind_mesh(mesh_obj, arm, mat)
    lod_meta = None
    if with_lod:
        lod_md, lod_meta = build_lod_from_meta(spec, sid)
        lod_obj = to_blender_mesh(sid + "_LOD", lod_md)
        if lod_obj.data.materials:
            lod_obj.data.materials[0] = mat
        else:
            lod_obj.data.materials.append(mat)
        # parent LOD to armature root so it shares the transform, but do not skin it
        lod_obj.parent = arm
    glb = GLB_DIR / f"{sid}.glb"
    size = export_glb(glb)
    meta['glbBytes'] = size
    meta['glb'] = str(glb.relative_to(REPO))
    meta['bones'] = [b.name for b in bones]
    if lod_meta:
        meta['lodTriCount'] = lod_meta['triCount']
        meta['lodBBox'] = lod_meta['measuredBBox']
    # measured vs target accuracy
    meta['accuracy'] = _accuracy(spec, meta)
    return meta, arm, mesh_obj


def _accuracy(spec, meta):
    out = {}
    def pct(measured, target, key):
        if not target:
            return
        err = (measured - target) / target
        out[key] = {'target': target, 'measured': round(measured, 4), 'relError': round(err, 3)}
    if spec.get('length') and 'measuredLengthY' in meta:
        pct(meta['measuredLengthY'], spec['length'], 'lengthY')
    if spec.get('wingspan') and 'measuredSpanX' in meta:
        pct(meta['measuredSpanX'], spec['wingspan'], 'wingspanX')
    if spec.get('shoulderHeight') and 'measuredHeightZ' in meta:
        # height is from z=0; bbox z may be antlers above the shoulder
        pct(meta['measuredHeightZ'], spec['shoulderHeight'], 'heightZ_includesAntlers')
    if spec.get('noseToRump') and 'measuredLengthY' in meta:
        pct(meta['measuredLengthY'], spec['noseToRump'], 'noseToRumpY')
    if spec.get('length') and spec['id'] == 'sockeye_salmon':
        pct(meta['measuredLengthY'], spec['length'], 'lengthY')
    return out


# ---------------------------------------------------------------------------
# Renders (Workbench, vertex colours, even studio light)
# ---------------------------------------------------------------------------

def _setup_world(scene):
    scene.render.engine = 'BLENDER_WORKBENCH'
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.render.resolution_percentage = 100
    sh = scene.display.shading
    sh.light = 'STUDIO'
    sh.studio_light = 'forest.sl' if 'forest.sl' in dir(sh) else sh.studio_light
    sh.color_type = 'VERTEX'
    sh.show_object_outline = False
    sh.show_shadows = True
    sh.show_cavity = False
    scene.display.render_aa = 'FXAA'
    # pale backdrop via world — transparent is better for compositing
    if scene.world is None:
        scene.world = bpy.data.worlds.new("world")
    scene.world.color = (0.76, 0.80, 0.74)


def _frame_camera(cam, bbox_min, bbox_max, view, margin=1.22):
    """Place an orthographic camera for a named view. View is side/front/top/threequarter."""
    mn = Vector(bbox_min)
    mx = Vector(bbox_max)
    center = (mn + mx) * 0.5
    size = mx - mn
    # For perched birds the feet sit near z=0; keep that in frame.
    if view == 'side':
        # look from +X, so we see the left side, head to the right (+Y)
        dist = 8.0
        cam.location = center + Vector((dist, 0, 0))
        cam.rotation_euler = Euler((math.pi / 2, 0, math.pi / 2), 'XYZ')
        span = max(size.y, size.z)
    elif view == 'side_flip':
        cam.location = center + Vector((-dist if False else -8.0, 0, 0))
        cam.rotation_euler = Euler((math.pi / 2, 0, -math.pi / 2), 'XYZ')
        span = max(size.y, size.z)
    elif view == 'front':
        cam.location = center + Vector((0, 8.0, 0))
        cam.rotation_euler = Euler((math.pi / 2, 0, math.pi), 'XYZ')
        span = max(size.x, size.z)
    elif view == 'top':
        cam.location = center + Vector((0, 0, 8.0))
        cam.rotation_euler = Euler((0, 0, 0), 'XYZ')
        span = max(size.x, size.y)
    else:  # threequarter
        cam.location = center + Vector((1.6, 2.2, 1.15)).normalized() * (max(size) * 3.2 + 1.5)
        # look at center
        direction = center - cam.location
        # track -Z to target
        rot_quat = direction.to_track_quat('-Z', 'Y')
        cam.rotation_euler = rot_quat.to_euler()
        span = max(size) * 0.85
    cam.data.type = 'ORTHO'
    cam.data.ortho_scale = max(span * margin, 0.05)
    cam.data.clip_start = 0.01
    cam.data.clip_end = 80.0



def _reset_pose(arm):
    for pb in arm.pose.bones:
        pb.rotation_mode = 'XYZ'
        pb.rotation_euler = (0, 0, 0)
        pb.location = (0, 0, 0)
        pb.scale = (1, 1, 1)
    arm.location = (0, 0, 0)
    arm.rotation_euler = (0, 0, 0)
    bpy.context.view_layer.update()


def _set_euler(arm, name, xyz, mode='XYZ'):
    pb = arm.pose.bones.get(name)
    if not pb:
        return
    pb.rotation_mode = mode
    pb.rotation_euler = Euler(xyz, mode)


def _evaluated_bbox(mesh_obj):
    deps = bpy.context.evaluated_depsgraph_get()
    ev = mesh_obj.evaluated_get(deps)
    me = ev.to_mesh()
    mw = mesh_obj.matrix_world
    pts = [mw @ v.co for v in me.vertices]
    ev.to_mesh_clear()
    xs, ys, zs = [p.x for p in pts], [p.y for p in pts], [p.z for p in pts]
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))


def _snap_min_z(arm, mesh_obj, target=0.0):
    bpy.context.view_layer.update()
    mn, mx = _evaluated_bbox(mesh_obj)
    arm.location.z += (target - mn[2])
    bpy.context.view_layer.update()


def _fold_wings(arm, style='perch'):
    """Fold both wings back along the body, primaries over the tail.

    Wing bones run outboard along ±X. Local Z is the fold-back axis (a Z-fold:
    humerus back, forearm reversed along the body, hand back over the tail).
    """
    if style == 'perch':
        upper, fore, hand, x_drop = 1.40, 2.50, 2.40, 0.20
        scale = None
    elif style == 'songbird':
        # tighter packet against the flanks. Local X is the same "drop" axis
        # on both sides — multiplying by sign used to lift one wing and drop
        # the other, which is why the chickadee front view was lopsided.
        upper, fore, hand, x_drop = 1.55, 2.85, 2.70, 0.55
        scale = (0.90, 0.70, 0.58)
    else:
        # swimming loon: fold tightly and shrink the packet so it lies along
        # the flank instead of standing up as a sail
        upper, fore, hand, x_drop = 1.45, 2.95, 2.75, 0.85
        scale = (0.20, 0.14, 0.12)
    for side, sign in (('L', 1.0), ('R', -1.0)):
        # X drop is unsigned so both wings tuck down the same way
        _set_euler(arm, f'Wing.{side}.Upper', (x_drop, 0.0, upper * sign))
        _set_euler(arm, f'Wing.{side}.Fore', (0.10, 0.0, fore * sign))
        _set_euler(arm, f'Wing.{side}.Hand', (0.08, 0.0, hand * sign))
        if scale:
            for name in (f'Wing.{side}.Upper', f'Wing.{side}.Fore', f'Wing.{side}.Hand'):
                pb = arm.pose.bones.get(name)
                if pb:
                    pb.scale = scale


def _tuck_legs(arm, amount=0.9):
    for side, sign in (('L', 1.0), ('R', -1.0)):
        # thighs back under the tail for flight
        _set_euler(arm, f'Leg.{side}.Thigh', (-amount, 0.0, 0.0))
        _set_euler(arm, f'Leg.{side}.Shin', (amount * 0.6, 0.0, 0.0))


def apply_qa_pose(arm, mesh_obj, spec, view, kind=None):
    """Natural QA poses. Bind / T-pose is left on the exported GLB.

    `kind` is perch / flight / swim / stand. If omitted it is inferred from the view.
    """
    _reset_pose(arm)
    body = spec.get('bodyType')
    if kind is None:
        if body in ('raptor', 'songbird'):
            kind = 'perch' if view in ('side', 'front') else 'flight'
        elif body == 'waterfowl':
            kind = 'swim' if view in ('side', 'front', 'threequarter') else 'flight'
        else:
            kind = 'stand'
    if body in ('raptor', 'songbird'):
        if kind == 'perch':
            # perched: raptors quite upright, songbirds a modest lean
            pitch = 0.95 if body == 'raptor' else 0.22
            _set_euler(arm, 'Body', (pitch, 0.0, 0.0))
            _set_euler(arm, 'Neck', (-0.50 if body == 'raptor' else -0.08, 0.0, 0.0))
            _set_euler(arm, 'Head', (-0.28 if body == 'raptor' else -0.06, 0.0, 0.0))
            _fold_wings(arm, 'songbird' if body == 'songbird' else 'perch')
            # modest droop only — the fan itself already has chord
            _set_euler(arm, 'Tail', (0.18 if body == 'raptor' else 0.10, 0.0, 0.0))
            bpy.context.view_layer.update()
            _snap_min_z(arm, mesh_obj, 0.0)
        else:
            # flight: wings out, slight dihedral, a little nose-up
            _set_euler(arm, 'Body', (0.12, 0.0, 0.0))
            for side, sign in (('L', 1.0), ('R', -1.0)):
                _set_euler(arm, f'Wing.{side}.Upper', (0.0, 0.0, 0.12 * sign))
                _set_euler(arm, f'Wing.{side}.Fore', (0.0, 0.0, 0.06 * sign))
            if body == 'raptor':
                _tuck_legs(arm, 0.85)
            # songbird legs stay in rest: they are already short and under the body.
            # Posing them previously flung the feet off as detached fragments
            # because the hip bones did not match the mesh.
            bpy.context.view_layer.update()
    elif body == 'waterfowl':
        if kind == 'swim':
            _fold_wings(arm, 'swim')
            _set_euler(arm, 'Tail', (0.10, 0.0, 0.0))
            bpy.context.view_layer.update()
        else:
            # top: flight, to show the wingspan
            for side, sign in (('L', 1.0), ('R', -1.0)):
                _set_euler(arm, f'Wing.{side}.Upper', (0.0, 0.0, 0.08 * sign))
            _tuck_legs(arm, 0.5)
            bpy.context.view_layer.update()
    # fish and moose stay in their modelled stand / swim pose
    bpy.context.view_layer.update()


def render_views(spec, meta, arm, mesh_obj, out_dir: Path, res=900):
    scene = bpy.context.scene
    _setup_world(scene)
    scene.render.resolution_x = res
    scene.render.resolution_y = res
    cam_data = bpy.data.cameras.new("shot")
    cam = bpy.data.objects.new("shot", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    arm.hide_render = True
    for obj in scene.objects:
        if obj.type == 'MESH' and obj.name.endswith('_LOD'):
            obj.hide_render = True
            obj.hide_viewport = True
    views = ('threequarter', 'side', 'front', 'top')
    written = []
    for view in views:
        apply_qa_pose(arm, mesh_obj, spec, view)
        mn, mx = _evaluated_bbox(mesh_obj)
        _frame_camera(cam, mn, mx, view)
        path = out_dir / f"{spec['id']}_{view}.png"
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        written.append(str(path))
    _reset_pose(arm)
    return written



# Typical in-game viewing distances (metres) and the pose Neil is most likely to see
GAME_DISTS = {
    'bald_eagle': [('flight', 15), ('flight', 60)],
    'common_loon': [('swim', 15), ('swim', 60)],
    'black_capped_chickadee': [('perch', 15), ('perch', 60)],
    'sockeye_salmon': [('swim', 5)],
    'moose': [('stand', 50), ('stand', 200)],
}


def _make_simple_material(name, color, *, alpha=1.0, roughness=0.85):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    bsdf.inputs['Base Color'].default_value = (*color, 1.0)
    bsdf.inputs['Roughness'].default_value = roughness
    if alpha < 1.0:
        bsdf.inputs['Alpha'].default_value = alpha
        mat.blend_method = 'BLEND'
        if hasattr(mat, 'shadow_method'):
            mat.shadow_method = 'NONE'
        if 'Transmission Weight' in bsdf.inputs:
            bsdf.inputs['Transmission Weight'].default_value = 0.55
        elif 'Transmission' in bsdf.inputs:
            bsdf.inputs['Transmission'].default_value = 0.55
    nt.links.new(bsdf.outputs[0], out.inputs['Surface'])
    return mat


def _setup_game_world(scene, mode='ground'):
    """Game-like lighting: hemisphere fill + a warm directional sun, matching
    the game's default hemi (0xdfefff / 0x56603a, 1.2) and sun (0xfff1dc, 2.0).
    """
    scene.render.engine = 'BLENDER_EEVEE'
    ee = scene.eevee
    if hasattr(ee, 'taa_render_samples'):
        ee.taa_render_samples = 24
    if hasattr(ee, 'use_shadows'):
        ee.use_shadows = True
    scene.render.film_transparent = False
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGBA'
    scene.render.resolution_percentage = 100

    world = scene.world or bpy.data.worlds.new("game_world")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    bg = nt.nodes.new('ShaderNodeBackground')
    # sky fill, close to the game's hemi sky colour
    bg.inputs['Color'].default_value = (0.87, 0.94, 1.0, 1.0)
    bg.inputs['Strength'].default_value = 0.70
    out = nt.nodes.new('ShaderNodeOutputWorld')
    nt.links.new(bg.outputs['Background'], out.inputs['Surface'])

    def add_light(name, typ, loc, rot, **kw):
        data = bpy.data.lights.new(name, typ)
        for k, v in kw.items():
            setattr(data, k, v)
        obj = bpy.data.objects.new(name, data)
        obj.location = loc
        obj.rotation_euler = rot
        scene.collection.objects.link(obj)
        return obj, data

    # Game sun.position is (300, 500, 200) in Y-up; Blender is Z-up.
    sun_dir = Vector((300, 200, 500)).normalized()
    sun_obj, sun = add_light(
        'game_sun', 'SUN', sun_dir * 40,
        (-sun_dir).to_track_quat('-Z', 'Y').to_euler(),
        energy=4.5, color=(1.0, 0.945, 0.863),
    )
    if hasattr(sun, 'angle'):
        sun.angle = math.radians(2.2)
    if hasattr(sun, 'use_shadow'):
        sun.use_shadow = True

    # Ground bounce, the game's hemi ground colour
    add_light(
        'game_bounce', 'AREA', (0, 0, -4), (math.pi, 0, 0),
        energy=250, color=(0.337, 0.376, 0.227),
    )
    bounce = bpy.data.objects.get('game_bounce')
    if bounce and bounce.data and hasattr(bounce.data, 'size'):
        bounce.data.size = 60

    # Ground or water
    bpy.ops.mesh.primitive_plane_add(size=8000, location=(0, 0, -0.01 if mode != 'water' else 0.0))
    plane = bpy.context.active_object
    plane.name = 'game_ground'
    if mode == 'water':
        plane.data.materials.append(_make_simple_material(
            'game_water', (0.12, 0.28, 0.30), alpha=0.45, roughness=0.12))
        # a shallow bed under the water so the fish has context
        bpy.ops.mesh.primitive_plane_add(size=8000, location=(0, 0, -1.4))
        bed = bpy.context.active_object
        bed.name = 'game_bed'
        bed.data.materials.append(_make_simple_material(
            'game_bed', (0.22, 0.20, 0.14), roughness=0.95))
    else:
        plane.data.materials.append(_make_simple_material(
            'game_ground_mat', (0.28, 0.32, 0.20), roughness=0.95))
    return plane


def _frame_game_cam(cam, center, distance, fov_deg=70):
    """Perspective camera at `distance` metres, a slight 3/4 from above — a
    bush-pilot glance, not a studio ortho."""
    off = Vector((0.42, 0.82, 0.30)).normalized() * distance
    cam.location = Vector(center) + off
    direction = Vector(center) - cam.location
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    cam.data.type = 'PERSP'
    cam.data.lens_unit = 'FOV'
    cam.data.sensor_fit = 'HORIZONTAL'
    cam.data.angle = math.radians(fov_deg)
    cam.data.clip_start = max(0.05, distance * 0.01)
    cam.data.clip_end = max(80.0, distance * 8.0)


def render_game_distances(spec, arm, mesh_obj, out_dir: Path, res=900):
    scene = bpy.context.scene
    sid = spec['id']
    shots = GAME_DISTS.get(sid, [])
    if not shots:
        return []
    # water under the loon and the salmon; ground under the rest
    mode = 'water' if sid in ('common_loon', 'sockeye_salmon') else 'ground'
    _setup_game_world(scene, mode)
    if sid == 'black_capped_chickadee':
        # a short log at foot height so the perched bird has somewhere to sit
        bpy.ops.mesh.primitive_cylinder_add(
            radius=0.03, depth=0.55, location=(0, 0, -0.03),
            rotation=(0.0, math.pi / 2, 0.0))
        snag = bpy.context.active_object
        snag.name = 'game_snag'
        snag.data.materials.append(_make_simple_material('game_snag_mat', (0.25, 0.18, 0.10)))

    cam_data = bpy.data.cameras.new("game_cam")
    cam = bpy.data.objects.new("game_cam", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    arm.hide_render = True
    for obj in scene.objects:
        if obj.type == 'MESH' and obj.name.endswith('_LOD'):
            obj.hide_render = True
            obj.hide_viewport = True

    scene.render.resolution_x = res
    scene.render.resolution_y = res
    written = []
    for kind, dist in shots:
        apply_qa_pose(arm, mesh_obj, spec, 'side', kind=kind)
        mn, mx = _evaluated_bbox(mesh_obj)
        center = Vector(((mn[0] + mx[0]) * 0.5, (mn[1] + mx[1]) * 0.5, (mn[2] + mx[2]) * 0.5))
        # lift a flying eagle off the ground; keep perched / standing / swimming near z=0
        if kind == 'flight' and sid == 'bald_eagle':
            arm.location.z += 6.0
            bpy.context.view_layer.update()
            mn, mx = _evaluated_bbox(mesh_obj)
            center = Vector(((mn[0] + mx[0]) * 0.5, (mn[1] + mx[1]) * 0.5, (mn[2] + mx[2]) * 0.5))
        elif sid == 'sockeye_salmon':
            # just under the water surface
            arm.location.z = -0.22
            bpy.context.view_layer.update()
            mn, mx = _evaluated_bbox(mesh_obj)
            center = Vector(((mn[0] + mx[0]) * 0.5, (mn[1] + mx[1]) * 0.5, (mn[2] + mx[2]) * 0.5))
        _frame_game_cam(cam, center, dist, fov_deg=70)
        path = out_dir / f"{sid}_dist_{dist}.png"
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        written.append(str(path))
        print(f"  dist {dist}m ({kind}) -> {path}")
        # reset any extra translation before the next shot
        arm.location = (0, 0, 0)
    _reset_pose(arm)
    # restore workbench defaults for the next animal (build_one clears the scene anyway)
    scene.render.engine = 'BLENDER_WORKBENCH'
    return written


def main():
    data = load_spec()
    GLB_DIR.mkdir(parents=True, exist_ok=True)
    SHOT_DIR.mkdir(parents=True, exist_ok=True)
    only = os.environ.get('WILD_ONLY')
    all_meta = {'blender': bpy.app.version_string, 'species': {}}
    # keep previously written metadata when building a single species
    if only and META_PATH.exists():
        try:
            all_meta = json.loads(META_PATH.read_text())
            all_meta['blender'] = bpy.app.version_string
        except Exception:
            pass
    for sid, builder in BUILDERS.items():
        if only and sid != only:
            continue
        spec = data['species'][sid]
        print(f"=== BUILD {sid} ===")
        meta, arm, mesh_obj = build_one(spec, with_lod=True)
        print(f"  tris={meta['triCount']} lod={meta.get('lodTriCount')} "
              f"bbox={meta['measuredBBox']} glb={meta['glbBytes']}B")
        print(f"  accuracy={meta.get('accuracy')}")
        if meta['triCount'] >= 2000:
            print(f"  WARNING: {sid} is {meta['triCount']} tris, budget is < 2000")
        shots = render_views(spec, meta, arm, mesh_obj, SHOT_DIR)
        dist_shots = render_game_distances(spec, arm, mesh_obj, SHOT_DIR)
        meta['shots'] = shots
        meta['distShots'] = dist_shots
        all_meta['species'][sid] = meta
    META_PATH.write_text(json.dumps(all_meta, indent=2))
    print("WROTE", META_PATH)
    print("DONE")


if __name__ == '__main__':
    main()
