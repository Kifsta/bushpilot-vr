# Bush Pilot VR — wildlife system design

This note is the plan for the full 47-species set: 20 birds, 10 fish, and 17 mammals of an Alaska-style boreal and coastal biome. Step 1 (this branch) ships tooling, five test models, a lab viewer, and this document. It does **not** change `index.html`. Integration waits until after the sound pass, as agreed.

Style, already approved by Neil: low-poly, flat-colour 3D animals with a consistent family look, shared skeletons per body type, real-world size, and accurate field marks. Animation is procedural in code, not hand-keyed clips. There is no camera item. Spotting is VR-only.

## 1. Rig and body-type plan for all 47 species

Eight approved body types, plus documented variants that reuse a type rather than invent a ninth skeleton:

| Body type | Shared skeleton (bones) | Species | Variants |
|---|---|---|---|
| **Raptor** | Root, Body, Neck, Head, Beak, Tail, Wing.{L,R}.{Shoulder,Upper,Fore,Hand}, Leg.{L,R}.{Thigh,Shin,Foot} | Bald eagle, golden eagle, osprey, great horned owl, snowy owl | Owl: same rig, extra head-yaw range and a quieter flap/glide mix |
| **Songbird** | Same bird rig, different proportions | Raven, gray jay, Steller's jay, willow ptarmigan, spruce grouse, belted kingfisher, black-capped chickadee, rufous hummingbird | Galliform (ptarmigan, grouse): plump body, short burst flight. Corvid: heavier bill. Kingfisher: oversized head. Hummingbird: same bones, figure-8 wing kinematics at ~40–50 Hz instead of a songbird bound |
| **Waterfowl** | Same bird rig; legs set far back | Common loon, trumpeter swan, sandhill crane, Canada goose, mallard, harlequin duck, puffin | Loon: legs at the rump, dense-body swim/dive. Goose/swan: long neck. Auk (puffin): stocky, short wings. Crane: long-leg, long-neck waterfowl variant (still this rig) |
| **Fish** | Root, Head, Jaw, Spine1–3, Caudal, Dorsal, Adipose, Anal, Pectoral.{L,R}, Pelvic.{L,R} | King, sockeye, coho and pink salmon; rainbow trout; Dolly Varden; Arctic grayling; northern pike; lake trout; halibut | Salmonid: kype and adipose, always the red spawning form (no silver ocean skin). Pike: elongated head and body. Flatfish (halibut): the same spine, flattened and rolled onto one side, both eyes on the up face |
| **Cervid** | Root, Pelvis, Spine, Chest, Neck, Head, Ear.{L,R}, Antler.{L,R}, Shoulder/Forearm/ForeHoof.{L,R}, Thigh/Calf/HindHoof.{L,R} | Moose, caribou | Antlers stay on all year (no seasonal shedding). Caprid variant for Dall sheep and mountain goat: same ungulate bones, horns instead of palmate / beam antlers, shorter neck, different shoulder |
| **Bear** | Cervid layout without antlers; plantigrade paws; heavier chest and a short tail bone | Brown bear, black bear | One rig, two skins and two size scales (brown larger) |
| **Canid** | Digitigrade version of the mammal layout: longer muzzle, no antlers, a real tail | Wolf, red fox | Felid variant for lynx: shorter face, retractable-look paws, a different walk (more crouch). Mustelid variant for wolverine: long body, short legs |
| **Small mammal** | Compact mammal rig: Spine, Head, Ear.{L,R}, four legs, Tail (optional) | Beaver, river otter, porcupine, marmot, snowshoe hare, harbour seal, sea otter | Otters: long body, swim-first. Beaver: paddle tail. Lagomorph (hare): long hind legs, long ears. Pinniped (harbour seal): the same spine, but the limbs become flippers and locomotion is undulation on land and a fore-flipper swim |

The five test animals already exercise four types: raptor (bald eagle), waterfowl (common loon), songbird (black-capped chickadee), fish (sockeye, spawning male), cervid (Alaska bull moose).

Family look, kept constant:

- Flat vertex colours, no photo textures
- Faceted forms, not subdivided organic sculpture
- The same eye treatment (iris disc + pupil, slightly proud)
- The same foot / hoof / talon language
- A slightly warm dark palette
- One skinned mesh per close animal, plus a cheap unskinned LOD hull of the same colour mass and bounding volume

