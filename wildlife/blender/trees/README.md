# Tree colour tooling (v1.31.8)

`recolor_tree_glbs.py SRC DST` rewrites the vertex colours of `{conifer,conifer2,birch,snag}_lod0..4.glb`: one flat bark colour per species
(trunk and branches identical), leaf colours untouched, mixed bark / leaf triangles split so no gradient streaks run across leaves,
lower-trunk vertex normals made radial. Geometry and triangle counts are unchanged.

`render_tree_atlas.py` (run with `blender -b -P render_tree_atlas.py -- GLB_DIR WORK_DIR --normals`) renders the 17 views per species of the
impostor atlas from lod0, and `pack_tree_atlas.py WORK_DIR alb.png n.png` packs the tiles into the 16-column atlas. Both reuse the older
pipeline helpers (`process_conifer_lods.py`, `process_forest_lods.py`, `rebuild_impostors.py`, `pack_atlas.py`) that live outside the repo
in `qa-wild1/treelod/work/`; the atlas shipped in `wildlife/glb/` is the bottom 5 rows (1280 px) of that 4096 x 2048 render.

## Birch (v1.31.25) — procedural, `gen_birch.py`
`python3 gen_birch.py OUTDIR` writes `birch_lod0..4.glb` (1504/798/453/249/127 tris): cream bark trunk with dark ring marks,
branches in the same bark colour, flat-shaded green leaf clumps (4 greens). All closed volumes (no flat cards, no sub-pixel stems).
Then re-render only the birch cells of the impostor atlas (render_tree_atlas.py, `ONLY=birch`) and repack; keep 4096x1280.

**v1.31.29:** all five LODs are built from the same 12-clump canopy (`design()`), merged/simplified per LOD; the impostor foliage is trimmed x0.92 so it matches the meshes in the engine's lighting (`ONLY=birch` re-render, then scale green-dominant pixels). Per-tree LOD distance jitter lives in `tree3d.js` (`jitF`).
