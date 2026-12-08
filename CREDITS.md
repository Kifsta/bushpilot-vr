# Credits

## Code
- [three.js](https://threejs.org) r160 (MIT), loaded from unpkg.

Everything else in v0.45 (the Cub, the cockpit, the valley, the towns) is built in code in `index.html`.

## Models (v0.53)
- **Lever-action carbine** (`assets/winchester.glb`, Winchester 1892 style, low poly, 4,273 tris, one 1K colour map): generated for this project on 3D AI Studio (Prism 3.1 image-to-3D from a project-made reference image, then Smart Low Poly), then cut into body / lever / trigger parts by a script. Generated on the project's own paid plan: no third-party licence applies.
- **Synty trees** (`assets/synty/synty-trees.bin`, `synty-atlas.webp`; the optional SYNTY setting under Tree models): eight tree models from the **POLYGON Nature** pack by Synty Studios (licensed pack, not CC0), converted to LODs and one atlas for this project. Loaded only when SYNTY is selected.
- **Irma's and the pilot's voices** (`assets/vo/irma/*.mp3` 31 clips, voice "Matilda"; `assets/vo/you/*.mp3` 28 clips, voice "Will"): text-to-speech generated for this project on 3D AI Studio (generate_speech; outputs are cleared for commercial use), cut per line and re-encoded with ffmpeg. Generated on the project's own paid plan: no third-party licence applies.
- **Hunting knife** (`assets/knife.glb`, a drop-point hunting knife, low poly, 2,029 tris, one 1K colour map; the game draws its baked-colour mesh from `index.html`): generated for this project on 3D AI Studio (reference image with Nano Banana 2.1, then Polygen 3.0), colours projected from the reference by a script. Generated on the project's own paid plan: no third-party licence applies.
- **Background music beds** (`assets/music/*.ogg`, 18 tracks, about 19.4 MB): longer CC0 instrumental pieces (about 1.5 to 2.2 minutes each, two or three per mood) from OpenGameArt and the Free Music Archive, trimmed, faded and re-encoded with ffmpeg. Titles, artists, source URLs and the CC0 1.0 licence for each track are in `assets/music/CREDITS.md`. The short 22 s 3D AI Studio loops from v1.31.115 were removed.
- **Pete's radio voice** (`assets/vo/pete/*.mp3`, 93 clips): text-to-speech, voice "Bill", generated for this project on 3D AI Studio (generate_speech; outputs are cleared for commercial use), cut per line and re-encoded with ffmpeg. Generated on the project's own paid plan: no third-party licence applies.
- **Deer and Stag** (`assets/animals/Deer.glb`, `Stag.glb`) are back, from the **Ultimate Animated Animals** pack by [Quaternius](https://quaternius.com/packs/ultimateanimatedanimals.html) (CC0).
- The binoculars, rifle racks, ammo box and cartridges are built in code.

## Earlier versions
v0.44 and before (tag `v0.44-full`, branch `full-game`) also used these CC0 models from [Quaternius](https://quaternius.com).
v0.45 removed them from the repo along with the systems that used them (v0.53 brought back the Deer and Stag):
- **Survival Pack**: https://quaternius.com/packs/survival.html (`assets/items.glb`: knife, hatchet, fuel can, first-aid kit, bandages, water bottle, flashlight, pot, bonfire, radio, compass, battery, cans, matchbox)
- **Ultimate Animated Animals**: https://quaternius.com/packs/ultimateanimatedanimals.html (`assets/animals/`: Deer, Stag, Fox, Wolf, Cow, Bull, Horse, Donkey)

Quaternius' packs are free to use in personal and commercial projects; credit is appreciated, not required. Thank you!

v0.56 (reputation and unlocks) adds no third-party assets: the Halvorsen board, stars and request badges are drawn in code.

v0.57 (plane upgrades) adds no third-party assets. The tank, pod, light, radio, tyres, bolts and parts board are built in code, with the mounts ported from the project's own full-game v0.32 upgrade code.

v0.58 (townsfolk and emergencies) adds no third-party assets. The townsfolk, casualties, stretchers, tents, canoes, the patient and the red signs are built in code from boxes.

## v1.15.0
Trees, ground cover, wildlife (deer, stag, elk, wolves, foxes, rabbits, birds) and camp props from Quaternius CC0 packs (Ultimate Nature, Ultimate Animated Animals, Survival, plus CC0 Poly Pizza rabbit / bird / crates). See `models/CREDITS.md` for the pack pages, the CC0 / QAL note, and what was changed. Packed bins: `assets/world/veg.bin`, `assets/animals/fauna.bin`.

**Wildlife branch, osprey and golden eagle (v1.31.26):** `wildlife/glb/osprey_perch.glb`, `osprey_fly.glb`, `golden_eagle_perch.glb` and `golden_eagle_fly.glb` were generated with Rodin 2.5 (Hyper3D) from Qwen reference images and are owned by Neil. Finished in Blender (scale, flat shading, wing symmetry, rig, idle / flap / glide animation); no third-party model or texture is used.

**Wildlife branch, gray jay (v1.31.119):** `wildlife/glb/gray_jay.glb` was generated with Rodin 2.5 (Hyper3D) from a Qwen 1K reference image (Alaska-form Canada jay, Perisoreus canadensis) and is owned by Neil. Finished in Blender (stump already absent from the Rodin mesh; flat shading, life size 0.29 m bill-to-tail, 4 s idle clip, 1K textures); no third-party model or texture is used.

**Wildlife branch, batch 1 (v1.31.120):** `wildlife/glb/belted_kingfisher_perch.glb`, `belted_kingfisher_fly.glb`, `harlequin_duck_swim.glb`, `harlequin_duck_fly.glb`, `snowy_owl_perch.glb`, `snowy_owl_fly.glb`, `willow_ptarmigan_perch.glb`, `willow_ptarmigan_fly.glb`, `spruce_grouse_perch.glb`, `spruce_grouse_fly.glb`, `harbour_seal.glb` and `sea_otter.glb` were generated with Rodin 2.5 (Hyper3D) from Qwen 1K reference images and are owned by Neil. Finished in Blender (scale to life size, flat shading, the snowy owl's stump removed, wing symmetry and a flap / glide rig for the flying birds, idle clips, 1K textures); no third-party model or texture is used.

**Wildlife branch, batch 2 birds (v1.31.121):** `wildlife/glb/bald_eagle_perch.glb`, `bald_eagle_fly.glb`, `black_capped_chickadee_perch.glb`, `black_capped_chickadee_fly.glb`, `horned_puffin_stand.glb`, `horned_puffin_fly.glb`, `rufous_hummingbird_perch.glb`, `rufous_hummingbird_fly.glb`, `common_raven_fly.glb`, `great_horned_owl_fly.glb`, `gray_jay_fly.glb`, `canada_goose_fly.glb`, `trumpeter_swan_fly.glb`, `sandhill_crane_fly.glb`, `mallard_fly.glb`, `common_loon_fly.glb` and `common_loon_swim.glb` were generated with Rodin 2.5 (Hyper3D) from Qwen 1K reference images and are owned by Neil. Finished in Blender (scale to life size, flat shading, wing symmetry and a flap / glide rig, a hover clip for the hummingbird, the loon's folded-wing swimming pose, idle clips, 1K textures); no third-party model or texture is used.

**Wildlife branch, batch 2 fish (v1.31.122):** `wildlife/glb/sockeye_salmon.glb`, `king_salmon.glb`, `coho_salmon.glb`, `pink_salmon.glb`, `rainbow_trout.glb`, `dolly_varden.glb`, `arctic_grayling.glb`, `northern_pike.glb`, `lake_trout.glb` and `pacific_halibut.glb` were generated with Rodin 2.5 (Hyper3D) from Qwen 1K reference images and are owned by Neil. Finished in Blender (scale to true length, flat shading, orientation, 1K textures); the swimming is a vertex-shader tail beat in the game; no third-party model or texture is used.