## 2. Tooling

Blender **5.3.0** (official linux-x64 tarball from download.blender.org, SHA-256 `dacb8264197a3f7fda6001285a5a506fc97ee943881261c2c3bd63c882f22e05`, commit `02f0899d78e3`, built 10 November 2026) is installed on the box at `/home/box/apps/blender-5.3.0-linux-x64/blender`, with a symlink at `/home/box/bin/blender`.

Models are built only from the Python scripts in `wildlife/blender/` (reproducible, no hand-sculpted `.blend` is required to rebuild). Rebuild:

```
blender -b -P wildlife/blender/build_animals.py
python3 wildlife/blender/compose_grid.py
```

Exports are small GLBs with a vertex-colour skin and an unskinned `*_LOD` mesh in the same file. The lab and, later, the game can also ignore the GLB and rebuild from the same measurements in Three.js if a zero-file procedural path proves leaner at integration time. For PCVR, instancing plus the LOD hull is the budget plan: one close skinned draw per visible animal, one instanced LOD draw for everyone else of that species.

## 2b. Organic modelling pipeline (all 47 species)

From pass 4 the five test animals — and later the rest of the set — are built by one data-driven pipeline in `wildlife/blender/organic.py`, driven by `wildlife/species-spec.json`.

1. A vertex skeleton (centerline + limb branches) and per-vertex radii are derived from the species `parts` and `bodyType`. Optional `organic` overrides on the species entry (for example `billHook`, `neckRadiusScale`, `brow`) are applied on top.
2. A Blender Skin modifier on that skeleton, then Subdivision, produces one organic body. Head, bill or muzzle, and neck are the same surface as the torso — not a ball on a tube.
3. The fuselage is shrink-wrapped to a curve-loft cage whose side and top profiles come from the same sheet stations.
4. Scripted displacement adds hooks, brows, a sockeye arch, cloven hooves, and similar marks.
5. Decimate (planar dissolve, then collapse) hits the close-mesh budget of 3,000 triangles, keeping flat-shaded facets.
6. Appendages (feathered wings with a few notched primaries, a fanned tail, fins, palmate antlers, eyes) are joined as already-budgeted geometry and painted with the same flat vertex / palette colours, following the surface.
7. A mid LOD (~500 tris, still skinned) and a far LOD (~80 tris) are further decimates of the same mesh.

To add a species later: fill in `parts`, `colors`, `bodyType` and the measurement fields, add any `organic` overrides that body type needs, and run `build_animals.py`. No new primitive assembler.

Close-mesh budget is 3,000 triangles (few animals on screen at once). Mid ~500, far ~80.

## 3. Animation (procedural)

No authored clips. Each frame the runtime poses the shared bones.

- **Birds:** flap at the species' real wingbeat rate (eagle ~2.6 Hz, loon ~3 Hz, chickadee 27 Hz), a glide with the wings locked in a slight dihedral, a perch with the wings folded, and a take-off (crouch, then leap plus flap). Chickadees use a bound (short flap burst, then a fold and drop). Raptors spend most of a soar in glide, with brief flap bursts.
- **Fish:** a travelling sine wave along Spine1–3 and the caudal at the species' tail-beat rate, idle pectorals, a jump, and a school offset (phase + a small radius around a lead fish).
- **Mammals:** walk / trot / run gaits (diagonal for cervids and canids), a graze or browse (head down), and an alert (head up, ears forward). Moose have no tail (NPS).

Distant animals do not run a full pose graph: the LOD hull may bob, bank or use a two-bone approximation so there is no pop when the close mesh takes over.

## 4. LOD and budgets

Each close mesh in this test batch is about 620–1,280 triangles. The LOD hull is 36–84 triangles and shares the animal's origin, facing and colour mass, so swapping at range does not leave a hole or a size jump.

A working PCVR budget for the full set, to be confirmed in a headset after integration:

