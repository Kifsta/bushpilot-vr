# Wildlife

Test batch of five low-poly, flat-colour, real-world-size animals for Bush Pilot VR, plus the lab and the design for the full 47-species set.

**This branch now also places two test Steller's jays at the home hangar** (a perched idle bird on a post by the entrance, and a flyer circling the base) **and twenty life-size test animals on the north lawn** (hare, great horned owl on a short post, fox, beaver, goose, wolf, mountain goat, brown bear, caribou, sandhill crane; then wolverine, Dall sheep, black bear, trumpeter swan, river otter, Canada lynx, porcupine, mallard, hoary marmot, and a common raven on a short post), all idle and spottable with binoculars, so they can be viewed in the live build via `play-local.bat`. The lab is unchanged. **v1.31.27 spreads the twenty ground animals round the hangar (bearing and distance, 30 to 185 m) and animates them procedurally: idle glances / twitch, graze, wander, and bolt when you approach.** **v1.31.26 adds an osprey and a golden eagle** (Rodin 2.5 generated, owned by Neil; finished in Blender: flat-shaded, life size, rigged, `idle` / `flap` / `glide` clips) that live in their habitat instead of on the lawn: the osprey on a post on the river bank 160 m west of the hangar, the golden eagle on the open rise 360 m south, each swapping its perched model for the flying one to circle the habitat and land again. This is not merged to `main`.

**3D LOD forest:** the live build on this branch draws the sprite-forest placements as 3D LODs + impostors (`wildlife/tree3d.js`, assets in `wildlife/glb/*_lod*.glb` and `forest_impostor*.png`). It matches the 2D ONLY billboard set (including the yellower deciduous card, which reuses the birch with a tint). Meshes and impostors share a brighter, sky-fill lighting path so they don't read darker than the 2D cards in the headset. Trunks are one plain flat bark colour per species and branches use the same colour (v1.31.8); the lower trunk is shaded with radial normals; the impostor atlas is re-rendered from the same colours (4096 x 1280, 5 rows). Trees have a per-placement yaw; impostors stay world-upright under headset roll. Snags use uniform height scale so they keep the original model's slim, flared-base proportions instead of filling the live-tree card. Instanced 3D shrubs replace the 2D bushes (fade 140 / 330 m); ferns, stumps, logs, mossy boulders, willows and driftwood scatter on the forest floor and along the river banks (`wildlife/prop3d.js`, `wildlife/glb/prop_*_lod*.glb`). `?tree3d=0` reverts the trees to the previous cones / billboards; `?prop3d=0` reverts the props to the 2D bushes. The lab is unchanged. This is not merged to `main`.

**Field log (v1.31.0, in the Field Guide since v1.31.1):** chapter 12 of the Bush Pilot's Field Guide (pages 13-34) lists the twenty lawn species and the two habitat raptors with a rotating model, a fact and where / when each was first spotted. Spotting is VR-only: aim a controller (45 m) or the binoculars (200 m) at an animal for a second. The log rides in the existing game save (optional `cmp` field), so there is no new save key. No wander / flee behaviour or animal calls yet.

## View the lab

From this worktree (or a clone of the `wildlife` branch):

```
python3 -m http.server 8000
```

Then open http://localhost:8000/wildlife-lab.html

Or, if you already use `play-local.bat` on a checkout of this branch, the lab is at http://localhost:8000/wildlife-lab.html.

Framed mode scales each animal to fill the turntable so you can compare them. Real scale is 1:1 metres (the chickadee is tiny next to the moose). Animation buttons run the procedural cycles. "Show LOD" swaps in the cheap distant hull.

## Rebuild the models

Official Blender 5.3.0 on the box:

```
/home/box/bin/blender -b -P wildlife/blender/build_animals.py
python3 wildlife/blender/compose_grid.py
```

The first command writes `wildlife/glb/*.glb` (close mesh, mid LOD, far LOD) and `/workspace/qa-wild1/shots/`. The second composes `/workspace/qa-wild1/grid-wild4.png` (not committed; `qa-*` stays out of the repo). Models are built by the organic pipeline in `wildlife/blender/organic.py` from `species-spec.json`.

Measurements live in `wildlife/species-spec.json`. The model, the silhouette and the species notes all read from that file. Do not trace photographs.

## Layout

- `wildlife/blender/` — mesh kit, species builders, export / render, grid compositor
- `wildlife/glb/` — GLBs (close skinned mesh + `*_MID` + `*_LOD`) and `metadata.json`
- `wildlife/blender/organic.py` — data-driven skin / profile-loft / decimate pipeline, reused for all 47 species
- `wildlife/js/lab.js` — the lab
- `wildlife/notes/` — design note and the five species sheets
- `wildlife-lab.html` — standalone viewer, Three.js r160, same import map as the game
