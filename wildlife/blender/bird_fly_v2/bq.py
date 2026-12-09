"""bird QA render helpers: orbit camera (az, el) around a mesh, albedo only, flat lit."""
from pathlib import Path
import sys, math
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
from mathutils import Vector
import anim_jay as aj

def render(mesh, path, az=35, el=15, res=480, fov_fit=1.0, extra_hide=()):
    """az 0 = looking from the front (bird faces camera, camera at -Y), 90 = from the bird's right (+X?) ..."""
    scene = bpy.context.scene
    aj.setup_beauty(res)
    centre, size = aj.mesh_centre(mesh)
    for o in scene.objects:
        if o.type == 'MESH' and o.name != mesh.name and not o.name.startswith('game_'):
            o.hide_render = True
        elif o.name == mesh.name:
            o.hide_render = False
    old = list(mesh.data.materials)
    slot = aj.albedo_only(mesh)
    mesh.data.materials.clear(); mesh.data.materials.append(slot)
    camd = bpy.data.cameras.new('qa'); camd.lens = 50; camd.sensor_width = 36; camd.clip_start = 0.01; camd.clip_end = 200
    cam = bpy.data.objects.new('qa', camd); scene.collection.objects.link(cam); scene.camera = cam
    ext = max(size.x, size.y, size.z, 0.05) * fov_fit
    dist = (ext * 0.68) / math.tan(math.radians(19.8))
    a, e = math.radians(az), math.radians(el)
    d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e)))
    aj.look_at(cam, centre + d * dist, centre)
    g = bpy.data.objects.get('game_ground')
    if g: g.location.z = centre.z - 0.5 * size.z - 0.01
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    mesh.data.materials.clear()
    for m in old: mesh.data.materials.append(m)
    bpy.data.objects.remove(cam, do_unlink=True); bpy.data.cameras.remove(camd)

def drop_stray():
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and (o.name.lower().startswith('ico') or (aj.tri_count(o) <= 80 and not o.vertex_groups and not o.modifiers)):
            bpy.data.objects.remove(o, do_unlink=True)