- At most ~12 close skinned animals (nearest, or ones the player is looking at through the binoculars)
- Everyone else of that species in a single instanced LOD (or two instanced batches: mid and far)
- Birds in a flock share one geometry and one material
- No GPU skinning of hundreds of individuals; the close set is capped, the rest are rigid instances
- Far stand-ins stay up so the horizon never pops empty

Shader and garbage rules of the game still apply: no new programs after warm-up, and no per-frame allocations in the tick.

## 5. Spotting (VR-only)

No camera, and no desktop or keyboard spotting control. Desktop mode stays the automated test harness only, as already agreed.

Two ways to log a species, both in VR:

1. **Point-hand gesture, close.** If the player points a hand at an animal for about one second, and that animal is close enough that its diagnostic field marks are actually visible, it is spotted. "Close enough" is an **angular-size threshold on the marks**, not a raw distance. A chickadee's black cap (~3 cm) and a moose's palmate antler (~1 m) become readable at very different ranges. A starting rule, to be tuned in a headset: the diagnostic mark must subtend at least ~0.5° (a few pixels at typical PCVR PPD). That is roughly 3–4 m for a chickadee, much further for a moose or a soaring eagle. The pointing ray must stay on the animal, within a small cone, for the hold time. A locked hover or a stabby flick should not count.

2. **Binoculars, at range.** The existing binoculars magnify, so the same angular threshold is tested in *magnified* image space. A loon on the far side of a lake, or an eagle on a ridge, can be spotted through the glasses even when a bare-hand point would fail. Hold the animal in the view for about one second, same as a point.

A species already in the book still increments the sighting count. There is no desktop fallback and no new CONTROLS entry.

## 6. Field-guide book (compendium)

A grabbable field-guide book is carried on the player's belt or chest, so it is always with them — a VR grab from the body, not a cockpit pocket or hook. Exact belt-versus-chest placement is at integration. It is VR-only to open and page; it is not given a keyboard control.

- One page per species (47 pages, plus a short contents / progress page)
- Unseen species show a blank silhouette and a name of "???" until first spotted
- A seen page shows: the close model on a small turntable, the common and scientific names, habitat notes, the place of the first sighting (the nearest named strip, lake, river or POI), and a running sighting count
- Optional later: a small reward or achievement for completing a family (all raptors, all salmon, and so on). Not in step 1

The page turntable reuses the same GLB / material as the world animal, at a fixed framed scale, so the book and the world cannot drift apart.

## 7. Spawn and habitat rules

Animals spawn from a habitat map, not at random on the whole terrain. Seasonal and daily clocks already exist in the game and should drive appearance.

**Test batch, as a pattern for the rest:**

- **Bald eagle.** Lakeshores, rivers and salmon streams; soaring circles over ridges and open water; perches on tall snags. Diurnal. More common near a salmon run in season.
- **Common loon.** Larger, quieter lakes in summer, diving for fish. Awkward on land (legs far back), so they almost never stand inland. Breeding plumage in the summer clock; a later grey winter skin is optional.
- **Black-capped chickadee.** Mixed woods, willow and alder, forest edge and settlement trees, year-round, in small flocks, often near Dry Fork, the lodge and home.
- **Sockeye salmon (spawning red form).** Rivers, streams and lake-beach upwellings, holding facing upstream, in season (Alaska: fish enter from June–July, spawning often later in summer and early autumn). Schools. Red spawning form only; there is no silver ocean skin.
- **Moose.** Wetlands and willow along lakes and streams in summer; forest browse in winter. Often solitary, or a cow with a calf or twins. The test model is a typical mature Alaska bull in hard antler, not the 7 ft / 1,600 lb record. Bulls keep their antlers all year; there is no winter shed.

**The rest of the 47, in brief:**

- Golden eagle and goat / sheep on high ridges and alpine meadows
- Osprey over open water, plunge-diving
- Ravens and jays around strips, camps and carcasses
- Swans, geese, mallards and harlequin ducks on lakes and fast water
- Cranes in open wet meadow
- Puffins and the two marine mammals (harbour seal, sea otter) on the coast only
- Ptarmigan and grouse in muskeg and spruce
- Owls at dusk and night (the clock already has owls as sound)
- Kingfisher on riverside snags
- Hummingbird in summer flowers around settlements, rare
- King, coho and pink salmon with sockeye, by season and river
- Rainbow, Dolly Varden, grayling, pike and lake trout following the fishing spots the game already names (lake shelves, deeper water, river, creek)
- Halibut only on the coast / salt
- Caribou in more open valleys and tundra-like high ground, in loose groups
- Brown and black bear: coasts and salmon streams in season, berries and forest otherwise
- Wolf packs on wide ranges, already a fauna presence
- Fox, wolverine, lynx, hare, marmot, porcupine, beaver and otter in the obvious cover (den, rock, pond, river)

