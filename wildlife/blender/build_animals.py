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


def render_views(spec, meta, out_dir: Path, res=900):
    scene = bpy.context.scene
    _setup_world(scene)
    scene.render.resolution_x = res
    scene.render.resolution_y = res
    # camera
    cam_data = bpy.data.cameras.new("shot")
    cam = bpy.data.objects.new("shot", cam_data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    # hide LOD for beauty shots
    for obj in scene.objects:
        if obj.type == 'MESH' and obj.name.endswith('_LOD'):
            obj.hide_render = True
            obj.hide_viewport = True
    views = ('threequarter', 'side', 'front', 'top')
    written = []
    for view in views:
        _frame_camera(cam, meta['bboxMin'], meta['bboxMax'], view)
        path = out_dir / f"{spec['id']}_{view}.png"
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True)
        written.append(str(path))
    # silhouette: same side view, but we'll also save a workbench 'silhouette' by
    # rendering the side PNG; the compositor draws a true sil from the alpha.
    return written


def main():
    data = load_spec()
    GLB_DIR.mkdir(parents=True, exist_ok=True)
    SHOT_DIR.mkdir(parents=True, exist_ok=True)
    all_meta = {'blender': bpy.app.version_string, 'species': {}}
    for sid, builder in BUILDERS.items():
        spec = data['species'][sid]
        print(f"=== BUILD {sid} ===")
        meta, arm, mesh_obj = build_one(spec, with_lod=True)
        print(f"  tris={meta['triCount']} lod={meta.get('lodTriCount')} "
              f"bbox={meta['measuredBBox']} glb={meta['glbBytes']}B")
        print(f"  accuracy={meta.get('accuracy')}")
        shots = render_views(spec, meta, SHOT_DIR)
        meta['shots'] = shots
        all_meta['species'][sid] = meta
        # keep the file on disk; next build_one clears the scene
    META_PATH.write_text(json.dumps(all_meta, indent=2))
    print("WROTE", META_PATH)
    print("DONE")


if __name__ == '__main__':
    main()
