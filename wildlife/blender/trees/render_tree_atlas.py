import sys, json
from pathlib import Path
import bpy
sys.path.insert(0, "/workspace/qa-wild1/treelod/work")
import process_conifer_lods as P
import process_forest_lods as F
import rebuild_impostors as R
GLB = Path(sys.argv[sys.argv.index('--')+1])
WORKD = Path(sys.argv[sys.argv.index('--')+2]); WORKD.mkdir(parents=True, exist_ok=True)
META = json.loads((GLB / "forest_impostor_meta.json").read_text())
R.WORK = WORKD
views = F.view_list()
radius = float(META["global_radius"])
man = {"cell": 256, "n_yaw": 8, "elevs": [8.0, 45.0], "has_top": True, "n_views": len(views), "views": views,
       "species_order": R.SPECIES, "tiles": {}, "tiles_n": {}}
for sid in R.SPECIES:
    P.reset()
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(GLB / f"{sid}_lod0.glb"))
    obj = next(o for o in bpy.data.objects if o not in before and o.type == "MESH")
    obj.name = f"{sid}_lod0"
    P.force_flat(obj)
    F.hook_color_attr(obj)
    frame = {"center_z": META["species"][sid]["center_y"], "radius": radius}
    P.assign_mat(obj, R.albedo_mat(obj, f"{sid}_alb"))
    man["tiles"][sid] = R.render_views(obj, sid, "alb", frame, views, 256)
    if '--normals' in sys.argv:
        P.assign_mat(obj, R.normal_mat(f"{sid}_nrm"))
        man["tiles_n"][sid] = R.render_views(obj, sid, "nrm", frame, views, 256)
    print("done", sid, flush=True)
(WORKD / "tiles.json").write_text(json.dumps(man))
print("ATLAS_TILES_DONE")