Flush and flee already exist for deer, wolves and foxes. New animals should reuse that scare radius: a low Cub pass, a gunshot, and a walking player at close range. Loons dive rather than run. Chickadees flit to the next tree. Eagles and moose are slower to leave.

Hunting is a separate question. The current deer / stag hunting jobs and `fauna.bin` stay as they are until a later pass replaces those Quaternius meshes with family-look cervids. This branch does not touch hunting, boards or saves.

## 8. Integration plan, after the sound pass

Do not merge `wildlife` into `main` until the sound pass has shipped and Neil has signed off the look of this test batch in the lab (and, ideally, a headset). Then, a dedicated integration build:

1. Copy `wildlife/glb/*.glb` to `assets/wildlife/` (or bake a packed `wildlife.bin` in the same spirit as `fauna.bin`, if a single fetch is preferred).
2. Add a `wildlife.mjs` (or an equivalent block) imported from `index.html`, rather than folding several thousand lines into the already large game file. The module owns: load and GPU prewarm, spawn / habitat, the pose tick, LOD / instancing, spotting (point + binoculars), and the field-guide book.
3. Prewarm every new skinned material with the same `renderer.compile` pattern used for deer, so the first sighting does not hitch.
4. Keep the VR-only rule: no new desktop spotting or book controls, no new CONTROLS rows for those. Existing keyboard controls stay as they are.
5. Do not break the Cub physics hash, the lint cap, the shader-program cap, or the per-frame garbage budget. Cap the close skinned set and instance the rest.
6. Leave the current `fauna.bin` deer, wolves and foxes in place for that first integration, so hunting and the ambient canids keep working. Replacement of those meshes with family-look models is a follow-up once the moose / cervid look is approved.
7. Saves: the compendium (first-seen place, counts) should be saved with the story. Live animals themselves do not need to be saved; they respawn from habitat rules, as today's fauna does.
8. Update CHANGELOG, CONTROLS (only if a VR mention of the book or pointing is needed for clarity, not a desktop binding) and `BP_VERSION` in that integration build, and say plainly whether a story restart is required. The compendium is new save data; a restart should not be required if the save reader treats a missing book as empty.

## 9. Accuracy caveats (test batch)

- **Bald eagle** size varies a lot by sex and latitude. The display bird is a northern mid-large adult (90 cm, 2.20 m span), not the 8 ft / 14 lb female maximum. Measured model span is about 2.08 m (−5.6%), length 0.91 m. QA side views use a folded-wing perch pose (the exported bind pose remains a T-pose for skinning). Pass 3: white volumetric tail fan, flatter crown and brow, more upright perch. Still weak: the bill is a blocky yellow wedge rather than a deep hook, and the neck is a brown tube. Flight ¾ is the stronger likeness.
- **Common loon** wingspan: USFWS / Cornell give 104–131 cm; Isle Royale NPS says "up to 60 in" (152 cm). The sheet follows the tighter USFWS range, mid-picked at 120 cm. Model span 1.20 m, length 0.80 m. Flap rate ~3 Hz is from field descriptions, not a Pennycuick table. Pass 3: swim wings tuck along the flanks (scaled packet, almost hidden), stronger necklace, finer checker. Still weak: the head is a ball on a tube; the checker is better but still a bit smeary at close range.
- **Chickadee** measurements follow Cornell / Audubon (also cited on NPS pages). Wingbeat 27 Hz is from Cornell K-12 flight material (270 beats / 10 s). Model length and span are within 1%. Pass 3: grey volumetric tail fan, hip bones scaled to the body (the ¾-flight “floating fragments” were a bind/pose mismatch, not loose mesh), narrower cap and proud white cheeks. Still weak: a front ortho can still read dark because the face sits in shadow, and folded wings peek as small tabs.
- **Sockeye** length and mass follow the ADF&G average (24 in, 6 lb). Spawning-male **hump depth (0.18 m) is estimated** at about 30% of length; the cited USFWS / ADF&G / NPS pages do not give a depth. Pass 3: the hump is a smooth lofted arch, not a backpack. Measured length is 0.63 m (+2.7%) because the kype projects past the snout. The kype is still a little slabby.
- **Moose** uses NPS Kenai Fjords figures for *Alces alces gigas*: 6–7 ft at the shoulder, 9 ft head-to-rump, antlers up to 7 ft. The display bull is typical, not record: 2.00 m shoulder, 2.74 m nose-to-rump (reading "head to rump" as including the head), 1.65 m antler spread, 600 kg. Model nose-to-rump is 2.75 m (+0.4%). Bounding-box height includes the antlers and is not a shoulder-height check. Pass 3: one continuous barrel, thicker antler palms that read from the side. A slight chest/neck step remains. NPS says moose have no tail; there isn't one on the model.
- Eagle flap rate 2.6 Hz is taken from similar-sized white-tailed eagles, not a bald-eagle-specific USFWS figure.
- Game-distance QA (pass 3) uses the game's sun + hemisphere, 70° horizontal FOV, and typical poses. A 13.5 cm chickadee at 15 m is already a speck (~0.5°); at 60 m it is one or two pixels. That is intentional.

