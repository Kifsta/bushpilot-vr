# Tree colour tooling (v1.31.8)

`recolor_tree_glbs.py SRC DST` rewrites the vertex colours of `{conifer,conifer2,birch,snag}_lod0..4.glb`: one flat bark colour per species
(trunk and branches identical), leaf colours untouched, mixed bark / leaf triangles split so no gradient streaks run across leaves,
lower-trunk vertex normals made radial. Geometry and triangle counts are unchanged.

`render_tree_atlas.py` (run with `blender -b -P render_tree_atlas.py -- GLB_DIR WORK_DIR --normals`) renders the 17 views per species of the
impostor atlas from lod0, and `pack_tree_atlas.py WORK_DIR alb.png n.png` packs the tiles into the 16-column atlas. Both reuse the older
pipeline helpers (`process_conifer_lods.py`, `process_forest_lods.py`, `rebuild_impostors.py`, `pack_atlas.py`) that live outside the repo
in `qa-wild1/treelod/work/`; the atlas shipped in `wildlife/glb/` is the bottom 5 rows (1280 px) of that 4096 x 2048 render.