## 10. Decisions from Neil

- **Antlers stay on all year.** Bulls (moose, and later caribou) do not shed in the winter clock.
- **Salmon use the red spawning form only.** There is no silver ocean skin, for sockeye or for the other salmon.
- **The field-guide book is carried on the player's belt or chest**, always with them. It is a VR grab from the body, not a cockpit pocket.

## 11. What would still help from Neil

- A headset (or lab) pass on the five: do they read as the right animals, and as one family?
- Belt versus chest for the field-guide holster, at integration
- Any species to drop or add before the remaining 42 are built

## 12. Flying-bird wing fix (v1.31.124)

Three flying models looked broken around the wings: **common raven**, **great horned owl**, **snowy owl** (the raven grew long spikes and its tail dragged; the great horned owl's face and chest were pulled into a V and its talons became spikes; the snowy owl's wings bent at a hard crease at the shoulder). Cause: the wings are fused to the body in the Rodin mesh, and the old fly-rig skinning (`raptor_build.py`, `build_fly_rig`) multiplied Gaussian weights together and then normalised them, so a face or chest vertex that sat inside a wing's reach ended up almost fully wing-weighted. Normals, torn geometry and scale were checked and are fine.

Fix: `weights_v2` decides the wing share first, from how far the vertex sits outside the body envelope (tapering toward the tail), keeps the head and feet out of the wings, and splits the rest between body / head / tail / legs. It is switched on per species with `w2=True` plus `x_in`, `x_out`, `ytaper`, `legs_on`:

| species | x_in | x_out | ytaper | legs_on |
|---|---|---|---|---|
| common_raven | 0.8 | 3.0 | 0.5 | (1) |
| great_horned_owl | 0.8 | 3.5 | 0.5 | 0 |
| snowy_owl | 0.8 | 3.5 | 0.5 | 0 |

The bird pipeline does **not** live in this repo (it is the box-only `/workspace/bird-work/raptor_build.py` plus `/workspace/bp-wild-notes/ai3d/`), so the v2 change is kept as a diff plus the scripts: `wildlife/blender/bird_fly_v2/` (`raptor_build.py` = pipeline with v2 weights, `fix_fly.py` = rebuild of the three birds, `raptor_build_v2.diff` = the change against the live pipeline, `anim_jay.py`, `bq.py`, `batch1_fly.py`, `batch2_fly.py`). Rebuild: `blender -b -P wildlife/blender/bird_fly_v2/fix_fly.py -- --species common_raven|great_horned_owl|snowy_owl` with the raw Rodin GLBs in `wildlife/refs/batch2/glb/`. Same names, clips (flap / glide) and triangle counts (raven 2360, great horned owl 2308, snowy owl 2426). No story restart, no new save keys.
