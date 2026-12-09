# Bush Pilot VR – changelog (v0.11 onward)

Live: https://kifsta.github.io/bushpilot-vr/index.html. Regression baseline: `node physics-test.mjs | md5sum` = `eee6637ebfc2fcee37f23c2813779dd9` from v0.20 on (v0.11–v0.19: `f1e1607f804bf17b4877bad1bf04feaa`). Versions after v0.20 must not change it (v1.18.0 changes it on purpose, once: `0a80428d014f1e1d8152a83cb8a1ed05`, the idle roll-out below).

## v1.31.124 – Bird wing fix: flying raven, great horned owl and snowy owl

No story restart; no new save keys (only three model files changed).

- **Three flying bird models no longer look broken around the wings.** The flying common raven grew long spikes and its tail dragged; the flying great horned owl's face and chest were pulled into a V and its talons became spikes; the flying snowy owl's wings bent at a hard crease at the shoulder. Cause: the wings are fused to the body in the generated mesh, and the old skinning gave face and chest vertices too much of the wing bones. The skin weights of the three flying models are rebuilt so the wing share is decided by how far a vertex sits outside the body, with the head and feet kept out of the wings. Same file names, same flap / glide clips, same triangle counts. The other birds were checked and left as they are.
- The v2 weighting and the rebuild script are in `wildlife/blender/bird_fly_v2/` (with a diff against the old pipeline); notes in `wildlife/notes/design.md` section 12.

## v1.31.123 – Quality pass: the menus, the boards and the tutorial tidied (no gameplay change)

No story restart; no new save keys (the tutorial's progress object is unchanged, the new hints are plain text).

- **The desktop menu board no longer overprints itself.** GRAPHICS had 23 rows in two columns of 11, so the last row (Cub + building light) sat on top of the first (Haze): now 12 + 11. Long notes ran under the value boxes (Trees, Tree models, 2D density, Story hints, Sound...): they are shorter and clipped to their column. COMFORT's RECENTRE button sat on top of two rows and CONTROLS' / AUDIO's extra lines on top of others: moved below the rows (or removed where the row already says it).
- **Version and dev clutter out of the settings.** Notes like "v1.12.0 the slipstream...", "(v1.31.65 louder at 100%...)", "(sfx/CREDITS.md)" are gone. The controls list no longer sends you to CONTROLS.md or the desktop backtick "old list". The version is on the menu board's header and the wrist menu's GAME page (it was on every wrist page). The wrist GRAPHICS presets page shows the live frame numbers only when the FPS counter is on. The desktop SAVE page no longer says a load restarts the page (in VR it resets in place).
- **One speed unit.** The watch, the clipboard JOBS header and the desktop line said knots while the airspeed indicator, the RFM and Pete say mph: all mph now. The tutorial's refuel line said litres (136 L) while the hangar, the clipboard and the weight sheet say gallons: now GAL.
- **Parts board:** the floats' row no longer runs under its price.
- **Tutorial:** the leg to Dry Fork now says where the map is (cockpit wall clip, or M); the last step (loaded, take off) says the lodge is on your map and that the game saves itself; the TUTORIAL COMPLETE line says you can save any time from the watch menu. Order unchanged (see the report). Voice lines unchanged; one is imprecise (Pete: Dry Fork is "about four kilometres", it is 3.3).

## v1.31.122 – Batch 2, the fish: ten species that swim, school and leap

No story restart; no new save keys (the field log keeps its one optional `cmp` field; an older save has simply not spotted the fish yet, and the existing 36 species keep their page numbers: the fish are pages 37 to 46).

- **Ten fish, 10 Rodin 2.5 models** (true length, flat-shaded, 1K colour map; the sockeye is the new model that replaces the old test one): sockeye salmon (2498 tris, 0.6 m), king salmon (2402, 0.9 m), coho salmon (2328, 0.65 m), pink salmon (2498, 0.55 m), rainbow trout (2386, 0.5 m), Dolly Varden (2476, 0.5 m), Arctic grayling (2372, 0.4 m), northern pike (2490, 0.8 m), lake trout (2370, 0.7 m) and Pacific halibut (2378, 1.0 m).
- **They live in the water.** Each species is a small school in its own water: the sockeye (5) at the fish camp bar, the king (3) and coho (4) on the river past home, the pink (5) on the river by home, the Dolly Varden (4) up the river, the grayling (4) on the river by the backcountry lodge, the rainbow trout (4) in the NW lake's shallows, the pike (2), lake trout (3) and the halibut (2, on the bed, East Lake being the deepest lake: the coast stand-in) in East Lake. The school's centre wanders along its stretch of water, each fish follows its own place beside it, and a salmon holding still faces up the river.
- **The swim is a tail beat done in the vertex shader** (one small wave down the body, faster and wider the faster the fish goes; the halibut undulates up and down): no skeleton, one draw per fish, only fish within 130 m (230 m through the binoculars) are moved or drawn. Fish dart away when you come near (a flush of 1 to 2 s), and now and then one leaps clear of the water in an arc with a splash (the salmon, trout, char, grayling and, rarely, the pike).
- **Spottable** by pointing or through the binoculars like the other animals: the school's nearest fish is the one you spot. River fish swim with their backs just awash (the river water is hazy and hides a fish a hand deeper), the lake fish a little below the surface.
- **Field guide: ten new pages** (37 to 46): the fish on the turntable with a scientific name and a fact. 46 species in the field guide.
- Draw calls: +4 to +5 where a school is in view (one per fish), none elsewhere.

## v1.31.121 – Batch 2, the birds: bald eagle, black-capped chickadee, horned puffin, rufous hummingbird, and flying models for eight more

No story restart; no new save keys (the field log keeps its one optional `cmp` field; an older save has simply not spotted the four new species yet, and the existing 32 keep their page numbers: the new pages are 33 to 36).

- **Four new birds, 8 Rodin 2.5 models** (flat-shaded, life size, rigged flap / glide flying models like batch 1): bald eagle (perched 1,984 tris / flying 2,428), black-capped chickadee (2,412 / 2,422), horned puffin (1,804 / 2,496) and rufous hummingbird (2,410 / 2,492, its flying model also has a `hover` clip).
  The eagle sits on a snag by the river a short way from the osprey and circles wide over the water; the chickadee sits at the tree line by the cabin and makes short, quick loops; the horned puffin stands on a rock on the East Lake shore (the coast stand-in, next to the seal) and circles over the lake with a constant whirr; the rufous hummingbird sits near the cabin and now and then leaves its perch to hover at one flower shrub after another (nose up, the wings a fast figure of eight, drifting a little as it feeds) and flies home.
- **Eight birds that were already in the game now fly** with the perched / flying swap: common raven (2,360 tris), great horned owl (2,308), gray jay (2,486; it stays in a tight circuit by the cabin), Canada goose (2,404), trumpeter swan (2,348), sandhill crane (2,432), mallard (2,412) and common loon (2,396 flying / 2,396 swimming, a new folded-wing swimming model made from the flying one). Their old perched models stay and keep their life size (the flying models are the same length as the perched ones: goose 0.8 m, swan 1.35 m, crane 1.05 m, mallard 0.52 m, owl 0.5 m).
  The goose, swan and loon now float on their lake, idle, paddle about and take off from the water and land on it again; the mallard floats on the river like the harlequin duck and flies low along it; the crane stands on the lake shore and circles; the raven, owl and jay take off from their posts. The moose is back to its true size.
- Posts and their caps are one mesh each now (one draw less per post). Draw calls in the new bird views are +0 to +2 against v1.31.120.
- **New in the field guide:** bald eagle, black-capped chickadee, horned puffin and rufous hummingbird (36 pages). The fish follow in the next version.

## v1.31.120 – Batch 1: kingfisher, harlequin duck, snowy owl, willow ptarmigan, spruce grouse, harbour seal, sea otter

No story restart; no new save keys (the field log still rides in the existing optional `cmp` field; an older save simply has not spotted these yet, and the first 25 species keep their page numbers).

- **Seven new species, 12 Rodin 2.5 models** (all `wildlife/glb/`, 1K colour map, flat-shaded, life size, feet / belly planted, an idle clip; the five birds also have a rigged flying model with the flap and glide clips, the flap a strong full stroke like the osprey's): belted kingfisher (perched 2,494 tris / flying 2,436), harlequin duck (swimming 2,482 / flying 2,474), snowy owl (perched 1,855 after its Rodin stump was cut away / flying 2,426), willow ptarmigan (2,498 / 2,428), spruce grouse (2,494 / 2,492), harbour seal (2,350) and sea otter (2,476).
- **The birds perch, take off, fly and land** with the osprey and eagle's perched / flying model swap: they flush when you walk up (10 to 22 m) or now and then on their own, beat their wings (a small bird's faster), glide, and land again. The kingfisher sits on a snag by the river and flies up and down it, banking at each turn; the harlequin duck floats on the river, drifts up and down it, and flies low over the water; the snowy owl watches from a rock on open ground and circles slowly; the ptarmigan and grouse sit on the ground and flush in a short low circuit. Perched birds now breathe and look about (the idle clip runs within 70 m); a bird further than 280 m (600 m through the binoculars) is not drawn.
- **Where:** kingfisher on the river bank 190 m west of the hangar; duck on the river 450 m north-west; owl on the open ground 390 m east; grouse in the spruce 400 m west across the river; ptarmigan on the mountain slope at the Ridge Strip; harbour seal on a shore rock of East Lake (250 m from the Fishing Lodge); sea otter floating on East Lake, 70 m from the Fishing Lodge (the map has no sea coast, so the lake stands in for it).
- **Field guide:** seven new Wildlife pages (pages 50 to 56), with scientific names and a fact each; spotted like the others (point up to 45 m, binoculars up to 200 m). 32 species in all.
- **Fixes:** the great horned owl and the raven (the post animals) were hidden by their distance from the map's origin instead of from you, so they vanished when you stood next to them away from the origin; they use the post's place now. The Wildlife page's pedestal for the osprey / eagle clones only the perched model.

## v1.31.119 – Gray jay (Canada jay) around the home cabin

No story restart; no new save keys (the field log still rides in the existing optional `cmp` field; an older save simply has not spotted this bird yet).

- **A perched gray jay** (`wildlife/glb/gray_jay.glb`, 2,446 triangles, 1K colour map, a 4 s idle clip): Rodin 2.5 from a Qwen 1K reference of the Alaska-form Canada jay (*Perisoreus canadensis*), finished like the raven and owl (flat-shaded, life size 29 cm bill-to-tail, feet on the post). It sits on a short post at the tree line just north-east of the home cabin, and is spotted the same way as the other species (point up to 45 m, or binoculars up to 200 m).
- **Field guide:** a new Wildlife page, “GRAY JAY”, scientific name *Perisoreus canadensis*, with a short fact (also called the Canada jay or whiskey jack). It is the 25th species; the earlier 24 keep their page numbers.
## v1.31.118 – Tree models setting: CLASSIC or SYNTY trees

No story restart; no new save keys (the choice is `tmod` inside the existing `bp_gfx` settings, next to Tree density).

- **Settings > Graphics > WORLD, "Tree models", right after Tree style:** CLASSIC (the Quaternius trees, the default) or SYNTY (Synty POLYGON Nature pines, birches and dead trees, the set tested on the tree bench). Switching rebuilds the whole forest in one frame, like a density change (no reload, no story restart). Presets leave it alone. `?gfx=tmod:1` for a test link. The Ambient life row moved to the LOOK page to make room.
- **Same forest:** SYNTY uses the same tree positions, yaw, lean, seed and height as CLASSIC (tree collision, landing and outlanding still run on those positions). Spruce becomes the Synty pines (Pine_Large_01 / Pine_01, Pine_02 / PolyPine_01), birch the Synty birches (Birch_02 / Birch_04), snags the Synty dead trees (Dead_01 / Pine_Dead_01); each tree picks one of its two models from its position. Willows on the lake shores are props, not forest trees: they stay Classic, as do bushes, rocks and props.
- **Bands:** the v1.31.117 layout: the fixed 68-92 m near ring in Synty L0, Synty L1 across Classic bands 1-2, Synty L2 across bands 3-4, then the far cards. Same per-tree jitter and world-dither crossfades, same density (`aKeep`), Tree style, Draw distance and Auto quality (the same budget scale, costed with the Synty triangle counts).
- **Look:** the bench set C materials: leaf cut-outs with soft edges (alpha to coverage with MSAA), leaf coverage and a gentle canopy lift with distance, flat facets, and far cards baked once at load from the full model (albedo + normals, colour dilated into the transparent texels so the mips keep leaf colour). Lit with the game's own tree light (`vlS/vlG/vlC/vlD`), so night, darker nights, haze and weather act on SYNTY as on CLASSIC. Synty albedo is scaled to sit about 8 % brighter than Classic birch (conifers about 15-20 %); a far card matches its L2 mesh within 5 %.
- **Assets, loaded only when SYNTY is picked (Classic players fetch nothing):** `assets/synty/synty-trees.bin` (126 KB: the 8 tree models x 3 LODs, quantised) and `assets/synty/synty-atlas.webp` (103 KB, 2048 x 1024, unused cells blank, leaf colour dilated), 230 KB in all (the full pack extract was 938 KB), plus `wildlife/tree3d-synty.js` (25 KB). Synty POLYGON Nature is a licensed pack (credits in CREDITS.md).
- **Numbers (densest stand, standing in it, Tree density FULL, 2D density NORMAL / MAX):** tree triangles 1.00 M / 1.75 M (Classic) vs 0.49 M / 1.27 M (Synty); tree draw calls 11-12 vs 13. Visible LOD changes within 50 m on a walk or a taxi: 0 in both; within 100 m (the 60-100 m crossfades) 1,362 / 2,498 (Classic) vs 866 / 1,550 (Synty).
## v1.31.117 – Neil's round 13: the trees no longer pop or flicker 20-60 m away

No story restart; no new save keys.

- **Cause (confirmed):** the first 3D tree swap, the full 1500-triangle birch to the 840-triangle one, sat at 22-40 m, and it was multiplied by the auto budget scale (`lodScale`), which in dense forest runs 0.4-0.9 (the same budget scale also moves with density and auto quality). The first swap was therefore at 9-35 m, at a different distance every few seconds, and the two meshes have different leaf shapes, drawn as a coarse 0.32 m world-space dither (about 18 px per cell at 20 m). Harness (Neil's settings, 1.5 m/s walk through 490 birches within 100 m): 363 state changes within 100 m, 82 within 50 m and 20 within 30 m, 41 trees swapping inside 50 m. Taxi speed (8 m/s): 897 / 305 / 127.
- **LOD 0 keeps the near ring:** its fade band is now a fixed 68-92 m (`NEAR0`) that the budget scale, density, auto quality and altitude never move (with the +-12 % per-tree jitter nothing swaps under about 60 m); the scale only compresses the bands beyond it (`applyScale`, also used by the cost estimate). The later bands moved out (100-135, 150-195, 210-265, 285-370 m). Same harness after: zero changes within 60 m, 585 -> 0 within 50 m at taxi speed; the swaps that remain are crossfades at 60-100 m, 24-25 m wide.
- **Finer dither:** the crossfade pattern is 0.12 m cells (was 0.32 m), so the mix of the two meshes is a fine grain, not a checker.
- **Cost:** triangles in the densest forest rise (402k -> 692k measured at one spot with 490 birches in 100 m; 5-20 % elsewhere), the pack cost is unchanged (3-6 ms). Keeping LOD 0 to the first card (about 150 m) would be 1-2 million triangles in dense forest, so the swap stays at 60+ m. The budget scale still compresses the far LODs.
- **Density / Tree style / Draw distance changes** snap the forest density and bands in one frame (they used to glide over about 15 s as a shimmer of dissolving trees); closing the menu only repacks.
## v1.31.116 – Longer CC0 background music, two or three tracks per mood

Neil: "Replace the old music we had and do up some other tracks" (the 22 s 3D AI Studio loops were short because that tool caps a clip at 22 s). No story restart; no new save keys. Settings > AUDIO > Music still sets the volume (OFF stops it). Sound RECORDED / CLASSIC is unchanged. No 3D AI Studio credits were used.

- **Eighteen CC0 beds** in `assets/music/*.ogg` (Vorbis, about 19.4 MB together, about 1.5 to 2.2 minutes each): cabin / town (home and Dry Fork, including the Dry Fork strip), morning (daytime flying; still alternates with bush after each play), lodge, night (on foot, camped in the swag, or flying), bush (on foot in the bush, and as the gentle default away from those places), and weather (rain, mist, fog, overcast, a storm, or weather turning that way). Each mood has two or three tracks. The director picks one at random and will not play the same file twice in a row. The six 22 s loops are gone. Titles, artists, source pages and the CC0 1.0 licence are in `assets/music/CREDITS.md`.
- **The director** still crossfades over 3-5 s, with hysteresis on the places, night, weather and whether you are flying. After a track it fades out and waits 6-12 s before the next play. Beds are streamed with HTMLAudio / MediaElementSource (one or two files at a time) so they are not all decoded into memory up front. The bed stays quiet under the engine, and ducks under Pete, Irma, you (radio or face to face), an unanswered COM call, and a story line on screen.
- **The old procedural score** (pads, bells, the hall) stays as a fallback if a file is missing, and the story / discovery stingers still play on top.
- Credits note updated. Checks: Cub md5, W&B, lint 139, handsexact, q40, vo (window 0.0022-0.0045) and vx pass; the only 404 is the favicon.

## v1.31.115 – Recorded background music: six place and weather beds

Neil: "Put them all in" (the six 22 s instrumental loops from 3D AI Studio). No story restart; no new save keys. Settings > AUDIO > Music still sets the volume (OFF stops it). Sound RECORDED / CLASSIC is unchanged.

- **Six beds** in `assets/music/*.ogg` (Vorbis, ~1.4 MB together): cabin (home and Dry Fork, including the Dry Fork strip), morning (daytime flying; alternates with bush after each play), lodge (near the lodge), night (at night on foot, camped in the swag, or flying), bush (on foot in the bush, and as the gentle default away from those places), weather (rain, mist, fog, overcast, a storm, or weather turning that way). Each source was 22 s; an 80 ms overlap-add at the loop point keeps the seam clean (weather's 4.5 % jump is gone), so each file is 21.92 s.
- **The director** crossfades over 3-5 s, with hysteresis on the places, night, weather and whether you are flying, so it does not flip-flop at an edge. After a loop it fades out and waits 10-16 s before the next play, so a short loop does not nag. The bed stays quiet under the engine, and ducks under Pete, Irma, you (radio or face to face), an unanswered COM call, and a story line on screen.
- **The old procedural score** (pads, bells, the hall) stays as a fallback if a file is missing, and the story / discovery stingers still play on top. Intensity still swells at a first takeoff, a ridge crest, sunrise and sunset, and story beats.
- Credits note updated. Checks: Cub md5, W&B, lint 139, handsexact, q40, vo (window 0.0022-0.0045) and vx pass; the only 404 is the favicon.

## v1.31.114 – Neil's round 12 bugs: quieter voices, Dad's box round the Cub, knobs / harness / folk that faded by place, the 3D forest

No story restart; no new save keys.

- **Voices another 25 % quieter:** Pete's radio chain (`VO_GAIN` 0.75 -> 0.56; dispatch uses the same chain), the squelch clicks (0.43 -> 0.32), Irma face to face, you in your head and on the radio (0.63 -> 0.47) and the no-clip burble (0.112 -> 0.084). The VO test window (Pete's level) moves from 0.0035-0.0072 to 0.0022-0.0045.
- **The cockpit knobs, your harness and the folk faded in and out by place:** `townTick` fades each town / store dressing mesh by distance through its material (opacity, transparency, depth write). Several store interiors and the Dry Fork shelves use the shared item material (`ITEM_VM`), which is also the material of every cockpit switch and knob, the harness, the folk figures and the carried items. Whichever store was last in its fade band set the opacity for all of them, and a store out of range never put it back, so it depended on where you had been: at the lodge pad it was 0.05 (near invisible, no depth write). A material used by more than one mesh is no longer faded (the mesh shows to its far and hides there); one used by a single mesh still fades. Harness ring round the faded towns and the lodge: 85 / 168 spots see-through before, 0 / 168 after.
- **Dad's box clipped through the Cub:** it now has the same Cub collision and settle as the packages: let go over the wing or roof it lands on top and slides off; let go inside the cabin with a door open it goes into the Cub as before; with the doors shut it is pushed out; it never ends inside the fuselage. (Job and story cargo already used the package physics since v1.31.113.)
- **The 3D forest:** Trees 3D ONLY draws 3D trees out to the 3D range and flat cards only past it (the setting's description now says so). The far cards used to be drawn solid from 12 m before the last 3D band, on top of 3D trees that were still solid; they now dither in cell for cell as the last 3D LOD dithers out. A Tree density / Tree style / Draw distance change, and closing the menu, repack the forest at once (density and bands snapped), so there is no slow dissolve or mass swap after the menu.

## v1.31.113 – Neil's round 11 bugs: quieter voices, the lodge delivery, cargo that stays put, physical packages

No story restart; no new save keys (the carried-piece speed is runtime only).

- **Voices 30 % quieter again:** Pete's radio chain (`VO_GAIN` 1.07 -> 0.75), the squelch clicks, Irma face to face, you in your head and on the radio (0.9 -> 0.63) and the no-clip burble (0.16 -> 0.112).
- **Packages vanished when let go (the lodge delivery that never completed; "Cub items disappearing by location"):** since v1.31.42 the truck load-zone test in `dlvDrop` turned the release point (`_dg`, passed in by `dlvRelease` / desktop E) into truck-local coordinates, so a piece let go anywhere but a load zone was moved to that point and fell there: a few metres away at home, about 2.9 km away at the lodge. It now keeps its own copy of the point. Harness: HOME -> LODGE job unloaded by hand over the yellow pad: before, the pieces ended ~2.9 km off and the job stayed open; after, the job completes ($150 -> $443).
- **Physical packages round the Cub:** a piece let go flies on with your hand's speed (capped 5 m/s); it collides with the parked Cub's solid boxes (cowl/cabin, aft fuselage, tail, stabiliser, wings, prop): it slides off the wing or roof, bounces off the sides and never passes through. One tossed in at the open right door, or let go in the cabin, settles in the nearest cargo zone (floor, rear seat, baggage; walls, seats and the strap physics as before). Cabin full: on the ground it drops out of the door ("NO ROOM IN THE CUB"); in the air it rides on the rear floor, never through it. Flight jolts and a hard landing keep loose pieces inside their zones. Pieces stay grabbable.

## v1.31.112 – Jobs over the Cub radio: the Dispatch Radio Set ($350, Dry Fork outfitting shelf)

A new shelf item at the Dry Fork hardware store, OUTFITTING unit (middle shelf, between the flashlight and the cigarettes): the DISPATCH RADIO SET, $350. Once you own it (and the COM radio is fitted, which the tutorial does), and the tutorial is over, new jobs come only over the Cub radio: Mae at Dry Fork dispatch rings the Cub every few minutes while the radio is on (key the mic to answer), or key the mic yourself to ask for work. She reads the job (what, from where, to where, weight, pay, time), and you key the mic again within 20 s to take it; no answer and it goes to someone else. The boards stop showing open jobs ("JOBS COME BY RADIO NOW"); your taken jobs, cancelling, and delivering to the yellow pads are unchanged. Before you buy it the boards work as before; the tutorial's first job is untouched. Dispatch calls keep no `r_` story flags. Save: `ow` bit 4 (the existing hunting `ow` key: 1 rifle, 2 binoculars, 4 dispatch set); no new save keys. No story restart. Mae's dispatch lines use the radio burble (no recorded clips).

## v1.31.111 – Cigarettes you can draw on and watch burn down; the pack grid shows where a thing fits (green) or not (red)

Cigarettes: raise the pack to your mouth to light one (as before), then raise the hand with the cigarette to your mouth to draw: the tip flares to a bright glow and a breath of smoke comes out when it comes away. Between draws it glows dim with a thin thread of smoke, and it burns down over about a minute (six lengths; a draw burns it faster), then goes out. The pack's grip is unchanged (the lit cigarette is part of the held mesh; the ember and its glow are two small MeshBasic children of it). Pack grid: with the pack open on the ground, an item held inside the opening shows a translucent box snapped to the cubes where it would go, plus a faint grid on the back, floor and left walls of the bag: green with the item tinted green when it fits, red with a red tint when there is no room. With the pack on your back, an item held over your shoulder tints green (a free spot exists) or red (full). VR-only visuals; no gameplay change. No story restart; no new save keys.

## v1.31.110 – Tutorial: the eagle's floating text, the passenger door glow, one task on the board, the loading lesson, the outlanding lesson

Neil's tutorial list (pt446u): five changes, all inside the tutorial's own state (`STORY.said.tut.h`: ticks `l0`, `l1`, `l2`, `ou`). **No story restart needed; no new save keys**; the hold frames, hands (handsexact) and Cub are untouched. A save already past the job board simply never sees the loading lesson (REPLAY TUTORIAL in the menu runs the whole thing again).

- **The eagle (1):** spotting it through the binoculars floats **"Golden eagle spotted"** over the bird for seven seconds (a billboard that keeps the same apparent size at any range, fading in and out; the existing line about the compendium still follows). The game's species is the golden eagle, so that is the name it shows.
- **Dad's box (2):** while the Cub's door is shut, the glow, label and the objective line are on the **passenger door's handle** (`cdhP.rcg`, on the right side) instead of the back baggage door; desktop E opens that door. Either rear door open still lets the box in.
- **One task (4):** from the job-board step until the tutorial ends, the HOME board offers **one** job, `LODGE SUPPLIES` (a sack and two parcels for the Lodge, $150), and every other offer on every board is hidden and cannot be accepted ("NO JOBS POSTED YET" on a board with none). After the tutorial the boards are exactly as before.
- **Loading lesson (3), new step `load`, chapter P:** accepting that job starts it, with a goal panel (OK) then the objective "Load the Cub: n of 3 packages in" with a glow and label on each package on the yellow pad, glows on the cargo spots (rear seat for the heavy sack, baggage bay for the light parcels), then glows on the seat belt and the net ("Strap them down"); the straps start undone so the lesson covers them. It ends when all three are in and strapped, then the usual take-off step and Pete's last call. Cancelling the job sends it back to the board. SKIP THIS PART from the board goes straight to take-off.
- **Outlanding lesson (5), once, after the tutorial:** the first dusk, or the first time you are down away from any strip, shows a card on flying at night (no strip lights; land while there is light, or landing light, height over the ridges, instruments), then a card on camping with the swag at the base of the pack (VR: grip it, trigger rolls it out; desktop Shift+I; sleep to dawn, which saves), with the objective "Camp: take the swag from the base of your pack and roll it out" and a glow on the swag. It ends when the swag is rolled out (or after four minutes). SKIP TUTORIAL skips it too.
- **Text-only lines for voicing later** (head-locked subtitles, no audio yet): *Pete:* "Take them one at a time: the heavy sack goes on the rear seat, the light parcels in the baggage bay. Go back for each one." / "That is the way. Load the rest, the same." / "All aboard. Now strap it down: loose cargo shifts in a bump, and that moves your balance." / "Good. Now take her up. I will call you once you are in the air." Cards: "Out here, flying at night is a risk: you will not see the ground or a strip until you are close. Land while there is light. If you must fly on, switch on your landing light, stay high above the ridges and trust your instruments." / "Caught out? Camp. Your swag is rolled up under the base of your pack: grip it and squeeze the trigger to roll it out, then get in it when you are tired. You wake at dawn, and the game saves." / "That is your camp. When you are tired, get in it: you sleep to dawn and the game saves. Grip it to roll it up again."
- Checks: Cub md5, W&B, lint 139, handsexact and the q40 tutorial test (updated for the passenger door and the new steps) pass; the only 404 is the favicon.
## v1.31.109 – Much darker nights (with the odd moonlit one), a pop-up when the log grows, and places count only when you go there or glass them

Nights are properly dark now: the hemisphere fill, moon light, fog, sky dome, clouds and stars all drop together, with an occasional bright moonlit night (every 3rd to 5th night; the first story night is a bright one). The panel glow, cabin lamps, lanterns and torch are separate lights and are untouched, so the instruments stay readable. A small in-world card (a head-locked canvas, VR and desktop) appears when the compendium gains an animal or a place, and hides while the binoculars are up. Places (landmarks) are added only when you walk up to one, fly its overflight trigger, or hold the binoculars on it with a clear line for about a second. No story restart; no new save keys (reuses `DISC.found`).

## v1.31.108 – The rifle is rebuilt from Neil's 1892 carbine photo

Neil picked the reference image for the Winchester (the three-quarter, walnut and blued steel 1892 carbine): the old blocky model is replaced. No story restart; no new save keys; the hold frames (`rifle`, `rifleSup`, `rlev`) are unchanged.

- **New model** (`assets/winchester.glb`, 318 KB): one 3D AI Studio Meshy 7.1 low-poly image-to-3D generation from the reference (20 credits, one try), decimated locally to **5,114 triangles** (body 3,662, lever 1,248, trigger 204) with one 1K colour map; split into Body, Lever and Trigger. About 1.0 m overall: slim round barrel over the tube magazine, barrel band, buckhorn rear sight and front blade, side loading gate, hammer, straight walnut stock with a crescent buttplate, the guard ring and the long finger loop.
- **Fitted to the old rifle frame:** 1.05x, so the muzzle sits at 0.68 m, the front bead on `RF.bead`, the rear sight on `RF.notch`, the receiver and trigger where the v0.44 ones were, the loop under the grip and the buttplate on `RF.butt`. Holds, grabs and the Pose Lab frames are untouched.
- **Lever:** pivots at the front of the guard ring (was the receiver front); the stroke at the loop is 9 cm (`GUN.leverMax` 0.9 -> 0.74 rad); the trigger hand still rides the loop through the whole swing. The trigger blade pivots on the top of its hook.
- **Gate:** the old brass gate box is gone (the mesh has its own gate); `RF.gate` moved onto it (y 0.002 -> 0.022, x 0.019 -> 0.0145) so rounds go in where the gate is. The muzzle point and sight line follow the mesh (`RF.muz`, `RF.notch`).
- The code-side slimming from v1.31.104 is dropped (the mesh has real proportions). The rifle clones (Irma's table, the store rack, the back sling, the shop shelf) follow automatically; the one by Irma's pack is re-centred on its length.
- Not refreshed: the Pose Lab viewer mesh (`posetool/items.glb`) still shows the old rifle; the frames match.
- QA: standalone side / three-quarter / lever open, two-hand hold, lever hand at 0 / 50 / 100%, back sling, store rack, Irma's table and a side-by-side with the reference (`r10-gun-*`); the physics, W&B, lint (139), hands-exact and tutorial (q40) checks pass.

## v1.31.107 – The hunting knife's edge faces down in the hand

Neil: the new knife sat upside down in the saved hold (the edge faced the thumb). No story restart; no new save keys.

- **Drawn knife:** the embedded mesh is rotated 180° about its long axis (the blade, +y) so that in Neil's existing `pk_knifeL` / `pk_knifeR` holds a normal hammer grip has the cutting edge down, away from the thumb, and the spine up under the thumb. The hold frames themselves are unchanged (they still match the Pose Lab).
- **Slicing:** the three blade points (`H2_BLADE`) sit on the true edge at +z (just past the guard, mid-blade, near the tip).
- **Sheathed handle** (chest holder, pack, shelf): its short brass guard is flipped the same way so the handle matches the drawn knife when you draw it.
- **`assets/knife.glb`** (the viewer copy, not loaded by the game) and the Pose Lab knife (`pk_knife`) get the same flip. 2,029 tris as before.
- QA: close-ups of both hands from the side, the front and a three-quarter, edge down (`r9-knife-flip-*`).

## v1.31.106 – A realistic low-poly hunting knife

Neil: "low poly but realistic: true proportions, a slim blade about 10-12 cm, a proper handle about 11-12 cm, a guard, a natural texture". No story restart; no new save keys.

- **The drawn knife** (the one in your fist, and in the Pose Lab as `pk_knife`) is a new model: a drop-point hunting knife, 23 cm long (11.4 cm walnut handle with two brass pins and a brass pommel cap, a brass finger guard, an 11.6 cm steel blade with a bevel and a fuller shadow), 2,029 triangles, colours from the reference painting baked per triangle (62 colours, no texture), soft normals with creases at the edges. The grip frame is unchanged (pommel at y = -0.062, guard at the index finger at y = +0.052, edge to the -z side), so Neil's saved holds (`pk_knifeL` / `R`) fit as they were; the handle is a little slimmer (2.1 cm x 2.7 cm, was 2.5 x 2.9). Slicing points moved onto the shorter blade (`H2_BLADE`).
- **The sheathed knife** (chest holder, pack, shelf, ground) keeps its leather sheath; the handle on it is now the same walnut and brass (two pins, pommel cap), a simple cylinder to fit the pack's vertex budget.
- The held-item buffers grow from 2,000 to 6,200 vertices (the new mesh is flat-shaded 6,087); memory about 0.4 MB more.
- The model came from 3D AI Studio (reference image Nano Banana 2.1, mesh Polygen 3.0 at a 1,900-triangle target); a 1K-colour-map copy with the same mesh is `assets/knife.glb` (251 KB; the source for the viewer, not loaded by the game). Credits note updated.
- Pose Lab refreshed (knife mesh and the default pose). QA: close-ups (`r9-knife-*`), the h2 slicing tests, hands exact hash unchanged unless noted below.

## v1.31.105 – Irma's voice and your voice

Neil: Irma and the pilot get voices, like Pete. No story restart; no new save keys.

- **Irma, face to face (31 clips, voice "Matilda", 3D AI Studio):** her talk card, her counter lines, the post office and store lines and the tutorial's queued lines play from her mouth (positional, 1.8 m reference, no radio filter) on the Effects bus. Subtitles keep the full text; names and money are reworded for speech (the pilot's name is left out of the clip). Her lines on the radio ("Irma and the letter", the home call) go through the same radio chain as Pete's.
- **You (28 clips, voice "Will", stability 0.35, "rough, tired, raspy" delivery):** your replies on the talk card play dry from your head before Irma answers (she waits for you to finish), and your side of the radio calls plays through a lighter radio chain (260 Hz to 4.2 kHz band-pass, a little presence, gentle compressor; no static and no squelch), because it is your own side of the call. The game has no pilot gender setting, so one voice for all.
- Not voiced: Voss, Mae, Dawson, Kowalski (the other call speakers), your `P:` thoughts, and Walt (he has no spoken lines). Anything with no clip keeps the old burble and timing; no audio means no change.
- Clips: `assets/vo/irma/`, `assets/vo/you/` with a `manifest.json` each (mono 24 kHz, about 223 s in total, 2.0 MB). Credits: generation by 3D AI Studio on the project's own plan.
- QA: `vx.cjs` (every Irma and pilot line maps to clips covering each sentence; all clips load; positional Irma; talk card order; radio chains; fallbacks), `vo.cjs` for Pete unchanged.

## v1.31.104 – Round 9 (5): a slimmer, truer Winchester 1892 carbine

Neil: the Winchester's blocky, stubby low-poly style does not suit the game; he wants it low poly but realistic. No story restart; no new save keys; no credits spent.

- **Mesh reshape (code only, the same GLB):** the barrel and tube magazine are now slim and round, the forend is slim, the receiver and butt are narrower and the buttstock is leaner. Overall length is about 0.995 m (was about 1.03 m). The rifle frame, both hand holds, the lever pivot and the lever loop are unchanged, so the hold still matches the Pose Lab exactly (handsexact hash unchanged).
- **Sights follow the shorter barrel:** muzzle and front bead moved back about 4 cm (-0.665 / -0.655), so the aim still lines up.

## v1.31.103 – Round 9 (1.5): Pete's calls queue instead of cutting each other off; praise after the touch-and-go; quieter, more radio

Neil: "Pete cuts himself off when doing the first touch and go circuit when downwind. After the touch and go can Pete praise you then tell you to turn right and head for Dry Fork. Pete's voice volume is a little too loud and can we make it sound more like he's calling on a radio." No story restart; no new save keys; no credits.

- **No more cut-offs:** on downwind the flap-lever, airspeed-arc and "downwind at 300 ft" calls arrive close together and each stopped the one before. A tutorial call now waits for the one playing (its subtitle too, so text and voice stay together); a waiting call is dropped if its step has gone by or it waited over 40 s, and all of them if the radio goes off. The in-flight story calls and the cabin call also wait for a clip that is still playing.
- **After the touch-and-go:** once you are airborne Pete says "Nice touch-and-go, <name>. That is how it is done. Now turn right and head for Dry Fork." ("left" if Dry Fork is on your left; fixed for the step so it never repeats). **No clip yet** (no credits spent): his burble plays and the subtitle shows. Wording to record in Bill's voice: *"Nice touch-and-go, kid. That's how it's done. Now turn right and head for Dry Fork."* (and, only if wanted, the same with "left").
- **Volume:** about 40 % quieter at the radio output (RMS 0.0100 -> 0.0064), same Master x Effects bus.
- **Radio sound:** band 500-2,800 Hz (was 300-3,400), asymmetric saturation for grit, a harder compressor with a fast release so it pumps, the static bed goes through the compressor (it breathes up in the gaps; a little quieter than before), a key-down click plus a carrier burst at the start and a key-up click plus a short squelch hiss at the end.
- QA: `vo` test gains the queue / drop / order, praise line, level and band checks (the cabin check now lets each clip finish).

## v1.31.102 – Round 9 (1, 2): the cabin radio's subtitle sits on the radio; shooting near the fox ends the step

Neil: "move the text box from the cabin radio closer to the radio (on top of it) and make the box slightly smaller" and "after shooting near the fox the next objective should be to return to Irma". No story restart; no new save keys.

- **Cabin subtitle (1):** the call's subtitle box now sits on top of the cabin radio (its bottom edge 10 cm above the set, centred on it; it was 60 cm up and 35 cm to the side) and is about 27 % smaller (width 0.4 x your distance, 0.55 to 2.2 m; was 0.55 x, 0.8 to 3 m). Still turns to face you.
- **Fox (2):** the scare round was only checked on the tutorial's half-second tick, and a round that lands in the dirt beside the fox is gone within a frame or two, so a good "shoot beside it" shot was usually never seen (and you just got "Missed"). The tutorial now sees every round when it lands: a round whose path passed within 3 m of the fox (was 1.1 m, in flight only) scares it. The objective, the goal card and the marker now read "Return to Irma" (walk back to her at the store; in the headset, wave). The "Missed" hint waits for the round to land and now says to aim at the glowing spot in the dirt beside the fox (it said "hold on its shoulder").
- QA: `q40` gains a near-miss, a far-miss and the objective / marker checks.

## v1.31.101 – Pete has a voice: every radio line recorded, played through a radio

Neil: "Go with Bill. Can you add all his lines and add some radio static over the top?" No story restart; no new save keys.

- **Clips:** 93 clips (457 s, mono 24 kHz 64 kbps, 3.5 MB) in `assets/vo/pete/`, voice "Bill" from 3D AI Studio (stability 0.4), one take per call and then cut per line on the pauses (checked by transcribing every clip). `assets/vo/pete/manifest.json` lists each clip with its spoken text, the subtitle it belongs to and where it fires. 95 credits.
- **Which lines:** the cabin call, the job-board call, the tutorial flight calls (first call, flap lever, airspeed arcs, circuit and approach calls, radio check, radio-fitted call, last call), Walt's trail ($5K / $35K / $40K), the in-flight story calls (first hello, first payment, halfway, first snow, north shelf, cache), and the mic-keyed check-in and hint lines.
- **Reworded for speech:** where the subtitle carries the pilot's name, a $ amount, a day count or a control hint, the clip drops it ("That you, kid?", "You still owe a fair bit", "I put in half"); the subtitle keeps the full text. A sentence with no clip (e.g. "Point at it.") is just shown.
- **Radio chain (WebAudio, no new asset):** 300-3,400 Hz band-pass, soft clip + compressor, a crackling static bed under the voice, a squelch click as the key goes down and a hiss tail when it lets go. Positional: from the Cub's COM radio (follows the Cub) or the cabin set. On the Effects bus (Master x Effects volume); cut mid-clip if the radio goes off.
- **Timing:** the subtitle and the pause before the next line follow the clip length (never shorter than the wrist pages need). No audio running, a clip not loaded or missing, or a line with no clip: the old burble and timing, unchanged. Clips are fetched in the background (the tutorial set first, then the story set).
- QA: `vo` test (every Pete line variant has a clip, all 93 load, no 404 but the favicon, band, triggers, cut-off, fallback); `q40` unchanged.

## v1.31.100 – Round 9: a new low-poly 1892 carbine replaces the Winchester

Neil: "Do you think we can replace the new Winchester model?" (and "very stubby": long barrel, slim stock). No story restart; no new save keys.

- **Model:** `assets/winchester.glb` (4,273 triangles, one 1K colour map, 228 KB), generated from Neil's liked low-poly reference (Prism 3.1 image-to-3D, then Smart Low Poly), replaces `assets/lever-rifle.glb` everywhere: the store shelf, slung on your back, Irma's table, in the hand and on the cabin / Cub racks all clone the one in-game rifle.
- **Proportions:** mapped into the existing rifle space piece by piece, so every v0.44 point stays put: muzzle -0.705 m, butt +0.33 m (1.035 m overall), the trigger and loop where they were, the support hand under the forend. The barrel and tube section is stretched (about 1.18x) so the barrel runs about 60 % of the length, the receiver is tightened, and the stock is slimmed (about 30 % narrower, 35 % shallower at the butt).
- **Lever:** the guard and finger loop are cut free of the receiver as their own part, pivoting on the top of the guard's front arm (the lever's front), through the existing 0.9 rad lever stroke. B / Y (the existing lever cycle) works it; the trigger hand rides the loop down and back, attached the whole way. The trigger blade is its own part on the existing trigger pin. The loop's grab zone moves to the new loop centre. The hammer is not animated (it is part of the body).
- **Unchanged:** the hand holds and Pose Lab poses (handsexact hash identical), the wrist curl box, bolt / gate / round, sights zero, aiming, recoil, save keys.
- The old `lever-rifle.glb` is removed; CREDITS updated.

## v1.31.99 – Round 8: close trees no longer flicker or pop as you move

Neil (r8 tutorial item 2): "Trees are still flickering up close." No story restart; no new save keys.

- **Cause (measured, not guessed):** every 3D tree is drawn in up to two levels of detail while it hands over from one to the next. The next, simpler model was put in the draw lists 12 m BEFORE its hand-over band and drawn fully solid there, behind the detailed one. In a forest the detail radius shrinks to fit the triangle budget, so in practice nearly every tree within 100 m was the detailed model with the simpler one poking through it (extra branch skirts, a lump over the trunk). As you walked, trees crossed that 12 m ring at each list rebuild (about 3 times a second) and the extra pieces snapped in or out; on top of that the hand-over bands moved a step at every rebuild, so the dissolve pattern on the trees in a band jumped at the same rate. A same-camera before/after test of each rebuild: 2,267 popped pixels over 33 rebuilds before, 63 after (960x540, three walks through the densest stand).
- **Fix:** the incoming model now dissolves IN over the outgoing one's band, cell for cell where the outgoing one dissolves out, so there is only ever one model per spot and nothing changes when the lists rebuild. The band edges and density values now glide to each new value over a third of a second instead of stepping. The forest lists follow the title-screen camera while it is the one drawn. Same triangles and draw calls (the lists are unchanged); trees look the same, minus the stray extra pieces.

## v1.31.98 – Round 8: open the cargo door before loading Dad's box; real grab handles on the Cub's rear doors

Neil (r8 tutorial 8): "Add opening the cargo door to the tutorial before loading the box, and a handle for the passenger door." No story restart; no new save keys (the step is a sub-state of the existing box step, nothing new is saved).

- **Handles:** the passenger door (the lower rear door + window, `rcg`) had no outside handle at all and the cargo / baggage door (`rbg`, behind the back seat) only a 2 cm stub. Both now have a real 12 cm pull bar on two posts.
- **Grip (headset, on foot):** squeeze within 15 cm of either bar and the door is yours: the glove is posed in a fist round the bar (a fist round the bar along z for the passenger door, round the upright bar for the cargo door) and rides it, and the door follows your hand through its whole swing (the passenger door about its bottom hinge to 77 deg, the cargo door about its aft hinge to 112 deg; the hand-to-bar gap stays 0 in the test). Let go past a quarter open and it settles on its stop; below that it swings shut. The hand lets go if it gets 40 cm from the bar. The old squeeze-to-toggle (desktop click / E) is unchanged.
- **Tutorial:** with Dad's box in hand at the Cub the step now says "Open the Cub's cargo door: grab the handle at the back of the Cub and swing it open" (desktop: "E by its handle"), with a floating label on the cargo door handle. The box will not load onto the back seat until a rear door is open (letting go over the seat with the door shut drops a cue; E by the Cub opens the cargo door first and loads on the next E). Once it is open the line goes on to "Put it on the Cub's back seat". Old saves in that step just see the new cue.
- QA: `q48` (grip, follow through the swing, settle, shut for both doors), `q40` extended (door-first gate).

## v1.31.97 – Round 8: no more falling through the Cub's wheel when you look around

Neil (r8 bug): "Standing on the wheel while refuelling and looking around, I fall through it, then pop back on when I look at the fuel port." No story restart; no new save keys.

- **Cause:** the "what am I standing on" test used the point under your EYES, and the tyre top is only a 20 cm circle. Your eyes sit about 9 cm in front of your neck, so turning your head swung the test point across the circle (and leaning a little did the rest): the support was lost, you dropped to the step 33 cm lower, and looking back at the port brought it back.
- **Fix:** the test point is now your neck (the eye point 9 cm back along the way you face), so it does not move when you only turn your head, and once you are on a step or the tyre you keep it out to 24 cm beyond the edge (leaning for a cap). Walking or leaning well off still steps you down. Same for the steps. The ground and the float deck are untouched.
- New QA `q47` (a full head turn on the tyre, a lean, a step-off; fails on v1.31.96).

## v1.31.96 – Round 8: an eased crouch in the headset, and the shoulder stow zones follow you down

Neil (r8 tutorial 5, 6). No story restart; no new save keys.

- **Crouch (6):** with the headset on, the right-stick crouch (and the stick-click toggle) now follows the stick depth with a critically damped, speed-capped ease (about 0.28 s time constant, at most about 1 m/s down or up, peak accel about 12 m/s2, never overshoots) instead of a straight 0.15 s ramp that jerked at the start and the stop, and with every flicker of the stick. Full crouch is the same 0.5 m. Desktop `C` keeps the old short ramp (this keeps the handsexact hash byte-identical; `FOOT.easeAlways = true` turns the ease on anywhere).
- **Shoulder stow (5):** the zones over your shoulders (the pack's right shoulder, the left-shoulder pack strap, the slung rifle's reach, and the let-go-by-your-head sling) were fixed distances from your head, but a crouch (stick or real) leans the shoulders further down and back. They now stretch with how low your head is: at a 0.5 m drop they reach 25 cm lower, 8 cm further behind, 15 cm further out and 10 cm wider. The head-drop counts the stick crouch plus a real one (the headset dropping below its start height). Upright, nothing changes.
- New QA `q46`: the crouch curve (monotone, speed, accel, full depth, back up) and the zones.

## v1.31.95 – Round 8: Irma's table stays, the box is talked over with Irma first, and the pack's rifle is the real Winchester

Neil (r8 tutorial 4, 6.5, 7). No story restart; no new top-level save keys (one nested flag, `STORY.said.tut.h.bq`, = "talked the box over with Irma").

- **Table (6.5):** Irma's table (TUT_TB) was only shown up to the supplies step, but Dad's box sits on it from the flight until the box hand-over, so the box floated. The table is now shown through the whole stretch ("dadbox" included).
- **Box flow (7):** after the flight the "confirm box" floating label no longer appears at once. You first talk to Irma about the box (the existing box card; wave or E); when that talk finishes the label shows. Walking away mid-talk no longer ends the box talk. A save at the box step with the box already on Irma's table asks once more.
- **Winchester (4):** the rifle lying beside the pack at Irma's is now a clone of the carried v1.31.84 Winchester model (not the placeholder boxes), laid beside Dad's box on the tabletop.

## v1.31.94 – Round 8: the tutorial fits the radio before the refuel

Neil (r8 tutorial 3): "Re-order the radio install after fixing the Cub, then refuel." No story restart; no new save keys.

- The Cub steps are now: walkaround, fix, fit the radio (Pete's free one from the hangar bench), refuel, then climb in. The chapter goals keep their letters (G, the radio, now comes before F, the refuel).
- A save left at the old refuel step with no radio fitted goes back to the radio step; skipping the radio step with the skip key now fits it as the natural advance does.
- Pete's line at the airstrip: "Fix her up, fit the radio, then refuel her and fly over to Dry Fork".

## v1.31.93 – Round 8: the flap lever is easy to find and grab (tutorial target 17 cm wide, the grab zone 16 cm, working the lever counts)

Neil (r8 tutorial 1): "It's hard to point at the flaps lever and progress the tutorial." No story restart; no new save keys.

- **Tutorial target:** on the downwind leg the "find the flap lever" step now completes when your pointing line passes within 17 cm of the T-grip (was 5 cm; looking: 10 cm, was 3), from up to 2.5 m (was 1.6), held 0.4 s (was 0.8). The orange ring on the lever is twice the size (7.5 cm).
- **Real movement counts:** gripping the lever or changing the flap notch (the `]` / `[` keys too) completes the step at once.
- **Grab zone:** the lever's grab reach is 16 cm round the T-grip (was 10), and its hover ring 7 cm (was 4.5). The trim crank and the stick keep their own, nearer wins.

## v1.31.92 – Story: Walt's last camp, his final notes, the charter cash, and Dad comes home to the corkboard

Neil (t416u Story, the Gordon-free storyboard, ending A). No story restart; no new save keys (`STORY.said.wcamp`, `wcampD`, `wfin`, `wcashg`, `wfound`, `wfoundD`).

- **Walt's last camp** stands 0.95 km NNE of the Skywagon, down the drainage, once Bill has called: a blue tarp lean-to, a cold fire ring, his pack, an orange flag on a pole, and a log table with his last notes and a brown envelope on it. Walking up to it on foot (25 m) finds it: journal, music, map pin.
- **His last notes** (two pages; VR grip, trigger turns the page; desktop E, `,` `.` pages): he turned his ankle on the scree, camped, and went on at first light. Reading to the last page ("I'm proud of you. I nearly made it, kid.") puts them in your pack. The papers stay on the table, so you can always read them again.
- **The charter cash**: the envelope is $2,500, the prospector's half up front, meant for the note. Taken once (`wcashg`), no double pay.
- **The corkboard completes**: walking up to Walt's corkboard in the hangar with his notes pins them, turns the middle card to "FOUND. HE NEARLY MADE IT.", adds the pinned sheet, the footer reads "Dad came home.", the map note and journal update, and the goal list finishes.
- **Both orders work**: pay the note first (Voss at the board, "the search for Dad goes on") then find him, or find him first and settle the note after (Voss then says "and you brought Walt home"). Nothing blocks the other, and the goal ladder follows whichever is next.
- The goal ladder's step 19 now asks you to read his notes at the camp, then to bring them home.

## v1.31.91 – Story: Walt's trail, $40,000 – Bill's sighting, the Skywagon, and Dad's note

Neil (t416u Story, the Gordon-free storyboard). No story restart; no new save keys (`STORY.said.r_w40`, `wsky`, `wskyD`, `wnote`).

- **$40,000 chalked: Pete on the radio.** Trapper Bill, chasing a wounded elk up the north ice, saw cream and red in the trees off the north end of Walt's wands. "That's the Skywagon, kid."
- **The Skywagon** (a Cessna 185, cream with a red stripe, wheels dug in, nose over, the door hanging open, a bent prop) appears off the shelf once that call has played. It sits at the north-east end of the shelf, 135 m off the centre line, because the ground off the very north end is a 45-degree wall; Bill's line still says "off the north end of the wands".
- **Walking up to it** (within 30 m, on foot) finds it: journal, music swell, map pin. **Dad's note** is on the pilot's seat (VR grip or desktop E): wheels dug in, radio dead, walking for the prospector's camp, NNE down the drainage, "Should have called the kid." The goal says read the note, then follow his trail.
- The map and the corkboard's "FOUND" card update with it. The Skywagon is hidden until Bill has been heard, so a player who lands on the shelf early finds nothing.
- Act (pay multiplier) is left alone: finding Dad does not end the story bonus on jobs, so finding him before the note is paid can't slow the payments.

## v1.31.90 – Story: Walt's trail, $35,000 – Pete and the ski shelf (Act 2)

Neil (t416u Story, the Gordon-free storyboard). No story restart; no new save keys (`STORY.said.r_w35`).

- **$35,000 chalked: Pete, over the radio.** From Walt's old chart tube: a snow bench under the ridge on the north ice that Walt staked with orange wands, the only flat ice up there. Land uphill, shut down, and the skis freeze in. Pete puts in half on the wheel-skis and stacks a search cache on the Home pad.
- This starts the **existing** Act 2 systems unchanged: the shelf on the map, the wheel-skis at half price on the hangar catalog, the four-piece cache on the Home pad, landing on the shelf, pitching the cache, and pouring its fuel.
- A save from the old story that was already in Act 2 has this call counted as heard (v1.31.85), so its shelf and cache carry over.
- **Dad's letter** now sits in Irma's held-mail cubby at the new Dry Fork post office (v1.31.88's `POST_CUBBY`: the brass-edged middle pigeonhole behind her counter), poking out a little, in place of v1.31.87's stand-in cubby box on the old store counter (removed). If there were no post office it would fall back to beside Irma.
- CONTROLS.md: the Polaroid's row no longer says it's on the stump (it's on Irma's shelves since v1.31.88).

## v1.31.89 – Round 7: the pack is a 3D grid (10 x 15 x 4 cubes); items go in over your shoulder

Neil (round 7): "Should we make it a 3d grid based system ... each item takes up a certain amount of cubes ... The player can place an item over their shoulder and if there's space in the bag, it will be added." No story restart; no new save keys (the same `pack.it` / `pack.ip` / `pk2`). Old saves migrate on load.

- **The grid (`PKG`):** 3.3 cm cubes, 10 wide x 15 tall x 4 deep = 600, filling the pack's inner box (0.35 x 0.51 x 0.13 m). Neil's 4 x 10 x 20 suggestion was the right shape. 20 long at this cube size would be 0.66 m, taller than the bag, and bigger cubes would round small things (a jerky packet, a bar) up to far more room than they take. The 4-deep axis is the bag's real 13 cm depth.
- **Footprints:** each side of an item = whole cubes, rounded up (a side up to a quarter cube over still rounds down), e.g. beans 3x3x3, tarp 8x3x3, first aid 5x4x3, canteen 3x6x3, rope laid on its side 5x5x2, jerky 3x5x1, scope 9x2x2. Turns are quarter turns (ry 0 / 90) and upright or on its side, so the box test, the auto-place and the drawing are all on the cubes (`pkxExtS`, `pkxAtC`, `pkxPlaceP`, `pkxAuto`, rewritten in place).
- **Placing by hand (open pack):** the item snaps to the cubes nearest your hand. Clipping another item, it moves to the nearest free block within 1 cube, else NO ROOM THERE and it stays in your hand (as before). The green fits tint uses the same test.
- **Over the shoulder (new, VR, pack worn):** let go of a pack item behind your shoulder (the same zones you reach for the pack) and it goes into the first free cubes (lowest, then back, then left; upright first, else on its side). No room: a strong buzz, "NO ROOM IN THE PACK FOR THE ... (n % FULL)", and it stays in your hand. Belt and chest slots still come first.
- **Auto-place order:** when several items are placed at once (a load, a repack) the biggest go first.
- **% FULL** is cubes in use / 600.
- **Migration:** a saved layout that is already on the cubes loads exactly. An older free-form layout is repacked onto the grid (biggest first). Anything that no longer fits is taken out of the pack and dropped by the cot in the cabin (on load) or at your feet (in play), with a line saying what and where (also in the boot log). Nothing is lost.
- The open-pack black bars stay gone (v1.31.84).

## v1.31.88 – Round 7: the Dry Fork store on shelves (food, hunting, fishing, outfitting); Irma is the postmaster

Neil (round 7): "Shelves for food, hunting gear, fishing gear and other items ... price tag and label ... grip to pick up with a description, trigger to buy ... move Irma to the other side of the store, she's the postmaster." No story restart; no new save keys (pack items bought go through the existing pack save, gear and tackle through their own flags).

- **Layout:** two 2 m shelf units on each side of an aisle from the strip door (shop frame lx 0.6 / 3.1, lz -1.4..3.2), 3 boards each under a header sign: FOOD, OUTFITTING, HUNTING, FISHING. The old rifle rack, its tags and the Dry Fork tackle bench's rod rack/tags/sign are gone. The stove corner moved to the hangar side, the kegs and feed sacks to Hank's back corner. Two more lamps light the aisle and the post office.
- **Stock:** the rifle, binoculars, ammo and all eight Dry Fork tackle items moved onto the shelves (same items, prices and buy code). New, all with a use already in the game: beans $3, chocolate bar $2, jerky $4 (food), Polaroid camera $35, first aid kit $25, signal flare $15, flashlight $12, cigarettes + lighter $6, tarp $20 (the pack items). The rest of the shelves is dressing stock.
- **Tags:** one atlas of 0.12 m paper tags on the shelf lips (name, $ price, OWNED / POUCH n / tackle state), redrawn twice a second near the store.
- **Grip, look, buy:** gripping a shelf item holds it in its Pose Lab grip (the pack items use their pack grips) and shows a floating card over it (name, price, description, wallet, "PULL THE TRIGGER TO BUY - LET GO: BACK ON THE SHELF"). The trigger on that hand buys it with the usual price check, buzz and Hank's thanks. A bought pack item stays in your hand as the real item (put it over your shoulder to pack it). The rifle goes on your back, binoculars on your hip, rounds into the pouch, tackle into the kit. The shelf copy goes back. Letting go without buying sends it back to its place. Desktop: E picks up the item you look at, B buys, E puts it back.
- **Catalog:** unchanged and still works. It lists all 20 shelf items; ordered items are laid out on the tackle bench at the end of Hank's counter and paid with the bell.
- **Irma:** moved to a post office on the back wall (counter, 9×5 pigeonholes, mail sacks, parcels, a postal scale, sign "POST OFFICE / DRY FORK - IRMA, POSTMASTER"). She is always there now, with postmaster lines outside the tutorial. The tutorial table (Dad's box, the pack, the rifle) stands beside her counter (`TUT_TB` 4.6, -3.5). The pest-quest talk and the tutorial run as before (q40 passes unchanged).
- **Held-mail cubby:** the middle pigeonhole behind Irma's counter is brass edged and left empty for story letters. `POST_CUBBY` gives its shop-local spot and `.w` / `.ry` (world position, facing) once the store is built.
- Hank's lines point at the shelves and the trigger instead of the rack and the bell.

## v1.31.87 – Story: Walt's trail, $25,000 and $30,000 – Irma's post cubby and Dad's letter, and Voss

Neil (t416u Story, the Gordon-free storyboard). No story restart; no new save keys (`STORY.said.r_w25`, `r_w30`, `wlet`).

- **$25,000 chalked: Irma, the Dry Fork post** (this one prefers the cabin radio, like Pete's $5,000 call; after about 4 minutes in the air it comes through on the Cub). She has a letter in her cubby in Walt's hand, left on her counter the morning he flew and never posted.
- **The post cubby** sits on Irma's counter in the Dry Fork store (her new store spot). Walt's letter is in front of it once she has called: pick it up (VR grip, or desktop E). It says he was short on the note, a prospector wanted a cash drop past the north ice (full tanks and two cans), and "When I'm back I'm going to call you." No Gordon. It goes in the journal and on the corkboard card.
- **$30,000: Eleanor Voss.** "This isn't about the note. Not only." She pushed Walt hard all summer, wishes she'd given him more time, and won't push you the way she pushed him.
- The goal points you to the letter at Irma's while the next call is still to come.

## v1.31.86 – Story: Walt's trail, $10,000 to $20,000 – Mae, Dawson, Kowalski, and the Goat Bench dead end

Neil (t416u Story, the Gordon-free storyboard). No story restart; no new save keys (the calls' own `STORY.said.r_w10` / `r_w15` / `r_w20`, and `wbench` for Goat Bench).

- **$10,000 chalked: Mae, Dry Fork.** The week before he went, Walt took the north survey sheet out of her dad's drawer. A prospector wanted a drop past the ice, for cash and off the boards.
- **$15,000: Dawson, Ridge camp.** Late on 28 August, with the ceiling on the deck, a cream-and-red 185 crossed the ridge low and heavy, heading north-north-west. "That's the heading for the ice."
- **$20,000: Ranger Kowalski.** The search ran nine days over the valleys, the river bars and the passes, and nobody flew the north ice. Folks asked about the old wreck at Goat Bench.
- **Goat Bench** is a dead end you can visit. After Kowalski's call, walk up to the old white-and-blue wreck (or stop the Cub by it): it's logged, pinned on Walt's corkboard as the dead end, and marked "checked - not him" on the map.
- **Walt's map** picks up the trail in pencil: "last out 28 Aug" at Home, the north sheet at Dry Fork, Dawson's line from the Ridge towards the north ice, and the Goat Bench check.
- These calls come over the Cub's radio, or the cabin radio rings if you're in the cabin. They play in order: chalk $20,000 at once and they come one after another.

## v1.31.85 – Story: Gordon and the Norseman are gone – the search is for Walt alone

Neil (t416u Story, the Gordon-free storyboard). No story restart; no new save keys (one new flag under `STORY.said`: `wmig`, the one-time migration mark).

- **Removed:** the Norseman wreck, its rag trail and mail sack, the cowling glint on the north ice, Gordon's logbook and letter, Harold Voss's card and the write-off / refund, the towns' Gordon gossip (and the radio call that pointed you at it), the Gordon notes and pins on the paper map, and the Gordon radio calls (Pete on the cowling, Dawson's flash, Voss on Harold, Pete at the wreck).
- **Walt's corkboard** is the search for Dad: Walt in the middle (the Skywagon, cream with a red stripe, "Aug 28 - never came home"), his logbook's last line, then one card per radio call on Walt's trail ($5,000 to $40,000 chalked), and the Goat Bench wreck as the one dead end. The card says "FOUND. HE NEARLY MADE IT." once he's home.
- **The photo on Walt's desk** is now Dad, you and the Skywagon at the home strip.
- **Act 2** (the ski shelf, wheel-skis at half price, the search cache) now starts from Pete's $35,000 call on the trail, not the cowling.
- **The epilogue:** once note 1147 is paid, Eleanor Voss meets you at Walt's board (she says so on the radio), with no write-off. The board becomes the MacRae Air Service board. It happens whether or not Walt has been found yet, and the trail carries on after it.
- **Goal ladder:** rewritten for the trail (21 steps): the letter, the logbook, the photo, a first job, a payment, each call, then the skis, the cache, the shelf, the Skywagon, his last camp, bringing him home, and the paid note. The truck tutorial's step moved from 17 to 99.
- **Saves:** a save from the Gordon story carries on along Walt's trail. Its old flags are ignored. A save already in Act 2 counts Pete's $35,000 call as heard, so the shelf and cache carry over. The Gordon lines come off its journal, and the Norseman finds come off the discoveries. A save that already ended (written off) stays ended, and since its note is settled, the trail's calls come to it in order.
- Pete's check-in on the radio now tells you about the next call on the trail.

## v1.31.84 – Round 7 small fixes: empty crate, store rifle, bag bars, wildlife across the map

Neil (t416u). No story restart; saves carry forward. Cabin jerky is stored as `d.cab.jk` on the existing cabin object (not a new top-level save key). Mid-play saves without `jk` get two packets of jerky on the cabin bench once. The jay's perch after you spot it is session-only (it starts at the hangar every load).

- **Crate and Polaroid:** the food, Polaroid and other sale items no longer sit on the supply crate outside the cabin, and the stump Polaroid display is gone. The crate is an empty prop. Two packets of jerky sit on the cabin bench (grab and eat as before). The Polaroid and the rest of the food are at Irma's. A new story (`tutStrip`) puts the bench jerky back.
- **Store rifle:** the rack at Irma's now shows the real in-game Winchester (the same model you carry), not the placeholder boxes, including after the GLB skin loads.
- **Open pack:** the two black front bars no longer show when the pack is open (they stay on the closed pack). The open interior is the same canvas as the walls, with no dark liner.
- **Wildlife:** the field-guide animals are scattered across the map in habitat (rivers, lakes, woods, meadows, alpine), not around the hangar. The pest-quest fox and golden eagle, and the osprey / eagle posts, are unchanged (the tutorial still moves the fox and eagle). Moose and common loon are added at the end of the guide (24 species; existing page indices stay). The hanging "HANGAR LAWN" line is gone.
- **Jay:** one jay stays at the base. By day it flies a circuit at the current home; at night it perches still and sleeps. After you spot it (binoculars, or looking at it on foot within 22 m) it flies to the next of three perches (hangar rail, cabin roof, strip-side post). It starts at the hangar every session.

## v1.31.83 – Story: the Walt trail begins (a radio call every $5,000 chalked), and the logbook's last line is back

Neil (t416u Story 1, storyboard approved). No story restart; no new save keys (a heard call is the radio's own `STORY.said.r_<id>` flag).

- **The trigger:** each time the payments chalked on Walt's board (the note) cross another $5,000, the next Walt-trail call comes in. Strictly in order: a save already past several steps gets the next call only, then the next. Nothing until the tutorial is over.
- **The radio rules:** a call rings. In the Cub with the radio on it comes over the aircraft radio (hand mic / '). On foot within 12 m of the cabin set it rings there: pick up the mic (grip it, or a trigger with your hand on it / E by the set). Otherwise it waits for whichever radio you get to first. Cabin-first calls hold for the cabin through 4 minutes of flying, then the Cub takes them. Missed calls ring again as before.
- **$5,000 - Pete (cabin first):** he pulled Walt's fuel book. On 28 August the Skywagon was filled to the brim with two extra cans, and there was no job in the log. "He took a cash job off the books, somewhere a long way out."
- **Walt's logbook** ends with "Still looking. North ice." again (after "Should call the kid."), so the cork board and the read-line quote what the book says.

## v1.31.82 – Round 6: auto quality no longer dissolves the trees close to you
- Neil (round 6): close 3D trees (inside 100 m) flickered, mesh and colours, in a screen recording. The v1.31.67 tree changes were reverted first (v1.31.78); this is the cause I could measure.
- **Cause.** Auto quality (on by default in VR) steps the forest density down when the frame runs over budget (and back up about 10 s later; the wait doubles if it bounces). The density step thinned trees at EVERY distance, so each step dissolved trees 5-70 m from you out and back in. Measured on a still view with the step at 45 %: near-tree pixels −27 % at 15 m (a tree 15 m away vanished, screenshots r6-trees-*), and −9 % at 80 m. Ruled out by measurement: depth z-fighting inside the trees (0 pixels differ between near plane 0.1 and 0.3 at 20 and 100 m), the sway (no effect on flicker), instance repacks (a few tens of pixels in 500 k), buffer overflow (never full).
- **Change.** `wildlife/tree3d.js`: auto quality only thins trees past 70 m (full effect from 150 m); inside 70 m every tree keeps the density you chose in MENU, Graphics, Tree density. Same step now: near-tree pixels +4 % at 15 m (the freed triangle budget lets near LODs reach further), no tree disappears. The pack lists, the LOD budget and the shaders (mesh and impostor) all use the same distance rule.
- No new save keys, no story restart. Flicker counter, same near views: 1568/430/367 flips before, 1580/429/349 after (unchanged: the remaining shimmer is thin-branch edge aliasing under MSAA).

## v1.31.81 – Round 6: sky cover polish (overcast greyer, only visible clouds drawn)

- The overcast deck is a darker grey and the storm towers darker still, so the bright sun-lit slivers that showed in light overcast are gone.
- Only the clouds that are showing are drawn: the 220 deck clouds are ordered by cover threshold and the mesh draws just the prefix that is up (`im.count`). A clear or scattered sky draws 64-89 clouds (as many triangles as before v1.31.80); overcast and storm draw all 284.
- Measured (swiftshader, 960x540, same view): triangles clear 397 k before / 399 k after, scattered 402 k / 409 k, overcast 416 k / 501 k, rain 418 k / 505 k, storm 420 k / 506 k; draw calls identical (all clouds stay one instanced draw). The cloud update (twice a second) costs 0.07 - 0.47 ms, nothing per frame.
- No story restart; no new save keys.

## v1.31.80 – Round 6: the sky now shows the weather (cloud cover, storm cells, lightning from them)

Neil (round 6, item 2): "there was a thunderstorm but on only a few clouds about and mostly clear skies." No story restart; no new save keys (the cover rides in the existing weather `P` array; a save from before it loads at the state's own cover).

- **What was wrong:** the cloud layer was the same 46 scattered cumulus (and 12 peak caps) in every weather. Weather only greyed the sky and lowered those clouds, so a thunderstorm was a grey wash over a few clouds. A storm could also build out of a clear sky, and the lightning struck at random bearings, not from anywhere.
- **Sky cover (new `cov` channel, 0..1, eased like the rest over the same ~2 min time constant):** clear = 1-2 oktas (~15 cumulus), few cloud (new state), scattered cloud (new), broken cloud (new), light overcast, low cloud + mist, rain and storm = a full deck. Each cloud has its own threshold and grows from nothing as the cover passes it, so a change is a slow build, not pops. 220 flat deck clouds (a shade greyer than the white cumulus) fill in broken to overcast; the high layer (Settings > clouds HIGH) thins with the cover too. Weather effects OFF keeps a fair scattered sky.
- **Per state:** the cover, sky grey, light dimming, cloud-deck height, fog and rain follow each state (the METAR cloud groups match). Sun/sky dimming and the night-sky star/moon cut now follow the cover too.
- **Storms:** a thunderstorm now only builds out of a sky that is already mostly covered (broken, overcast, low cloud or rain), never out of clear. Six tall dark cumulonimbus cells grow with the storm, appear round you (one within ~1.4 km), drift with the cloud and are replaced if they drift away. **Every lightning strike now comes out of one of those cells** (nearer cells more often), under the cell, from its base to the ground; thunder still follows at 343 m/s. The rain, fog, thunder and distant rain showers are unchanged.
- **Kept:** the v1.31.58 rain-cloud cockpit fix, the cockpit guard, and no wind. The deck stays above a Cub flying low (it comes down 55 % as far as the cumulus).
- **Cost:** +~60 k cloud triangles in one instanced draw (all clouds were already one draw); the cloud update (twice a second) is ~0.2 ms; nothing is allocated per frame. Test: `r6/wxcheck.cjs` (cover per state, storms only from covered sky, strikes under cells, smooth transition, save compatibility).

## v1.31.79 – After Dad's box, Pete calls on the cabin radio and points you at the job board
- **Job-board call (t415u 3):** once the torch and knife from Dad's box are holstered, the cabin radio rings. Pick up the mic (same as the first cabin call: grip it, or E on desktop) and Pete talks: the bank letter, start making money if you want to keep the business, and the job board on the hangar wall. When he signs off, chapter N (the job board) continues as before.
- No new save keys. A save already past M (on the job board or later) never rings this call. A mid-box-open save gets it when the box is finished. No story restart needed.

## v1.31.78 – Round 6: tree changes from v1.31.67 reverted
- Neil (round 6): the far-tree and LOD changes of v1.31.67 are reverted (wildlife/tree3d.js is exactly as it was at v1.31.66): far coverage edges and fades, un-swayed dither, the incoming LOD drawn deeper, the single head point. The cockpit guard from v1.31.67 stays. The close-tree flicker (0-100 m) is handled next.
- No new save keys. No story restart needed.

## v1.31.77 – Round 5 T9 + T10: Dad's box is there before you arrive, and you grab it like cargo
- **T9:** Dad's box now sits on Irma's table from the flight on (steps fly to the Irma talk), at the far end of the table clear of your pack, not when the talk ends. It does not show at the cabin/Pete steps.
- **T10 (VR):** squeeze the grip with your hand on the box to take it, like the Cub's cargo. It stays in your hand (no more floating in front of you). Let go over the Cub's rear seat to load it (the ghost shows where) and strap it in as before. At the cabin: over the bench puts it there (opens the box), over the truck cab/tray stows it. Anywhere else it drops to the floor and can be grabbed again; over Irma's table it goes back there. Pointing at it with the trigger still works as a fallback. Desktop is unchanged (E).
- No new save keys: the box state lives in STORY.said.tut.bx (a new value 'drop' that falls back to the table or the Cub on reload). No story restart needed.

## v1.31.76 – Round 5 T6 + T7: the trail glow advances, and the fox runs after the shot

Neil (round 5, tutorial T6, T7). No restart; no new save keys (the waypoint step and the run timer are in memory).

- **T6:** the sneak step used to show one glow at the trail head until you were near the rocks, and walking through it did nothing. Now it is one glow at a time: the trail head ("Trail to the rocks"), then the bend halfway along ("Follow the trail"), then the rocks ("Hide by the rocks", the hiding point). Walk into a glow (within 2.2 m) and it moves on. If you cut across the wood and get nearer a later point, it skips ahead.
- **T7:** after the shot the fox now **runs**: it stays in its flee state (run speed 7 m/s, run animation) for up to 9 s, about 50 m, until it is well clear. Before, the flee distance was the crouched-sneak scare distance (6 m), so the flee ended after about 10 m and it walked off. It is still unhurt and "bolts for the brush, unhurt and wiser".

## v1.31.75 – Round 5 T8: the fox's wood is permanent

Neil (round 5, tutorial T8). No restart; no new save keys (nothing is saved).

- **Cause:** the spruce wood round Clover's clearing east of Dry Fork was built and shown only while the tutorial's animals were out, and hidden again when they went home or the tutorial ended. Games that skipped the tutorial or were past it never had it.
- **Fix:** it is now built once the world is up, in any game and any tutorial state, and **never hidden**: not when the animals go home, not at the end of the tutorial, not by distance (only the normal fog fades it). 280 spruce, the rocks and the trail are one instanced mesh and two meshes, so the cost is small.

## v1.31.74 – Round 5 T5: right stick click toggles crouch

Neil (round 5, tutorial T5). No restart; no new save keys (the toggle lives in memory only).

- **Bindings checked first:** on foot, the right stick click (Quest button 3) did only one thing: with the **rifle in your right hand** it fed the grip-angle adjust (click held + stick up/down). Otherwise it was unbound. The left stick click is run. A and B are re-centre and the grab ray. In the Cub the right click isn't used.
- **Change:** with no rifle in the right hand, **clicking the right stick toggles crouch** (full crouch, a tick of haptics, a "CROUCH ON / STANDING" line). Click again to stand. Pushing the stick down still gives analog crouch, and the toggle clears when you board the Cub. With the rifle in the right hand the click still adjusts the grip angle, as before.

## v1.31.73 – Round 5 T4: Dry Fork approach on the reciprocal runway

Neil (round 5, tutorial T4). No restart; no new save keys.

- The tutorial's Dry Fork landing now always comes in from the **south end, heading north** (the reciprocal of the old approach from the north end). Before, the end was whichever you were nearer to, which from Home was the north end, heading south.
- "Line up here" gate: 520 m south of the strip and 45 m up. The ground climbs to a ridge about 600 m out, so the old 650 m gate would have been inside the hill. The "Runway" glow marks the south threshold and "Touch down here" is 120 m in from it.
- You count as lined up only heading north within 18 degrees of the centreline. Pete's call reads "land heading north today - fly round to the glowing gate south of the strip", and the "swing round" hint says the same.
- Deviation: the approach is an uphill landing (the strip rises about 2.7 m north). It is a short, mown strip, so that is fine, but it is worth a headset check.

## v1.31.72 – Round 5 T3: on the circuit, find the flap lever, and Pete explains the airspeed indicator

Neil (round 5, tutorial T3). No restart. No new save keys: the ticks are `STORY.said.tut.h.fp` and `.av`.

- On the Home touch-and-go circuit's **downwind** leg, Pete first asks you to find the **flap lever**, up on your left by the window. An orange ring sits on its T-grip. Look at it (desktop) or point at it (VR) for 0.8 s. Pete then says "that's the flap lever, one notch at a time" and tells you the keys.
- Then the ring moves onto the **airspeed indicator** and Pete talks through its markings, one every 6.5 s over the radio:
  - **white arc**, 33–70 mph: the flap range;
  - **green arc**, 42–120: normal flying;
  - **yellow arc**, 120–153: caution, smooth air only;
  - **red line** at 153: **Vne**, never exceed.
- The downwind leg doesn't complete until both are done; extend downwind if you need to. A reload far from Home skips them, as the circuit itself is skipped.

## v1.31.71 – Round 5 T2: read the RFM before the park brake comes off

Neil (round 5, tutorial T2). No restart. No new save keys: the tick is `STORY.said.tut.h.rf`, inside the tutorial's own state.

- In the tutorial's engine-start chapter (H), after the COM radio and the radio check there is a new item before the park brake: **read the RFM**. Open the clipboard's RFM tab (it is highlighted) at the **TAKE-OFF** chapter. Desktop: N, then , and . to turn pages. VR: lift the clipboard and tap the tab. Keep the page up for 2 s.
- The orange start ring sits on the clipboard until you lift it.
- Until the page has been read, the park brake won't come off. Released early, it sets itself again with "NOT YET - READ THE RFM FIRST…". Once read, a recap of the take-off shows, and the park brake is the last item as before.
- Other RFM chapters don't count. A save made mid-chapter H simply asks for the RFM at that point.

## v1.31.70 – Round 5 T1: the cabin radio is off the logbook, and picking up the mic answers Pete

Neil (round 5, tutorial T1). No restart; no new save keys.

- **What was wrong:** the cabin radio stood on the edge of Walt's green logbook. The two z-fought, and the hand mic lay on the book, so in VR a grip there could pick up the logbook instead of answering. The radio kept ringing and Pete stayed silent.
- **Fix:** the radio moved 14 cm along the desk (between the logbook and the lantern), clear of every story item (checked by bounding box). Picking up the mic answers at once: grip on the mic or the set (or a trigger with your hand on the mic), or E on desktop. Pete starts his first line straight away, with no separate key. The old point-and-trigger and look-for-a-moment answers still work.
- The ring now sits on the mic and reads "Pick up the mic to answer". The objective reads "Pick up the radio mic to answer (grip it / E)."

## v1.31.69 – Round 5 G2 + G3: COM radio power switch you can read, and the hand mic on a bracket

Neil (round 5, G2, G3). No restart; no new save keys.

- **G2:** the COM radio's power control is now a chrome toggle like the landing-light switch: **UP = ON, DOWN = OFF**, with ON / OFF printed beside it and a lamp above it (bright green with the master on, dim green with the master off, dark red when off). The display still goes dark when the set is off. The toggle is a grip target: the ring shows "COM RADIO ON/OFF", and the hand closes in the landing-light toggle's **pinch** pose and flips it at once. A fingertip poke and Shift+C still work. The old hex knob is now a flat bezel the toggle sits in. The tutorial prompt reads "COM radio ON: flip its power switch UP (grip or poke)".
- **G3:** the hand mic no longer hangs in mid-air under the panel. It sits on a grey bracket: a plate behind the handset, bolted up under the panel's bottom edge, with a hook over its top. Picking it up, the cord and the spring back onto the hook are unchanged.

## v1.31.68 – Round 5 G4: foveated rendering now applies on Quest

Neil (round 5, G4). No restart; no new save keys.

- **What was wrong:** on Quest Browser, three.js r160 draws through a WebXR projection layer. Because it gives that layer its own depth texture, three switches off the render-to-texture (multisampled_render_to_texture) path, renders into its own 4x MSAA buffer and then copies the result into the layer's texture. The Foveation setting was passed on (`fixedFoveation` was set on the layer), but nothing was ever drawn into the foveated texture directly, so it had no effect.
- **Fix:** Quest now uses the classic `XRWebGLLayer`, as PC Link already did since v1.10.6. three draws straight into it (the browser's own MSAA), and its `fixedFoveation` is the one the Foveation setting and auto quality drive. It also drops a full-screen copy each frame. `?xrlayers` brings the projection layer back.
- At VR start the boot log now says which layer was granted, its size and the foveation it reports (for example "XR layer: GL layer 3664x1920, fixed foveation 1.00 (asked 1)"). The Settings perf line already shows the same.

## v1.31.67 – Round 5 G1 + G5: cockpit guard for the knobs; tree flicker (far forest edges, sub-pixel fade dither, LOD overlap, per-eye fades)

Neil (round 5, G1 and G5). No restart; no new save keys.

- **G1 knobs disappearing.** I probed the real game loop along the Home → Dry Fork route (light rain, 250 m up, 3–7 head angles at 3–6 points, with and without the tutorial flight state and the radio fitted): every knob, switch and lever (49 small cockpit parts) was drawn in every view; removing any one of them changed 30–160 pixels. The cause could not be reproduced on desktop. What changed: the knobs, throttle, flap lever, trim crank and stick are never frustum-culled (they are always in front of you, and XR culls with a combined two-eye frustum), and a **cockpit guard** checks them every 15 frames. If one is hidden, its material switched off, moved to a stray layer, left on a dead batch or given a broken (NaN) matrix, it is put back at once and logged once with the mode, XR/desktop, weather and version (console + the boot-log store `bp_bootlog`, key `guard`; not the save). The next headset run that hits it will name the cause.
- **G5 tree flicker.** Measured with a flicker counter (pixels that jump up then down by >40/255 over three frames, trees only, walking 2 cm a frame with a slow head turn, 960x540, MSAA on). Causes found and fixed in `wildlife/tree3d.js`:
  - The far forest (impostors, 270 m to 2.8 km) had alpha-to-coverage switched on but wrote alpha 1 after a hard 0.5 cut, so every far tree had aliased cut-out edges that shimmered as the head moved. The soft edge and the fade now go out as sample coverage.
  - The LOD fade dither used 32 cm world cells. Past ~120 m those go sub-pixel and sparkled. Past 120 m the fade is now sample coverage (MSAA on); nearer, the dither stays (its cells are several pixels there). The dither also uses the un-swayed surface, so the breeze no longer slides leaves through the cells.
  - While a LOD dithered out, the next LOD stood solid behind it at almost the same depth and z-fought. The incoming LOD (and the impostor) is now drawn 0.5 % deeper until the outgoing one is gone.
  - In VR each eye computed its own fade distance and billboard facing (cameraPosition is per eye). They now use one head-centre point, so both eyes agree.
  - Result: 250 m from a dense stand −60 %, 110 m −17 %, from 40 m up −30 %, and +10 % in a ground view at 30 m (more far trees on the horizon are now drawn with soft coverage instead of dropping out). With MSAA off the old dither path is kept.

## v1.31.66 – Tutorial round 4, item 7.5 (part 2): the shutdown lesson at Dry Fork, with the volts

Neil (round 4, item 7.5). No restart; no new save keys (shut is a new value of STORY.said.tut.f). Goal I now reads "...then fly to Dry Fork, land and shut down."

- **Shutdown lesson.** A new last flight sub-step (shut) after you stop at Dry Fork. It follows the Cub's SHUTDOWN card, with the hover ring on each control: park brake SET → throttle idle ("watch the VOLTS: under 1,000 rpm the alternator stops charging") → mixture CUT-OFF (she stops) → mags OFF → master OFF ("the VOLTS read 12.5 V. With the engine stopped the alternator can't charge - left on, the master drains the battery flat and she won't crank", live from the electrical model) → fuel valve OFF. Then on to Irma. Goal I now ends "...land and shut down."
- If you got out with her still running, the lesson first says "Climb back into the Cub - she is still running."

## v1.31.65 – Tutorial round 4, item 7.5 (part 1): the engine runs on when you get out, no solid prop while it turns, louder engine + ENGINE VOLUME to 200 %

Neil (round 4, item 7.5). No restart; no new save keys. The engine volume uses the existing `volE` in the existing `bp_gfx` settings store.

- **The engine runs on when you get out.** Getting out no longer stops it. The flight model, fuel burn, prop and engine sound all carry on with you outside (the same idle burn as in the seat), and the sound stays placed at the Cub. As you step out with it running, the park brake is set and a line tells you to shut down from the seat. A sputter at low fuel now happens on foot too.
- **No solid prop while it turns.** The blades show only when the prop is nearly still. Running (idle included: 571 rpm with carb heat used to show the blades), cranking or coasting, you see the disc alone, at least 45 % opaque while she runs.
- **Louder engine, ENGINE VOLUME.** The engine and prop thrum are 1.6x / ~1.4x louder at 100 %. The audio settings row is now "Engine volume", OFF to **200 %** (it stops at 100 % no more). It persists in bp_gfx as before.

## v1.31.64 – Tutorial round 4, item 7: a circuit with a touch-and-go at Home, heights in feet, Pete will help you land

Neil (round 4, item 7). No restart; no new save keys (the new sub-steps are values of STORY.said.tut.f; the circuit side is in memory).

- **Circuit first.** After take-off the lesson flies one circuit of the Home strip at **300 ft**, on its east side (toward Dry Fork). The legs are crosswind → downwind → base → final → **touch-and-go** on the Home strip, then the old turn → Dry Fork → land → stop. New sub-steps: xwind, down, base, final, tng.
- **Glows on every leg.** "Climb to 300 ft" ahead on the climb. Then "Crosswind: 300 ft", "Downwind: turn base here" past the strip's end, "Base: turn final here, 200 ft" on the centreline, and "Touch and go here" on the strip, plus "Home strip" at its threshold on base and final. Each leg's line comes from Pete, and over the radio when it is on.
- **Pete will help you land.** The climb line says so. His airborne call now goes: "First one circuit of Home at three hundred feet, east side, and a touch-and-go on the strip. Then Dry Fork... Don't worry about the landings: I'll talk you round and help you down, both times." It now fires during the climb, crosswind or downwind.
- **Feet.** Every tutorial height is now in feet. The climb is done at 230 ft. A reload far from Home skips the circuit.
- Goal I now reads "Fly a circuit with a touch-and-go at Home, then fly to Dry Fork and land."

## v1.31.63 – Tutorial round 4, item 5: hover rings on the engine start, the COM radio's power knob, a radio check, the park brake last

Neil (round 4, item 5). No restart; no new save keys (the radio check flag is STORY.said.tut.h.rk; the tutorial's radio exchange keeps no r_ flag).

- **Hover rings.** Each engine-start step puts the cockpit's yellow / orange hover ring, pulsing, on the control it wants. The steps are: fuel valve, master, mixture, carb heat, primer, throttle, mags / starter, then the radio knob, the hand mic and the park brake. The label glow stays beside it.
- **COM radio power.** The fitted COM radio's left knob is now its power switch. Poke it with a fingertip in VR (it has its own hover ring); on desktop press **Shift+C**. Its display goes dark when it is off or has no master. The radio only works with master on AND its power on. The setting is in memory only and is on by default, so nothing changes for anyone outside the tutorial.
- **The start sequence.** As the start step begins, the Cub sits with the park brake set and the COM radio off (when one is fitted). Once the engine runs: COM radio ON → **radio check** (key the hand mic: "Home, Macrae Cub. Radio check." Pete: "Read you five by five...") → **park brake OFF**, the last item. Then the take-off step.

## v1.31.62 – Tutorial round 4, item 4: point at the cowl, FIX by hand, the book faces you

Neil (round 4, item 4). No restart; no new save keys (the "cowl pointed at" flag is STORY.said.tut.h.cp).

- **Point at the cowl.** After the walkaround, "something is wrong with the cowl. Point at it." Aim at it (VR: the pointing hand; desktop: the middle of the view). A circle closes on it over 1.2 s, fading from yellow to red as it shrinks. Then: "Dented and loose... pick up the hangar book and press FIX".
- **No auto-fix.** The tutorial's REPAIR: COWL row shows a **FIX** button (Pete's account, no charge). It works only once the cowl has been pointed at and the book has been in your hand (or held up on desktop) for half a second. A press with the book on its stand, or as you pick it up, does nothing but say what to do. Desktop: E holds it up, then 3.
- **The book faces you.** Held in a VR hand, the open pages turn to your face every frame. They stay where your hand holds them. Held up on desktop, it already faced the camera.

## v1.31.61 – Tutorial round 4, items 1 + 3: the cabin radio on the desk, the guide on the right hip, the Cub's radio from the hangar, a flush com box

Neil (round 4, items 1 and 3). No restart; no new save keys (tutorial state stays in STORY.said.tut).

- **Cabin radio.** Now built like the Cub's set: a com box (amber dial, two knobs, mic jack) and a hand mic with a red press-to-talk. A coiled cord joins the two. It sits on the **desk** under the west window, not the shelf. Its subtitles float just above it.
- **Guide holstered.** Chapter D now ends when the Field Guide is closed and put in its holder on the **right hip** (VR: close it, hold it at your right hip and let go; desktop: L). A glow marks the holder. Two pages read is no longer the end.
- **Pete and the Cub's radio.** Pete's cabin call adds: "There's a COM radio for the Cub on the hangar bench, too. Bolt it into her panel so I can talk to you in the air - I'll help you down when you land." The part to fit now always waits on the **hangar bench**. The cabin set stays on the desk.
- **Flush com box.** The Cub's COM radio sits 7.9 cm further back, so its faceplate is flush with the panel face.

## v1.31.60 – Tutorial round 4, item 9: the eagle by binoculars, the fox's spruce wood, shoot to scare

Neil (round 4, item 9). No restart; no new save keys (tutorial state stays in STORY.said.tut).

- **Eagle by binoculars.** Binocular spotting of the eagle is back (v1.31.53 had turned it off). The tutorial stretches the binocular range to 280 m for it. Pointing no longer reaches it (the 45 m finger range is back). Desktop: V raises the binoculars; hold the eagle in the middle. The **fox** is still spotted by **pointing** only.
- **Compendium.** Irma's "how do I find it" reply and the "Spotted" lines say the Field Guide keeps a compendium of every species you spot. The Spotted line now comes after the step change, so it is no longer replaced at once by the next step's line.
- **The fox's wood.** Dense spruce (280 trees, own seed, one instanced draw) round Clover's clearing. A **rocky outcrop** 30 m from the fox, on the side you come from. A dirt **trail** (about 57 m) winds through the trees to it. Glows: "Trail to the rocks" at the trail head while you are far off, and "Sneak to the rocks" on the outcrop. The sneak step ends at the rocks (within 4.5 m, or 22 m from the fox) while the fox is still grazing. The wood shows only while the fox chapter is on.
- **Shoot to scare, not kill.** Goal K: "Scare the fox off Irma's property: shoot to scare it, not to kill." Irma, the radio line and the rifle line all say so. The aim glow sits **in the dirt 0.7 m beside the fox** ("Aim here: the dirt, not the fox"), inside the 1.1 m line that sends it running. The fox stays unhurt, as before.
- q40 (A–O): the eagle is not spotted by the crosshair alone and is spotted by the binoculars (the line names the compendium), the wood and its glows, still sneaking 45 m out on the trail, the fox at the rocks, the aim spot in the dirt. ALL PASS.

## v1.31.59 – Tutorial round 4, items 2, 6, 8: panels at the top of the view, no lag, OK by trigger

Neil (round 4, items 2, 6 and 8). No restart; no new save keys.

- The goal / context / OK panel now rides on your head at the **top of the view** (1.5 m ahead, ~17° up). It is a child of the camera, so it **never lags**, whatever the speed or turn. Before, it followed in world space with a lag and fell out of view when the Cub accelerated.
- **OK needs a deliberate press.** VR: put the UI pointer (orange dot) on OK and pull the trigger. The 0.6 s hover-to-confirm is gone. Desktop: Enter, or a click (mouse free: on the OK; mouse locked for looking: any left click).
- **Irma's replies** use the same orange UI-pointer dot + trigger (a UI-pointer surface, as the menus are). The pointing finger and the 0.8 s dwell no longer pick a reply. Desktop: the number keys as before.
- New q43 (10 checks): the panel's parent and place, no dwell, the talk surface, the desktop click hit test, Enter, and the panel holding its place at 60 m/s.

## v1.31.58 – B1: the cockpit no longer vanishes in rain cloud

Neil (round 4 B1): gauges, switches and levers disappeared or faded when flying into rain.

- Cause: the v1.18 / v1.22 cloud depth trick (FIX_CLD: a cloud past 500 m is drawn puff by puff at its centre's depth, against far-off z-fighting) used the centre's depth even when the cloud was beside or over you. Rain lowers the cloud deck to where you fly and a rain front's dark base is 400–700 m wide, so a cloud's centre could be 500+ m away but almost abeam (view depth near 0). All its puffs were then drawn at about 0.3–2 m depth, in front of the cockpit, and hid the panel, the controls, the prop and the cowl in slices that moved as you turned your head.
- Fix: the flat depth now only applies to a cloud that lies wholly ahead of you (its bounding sphere, 1.5 × its largest scale, then eased in over another 30 %). Clouds beside, over or around you keep their true depth, so the Cub always draws in front of them. Far clouds ahead keep the anti-z-fighting depth. One shader line; no new draw calls.
- Not changed: rain streaks, the shafts, the mist and the fog (none of them reach the cockpit: the fog starts at 60 m or more, IMC fog at 3 m, the streaks leave out 1.6 m round you, and the shafts fade out within 150 m).

## v1.31.57 – Tutorial round 3, stage 2f: G – the cabin radio is the one you fit

Neil (brief round3.md C/G). No restart; no new save keys (h.rg in STORY.said.tut.h).

- The COM radio you bolt into the Cub in chapter G is **the cabin radio Pete called you on**: it waits on the cabin bookcase where it stood (not the hangar bench); "Take the cabin radio from the bookcase". While it is the part (carried, or fitted in the Cub) the cabin model is hidden, so there is only one; after the tutorial the cabin set is back on the bookcase for later calls.
- Still free; carrying, the mount ghost and the bolts are the existing parts flow. The radio sits in its new tray under the panel (v1.31.52).
- q40 (A–O): 95 checks.

## v1.31.56 – Tutorial round 3, stage 2e: E – one planted damage, fixed with the hangar book

Neil (brief round3.md E). No restart; no new save keys (h.dm in STORY.said.tut.h marks the damage as planted; the damage itself is the crash module's own saved cowl value).

- When the walkaround starts, the **cowl** is dented and loose (the existing crash-damage system's COWL part, so it shows with its own dents). Only if the Cub has no damage already.
- After the six checks: **"Fix the damaged cowl using the hangar book"** - glows on the cowl and on the hangar catalog. Its **REPAIR** row reads "COWL (PETE'S ACCOUNT - NO CHARGE)": poke it (desktop: E holds the catalog, then the row's number) and the cowl is as new, no cash taken. Then fuel, as before.
- A save already past the walkaround skips the new step.
- q40 (A–O) checks the plant, the line, the glows, the free repair (92 checks).

## v1.31.55 – Tutorial round 3, stage 2d: M – strap in the box

Neil (pt409u "Add: M: Strap in the box"; brief round3.md M). No restart; no new save keys (STORY.said.tut.bx gains the values 'irma' and 'cubu'; 'cub' is now saved too).

- After Irma's talk, **Dad's box sits on her table** at Dry Fork (she now says so). Take it (grab / point, desktop E), carry it to the **Cub's back seat** (a ghost shows where; trigger / 0.9 s there, desktop E by the Cub; climbing in with it does the same) - or the truck, as before.
- On the seat the rear **seat belt** is shown undone: **"Strap in the box"** - grab the buckle and pull it across (the existing strap mechanic; desktop `/`). The belt lies over the box's top. Then: fly it home, take it out of the Cub, carry it to the cabin bench, red tab, torch (left chest), knife (right chest).
- A save from before with the box already flown home keeps it in the Cub.
- q40 (A–O) plays M through the table, the seat, the strap and the bench (89 checks).

## v1.31.54 – Tutorial round 3, stage 2c: Pete talks you round the circuit (chapter I)

Neil (brief tut-brief/round3.md, I). No restart, no new save keys (the circuit progress is in memory only).

- **Climb:** a glow marker 320 m ahead at circuit height (100 m above the ground), "Circuit height 100 m".
- **Coming in to Dry Fork:** Pete's calls in order, each once: **reduce speed** (until under about 31 m/s, ~70 mph), **flaps down** (one notch), **line up with the runway**. Each comes as the context line and over the COM radio (the message screen, now full height).
- **Glows:** a gate 650 m out on the strip's centreline at 60 m ("Line up here") and the runway's near end; once lined up, a "Touch down here" glow 30 m in from the near end. The old fine-tuning hints (high, fast, sinking) follow as before.
- q40 (A–O) checks the calls, their order, the glows and the radio line (84 checks).

## v1.31.53 – Tutorial round 3, stage 2b: chapter K (the fox) by pointing, the sneak glow, the aim glow, B loads

Neil (brief tut-brief/round3.md, K). No restart, no new save keys.

- **Eagle and fox are spotted by pointing only** while the tutorial runs (the binoculars no longer log those two; everything else is unchanged). The circling eagle can be pointed at out to 280 m in that step (the normal point range is 45 m). Desktop: the crosshair held on it, no binoculars needed.
- **Sneak:** a glow marker sits on the spot itself (it was a label 6 m up).
- **Rifle:** with the rifle out, a glow spot sits on the fox's shoulder ("Aim here"); the round only scares it off (the fox is unhurt, as before).
- **B loads:** in the tutorial's rifle step, B on the rifle hand with an empty rifle puts one round in and works the lever (the belt pouch + side gate still work). Desktop Z unchanged.
- q40 (A–O) now plays K through (80 checks).

## v1.31.52 – Tutorial round 3, stage 2a: equipment holders, Dad's logbook, the COM radio on its mount, full-screen radio text, clipboard top at the knee

Neil (pt406u 0.2, pt408u; brief tut-brief/round3.md). No restart needed, no new save keys (old saves migrate on load).

- **Holders:** the Field Guide rides in a leather **hip holder on your right hip** (grip it there to take it out; let go of it anywhere and it goes back in its holder). The knife moved to the **right chest holder**; Dad's torch goes in the **left chest holder** (chapter M). The guide is no longer a pack item.
- **Save migration:** a save with the knife on the right hip puts it in the right chest holder (or the left one, or the pack if both are full); a guide in the pack moves to the hip holder.
- **Dad's logbook (cabin, chapter B)** rewritten: four pages on the weather turning, the bank payments falling short, and the falling-out with his kid ("Should call the kid."). No more Walt/hangar-tour/other-plane text.
- **COM radio:** it no longer floats 8.5 cm under the panel - it hangs in a tray whose cheeks and back flange meet the panel's lower edge, right of the switch strip (bolts unchanged).
- **Radio text on the Cub's message screen** uses the whole screen (7 lines, paged; flaps + the top warning in a strip above) instead of the bottom two lines.
- **Clipboard:** its home moved 10.75 cm down the thigh so the board's TOP edge sits at your left knee (hover ring still bottom-left, grab radius unchanged).
- Tests: bp-tut-qa/q41.cjs (holders through turns/crouch/steps, migration, box give, knee, radio mount, screen rows) and q40 (A–O) pass.

## v1.31.51 – Tutorial round 3, stage 1 (structure): chapter goals, the new order, Pete's ringing radio, Dad's guide on the bookshelf, the job board and Pete's last call

Neil (pt406u item 0.2, pt407u, pt408u, pt409u, pt410u; brief tut-brief/round3.md). No restart needed, no new save keys (all in STORY.said.tut: h.ga = goals OK'd, h.gt, h.jb0).

- **The cycle:** every chapter (A–N) opens with one **GOAL** panel (floating, follows the view with a lag) that stays until **OK**: VR, the UI pointer's orange dot on OK + trigger (the same surface path as the menus) or a 0.6 s hold; desktop Enter. The goal is mirrored on the clipboard's OBJECTIVES tab (GOAL over NOW). The step's own line is the **context** text at the thing (labels in Neil's wording: "Read the letter on the seat", "Look at the photo", "Check the propeller", "Pick up the fuel hose", "Bolt the radio into the Cub", "Wave at Irma to talk", "Pull the red tab" ...); it is not dismissible and stays until done. Only goals have an OK now (the old long-line OK is gone).
- **New order:** letter, drive, cabin, Pete (radio), **guide book**, the Cub (walkaround, fuel, radio, clipboard start, fly to Dry Fork), Irma's pack, the fox, **report back**, Dad's box, **job board**, **Pete's last call**. The clipboard LOG step and the guide-after-the-fox step are gone, and so are the radio-call / fly-home steps (a save on any of them carries on at Irma / Dad's box).
- **C:** the cabin radio rings (lamp + ring) until you pick it up (grab it, point + trigger / 0.8 s, desktop E); Pete: welcome back, refuel and fly to Dry Fork for your gear, give the Cub a daily and fix what needs it, the old guide book on the bookshelf.
- **D:** Dad's Field Guide waits on the cabin bookcase's top board (glow + label); take it (VR grab, desktop E or L), open it, two page turns or a chapter jump.
- **I / O:** Pete talks once you are up on the way to Dry Fork; after the first job is picked from the home board (N) his last call comes through once airborne and ends the tutorial.
- Irma's pest quest now says point at the eagle (not the binoculars).
- Tests: q40 (A–O end to end, 75 checks) ALL PASS; tuip 23/23, tsf 27/27; md5, W&B, lint 25, handsexact 348cc2f0 unchanged; console favicon only.

## v1.31.50 – Fuel hose: drawn clear of the runway, the drum and the whole Cub

Neil (pt406u item 0.1). No restart needed, no new save keys.

- **Why it still clipped:** (1) the runway is a ribbon laid 3 cm over the terrain and the hose lay on the *terrain* at +1.2 cm with a 1.2 cm tube, so it sat inside the runway everywhere on the strip; (2) the hose's Cub collision used the drawing-frame wing / fuselage numbers in the body frame, but the visible Cub is pitched 4 deg and dropped 14 cm from that (CUB_M), so the collision wing sat ~15 cm above the one you see: under the wing the hose went straight through it; (3) only the sim nodes (0.5 m apart) were kept clear, the straight pieces between them cut through the thin wing; (4) flaps / ailerons / elevator / rudder (they hang below and behind the fixed wing when deflected) and the drum itself had no collision.
- **Fix:** the ground under the hose = terrain + the highest ribbon (runway, roads, tracks, meadows) within 15 cm; the sim lies on it with tube radius + 2 cm. The Cub collision now works in the drawing frame (gear, tail wheel, tyres carried over from the body frame each tick; the windscreen top added to the fuselage stations), rope segments are pushed out at their middles too. The DRAWN tube is now a smooth curve (4 pieces per segment, 96 pieces); every point is lifted to ground + radius + 2 cm and pushed to the nearest face outside the wing / fuselage / struts / gear / tyres / tail / moving surfaces / drum, inflated by radius + 2 cm, pieces are checked at 1/4, 1/2, 3/4 and shifted out whole, and a piece that would go straight through the wing (nozzle carried through it) is drawn round the nearest edge.
- **Measured (q39, 46 poses, Cub at 3 spots / headings, every rendered piece at 5 points, tube radius included):** before: ground min -3.0 cm (693 of 1104 pieces under 2 cm; the drum -28 cm), Cub min -15.5 cm (72 pieces, 21 straight through a Cub mesh). After: ground min 2.0 cm (0 pieces under 2 cm, runway and grass), with the hand kept outside the airframe the Cub min is >= 2 cm and no piece passes through a Cub mesh; stress poses (nozzle carried over / through the airframe, taut at 12.6 m) leave 7 pieces of 1536 inside the 2 cm margin.

## v1.31.49 – Field Guide book: a whole-game manual with pictures; clipboard up the leg

Neil (pt400u, items 9 + 10 + 11). No restart needed: nothing new is saved (the guide's `pg` key is unchanged; an old saved page just clamps). Old saves keep playing.

- **The Field Guide book (the one in your pack) gets the RFM treatment.** 12 tabs, 24 guide pages then the 22 species. HANDS (foot controllers with both thumbsticks, point and poke, comfort), FLY (thumbstick = yaw, take-off, landing), CHECK, FUEL (W&B, refuel), JOBS (board, loading, special cargo), TRUCK, MONEY (the note, shops), SPOT (pointing, binoculars), HUNT (rifle, deer, knife), FISH, SURVIVE (gauges, pack, flare, weather), WILD. Each page has a line drawing in the RFM style and short, checked steps (no invented controls). The contents page rows and the page-edge tabs are tappable (fingertip or pointer). Flying detail stays in the clipboard's RFM tab.
- **Clipboard up the thigh:** home moved 7 cm toward the hip along the paper (it clears the harness and the belly; the watch and the hand reach are unchanged; the in-hand Pose Lab hold is untouched).
- **Clipboard grab point at the bottom-left:** the yellow hover ring, its tag and the grab target sit at the paper's bottom-left corner instead of the middle (ring + tag; grab radius 13 cm). I read "floating interact marker" as that ring and tag.
- **Fix: the clipboard hover tag said "undefined"**. It now says CLIPBOARD.
- No new save keys. Cub md5 and W&B unchanged.

## v1.31.48 – The cabin's wall chart is the area map

Neil (pt400u, item 1). No restart needed: nothing new is saved.

- **The chart on the cabin wall is now the area map.** It used to be a printed "SECTIONAL 1:500,000". It shows the Cub's own map texture, so it carries the same story fog of war (what you have flown over or walked through is inked in), the found strips, pins, job marks and notes. It updates whenever the Cub's map does (every 0.5 s), at no extra texture cost.
- It glows a little on its own so it can be read by the lamp. The two blue drawing pins still hold it. Test: `q38.cjs`.

## v1.31.47 – Ammo pouch and binoculars stay on the belt

Neil (pt400u, item 6). No restart needed.

- **Fix: the belt pouch (rounds) and the binoculars no longer drift off the harness.** They were placed each frame before the body was posed, so they used the previous frame's belt. On a snap turn, a step or a crouch they sat up to 20–60 cm away from the belt and rig for a frame, then caught up, so they seemed to swim on their own. The pouch, the binocular holster and the binoculars in it are now placed again right after the body, in the same pass as the chest rig and belt slots.
- Checked at snap turns of 45°, 90° and 180°, a 0.6 m step, a crouch, a crouch plus turn, standing up, and a 60° head turn: they stay within 0.4 mm of their place on the belt. Before the fix the error was 6–60 cm. Test: `q37.cjs`.

## v1.31.46 – Walkaround: the spotting circle on the Cub's parts

Neil (pt400u, item 4). No restart needed.

- **Walkaround circle:** as you point at a Cub part (desktop: look at it), the same yellow circle as animal spotting appears round it. This works for the propeller, both tyres, both wings with their ailerons, and the tail. The circle shrinks and firms up as the 0.6 s check fills. It flashes once when the part is ticked off, then goes.
- The circle is at least about 2° across, like the spotting circle. It only shows during the walkaround on foot.
- The check timing and the part list are unchanged. Test: `q36.cjs`.

## v1.31.45 – Smaller objective icons, an edge glow toward the objective, guidance that waits for OK

Neil (pt400u, items 2 and 5). No restart needed: nothing new is saved. The OK'd lines are remembered for the session only.

- **Objective glows are capped by distance.** Near (within 8 m) a glow is its true size. Further off it stays between 0.7° and 3° across the view; before, it grew with distance past 40 m, and the 30 m Dry Fork marker filled the sky.
- **Labels:**
  - at most about 6° wide (was 16°);
  - on foot a label only appears as you come close, fading in from 22 m;
  - flying keeps the far ones (Dry Fork, Home) for navigation, at the smaller size.
- **Edge glow:** while the objective is outside your view (more than about 40° off where you look), a faint soft arc glows at the edge of the view on its side. Its strength is at most 0.2, additive. It fades as you turn toward the objective, and the thing's own glow takes over. It is hidden during Irma's talk card.
- **Guidance waits for OK:**
  - a long guidance line (over 64 characters) gets an **OK** button and stays up until you press it: VR, point the UI pointer at it and pull the trigger, or hold the point 0.6 s; desktop, **Enter**;
  - the line is up to three lines, at a larger size;
  - a line you have OK'd once comes back without the button;
  - short lines fade as before;
  - the objective is always on the clipboard's OBJECTIVES tab.
- Test: `q35.cjs`.

## v1.31.44 – Wave to Irma; her quests in her talk card; LOG step on the clipboard and a Field Guide step after the fox

Neil (pt400u, items 7 and 8). No restart needed. The only new state is a flag inside the existing `STORY.said.tut` (`h.pq`, "pest quest heard"). A save sitting on the old journal step, which came before the eagle, picks up at the eagle and hears Irma's favour in her card; the log step now comes after the fox.

- **Wave to talk (VR):** wave at Irma to talk to her; pointing at her no longer opens it. Raise a hand to about shoulder height or above and sweep it side to side. Two turns of 6 cm or more, under 1.2 s apart, with her ahead of you within 8 m. Either hand counts, and a short buzz confirms it. Then pick a reply with the UI pointer on her talk card, the same as before: point and pull the trigger, or hold the point for 0.8 s. Desktop still uses E to talk and 1–3 to answer.
- **Her quests come in her talk card, not a toast:**
  - Once the pack is on, she asks her favour (Clover, the eagle over the flats). "How do I find it?" leads to a second line about the binoculars and the Field Guide.
  - Back at Dry Fork, her thanks, the pay and Dad's box (on the Cub's back seat, open it at home) come in the card too.
  - If you are already more than 7 m away, the favour falls back to the old toast lines.
- **Steps reordered:** supplies → eagle → sneak → fox → rifle → **log** → **guide** → return.
  - **Log** (after the fox): "the LOG tab on your clipboard" in the wording. The LOG tab glows, and the step is done once the clipboard has been open on LOG for 2 s.
  - **Guide** (after the log): the guide is **the Field Guide book in your pack** (the existing `guide` pack item and book with chapter tabs), not the clipboard. Take it out of the pack and open it (VR: hold it, trigger opens; desktop: L), then turn two pages or jump to a chapter tab. It is put in the pack if it is missing.
  - The clipboard intro is unchanged: first Cub entry, CHECK tab glow.
- The fox still flees unhurt. The guide's chapter content is untouched. Test: `q34.cjs` (wave, pointer reply, both quest cards, log/guide steps desktop and VR, old journal save).

## v1.31.43 – Fuel hose holds, reaches both caps, hangs back on the drum

Neil (pt400u, item 3). No restart needed: nothing new is saved. Old saves keep playing.

- **Fix: the nozzle no longer drops into the ground mid-walk.** It used to slip out of the hand the moment the hand was 9 m from the drum outlet. The far (right) wing cap is 8.6 m from the home drum in a straight line, so walking round the tail or nose to it dropped the nozzle, and it lay nose-down in the grass, never reaching the wing. Now:
  - the hose is 12 m;
  - past its length it goes taut and stays in your hand, with a buzz and a reminder every 2 s;
  - it only slips out 1.5 m past the end.
- **Reaches and fills either cap:** the cap catch is 20 cm from the spout or 25 cm from the inlet (was 15 / 20 cm).
- **Grabbing:** you can take it by the pistol grip or by the inlet, within 26 cm (was 20 cm from the inlet only).
- **Rests on the drum:**
  - let go within 70 cm of the drum hook and it hangs back up (was 45 cm);
  - a nozzle dropped anywhere else lies flat on the ground, above the grass, and reels back onto the hook after 8 s, or at once if you walk well away.
- Desktop G refuelling is unchanged. Test: `q33.cjs` (VR grip: grab by the grip, the right cap, pump, taut past the length, drop, reel back, re-hang).

## v1.31.42 – Packages in the truck cab and tray

Neil (pt396u, tutorial follow-up). No restart needed: nothing new is saved at the top level; cargo already records its zone, and Dad's box remembers `tcab` / `ttray` inside the existing tutorial object. Old saves keep playing. The Cub's stow, straps and W&B are unchanged.

- **No auto-opening rear door.** Instead, packages (job parcels and Dad's box) can be placed in the truck the same way as in the Cub: carry a piece to the cab (passenger seat and footwell) or the tray (the bed) and set it down. A ghost silhouette and a faint floor glow show both zones, but only while you are carrying a package.
- **Drive it over:** cargo in those zones rides with the truck and stays put. You can take Dad's box off the Cub's back seat, put it in the cab or the tray, drive to the cabin, then carry it in to the ghost on the bench and open it. Climbing into the truck with a package in hand stows it in the cab (or the tray if the cab is full), as boarding the Cub stows a load in the back.
- Pete's letter on the seat, and the truck's sounds and controls, are unchanged. The payment chalkboard is unchanged. The decorative crate and jerry can in the bed are left where they are; packages sit around them.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, W&B pass, lint 25, handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1`, console clean (favicon 404 only).

## v1.31.41 – Dad's Skywagon, the clue board's title, a hands-on radio, Irma's voice

Neil (pt393u, tutorial follow-up). No restart needed: nothing new is saved; existing saves keep playing. REPLAY TUTORIAL starts the current flow.

- **Dad's other plane:** Walt went missing in his **Cessna 185 Skywagon**, not the Cub. The Cub at home is the player's to use. The cabin photo now shows Dad with the Skywagon (cream, a red stripe, a tall tail, on wheels at the home strip - not Gordon's Norseman, which stays the hangar clue). The logbook, Pete's truck letter and the cabin radio call all name it; the bank letter did not need a change.
- **Clue board title:** the hangar corkboard is headed **SEARCH FOR DAD** (the count is still on the same line). The payment chalkboard is unchanged: that is a different board.
- **Radio install:** the tutorial no longer fits the COM radio instantly from the catalog. Pete pays for it and it waits on the hangar bench; you carry it to the Cub (a ghost silhouette on the mount), then bolt it in - the existing parts flow, still free. Skip this part (or skip the fly step) still fits it so later radio calls work.
- **Irma's voice:** her talk-card lines are spoken with the same burble as Pete's radio voice (`radVoice`, a slightly higher IRMA timbre). The card itself stays as the subtitle, including as you point through the choices.
- **Dry Fork tackle:** the rod now hangs on a wall rack; the reels and lures sit in a tidy row on the bench.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, W&B pass, lint 25, handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1`, console clean (favicon 404 only).

## v1.31.40 – Tutorial rework, part 2: the walkaround, a guided refuel, the free radio, the clipboard, Irma's talk, Dad's box, a new knife

Neil (pt391u, tutorial rework, build 2 of 2). Built on the clipboard tabs of v1.31.39 (`openClipboardTab`, `highlightClipboardTab`, `setObjectiveText`).

- **Walkaround**: after Pete's call, each part of the Cub glows with a label - propeller, both tyres, both wings/ailerons, the tail. Point at each one (desktop: look at it) to check it off (6 of 6). The tanks are then drawn down (she has been sitting).
- **Refuel with ghosts**: the nozzle on the red drum is labelled; a pale ghost nozzle shows exactly how it sits in the nearest wing filler cap; the cap label counts the litres while it fills; when full a ghost on the drum shows where to hang it back. Desktop: stand at the cap and press G, as before.
- **Mods**: the hangar catalog is labelled "free radio" - pick it up (or point at it) and Pete's COM radio is fitted in the Cub at no charge (skipped if you already have one).
- **Cockpit**: climbing in opens the clipboard on its **CHECK** tab (highlighted), and the existing glow walks the start-up. On the take-off roll and again on the approach the **RFM** tab is highlighted with a line saying the numbers are there. The flight steps are as before.
- **Dry Fork**: Irma is labelled; point at her (or squeeze while pointing; desktop: look at her, E) and a talk card opens beside her, readable size, with replies you point at (desktop 1-3). She explains the pack on her table has everything - lunch, glasses, shells, the rifle strapped on - except a torch and a knife. Grab the pack and it is all yours (rifle on your back). Nothing on the shop counter any more; the table holds just the pack. Then her favour (journal, eagle, fox, rifle) as before.
- **Dad's box**: after the fox, Irma pays you and puts a box of Dad's things (tag "W. MACRAE") on the Cub's back seat; Pete's radio call on the way home asks you to open it at the cabin. At home take it off the seat (point at it, grab it, or E), carry it into the cabin - a ghost box on the bench shows where - then pull the red tab to open the lid: Dad's torch (into your pack) and his sheath knife (on your belt). That finishes the tutorial. Irma's parcel job, the hangar tour and Walt's desk letter are retired (they no longer fit the story).
- **New knife model**: the sheathed knife has a stitched leather sheath with a belt loop and tip cap, a brass guard, a stacked-leather handle with spacers and an alloy pommel; the drawn knife has the same handle, a brass double guard and a drop-point blade with a fuller and a bright edge. Same size and grip point, so the Pose Lab grips (`pk_knifeL/R`) are unchanged (handsexact unchanged).
- **Labels** are bigger (about 2° of text at any distance) and only the nearest four show at once.
- **Saves**: nothing new saved; flags live in `STORY.said.tut.h`. Existing saves keep playing. A save part-way through the old tail (Irma's parcel / the tour / Walt's letter) picks up at Pete's radio call / Dad's box. MENU > GAME > TUTORIAL > REPLAY starts the whole new flow. No story restart needed.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, W&B pass, lint 25, handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1`, console clean (favicon 404 only).

## v1.31.39 – Clipboard tabs you can tap, the RFM flight manual, and the UI pointer on the poke menus

Neil (pt391u, asks 2 to 4). Clipboard, pointer and manual only; nothing physical changed (Cub md5, W&B and handsexact all unchanged), no new save keys, and **no story restart is needed**: the tabs are rebuilt from the tab list each time the story state changes, and an existing save just opens on the JOBS tab as before.

- **Tabs** (two rows, every one a tap target with a fingertip or the pointer): OBJECTIVES, JOBS, LOG, CHECK, RFM, NOTE on top (LOG and NOTE in story games only), W&B, CUB, PERF underneath. The trigger of the hand holding the clipboard (and `,` / `.`) still turns pages; pages are now looked up by name (`KB_PAGES[KB.page]`), so nothing indexes by number any more. OBJECTIVES replaces GOAL: it shows the line the tutorial sets (`setObjectiveText`), else the story goal page, else FREE FLIGHT. NOTE is an empty slot now: the debt letter is off the clipboard (it is on the cabin desk), with `setClipboardLetter(true)`, `setClipboardNote(textOrDrawFn)` and `BP_CLIP.drawDebtLetter` / `readDebtLetter` as hooks (the letter's first-read log + toast is `storyReadLetter()`).
- **API** (on `window.BP_CLIP` and as bare names): `openClipboardTab(id, show)`, `clipboardTab()`, `clipboardOpen()`, `clipboardTabs()`, `highlightClipboardTab(id, on)` (pulsing amber glow on the tab), `setObjectiveText(str)` / `getObjectiveText()`, `onClipboardTab(fn)` (called with the id and 'tap' or 'flip'), `setClipboardNote(src)`, `clearClipboardNote()`, `setClipboardLetter(on)`, `openClipboardChapter(n | name)`, `clipboardChapter()`, plus `compassHeading()`. The tutorial's existing `tutApi('setObjectiveText', ...)` call now lands on a real function.
- **RFM** (the Cub's quick flight manual): a chapter list (every row tappable) and seven chapters, CONTROLS, START, TAKE-OFF, CLIMB + CRUISE, APPROACH, LANDING, EMERGENCIES, each with a stylised line drawing drawn on the page (the controllers with both thumbsticks marked YAW and the rudder swinging, the prop, the take-off roll in three steps, the climb with a speed dial, the circuit from above, the flare to a three-point landing, an engine-out glide) and a short numbered list. It says plainly that **the thumbsticks are YAW (rudder)**, and what the hand on the stick, the throttle knob, the free-hand trigger and the roof controls each do. PREV / INDEX / NEXT on every page; the page-flip also steps through the chapters.
- **UI pointer on the poke menus**: the job boards, the shop catalogs' two pages, the hangar catalog's service and parts pages, the red emergency signs, Walt's story board and the held clipboard now take the aim dot + trigger (same latch, press lock and target ring as the watch menu). The free hand points only while the aim is on one of them, and a hand holding the clipboard or the catalog never becomes a pointer. Fingertip poking is unchanged. The shop counter's loose items remain fingertip-only.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, W&B pass, lint 25, handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1`, only the favicon 404, tuip 23/23, tuiptap 13/13, tsf (new) 27/27, twatch and tpoint unchanged from baseline (11 and 1 known fails).

## v1.31.38 – Hotfix: the MENU pill's show / hide line was swallowed by a comment in v1.31.36

My v1.31.36 compass edit put a `//` comment in the middle of the watch's per-frame line, so `WBTN.m.visible = W.a > 0.01 && !SETP.open` never ran: the MENU pill kept whatever visibility it last had (it stayed up while the menu panel was open, and did not follow the watch waking or sleeping). The line is back; tuip.cjs (23 of 23) caught it. Nothing else changed (Cub md5, handsexact), no new save keys, no story restart needed.

## v1.31.37 – Tutorial rework, part 1: Pete's letter, Dad's cabin, the radio; objectives you can read

Neil (pt391u, tutorial rework, build 1 of 2). The story is now: Walt is your **dad**. You fell out years ago and left; he went north at the end of August and did not come back; the search has been called off. Old Pete writes to ask you home to sort his affairs, and the truck is yours.

- **The letter on the truck seat** is from Old Pete (glow kept). Parking at the cabin now sends you *into the cabin*, not to the hangar desk (the hangar's Pete letter is retired).
- **Dad's cabin**: a framed photo of Dad and the yellow Cub on the table (the picture now shows on the frame while it rests, not only in the hand - the hangar's Gordon/Norseman photo got the same fix and is still the story clue), **Dad's logbook** moved to the cabin table and rewritten (his last flights: the weather closing in, the bank, and a quiet line about his own kid), the empty **cork board**, and the **bank's letter** - moved off the clipboard onto the table, now written to you about your father. Look at / read all four.
- **The radio**: a valve set on the bookcase crackles when you are done; Pete welcomes you home, says your gear is at Irma's store in Dry Fork and to walk round the Cub and fuel her first. Large subtitles stand over the radio (they scale with distance), and its red lamp blinks while he talks. Then the existing flight steps.
- **Objective display** (Neil confirmed): a subtle glow on each next thing, a short label standing at the thing (sized for the distance, always readable), the objective line sent to the clipboard's OBJECTIVES tab (`setObjectiveText`, looked up by name - it lands with the clipboard build), and the old head-locked line only as the fallback when nothing in the world is labelled (now a world panel 1.7 m ahead that follows with a lag).
- **Saves**: nothing new saved; progress is still `STORY.said.tut`. Existing saves keep playing; a save that was mid-tutorial at the old hangar/Pete-letter steps picks up at the cabin / the radio. MENU > GAME > TUTORIAL > REPLAY starts the new flow. No story restart needed.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, W&B pass, lint 25, handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1`, console clean (favicon 404 only).

## v1.31.36 – A compass on the wrist watch

Neil (pt391u, ask 1). The watch's resting face is now a compass: a card that turns under a fixed amber mark at the top (N in orange, then E S W, a tick every 10°, a longer one every 30°), the heading as a big three-digit number in the middle and the time small beneath it. It reads the Cub's nose heading in the plane and the way you face on foot (the same source as the awake card's HDG line, but exact to 1° instead of 5°), redraws only when the whole-degree heading or the minute changes, and the awake card now sits above the dial instead of covering it, so the compass stays in view after the 3 s look. Nothing physical changed (Cub md5 and handsexact unchanged), no new save keys, no story restart needed. `watchHdg()` returns the heading in degrees.

## v1.31.35 – The shop catalog: a ring binder on the counter at Dry Fork hardware and Cutler's store

Neil (pt390u, shop catalogue). Same look and idea as the hangar's catalog; its rows are the shop's own counter items, so every price, owned / not-yet rule, the 4-item counter, the bell and the tutorial's PAID flow are the old code (`shxStage`, `shxHome`, `shxPay`). Nothing new is saved.

- **Browse**: two pages a spread, six rows a page (Dry Fork 11 items on one spread, Cutler's 16 on two), PREV / NEXT. A row shows the price, ON COUNTER, OWNED, NOT YET or (during the tutorial) PAID.
- **Basket and checkout**: poke a row to put the item on the counter (the basket); poke it again to put it back; COUNTER n / 4 and the running total sit in the footer; PAY rings the bell for you (an empty basket tells you so instead of buying the ammo box). Short of cash says so, as before.
- **Controls**: VR fingertip poke (armed once the finger has left the page, a buzz on a hit). Desktop: look at a page, 1-6 a row, 7 PREV, 8 NEXT, 9 PAY.
- **Cost**: two small canvases per shop (4 in all), redrawn only when what they show changes and you are within 7 m (4 Hz check); hidden beyond 70 m; one merged base mesh a binder; no new light or shader.
- Hank's tutorial line now points at the catalog too.

## v1.31.34 – The tutorial, build three: Irma's reward, the first parcel, the radio call, home, the tour, Walt's last note

Neil (pt390u steps 7 to 11). Same `STORY.said.tut` (steps `return, package, radio, home, tour, close`, then `done`; `h.rw` reward paid, `h.pj` parcel accepted, `h.tr` tour items seen, `d0` deliveries at the start). No new save key; old saves never see the tutorial.

- **return**: walk up to Irma after the fox. She gives you the old flashlight (the game's own FLASHLIGHT pack item, same grip, same trigger; a new story now starts without one so this is where it comes from) and $120. Warm lines, then she hands you the first job.
- **package**: a real job, "IRMA'S PARCEL" (one 12 lb parcel, Dry Fork to Table Mesa, 1.3 km, $110, no deadline) put on the Dry Fork board. One soft line per stage, read live from the job system: accept, load on the rear seat, strap it, fly (distance and left/right), land on the yellow pad. Pay is the normal delivery pay. SKIP THIS PART drops the job and moves on.
- **radio**: the lamp blinks while the message waits; the call rings when the master is on, and "KEY THE MIC" is the lesson (hand mic trigger in VR, ' on desktop). Pete: "come home, there's something in the hangar". The ordinary radio calls (the 60 m hello, the first-payment line) are held back while the tutorial runs.
- **home**: fly home. A windsock hint on approach, and "that is a landing" on touchdown near the hangar (first landing check).
- **tour** (5 required, 2 bonus): pre-flight checklist (clipboard CHECK page), the hangar catalog (pick it up: service and repairs, parts and upgrades), the fuel drums, the job board, the bank note (clipboard NOTE page); bonus: the cot (sleep and save), the windsock (weather). Each gets one explanatory line.
- **close**: Walt's last short note lies on his desk; read to the end and the tutorial is `done`: story continues.
- SKIP THIS PART now steps through every new step; SKIP TUTORIAL ends it.

## v1.31.33 – The tutorial, build two: fly to Dry Fork, collect the company's order, the journal, spotting the eagle, sneaking up on the fox, the rifle

Neil (pt390u steps 4 to 6). Same framework; progress is still `STORY.said.tut` (now `{ s, h, f }`: `f` the flight sub-step, `h.sup` the supplies collected). No new save key; old saves never get the tutorial.

- **fly** (sub-steps `walk, start, roll, lift, climb, turn, nav, land, stop`): one soft line per step, each checked against the live aircraft, so a pilot who already flies skips whatever they have done. Engine start follows the Cub's own checklist order (fuel valve, master, mixture, carb heat, prime, throttle, mags, starter). Navigation is a words-only hint ("Dry Fork, 2.8 km: to your left"); the landing prompts correct gently (strip runs north-south, a bit high, a touch fast, sinking quick). MENU > GAME > TUTORIAL > SKIP THIS PART skips one sub-step (or one step). No physics change.
- **supplies** (Dry Fork hangar): rifle, binoculars and ammo go through the hardware counter's own flow with the price at nothing, the tags read PAID and the bell is rung for you; the pack, knife and two lunches lie on a table beside it as the existing ground pickups (so the grips are the ones you have). A new story starts with no pack, knife, lunch, rifle or binoculars. Irma stands by the table. Desktop: E at the table takes pack, knife and lunch.
- **journal** (open the clipboard on its LOG page), **eagle** (Irma's goat request; the golden eagle circles over the flat east of the strip: binoculars on it), **sneak** (the red fox is eating at the goat: low and slow lets you in, upright is wary at 16 m, rushed bolts at 36 m, and it creeps back if you try again), **fox** (point at it), **rifle** (take it off your back, load, work the lever, aim, squeeze; a shot that finds the fox sends it running, unhurt: the game has no kill for a fox). **return** is where build three picks up.
- The goat is lying in the grass with a red collar and bell, tasteful. The existing eagle and fox are moved to Dry Fork for these steps and put home after.
- **Tidy:** the opening toasts and GOAL/HINT toasts are gone during the tutorial (the GOAL page shows the tutorial line); the truck letter has a soft pulse in the corner of the eye and a chime from the seat until it is picked up.
- Letters now say Dry Fork is about two miles east (it is 3.3 km).

## v1.31.32 – Performance: the Render scale now works live in VR, Low really cuts cost, the animals spread out and hide when far, a CPU / GPU readout

Neil (pt388u): ~66 fps on the Quest, lower settings changed nothing. Headless A/B (relative counters, see the report): the scene is ~620-780k triangles and 110-250 draw calls per eye, drawn twice in VR; the JS side is ~1 ms a frame here (a few ms on a Quest).

- **Render scale applies live in VR (lowering it):** it used to wait for the next VR start, which is why the presets and the scale row did nothing mid-session. A lower value now shrinks the viewport inside the running session at once (the same `requestViewportScale` path auto quality uses; the readout says "view N%"). A higher value still needs the next VR start (the framebuffer is made at session start).
- **Props follow the settings:** rocks, stumps, bushes (prop3d) ignored Tree density and Draw distance, so SPARSE / NEAR / PERFORMANCE left all ~60k triangles drawn. They now scale with Draw distance (NEAR / MEDIUM) and Tree density (and the auto-quality forest step); at NORMAL / FULL nothing changes.
- **Animals spread over the map:** ten of the land mammals / birds now live 135 to 640 m from the hangar (lynx 310, black bear 340, wolf 430, brown bear 520, sheep 560, caribou 600, goat 640); the fox (the pointing lesson), the small ones and the water species stay near the start. An animal further than 280 m (170 m on NEAR draw distance; 600 m with binoculars up) is not drawn at all.
- **Tree and prop lists repacked half as often:** the 3D trees / props rebuild their instance lists every 0.15 s or 8 m; each rebuild is the biggest single CPU item (3-8 ms here, a few times that on a Quest, 6-7 times a second). Now every 0.35 s or 12 m (the fades still use the live camera distance; the lists reach 40 m past the far fade).
- **PERFORMANCE** also sets Ambient life to 1 (BALANCED / QUALITY set it back to 2); animals hide beyond 170 m on a NEAR draw distance.
- **FPS counter (Graphics > FPS counter, F3):** a third line says CPU-bound / GPU-bound (cpu time close to the frame time = CPU) with the live view % and the auto-quality step.
## v1.31.31 – The Cub's checklist is on the clipboard, the job board stands by the hangar, and the car park is at the cabin

- **Checklist.** The laminated checklist card that hung under the right of the panel beside the hand mic (and its holder) is removed. The same checklist is now the clipboard's last page, **CHECK** (page 8 in a story game, page 5 otherwise), drawn 1.28x on the page so it reads at arm's length. The page tabs shrink to fit eight tabs. Desktop: **J** holds the clipboard up on CHECK, J again puts it away (it used to bring up the card). The old card is only an inert, hidden stub: no grab zone, no yellow home ring, and an old save's saved card position is ignored. The clipboard's hold pose, Pose Lab data and the hand pose hash are untouched (handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1`). The checklist was a static card, so there was no tick or progress state to carry over.
- **Home job board** moved from the east shoulder of the strip (18, -28) to beside the hangar (-18.5, -17.5), on the west shoulder (the strip's edge is x = -16), facing east across the strip and apron; the emergency sign stands beside it. Its yellow cargo pad moved with it (-18.5, -25.5), the same 8 m along the shoulder as before, so jobs taken at the board lay their cargo on the new pad (the paper map, job lines, delivery and the board's tree / scenery clearing all follow the board / pad).
- **Car park (Walt's pickup pad)** moved from the hangar's south wall to the cabin: the marked pad (gravel, white logs, stop log, sign) now sits on the south side of the home road at (44.5, -9.4), 8 m east of the cabin and just off the road (about 3 m from its edge), nose west. Driving down the road from Walt's gate (106, -19.3) the cabin is dead ahead and the pad is on the left just before it. The truck's respawn / new-game parking, the arrival trigger (`TK.ARR`), the GOAL waypoints (gate, road to the cabin, pad), the GOAL text, the intro and arrival messages, the stop-log collision and the cleared scenery are all at the new pad. The old lane past the cabin and across the apron to the hangar is gone from the goal path.
- **Tutorial text (v1.31.30 build one)** follows the car park: the drive step says to park by the cabin, Walt's letter says to park by the cabin and walk across the strip to the hangar, and the parked line points at the hangar across the strip (the step logic already used the pad's position, so it needs no other change).
- No new save keys, no story restart (a truck saved in v1.20.1 or later stays where it was left).

## v1.31.30 – The tutorial, build one: Walt's letter on the truck seat, drive to the strip and park, the hangar's logbook / photo / clue board, then Old Pete's letter

Neil (pt390u): an interactive, Stardew-gentle tutorial, then the story. Build one is the framework plus the first three beats.

- **Steps (an objective state machine, one object):** `letter` (Walt's letter on the pickup's passenger seat; done when you have read to its last page) -> `drive` (take the truck down to the strip; done when it is stopped within 4.5 m of the parking pad, or you are on foot at the pad) -> `hangar` (read the logbook to its last page, look at the photo, and study the clue board for a couple of seconds from within 4.6 m: any order) -> `helper` (Old Pete's letter turns up on Walt's desk; done when read to the last page) -> `fly` (the hand-off: fly the Cub to Dry Fork for the supplies; the next build).
- **Cues, all quiet:** one soft line of text low in the view that fades in over a second, holds about 10 s and fades out (it comes back when a step starts, when a hangar item is ticked off, and from the menu: GAME > TUTORIAL > SHOW OBJECTIVE); a slow golden glow and one gentle chime on the letter that matters (a second chime when you walk within 3 m); a small red lamp on the Cub's panel by the radio handset that blinks when a message is waiting (wired for the later steps; it also blinks for an incoming radio call).
- **The letters** are readable props like the logbook: grip one (desktop: E), the page floats at the hand, the trigger turns the page, a letter is 2 to 3 pages at a comfortable size. They reuse the logbook's hold, ghost and flex, so the Pose Lab holds are untouched (handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1`). The truck letter rides the seat with the truck.
- **Skip / replay:** menu GAME > TUTORIAL: SHOW OBJECTIVE, REPLAY TUTORIAL (poke twice; the letter goes back on the truck's seat), SKIP TUTORIAL (poke twice). NEW STORY starts it; NEW STORY is still a full wipe (it reloads from nothing). Old saves and free-play games have no tutorial.
- **Save:** no new key. The progress is `STORY.said.tut = { s: step, h: { log, photo, board } }`, inside the story's existing `said` field. No story restart; a save with no `tut` simply has no tutorial. Cub physics unchanged (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`).

## v1.31.29 – Tree LOD swaps no longer pop: every birch LOD matches (shape, colour, trunk marks), and the swaps are spread over a distance range

- **Cause.** The low birch LODs (v1.31.25) were not the same tree: LOD 2-4 merged the leaf clumps into 3-5 oversized blobs (up to +140 % volume, gaps closed), LOD 4 dropped the trunk marks, the impostor crown was about 8 % brighter than the meshes, and every tree switched LOD at exactly the same distance (one ring round the player).
- **Birch LODs rebuilt from one canopy** (`gen_birch.py`): the same 12 leaf clumps at every LOD (merged only at the smallest), fewer facets (icosahedra, then octahedra), softer baked normals and a small brightness trim so the average crown colour is within about 2 % of LOD 0, the dark trunk marks kept (fatter at distance) and branches in the trunk cream. Tris 1504 / 838 / 461 / 210 / 132 (was 1504 / 838 / 429 / 256 / 111): same cost.
- **Impostor** birch cells re-rendered; foliage trimmed 8 % so it matches the meshes; atlas still 4096x1280.
- **Per-tree LOD distance jitter (+-12 %)** from the tree's own random number, used identically by the CPU LOD choice and the shader fade, so the switches are spread over a ~25 % deep zone. The dithered cross-fade (30-58 % of the switch distance wide, both LODs drawn) and its hysteresis are unchanged; LOD distance is measured from the camera each frame (no head-turn dependence).
- No new save keys, no story restart.

## v1.31.28 – Menu buttons that always press, no wrist CLOSE pill, a draggable panel handle, no finger bend, and an aim line from the dominant eye (with CALIBRATE AIM)

- **Next / Prev (and every lower button) intermittent after the first press: fixed.** Three causes, each reproduced in `qa-spot/tbtn.cjs` before the fix: (1) the 0.3 s press lock (`LOCK_S`, added in v1.31.18 to stop a fingertip tap and a trigger pull counting twice) dropped ANY press within 0.3 s of the last, so a quick second tap was silently lost; a trigger press now only needs 0.08 s since the last trigger press (contact bounce), and the 0.3 s lock stays only between a fingertip tap and a pull (the same press seen twice); (2) pulling the trigger moves the aim (the fingertip origin followed the dipping index, the controller tips), and the 3.3 x 2.4 cm PREV / NEXT / CLOSE buttons sit on the panel's bottom edge, so the aim had often slid off them by the frame the trigger crossed the threshold: the press now goes to what was under the aim just BEFORE the pull started (a latch of the last un-pulled frame, used if still within 7 cm of the current aim and inside 0.45 s); (3) the wrist MENU / CLOSE pill sat right under the panel footer, so a pull a few mm low closed the menu (see below).
- **No CLOSE button on the wrist.** While the panel is open the wrist pill is hidden and cannot be poked or aimed at (it is still the MENU button when the panel is closed). The panel's own CLOSE (and GAME > RESUME) stay.
- **The pointing finger stays straight on the trigger** (menu, Field Guide book): the index no longer dips (it was 0.03 + 0.4 x trigger); it also stops the fingertip, which is the aim origin, moving as you pull.
- **A round handle under the panel.** Aim at it and pull the trigger (or pinch), hold, and move: the panel comes off the wrist, hangs in the rig where you let go (faces your head, stays upright, grows up to 2x with distance so it stays readable), and keeps working with the aim from afar (the orange dot on the fingertip and the target ring on the panel are unchanged; near-touch still works). Reach out with the hand to send it further (0.3 to 2.3 m), draw back to bring it closer. Put it back: double-select the handle, or MENU > COMFORT > PANEL: ON THE WRIST button, or it comes back on its own if it is more than 3.2 m away when the menu opens. A detached panel does not auto-close when the wrist drops. Session only: nothing is saved.
- **Pointing at animals: the aim line starts at the dominant EYE.** The old origin was the head centre (halfway between the eyes), while a person points with one eye through the fingertip; the line through the same fingertip differed by about 3.7 degrees at arm's length (half a metre at the animal). `CMP.PT.EYE_X` is now 3.2 cm toward the dominant hand's side (right-handed = right eye) instead of 0. New **MENU > CONTROLS > POINTING AIM** page: *Aim: sideways* / *Aim: up / down* (-5 to +5 cm in 0.5 steps) nudge it, and **CALIBRATE AIM** closes the menu and puts an orange marker 8 m ahead: point at it as you point at animals and hold still for 1.2 s, and the eye offset that puts marker, fingertip and eye on one line is solved and applied (clamped to 5 cm). Stored as two numeric fields (`aimx`, `aimy`) inside the existing `bp_gfx` settings: no new localStorage key, nothing in the game save.
- Tests: `qa-spot/tbtn.cjs` (next / prev at 0.5 / 0.35 / 0.2 s cadence and with the aim sagging 10 and 18 mm, pill hidden, handle drag, distance select, double-select re-attach, the COMFORT button, far re-attach, no auto-close, no stored key), `qa-spot/taimcal.cjs` (the eye origin, the nudge, the calibration solve and its storage, a left eye, jitter, cancel), `tuip.cjs` updated (no trigger dip, no CLOSE pill).

## v1.31.27 – The animals are spread right round the base, and they move: idle, graze, wander, and bolt when you come close

Neil (pt387u): "Can you spread out the animals around the base and add animations."

- **Spread out:** the twenty ground species are no longer a block on the north lawn. Each has a bearing and a distance from the hangar (all within 200 m, so the binoculars reach every one; nearest 30 to 46 m so you can point at them from the hangar): hare N 30 m, owl NW 46 m, fox NE 55 m, wolf NNE 120 m, porcupine N 68 m, caribou N 170 m, lynx E 110 m, brown bear ESE 95 m, Dall sheep SE 185 m, mountain goat SSE 150 m, raven S 36 m, wolverine S 72 m, crane SSW 125 m, black bear SW 92 m, marmot W 40 m, and the water-edge species (goose, mallard, beaver, otter, swan) on the east bank of the river 120 to 170 m west. Each spot is searched for in a fixed order, so the layout is the same every start, and it must be off the strip, out of the river and any town, away from the hangar, on a gentle slope; water-edge species need a bank 6 to 28 m from the water. The osprey (x -170, z -9) and golden eagle (x -55, z 351) are unchanged.
- **Animated (no new models, no new clips):** procedural on the three bones every model already has (root / body / head) plus the whole-body bob, rock and terrain tilt. **Idle:** head glances (owl up to 125 degrees each way, raven 90), looks at you when you are within about 2 x its flee distance, breathing, and a quick ear / tail twitch every few seconds. **Graze / peck:** head dropped (hoofed and furred animals), quick pecking for the birds. **Wander:** walks to a spot inside its home range (5 to 20 m by species) on valid ground, with a gait bob and rock; the hare and marmot hop. **Startled:** come closer than its flee distance (hare 14 m, wolf 30, caribou 30...) and it runs from you at 3 to 8 m/s for up to 9 s, stops, watches you, then wanders home. Never into the river or onto the strip (each step is checked).
- **Cheap:** one seeded random stream per animal (the world rand() is untouched). Within 210 m (binocular range) an animal updates every frame; 210 to 500 m it moves four times a second with no pose; beyond that it is not updated. Ground follows `groundY`. The idle mixer is no longer updated per frame.
- Spotting, the Field Guide and the saved log are unchanged (the log still rides in the optional `cmp` field): **no new save keys, no story restart.** Cub physics unchanged (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`).

## v1.31.26 – Osprey and golden eagle (Rodin 2.5 models, owned by Neil): perched on a post in their habitat, then up and circling

- Two new species, 22 in all: **osprey** and **golden eagle**, each a perched model (`idle` clip) and a flying model (`flap` + `glide` clips): `wildlife/glb/osprey_perch.glb`, `osprey_fly.glb`, `golden_eagle_perch.glb`, `golden_eagle_fly.glb` (2396 / 2412 / 2388 / 2466 tris, no decimation, one 1024 px diffuse each, flat-shaded, rigged, life size: bill to tail 0.58 m and 0.85 m, wing spans about 1.5 m and 1.9 m in the glide). Made free in Blender from the four Rodin GLBs (no credits spent): feet on z = 0, facing -Y, the wings of the flying models lengthened to a real span and mirrored for symmetry (the Rodin osprey_fly wing was not actually lopsided in the file; the symmetry pass leaves it exact), the jay-v2 stronger flap stroke, finger feathers weighted with the wing so they follow it.
- They live where they would: the **osprey** perches on a 2.6 m post on the east bank of the river, 160 m west of the hangar (x -170, z -9), and about every 20 s (or when you walk within 14 m) takes off, climbs, circles over the river at 17 m for about a minute (a flap burst, then a long glide, banking in the turn), then spirals down and lands; the **golden eagle** sits on a 1.4 m post on the open rise 360 m south of the hangar (x -55, z 351), and soars a wide 170 m circle 32 m above it (nearest the hangar about 190 m, so the binoculars can reach it). The perched model swaps for the flying one on take-off and back on landing.
- Spotting and the Field Guide: both are spottable in flight or perched (pointing gesture, 45 m; binoculars, 200 m; the same 20 degree cone and hold time), with field notes (Pandion haliaetus, Aquila chrysaetos). Chapter 12 is now pages 13-34 (22 species); the contents page counts them. A new species just appears undiscovered in the existing `cmp` save field: **no new save keys, no story restart**.
- `wildlife/species-spec.json` gets both species; CREDITS notes the models (Rodin 2.5 generated, owned by Neil). Cub physics unchanged (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`).

## v1.31.25 – Birch rebuilt: cream bark with dark marks, branches the same colour as the trunk, flat green leaf clumps, and no more flicker from fine/thin geometry

- The old birch was an AI-generated soup of ~1500 thin pieces: the branches and stems were part of the leaf mesh (so they stayed green), and the sparse flat leaf cards and sub-pixel stems shimmered in the headset and in the far impostors.
- New procedural birch (`wildlife/blender/trees/gen_birch.py`): cream trunk with a few dark ring marks, thicker branches in the same cream, closed flat-shaded green clumps in four greens. LODs 1504/798/453/249/127 tris (was 1500/800/450/250/119): same cost. Far LODs use thicker branches so nothing is sub-pixel.
- Birch impostor cells re-rendered (albedo and normals); atlas stays 4096x1280, other species untouched. Dithered LOD fade, sway, snags, placement counts unchanged. No new save keys, no story restart.

## v1.31.24 – 2D reeds, twice as many

Neil (t380u): "Can we make the reeds 2d and increase their default density."

- **2D:** the river reeds are now instanced cut-out cards, not 3D blades: three crossed vertical cards per clump (6 triangles) with one procedural reed texture (flat low-poly greens, brown cattail heads on about 40 % of the clumps, alpha-tested with mipmaps, no blending, so no sorting). One draw call for all of them, fully drawn to 120 m and dithered away by 200 m (same dither as the trees), at most 3,000 clumps a frame. Static, no collision. They read from the cockpit and the ground in stereo because the crossed cards look right from any side.
- **Denser:** 4,927 clumps became 10,062 (2.04x), spread evenly along the whole river including the southern reaches. The busiest river view draws about 610 clumps (3.7k triangles; the 3D reeds were up to about 19k) and the frame has 1 draw call for reeds instead of 2.
- **Independent of the 3D props:** the reeds live in the new `wildlife/reeds.js`, so `?prop3d=0` has reeds now too. `?reeds=0` turns them off. The 3D reed code is gone from `prop3d.js`; willows, bushes and driftwood are handled exactly as before.
- **Unchanged:** the Cub's physics block (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`), hand tracking, save keys. **No story restart is needed.**

## v1.31.23 – NEW STORY is a complete reset: the Cub comes back undamaged (it kept its crash damage), and nothing else from the old run carries over

Neil (pt377u): "I crashed the cub and restarted the story but the cub remained damaged. Make sure there's nothing flowing over, it should be a complete reset."

- **Root cause (two parts):** (1) the in-place restart a headset uses (`svInPlace`, the menu's NEW STORY) reset the flight and loaded every module with `null`, but `ecoLoad(null)` simply returned, so the Cub's wear and crash damage (`ECO.gear`, `ECO.eng`, tyres, oil, brakes, seized, the crash bill) stayed, and the V3 CRASH module's own state (damage per part `CRX.dmg`, the dents + bent prop, pilot health, a wreck / recovery / fade in progress, the flare gun) was only ever read at boot and never reset; (2) `saveGame('reset')` at the end of the restart then wrote that old damage straight into the new save (the crash module stores it in the existing `eco` blob as `cx` / `hp`), so even a reload brought the wreck back.
- **Fix:** `ecoLoad(null)` now restores a fresh Cub (`ECO0`, the boot values); the crash module wraps `ecoLoad` so every load (a new game, or a LOAD in place) sets its damage and health from the save's `cx` / `hp`, or to undamaged / 100 % with no save (`CRX.reset()`: damage, overlay, bent prop, state machine, fade, flare gun and flare, counters). `ecoCrash` bills, `DLV.paid / done / spent / iseq` and the crash-seen flags, the weather (`wxLoad(null)` is clear, as at boot, instead of keeping the old storm), `HUNT.shots / hits` and the truck's trip meter and pedals are reset too.
- **Already reset (checked, unchanged):** position / orientation / velocity, fuel (full), engine + temperatures + switches, flaps, trim, battery / master, floats / wheels, upgrades and parts fitted, cargo and the jobs on the boards, the rescue call and its party, the carried pack items, the fish creel, the story flags, the truck's place / gear / engine / lights (the truck has no damage state).
- **Not changed:** flight physics (Cub md5 `39464a9a5ad7a3d48197f5b9b5be85e8`), RESTART FLIGHT after a crash (still a recovery: the damage stays until you pay for the hangar repair), saves (no new key; `cx` / `hp` are the existing `eco` fields), and CONTINUE of an existing damaged save (still loads damaged).
- **Existing saves:** they load exactly as before; only NEW STORY (and a LOAD in place) behave differently, now clearing the live wreck. No story restart is needed for this update.
- **Regression test:** `node story-reset-test.mjs` crashes the Cub eight ways (gear, nose, water, wheels-down on the water, floats crushed, a cliff / trees mid-fade, a fatal crash through the wake-up, a wing strike) with the session dirtied (truck moving, storm, a rescue call, an active job, carried items, switches, cash), runs NEW STORY, and requires state + visuals to equal a fresh boot; it also checks the saved `eco` blob, a reload and LOAD in place. It fails on v1.31.21 (damage, health and weather carried over) and passes now.

## v1.31.22 – spotting: the sweet spot is your eye, your fingertip and the animal in one line

Neil (pt377u): "can we make it so the sweet spot is when the players eyes line up with the tip of the finger and the animal?"

- **The aim line is eye -> fingertip** (`cmpSpotTick`): from your head (the camera, the cyclopean eye between your eyes) through the tip of your pointing index finger (`HANDS.st[h].tip`, controller and tracked hands alike). The controller's own pointing direction and the finger's direction no longer matter; it is where the fingertip sits against your eye. Put the tip of your finger over the animal, as if covering it with your fingertip.
- **Same cue as v1.31.17:** the angle between the eye -> fingertip direction and the eye -> animal direction is measured; within `CONE_DEG` 20 degrees the yellow circle appears on the animal and shrinks as the two lines meet, inside the animal's aim radius (at least `CENTRE_DEG` 2) it keeps shrinking and the animal is spotted after `SPOT_S` 1.0 s. The circle stays centred on the animal. Binoculars are unchanged.
- **Constants:** `EYE_X` 0 m sideways offset of the eye from the head centre (0 = cyclopean; set 0.032 for a right-eye / -0.032 for a left-eye dominant aim), `FT_MIN` 0.12 m (a fingertip closer than that to the eye has no line), `FT_FWD` 0.3 (the fingertip must be in front of your face, about 72 degrees or less off forward). `cmpPointRay` (the old hand ray) is gone.
- **Cost:** no allocation (matrix reads and the existing scratch vectors only); `tgarb` still about 3 B/frame while a circle is up (the cached clear-line test), 0 otherwise.
- **Tests:** `tpoint` 76 (new: tip on the eye line spots; angle measured eye-to-fingertip, 8 degrees; controller aimed at the fox is ignored when the tip is off the line; 25 degrees none / 19 circle; four head positions agree with independent maths; head stepped 25 cm sideways breaks the line; `EYE_X`; fingertip on the eye or behind the head; tracked hand). `t1b`, `tgarb` updated. No save keys, Cub md5 and hands hash unchanged.
## v1.31.21 – the rescue party's canoe is a real canoe, afloat at the water's edge, easy to see

Neil (pt377u): "...the canoes ... could not be seen."

- **Before:** the "canoe" was a plain 0.8 x 0.35 x 4.4 m green box lying on the grass 6 to 8 m from the water, the same green as the meadow, so from the air it was a dark speck (and in v1.31.20's rock cases it was inside the pillar).
- **Now (`emgCanoe`):** a ~4.9 m red canoe (pointed bow and stern, cream gunwales, two thwarts, a paddle) floating in the creek / river / lake edge 1.2 m in from the bank, long side along the water, on the real water surface height (`fWaterAt`), 3 to 9 m from the people, inside the 12 m cleared circle. A 2.6 m signal pole with a bright orange flag stands on it so it shows from the air and from 100+ m (a bare red hull only shows 2 px tall at 100 m at a low angle). The tarp, pack and the waving people are as before. Hikers' camps are unchanged.
- **Cost:** the canoe parts merge into the party's existing one-mesh props geometry (12 more boxes / cones), no new draw call; built once when the call-out is accepted.
- **Mission rules unchanged:** spot distance, the 60 m drop radius and the rescue / boarding all use the party's position, not the canoe.
- **Saves:** no new key; a mission in progress on an old save gets the new canoe when it loads.
- Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, W&B pass, lint 25, only 404 is the favicon, `handsexact` `348cc2f00f0127fc393fb0bc0b5e6bc1`.

## v1.31.20 – rescue parties are never placed inside a rock pillar (the invisible canoes at the arch)

Neil (pt377u): "I did the rescue mission for the canoes near the arch. They could not be seen."

- **Cause:** a canoe party is placed 5 to 8 m off a creek's water edge. The east creek ran through the Needle Eye Arch's south-east pillar (v1.31.19), so every canoe call-out whose random draw landed on that stretch put the party, the green canoe box, the tarp and the people inside or behind the solid rock. Headless, call-out 3785 stands inside the pillar: from 3 m and 20 m the camera sees only rock (reproduced). Of 6000 generated call-outs, 72 were within 400 m of the arch (48 canoe parties): 3 stood inside the rock capsule and 5 within 14 m of it, i.e. in or hugging the visible pillar.
- **Fix 1, new call-outs:** `epSar` now rejects any site inside the arch's legs or a sea stack plus 14 m (`VISTA.rockNear`, the collision capsules plus a margin for the visible rock being up to 7 m wider). Over the same 6000 call-outs: 0 sites in rock, all 71 near the arch on the new creek bank, 5.1 to 7.9 m from the water.
- **Fix 2, saves already in progress:** the first frame after a load, a saved or offered call-out whose party stands in rock (or, near the arch, whose canoe bank has moved with the creek) is moved to the nearest dry, flat, clear bank spot (a canoe party: 3 to 10 m from the water), the red search circle moves with it, the people are rebuilt there and the map redraws. In the four old-save cases tried the party moved 40 to 44 m, 7.3 to 9.3 m from the water, flat, clear of rock. Nothing to do on your side; the mission keeps its timer, pay, progress and bundles.
- **Saves:** no new key (only `emg.x/z/cx/cz` of a call-out already in the save change).
- **Unchanged:** hikers and fixed rescue areas, rescue / drop rules (60 m), spotting distance, the rock's collision.

## v1.31.19 – the east creek no longer runs through the Needle Eye Arch's pillar

Neil (pt377u): "the river ran through one of the arch pillars."

- **Cause:** the east drainage creek (the one from the icefall's meltwater at 4800, 3400 down to 2600, 1600) runs along the arch's axis but 44 m off to the side, which is inside the south-east pillar (the pillar spans 38 to 78 m from the centre line, the creek was 0.7 m inside its rock).
- **Fix:** after the creek points are built (`ARCH_SITE`, one shared centre + axis that the arch itself is now built from), the creek is bent to the middle of the opening: a full shift within 40 m of the arch plane, easing back to its old line by 240 m (smoothstep, so there is no kink; the slope across is at most 0.33). Nearest creek edge to the rock is now 41 m (was inside it); segment spacing stays 11.9 to 13.4 m.
- **Everything reads the same points:** the water ribbon, the map line, the water sound, fishing, `waterDist` (so reeds, rescue sites, the beach test and the tree clearing) all follow the new line. The creek has no terrain carve, so nothing needed re-cutting. The reeds only grow on the main river, none near the arch.
- **Saves:** no new key; nothing in a save depends on the creek line.
- **Unchanged:** the arch rock, its collision, the main river and the other four creeks.
- Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, W&B pass, lint 25, only 404 is the favicon, `handsexact` `348cc2f00f0127fc393fb0bc0b5e6bc1`.

## v1.31.18 – menu + Field Guide: the dot sits on your fingertip; tap it OR pull the trigger

Neil (pt377u): "Make it so the orange dot is always under the tips of the finger. The player can either pull the trigger to select or tap the UI."

- **Dot on the fingertip:** whenever a pointing hand is up for the watch menu, the MENU pill or the open Field Guide, the orange dot is drawn on top at the tip of your index finger (`st.tip`), always, not out on the panel. A small ring (`UIP.tg`) marks the control your trigger would press.
- **Tap (`UIP.tap`):** push the fingertip into the panel, the MENU pill or a book tab / contents line (the old poke tests, 8 mm trigger depth, arm off the surface first) and it presses, with the haptic. It only works from a pointing hand (`uipTapOk`): controllers must be in the UI pointing pose; tracked hands also need the index straight (`TAP_EXT` 0.82) and the middle finger curled (`TAP_CURL` 0.88), so a flat hand, a fist or the other fingers never tap. The legacy touch-only path stays behind `UIP.touch` for the old test suites.
- **Trigger still works:** trigger (or pinch on tracked hands) selects as in v1.31.16, aimed from the fingertip along the controller.
- **No double press:** trigger and tap share one real-time lock per hand (`LOCK_S` 0.3 s, `uipOk` / `uipMark`), so pulling the trigger while tapping presses once. The book's own page-turn lock still applies.
- **Tests:** `tuip` 23, `tuiptap` 13 (new: tap press, arming, debounce, palm / other finger, pill), `tuipbook` 11, `tuipbooktap` 8 (new). No save keys, Cub md5 and hands hash unchanged.

## v1.31.17 – spotting: no beam; a yellow circle round the animal that shrinks to spot it

Neil (pt376u): "Remove the beam when pointing. Instead, if the player is pointing at an animal, when they're within 20 degrees, the yellow circle appears around the animal and as they point closer to the direction of the animal, the circle gets smaller and eventually once the player is centre, the circle continues to get smaller until the animal is spotted."

- **No beam:** the thin ray tube from the finger is gone (`CMP.PT.rays` removed).
- **The circle (`cmpCircles`):** while a hand makes the pointing gesture and its aim is within `CONE_DEG` = 20 degrees of an animal you have not logged (nearest in angle, within 45 m, clear line), a yellow ring appears round that animal. Its size is an angle on screen (animal's own size plus up to `FAR_DEG` = 7 degrees at the cone edge, fading in brighter as you close in), so it reads the same at 5 m and 45 m. Once the aim is on the animal (inside its aim radius, at least `CENTRE_DEG` = 2 degrees) the hold runs and the ring keeps shrinking, to `END_K` = 45 % of its size, until `SPOT_S` = 1.0 s is up and the animal is spotted. Off-centre the circle shows but nothing progresses. Fades out in 0.1 s when the pose or the aim goes.
- **Same rules as before:** the pointing gesture is still needed (fist, open hand, trigger, held item: nothing); the old 1 s hold on pointing is replaced by this shrink (binoculars keep their own 1 s hold and ring); logged animals are never circled and only block the aim if you point through them; terrain / hangar line-of-sight as before.
- **Cost:** one 96-triangle ring per hand (`depthTest` off, one draw each, only while visible), no allocation per frame; the clear-line test (8 terrain samples through the wrapped `groundY`, which boxes its results) is cached per hand for `LOS_S` = 0.4 s and only runs while a circle is up (about 3 B/frame then, 0 otherwise).
- **Tests:** `tpoint` 65 checks (no beam object, 25 degrees none, 19 / 10 / 5 / 0 shrink monotonically, centred on the animal, off-centre never spots (2.5 s at 12 degrees), spot time 1 s + dwell, fade, logged animals, gestures and tracked hands as before, binoculars unchanged), `tgarb` heap sampling. No new save keys, physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, W&B pass, lint 25.

## v1.31.16 – the watch menu and the Field Guide: point and pull the trigger, the dot is in front of the hand, the menu faces you

Neil (pt376u): "Interacting with the menu is finicky. There's an orange dot ... on a graphic layer where the player can only see it if it's behind the hand. Make the hand gesture always a pointing one and they have to pull the trigger to interact. Same for the guide book. For the menu interface, always have it pointing at the player's face regardless of which direction the player moves their wrist."

- **Point + trigger (new `UIP` pointer, `uipTick`):** while the watch menu is open (panel, the MENU pill or the old board) or the Field Guide is open, the free hand is forced to the pointing gesture (index extended, the other fingers curled, thumb relaxed) through `handTargets`; releasing the menu / book gives the hand back. Controllers use their aim ray; the trigger edge (rising past 0.6) presses. Tracked hands use the index finger's line and a thumb-index pinch (on at 2.2 cm, off at 3.5 cm).
- **The dot is in front of the hand:** a camera-facing disc (orange, dark rim) with `depthTest` off and `renderOrder` 5000+, so the glove no longer hides it; it keeps a constant visual size with distance, only shows while the aim is on the panel / pill / tab / contents line, and goes pale and smaller while the trigger is down. One mesh pair per hand, built once, no per-frame allocation.
- **No misfires:** the fingertip pokes on the menu and the book are gone (kept only behind `UIP.touch` = false, for the older regression tests). A press needs a fresh trigger pull on a target, a trigger already held when the dot lands does nothing, and the book's chapter tabs / contents lines fire once per pull (the old slide-along-the-tabs while held is the one exception).
- **Menu always faces you (`wpFace`):** the open compact panel hangs over the dial (up and toward your head), looks at your face and keeps its text upright for the head, whatever the wrist angle; closes back to the wrist pose when shut.
- **Unchanged:** the desktop menu (Esc / F2) and book keys, controller ray hook `window.__ray` for tests, hand pose elsewhere (`handsexact` hash same), no new save keys, physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, W&B tests pass, lint 25, only 404 is the favicon.
- **Tests:** `tuip` 23 checks (pose forced, dot in front of the glove incl. render order / depth test, trigger edge, pinch, press once, held-trigger landing, menu pill, board fallback, book tabs / lines / pages), `tuipbook` 11, panel faces the head over wrist angles; older watch / book suites run in the legacy touch mode.

## v1.31.15 – watch menu tidy-up: grouped pages, plain labels, one-line descriptions, ON / OFF switches, cost bars

Neil (t376u): "go over the interface menus to clean them up a bit." Tab content and layout only: how the panel is pointed at and selected is unchanged.

- **Rows:** every setting has a short plain name, a one-line description under it, and a control that shows its state: two-choice settings are a two-part switch with the lit side filled (OFF / ON, FLAT / FILM ...), longer lists are a pill with a dot per step; a value that differs from the default keeps its amber outline.
- **Performance cost:** on the graphics pages three small bars by each row show how much the CURRENT choice costs the frame (a design estimate, not a measurement on the Quest); the footer says "bars = cost to the frame". The flat-forest density row is greyed out ("no effect with 3D ONLY trees") when Tree style is 3D ONLY.
- **GAME** is RESUME / RESTART plus a new page STORY + TIME (story hints, time of day, day length: these were hidden under Comfort and Graphics). **GRAPHICS** is four named pages: PRESETS (the three presets, the FPS counter, live numbers), SPEED (render scale, foveation, auto quality, refresh, shadows, Cub lighting, terrain light), WORLD (trees, forest, distance, grass, clouds, haze, ambient life) and LOOK (colour grade, water, weather, ground style / texture, anti-aliasing). **COMFORT** is one page (vignette, turning, stick, control labels, recentre). **CONTROLS** is HANDS (dominant hand, glove, body, item weight), HAPTICS, FISHING and the controller help. **AUDIO** is one VOLUME page. Page names show "NAME n/N" in the footer. SAVE is unchanged.
- **Not changed:** every setting and its values and save key (no new save keys), the presets, the desktop menu and the fallback board. **No story restart is needed.**

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`).

## v1.31.14 – a failed zoom pass can no longer leave the world half-frozen; cockpit visibility regression test

Neil (t376u): "whilst I was testing the items in the cockpit disappeared (mixture knob, fuel valve), all of them. I could still interact though."

- **What I checked:** every graphics option value, every preset and every auto-quality step, with the cockpit switches moved off their batched state, plus a random 120-step stress run: after each change every cockpit interactable's layer, batch membership, parent visibility, material state and matrices were checked. Nothing vanished in software GL, so the exact Quest trigger is not proven.
- **A real fault found on the way:** `binoRender` and `h2Render` (the binocular and scope views) froze the scene's matrix updates, hid your head rig and body, and switched XR rendering off for the zoom pass, and put them back only if the pass did not throw. A throw (for instance a shader that fails to compile right after a graphics change) left the world matrices frozen and the rig hidden for the rest of the session: moving things stop updating while the controllers still hit the invisible switches. The zoom passes now restore everything in a `finally` (`zpEnd` is also safe to call twice).
- **Regression test:** `node cockpit-vis-test.mjs` (needs puppeteer-core and Chrome; see the file head) checks the cockpit invariants after every graphics option value, preset and auto-quality step, and that a zoom pass that throws puts the matrices, XR flag and render target back.
- **No story restart is needed:** no new save keys.

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`).

## v1.31.13 – performance pass: far less per-frame garbage from the tree and prop systems (no visual change)

Neil (t376u): "I was dropping to 66fps for some of the test... Can we run a performance check." Measured headless (software GL, 480x270, loaded box, so only the before / after ratios mean anything) on six scenes: Cub cockpit on the ground, low flight over forest, near the truck, lawn with animals, Field Guide open, watch menu open.

- **Scene cost (unchanged, for the record):** 113 - 173 draw calls, 526 - 728 k triangles, 345 shader programs and 460 materials after boot (a Shadows or Colour change compiles about 44 / 36 more programs: one hitch each). The tree budget (220 k) and prop budget (110 k) are only part of the triangles; the rest is the Cub, terrain, truck and animals.
- **Where the garbage came from:** the tree packer (`pack`, `writeImp`, `tintOf`, a `Set` of written instances rebuilt every pack) and the prop packer (`pack`, `Math.hypot`, a fresh bucket array per pack), about half of all per-frame allocation; plain pack work every 0.15 s shows up as GC pauses at 72 Hz.
- **Now:** tree3d keeps its 256 m cells in one `Map` keyed by a number (no string keys, no arrays per query), uses a per-instance bit mask instead of the `Set`, precomputed mesh-key strings and constant tints; prop3d reuses its bucket arrays, stores squared distances and sorts by them. Same instances are drawn, in the same order (checked: identical packed counts per LOD, and instance data equal to within the run-to-run noise of the unmodified build).
- **Before -> after (garbage per frame, JS logic ms per frame; both builds include the reeds):** cockpit 873 -> 552 KB, 15.9 -> 11.0 ms; low flight 835 -> 393 KB, 15.7 -> 9.2 ms; near the truck 800 -> 482 KB, 14.3 -> 9.3 ms; lawn 686 -> 411 KB, 10.7 -> 6.9 ms; Field Guide open 719 -> 431 KB, 11.1 -> 7.9 ms; watch menu 785 -> 404 KB, 11.6 -> 7.4 ms.
- **Not changed:** every quality default and preset; the physics (`stepAircraft` still allocates about 18 - 34 KB / frame: left alone on purpose). **No story restart is needed:** no new save keys.

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`).

## v1.31.12 – reeds along the rivers (the willows are gone)

Neil (t376u): "The plants next to rivers look alien and strange. Instead can we perhaps just have some type of reed."

- **What was there:** the 3D willows (a leaning, palm-like trunk with a few sparse yellow-green strands) that the v1.30.2 prop pass put 10 - 35 m back from the river (118 of them). They are removed along the river (the lake-shore willows are untouched). Driftwood stays, in the same places.
- **Now:** about 4,300 reed clumps line both banks of the whole river (z +2400 to -5900): 6 - 12 thin blades each with drooping tips, flat vertex colours in dark-to-light green with a little olive, and on about a third of the clumps one or two brown cattail heads on tall straight stalks. They sit from 1.4 m out in the shallows (water no more than 0.5 m deep) to about 2 m up the dry bank (no more than 0.7 m above the waterline), found per 4 m of river from the real waterline, so they stand on `terrainHeight` and do not float. Clumps come in irregular groups of 1 - 4, the density drifts along the river (about 95 m patches plus finer breaks) and so does the height (clump scale 0.6 - 1.25, so stalks about 0.8 - 1.8 m, cattails to about 2 m). None on the Caribou Reach beach, the yard, towns, roads or farms.
- **Cost:** reeds are one more species in `prop3d.js` (procedural geometry, no GLB, no texture), so they reuse its two-LOD instancing and dithered fade: LOD0 (118 tris) to 30 m, LOD1 (32 tris) to 110 m, fading out by 210 m. At most two more draw calls; the busiest river view adds about 19k triangles at most (under 4 %), and removing the willows gives some back. No sway (static, no wind). No collision: the truck and the player pass straight through. `?prop3d=0` still reverts to the old 2D bushes (and so has no reeds).
- **Unchanged:** the Cub's physics block (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`), hand tracking, save keys. **No story restart is needed:** no new save keys; existing saves load as before.

## v1.31.11 – arm rework: the wrist is at the END of a rigid forearm, with real wrist limits

Neil (t374u): "Can we rework the wrist IK arm interactions. The player can bend their arm in weird directions because the wrist joint appears in the middle of the forearm."

- **What was wrong:** the arm IK reached for the gauntlet mouth (8.2 cm up the forearm from the true wrist) and the gauntlet was rigid to the hand, so the visible hinge sat at the sleeve / gauntlet seam in the middle of the forearm (median 76 deg, up to 170 deg of bend there, measured over random poses), and the wrist-bend cost allowed 60 - 164 deg of wrist angle ("weird directions").
- **Now:** the IK target is the real wrist (the glove bone-1 origin, which is also the tracked wrist joint with hand tracking). The forearm is one rigid elbow-to-wrist segment and the sleeve runs straight into the gauntlet (kink at the old seam 0 - 1 deg), so the only hinge is the real wrist. The gauntlet cuff follows the forearm in the glove shader (new uniforms `hCuff` / `hCuffOn` / `hCuffPl`; `hSk`, the grips and the Pose Lab hand-relative offsets are untouched, so the hand never moves). Forearm roll is shared over the sleeve, the cuff and the hand.
- **Wrist limits:** 70 deg flexion, 60 deg extension, 20 deg radial, 30 deg ulnar as one limit ellipse in the elbow search (the elbow is chosen so the wrist stays inside it; beyond it a bounded post-clamp turns the forearm toward the limit about the wrist, as far as the shoulder, which may give 12 cm, plus a 4 % stretch can follow). An arm at full stretch stops instead of detaching the hand.
- **Watch:** the watch (case, dial, card, hover panel, MENU pill) rides the forearm through a pivot (`WPIV`) under the grip, so it stays exactly 7.5 cm up the forearm axis from the wrist point (it used to wander 0 - 8 cm along it) and is still levelled the same way.
- **Unchanged:** hand / tracking pose, every hold and grip, the Pose Lab, ARMS / HANDS ONLY, the desktop fists (no-glove path), seated plane-local mode, the handedness setting. No new save keys. Draw calls and triangles identical (342 calls, 833,396 triangles in the test view, before and after). Still zero garbage per frame in the body block.
- **Tests:** anatomical poses (real arm exists): 0 of 240 over the limit (before: 66), forearm kink max 0.7 deg (before 98), bone lengths constant; no elbow flip or jitter over crossing / behind-the-head / overhead / roll / full-extension paths (per-frame elbow jump < 6 cm, forearm axis < 20 deg / frame); noise not amplified; controllers and tracked hands, both hands.

## v1.31.10 – animal sizes: the swan and goose were too big (all 20 lawn species checked)

Neil (t374u): "The goose or swan was too big and the moose too small." The 20 lawn animals were built to a body *length* (the goose to 0.90 m bill to tail, the crane to 1.10 m), so the leggy and long-necked birds came out tall: the trumpeter swan stood **1.77 m** and the goose 0.80 m, the mallard 0.51 m, the crane 1.47 m. Every species was measured on its animated model (back or shoulder height for mammals, standing crown-to-ground height for birds) and compared to field figures (swan 1.15-1.5 m with the neck up, Canada goose 0.55-0.75 m, mallard 0.36-0.46 m, crane 0.95-1.25 m, red fox 0.35-0.52 m shoulder, wolf 0.65-0.95 m, caribou 1.0-1.3 m, and so on).

- **Fix:** a per-species scale `k` in `LAWN.SPEC` (11 of the 20 changed; the other nine were already inside the real range and keep k = 1). The mesh is scaled about its feet, the spotting / label point `spotY` scales with it, the aim radius comes from the scaled box, and spacing on the lawn is unchanged (they only shrank). The Field Guide pages are unchanged: the viewer fits every species to the same 5.2 cm pedestal whatever its lawn size.
- **The moose:** there is no moose on the lawn (the 20 species have the caribou; there is no moose in the game). The `moose.glb` in the wildlife lab is already realistic (2.0 m at the shoulder, 2.7 m to the antler tips), so it is untouched. The caribou's back is 1.19 m (real 1.0-1.3 m), so it also stays at its measured size. If a moose is wanted on the lawn or in the world, that is a separate addition.

| Species | Scale | Overall height incl. head / antlers (m) | Standing height (birds) or back height (mammals) (m) | Real range (m) |
|---|---|---|---|---|
| snowshoe hare | x1 | 0.52 -> 0.52 | 0.34 -> 0.34 (back) | 0.20-0.40 |
| great horned owl | x0.85 | 0.68 -> 0.58 | 0.68 -> 0.58 (standing) | 0.46-0.63 |
| red fox | x0.8 | 0.80 -> 0.64 | 0.57 -> 0.46 (back) | 0.35-0.52 |
| beaver | x0.75 | 0.55 -> 0.41 | 0.52 -> 0.39 (back) | 0.25-0.45 |
| canada goose | x0.82 | 0.80 -> 0.65 | 0.80 -> 0.65 (standing) | 0.55-0.75 |
| gray wolf | x1 | 1.14 -> 1.13 | 0.85 -> 0.85 (back) | 0.65-0.95 |
| mountain goat | x1 | 1.42 -> 1.41 | 1.02 -> 1.02 (back) | 0.90-1.15 |
| brown bear | x1 | 1.34 -> 1.33 | 1.26 -> 1.26 (back) | 1.00-1.40 |
| caribou | x1 | 1.79 -> 1.78 | 1.19 -> 1.18 (back) | 1.00-1.30 |
| sandhill crane | x0.76 | 1.47 -> 1.12 | 1.47 -> 1.12 (standing) | 0.95-1.25 |
| wolverine | x0.85 | 0.51 -> 0.43 | 0.50 -> 0.43 (back) | 0.33-0.48 |
| dall sheep | x1 | 1.38 -> 1.37 | 1.00 -> 1.00 (back) | 0.85-1.10 |
| black bear | x0.92 | 1.05 -> 0.97 | 1.03 -> 0.95 (back) | 0.80-1.05 |
| trumpeter swan | x0.74 | 1.77 -> 1.31 | 1.77 -> 1.31 (standing) | 1.15-1.50 |
| river otter | x0.78 | 0.57 -> 0.44 | 0.45 -> 0.35 (back) | 0.20-0.40 |
| canada lynx | x1 | 0.71 -> 0.70 | 0.56 -> 0.56 (back) | 0.45-0.65 |
| porcupine | x0.8 | 0.46 -> 0.37 | 0.44 -> 0.36 (back) | 0.22-0.42 |
| mallard | x0.8 | 0.51 -> 0.40 | 0.51 -> 0.40 (standing) | 0.36-0.46 |
| hoary marmot | x1 | 0.33 -> 0.33 | 0.28 -> 0.28 (back) | 0.20-0.35 |
| common raven | x1 | 0.48 -> 0.48 | 0.48 -> 0.48 (standing) | 0.40-0.55 |

- **Save:** no new key. **No story restart is needed.** Nothing but the lawn's visuals changed (physics md5, W&B tests, hands and the book layout are untouched).
- **Tests:** 86 checks: each species' back / standing height inside its real range, model scale equals `LAWN.SPEC.k`, feet on the ground (lowest vertex within 3 cm), spot point inside the body, no two animals overlap in plan view, centre spacing over 2 m, Field Guide viewer fits all 20 species to 5.2 cm standing on the pedestal, the 20 binocular names intact.
## v1.31.9 – fix: boot errors for the deer and stag models

Neil's console (t372u) showed `world assets TypeError ... reading 'clone'` (deerMake <- faunaPrewarmDeer <- faunaDeerSrc <- faunaSpawn) and `stag model TypeError ... reading 'clone'` (deerMake <- deerSrc). This is in v1.15.0 and is on main too: two sources fill `DEER.src` (the baked `fauna.bin` stand-in, which has no scene, and the GLB models) and whichever lands last wins, but both ran a shader prewarm through `deerMake`, which needs `HUNT.SU` (the GLB loader, not up yet at boot) and a scene.

- **Fix:** `deerMake` returns nothing when its source has no scene or the loader isn't up (deerAssign already skips that); the two prewarm loops skip a missing model; `faunaDeerSrc` no longer replaces a GLB model that got there first; the dead second prewarm (`faunaPrewarmDeer`) is gone (the GLB path prewarms once both models are in).
- **Why it mattered:** the throw rejected the `world assets` promise, so the loader retried three times (re-fetching and re-unpacking veg.bin and fauna.bin during boot), and if `fauna.bin` landed after the GLBs the deer were left with no animated models at all, with no message.
- **Checked** (headless, all three load orders: default, GLB late, fauna late): no console messages, both models have scenes, `HUNT.err` empty, animated deer assigned next to a herd. No new save keys.

## v1.31.8 – plain tree trunks, branches the same colour as the trunk, leaves green, no orange

Neil (t374u): "Trees still displayed some texture fighting on the trunk and on the pines in the leaves with a strange orange colour. Can we make the trunks more plain coloured and make sure the branches are the same colour as the trunks and the leaves are green."

**Causes found (headless shots of every species / LOD / the impostor at 5, 20, 60, 150, 400 m, high and low sun, plus the asset colours):**
- **The orange in the pines was bark colour, not lighting.** The spruce trunk was a saturated orange (RGB 0.65 / 0.38 / 0.16) and the second spruce had yellow-orange branch stubs (0.54 / 0.42 / 0.15) poking out of the leaf tiers, so every pine showed orange patches in its crown. The same colours were baked into the impostor atlas (orange in 3.7 % / 1.5 % of the opaque pixels of the two spruce cells). The sun colour at low sun added nothing measurable: the leaf hue is 120-129 degrees in every shot.
- **Gradient streaks:** in the low LODs (second spruce and birch LOD 3 and 4) 6 / 5 / 8 / 4 triangles shared vertices between bark and leaves, so orange-to-green streaks ran across leaves.
- **The "texture fighting" on trunks was vertex-colour noise, not a texture** (the trees have no textures). The birch bark had random dark and light lenticel patches painted per face (impostor bark colour std 0.26), a different pattern in every LOD, and the snag bark was decimated into 26 / 20 distinct greys in its low LODs, so trunks shimmered when LODs dissolved. Trunk vertex normals were also ragged (17-36 degrees off the radial direction), which read as blotchy facets. Not found: z-fighting (no duplicate or degenerate triangles in any LOD; near 0.1 m / far 14 km leaves about 1 cm of depth resolution at 150 m).
- The second spruce's trunk was painted leaf green; the yellow-green deciduous tint (list 3) multiplied the bark too and turned its cream bark tan-orange.

**What changed:**
- **Bark:** one flat colour per species, with no variation at all: spruce 0.33 / 0.265 / 0.21, second spruce 0.36 / 0.29 / 0.23 (its trunk is now brown), birch 0.66 / 0.635 / 0.58, snag 0.42 / 0.40 / 0.375. Branches use exactly the colour of their trunk (the snags are all one colour). The lower trunk now has smooth radial normals.
- **Leaves:** untouched green (hue 96-129 degrees in every LOD). The yellow-green tint of the deciduous card now applies to leaves only, in both the meshes and the impostor, so its bark stays plain. Nothing in the forest is orange any more; there is no autumn or dead-leaf species.
- **Mixed triangles split** (46 extra vertices in all, same triangles), so no colour gradient crosses a leaf.
- **Impostor atlas re-rendered from the new colours** (albedo and normals), so there is no colour change across the LOD dissolves; the unused empty rows were dropped: the atlas is 4096 x 1280 (was 4096 x 2048), texture memory about 56 MB (was 89 MB) for the two textures with mips.
- **Cost:** the same triangles per LOD, the same draw calls (595 over the 40 test views, before and after). Kept: dithered LOD dissolve, snag scaling, tilt / yaw, sky-fill lighting, `forest` 0, `sprL` 2600.

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`). **No story restart is needed:** no new save keys.

## v1.31.7 – the watch needs a 3 second look

Neil (t374u): "The player should have to look at the watch for 3 seconds (a subtle indicator shows this) for the menu watch overlay to come up." Before, the card, the MENU pill and the survival gauges grew out of the dial the moment the wrist faced you, so a glance at your hand, or turning the wrist while flying, popped the overlay over the view.

- **What you do:** turn the inside of the wrist to your face as before. The dial still wakes with its brief glow at once. Keep looking (the same wrist-to-face test as before: within about 45 degrees and 0.6 m, hysteresis out at 57 degrees and 65 cm) and a **thin ring round the dial fills clockwise from 12 o'clock over 3 seconds**; when it is full the ring goes out and the overlay (card, MENU pill, gauges) grows in as it did in v1.31.3. The pill can not be poked before then.
- **The numbers are named:** `WATCH_LOOK_S = 3.0` (the look time) and `WATCH_GRACE_S = 0.3` (a glance away or a jittering wrist shorter than this does not reset the fill; longer than this, or lowering the wrist, empties it and the next look starts from zero).
- **The ring:** 60 sectors, one 120-triangle mesh in the watch group (nothing else is drawn), 2 mm wide on the bezel, pale cyan fading in over the first sixth of a second; drawn by a growing draw range, so there is no garbage. At night it is dimmed to 22 % like the rest of the watch.
- **Already open stays as it was:** an open overlay stays while you look at it, ignores glances shorter than 0.3 s, and closes after you drop the wrist. A menu panel that is open (the hovering panel) needs no look: raising the wrist shows its CLOSE pill at once, and it still closes by itself 4 s after the wrist drops.
- **Messages do not wait 3 seconds:** a `say()` message (GAME SAVED, a job update, a spotted animal) shows at once as a small toast on its own card above the dial while you look at the watch; it becomes the full card when the 3 s are up.
- **Desktop and no-wrist fallback:** unchanged (the old board in front of you opens on Esc / F2).
- **Save:** no new key. **No story restart is needed.** The watch's pose, levelling, hands and glove are untouched.
- **Tests:** 25 new checks (named constants; raise glow without overlay; the ring at 0.1 s / 1.5 s / 2.8 s with exact sector counts; the pill inert before 3 s; opening at 3.0 s; the pill working after; 0.2 s glance forgiven; 0.4 s away resets; a jittering wrist never resets; drop and re-raise needs 3 s again; the 4 s auto-close; an open panel needs no new look; toast without the 3 s and its swap to the full card; night dim 22 %; ring geometry clockwise from 12; one extra mesh only while it shows) and the existing 150+ watch tests, which now give the 3 s look first.
## v1.31.6 – fix: getting out of the truck crashed the game (and the truck audio kept playing)

Neil's headset console (t372u): `Uncaught TypeError: _tkP.set is not a function` at `trkSndOut`, thrown from `trkSfx` in `trkExit` and again from `trkTick`. The v1.28.0 pooled-panner pass (`trkSndOut`) called `.set()` on `_tkP`, which the truck code declares as a plain 2D `{ x, z }` point (it is also the scratch point for `trkNear` / `trkW` / `solidPush`). Any truck one-shot played from outside (the door sound on getting out, the door clunk as it closes, opening the door from outside with O) threw, which aborted the frame.

- **Fix:** `trkSndOut` now uses its own dedicated `THREE.Vector3` (`_tkSv`); the 2D `_tkP` users are untouched.
- **Checked:** every truck sound path (enter, exit, door open / close, horn, key, starter, gravel, handbrake) through a real headless run with a real AudioContext; three enter / drive / exit cycles give zero errors across 300 frames after each exit, the truck loops are reused (3 sources in total, none re-created), and all truck gains go to zero when the engine is switched off. `?nosfx`, `?safe` and CLASSIC still work. No new save keys.

## v1.31.5 – spotting needs the pointing gesture

Neil (t374u): "For finger spotting, the player must make a finger pointing gesture." The controller / finger ray of the field log (v1.31.0) used to count any aim, so a hand that was simply holding something, or hanging at your side, could log an animal. It now only counts while that hand is **pointing**. VR only; the binoculars (centre of the view, up to 200 m) are unchanged and need no gesture.

- **The gesture, on tracked hands:** the index finger straight (chord / path length of its three bones at least 0.90, and it keeps the pose down to 0.85) with the middle, ring and little fingers curled (at most 0.75, kept up to 0.82). A fist, a flat or relaxed open hand, a peace sign, or only the little finger out do not count. The thumb is ignored: out or tucked both point. The ray starts at the index fingertip and runs along the finger.
- **The gesture, on controllers (the Quest "point" pose):** the grip squeezed (at least 0.6, kept down to 0.35: the other three fingers closed) with the index finger **off** the trigger: not pressed, and not resting on it (the capacitive touch, when the runtime reports it). A runtime that does not report touch leaves it "not touched", so the rule becomes grip squeezed + trigger not pressed. A fist (trigger pressed or touched), an open hand, a half-pulled trigger or a half-closed grip do not count.
- **Holding things never counts:** a hand that carries or aims anything (pack item, the Field Guide, rifle, binoculars, rod, map, a control it has hold of) is not "free", so squeezing the grip around it does not point.
- **0.12 s dwell** before the pose counts, so a hand passing through the pose does not flicker the ray; the existing 1 s hold, 45 m range, 60-degree view cone, terrain / hangar line of sight and nearest-animal-wins rules are as before.
- **The cue:** a thin 7 mm ray (one 12-triangle tube per hand) fades in from the pointing finger while you point, and no ray at all otherwise. It is a dim blue-grey 3 m stub in the air, and turns warm yellow, brighter and reaches out to the animal when it is on one you have not logged yet (a dimmer one on an animal already in the log). Once all 20 are logged there is no ray.
- **Desktop:** unchanged (the log is VR-only).
- **Field Guide:** the contents line now reads "Point a finger at an animal, or use the binoculars, for a second."
- **Save:** no new key. **No story restart is needed.** Hands, grips, Pose Lab and the glove are untouched (`handsexact` unchanged).
- **Tests:** 53 checks (pointing vs fist vs open hand vs trigger pressed vs trigger resting, no-touch runtimes, dwell, hysteresis, held item, the ray's life and look, binoculars, all-spotted, 9 tracked-hand poses with the thumb in and out, the tracked ray, a pack item in a tracked hand).

## v1.31.3 – the wrist menu is a watch

The wrist screen and the gold MENU button are gone. Your left wrist now wears a **watch**: a dark case and strap with a glass face, and a hover panel for the menu. In VR only; the desktop Esc / F2 board is untouched.

- **At rest:** a small round dial on the inside of the wrist: the in-game time in dim amber, a tick ring, and a tiny cyan dot while a message is waiting. It is dim by design and dimmer still at night (every unlit surface of it is dimmed by the night factor, so it never glows in the dark). The survival gauges still ride under the MENU pill and show only while the watch is awake, as before.
- **Wake:** the same gesture as before (inner wrist to your face within about 45 deg and 0.6 m, with the same hysteresis). The dial gives a short glow and a **card** grows out of it: the time, your cash, `HDG / ALT / KT` and the say() messages (up to three lines, as before). Take the wrist away and it shrinks back. A card or panel left behind when you drop the wrist closes itself after 4 s, so the menu can never get stuck open and block the rifle.
- **MENU:** a small pill (5.2 x 2.2 cm) under the card; poke it with your dominant index finger. It becomes CLOSE (amber) while the menu is open. Same arming rule as before: a finger already there when it appears does not press it; the card itself does nothing.
- **The panel:** a compact **22 x 26 cm** page hovering about 9 cm over the wrist, attached to it. Six tabs along the top (**GAME, SAVE, GRAPHICS, COMFORT, CONTROLS, AUDIO**: the same six as the old board, the last tab is remembered in `bp_menutab` as before), (3 cm tall by 3.6 cm wide, and you can slide a pressed fingertip along the strip: each new tab opens without lifting off), then up to eight rows of 2.2 cm, and PREV / NEXT / CLOSE at the bottom. Text is turned about the wrist's face normal to stand upright for your head (the case and strap stay rigid on the wrist; the panel and card orbit the wrist centre at a fixed distance), so it reads with your forearm in any roll. Poke a row to cycle it, or point a controller at it and pull the trigger (the orange dot lands on the panel).
- **Nothing was lost:** every row of every old page is on a panel page (GRAPHICS 4 pages incl. presets + the PERF strip, SAVE 2 pages incl. the 3 slots, CONTROLS 3 pages incl. the haptics test and the button reference, COMFORT incl. RECENTRE + SET HEIGHT, AUDIO, GAME with RESUME and RESTART FLIGHT). They run through the same poke handlers as the old board, so LOAD / NEW / SAVE HERE over a used slot / RESTART FLIGHT still ask you to poke twice within 4 s.
- **Fallbacks:** if there is no watch on a wrist (a hand not tracked yet) the old 0.8 x 0.5 m board opens in front of you as before; on desktop Esc / F2 opens the page overlay as before.
- **Hands and grips unchanged:** Pose Lab, grips and the hand model are not touched (`handsexact` still `348cc2f00f0127fc393fb0bc0b5e6bc1`). The watch rides the same wrist pose and the same grip as the old screen and follows the dominant-hand setting (LEFT puts it on the right wrist).
- **Save:** no new key, save version unchanged. **No story restart is needed.** No gameplay wind.
- **Cost:** the card, panel and pill are canvas textures redrawn only when their text changes (the dial about once a minute). Lawn view, first person: 221 calls / 699,079 triangles before; now 222 / 699,463 awake and with the panel open (the panel replaces the card), about +2 calls and no more than +0.4k triangles with the case and dial in view at rest.
- **Not done:** the panel is bigger than a normal watch screen on purpose (poke targets of at least 2 cm). It has not been tried on a headset yet.
## v1.31.2 – Field Guide chapter tabs (poke a tab to turn straight to a chapter)

Thumb-index tabs on the open Field Guide, VR only. **Poke one with a fingertip and the book turns to that chapter** with the usual page turn and `paper` sound, from any page.

- **Tabs:** twelve coloured tabs on the outer page edges, 1-6 down the left edge and 7-12 down the right, each 2.7 cm tall and about 5 cm long with the chapter number over a short name (NOTE, FLY, CHECK, JOBS, W&B, PACK, FISH, HUNT, FOOD, CRASH, WEATHER, WILD). The tab (or two tabs, when two chapters share a spread) for the pages you are on is lit pale yellow and stands out further. They are children of the open book, so they ride it through opening, turning and closing and disappear with it; the closed-book mesh, grip, `pk_guide` / `pk_guideOpen` holds and the 0.45 s turn are untouched.
- **Poke:** only the free hand's index fingertip counts (the same `HANDS.st[i].tip` the job boards and menus use; on tracked hands it is the index-finger-tip joint), never the palm, the other fingers, the hand holding the book, a squeezing fist or a hand carrying something. It fires on touch, not after a dwell. The hit area is the tab plus a 9 mm skin (about 4.5 x 5 cm), the nearest tab wins, and the finger's path since the last frame is swept so a fast jab cannot skip a tab.
- **Feel:** a fingertip within 3 cm lifts and brightens the tab (full at 1 cm) with a faint haptic tick; touching dips it, plays a click (then the paper turn) and a small haptic pulse.
- **No double fire:** the fingertip has to leave every tab (3.5 cm) before it can fire again, so a finger resting on a tab, or sliding along the edge, fires once; a poke while a page is turning (or just as it lands) is ignored; and nothing fires for 0.3 s after a jump.
- **Also:** the contents page's chapter lines are pokeable (poke "12 Wildlife" to go to the animals), and the free hand's controller ray at a tab plus its trigger jumps too. The trigger / other-hand-trigger turns, desktop `L` `,` `.` and the saved spread (`pg`) are as before. The book's open message now mentions the tabs.
- **Save:** no new key. **No story restart is needed.**
- **Cost:** +1 draw call and +48 triangles while the book is open (one 96-vertex mesh and one 1024 x 560 canvas, drawn once, vertices rewritten only when a tab's look changes); tab logic about 1.4 microseconds a frame with a fingertip beside it, zero garbage.

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`).

## v1.31.1 – the animal log is now a chapter of the Field Guide

The v1.31.0 log moves off the clipboard into **the Bush Pilot's Field Guide** as a new **chapter 12, Wildlife** (pages 13-32, after Battery and weather). The clipboard goes back to its own tabs (4 in free play, 7 in a story game: NOTE is page 5, LOG 6, GOAL 7 as before); its WILD page, paging code and the stick-steals-the-walk hook are gone.

- **Pages:** one species per page, two to a spread like the rest of the book: name, scientific name, a fact, SPOTTED / UNSEEN, where / when / how it was first spotted, and the animal turning on a pedestal that stands out of the page. An unseen species is a dark silhouette, a big "?" and no name. The contents page lists chapter 12 with how many you have spotted, and a line says how to spot.
- **Book unchanged:** same hold (grip, `pk_guide` and `pk_guideOpen` Pose Lab poses), same trigger / other-hand-trigger page turns and desktop `L`, `,`, `.`, same `paper` sound, same closed-book mesh. The viewers are two extra children of the open book, shown only while a settled wildlife spread is up (hidden during the 0.45 s page turn and when the book is stowed), so they stay on the page through the whole open / turn / close range.
- **Live:** spot a species with the book open and its page (and the contents count) redraws that frame; the silhouette turns into the real animal.
- **Spotting unchanged:** controller ray 45 m, binoculars 200 m, about a second, the ring, one chime, one toast per species (the first toast now names its Field Guide page). It works with the book put away.
- **Save:** still one optional log field (`cmp`) and no new key. The guide's own saved spread (`pg`) used to stop at 5; it now clamps to the last spread (15), and older values load as they were. Save version stays 55. **No story restart is needed.**
- **Cost:** with a wildlife spread open, about 4 extra draw calls and 5.3k triangles for the two pedestals and animals; nothing extra while the book is closed or on chapters 1-11.
- **Not done (still):** animals do not wander, flee or call; only the 20 lawn species can be logged. There is no jump to a page: you turn to chapter 12 with the trigger like any other page.

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`).

## v1.31.0 – field log (compendium), first version

A species log on the clipboard's last tab (**WILD**: page 5 in free play, page 8 in a story game) and VR spotting for the 20 hangar-lawn animals.

- **Log page:** one species at a time: name, scientific name, a short fact, the animal's own model turning slowly on a pedestal (the lawn GLB cloned, about two extra draws and 2.7k triangles while the page is up), SPOTTED or UNSEEN, and where / when / how it was first spotted. An unseen species shows as a dark silhouette with a big "?" and the name hidden. A progress count and 20 dots (filled = spotted).
- **Spotting (VR only):** aim either controller at an animal (up to 45 m) or centre it in the binoculars (up to 200 m, through binoSpot's naming hook) and hold for about a second. It has to be inside your 60° view with a clear line (terrain and the hangar's walls block it). An animal standing in front of another gets the ray, whether or not it is logged. A ring closes in on it while you hold; on the second a chime and one wrist message, queued three seconds apart if several go in at once.
- **Paging:** thumbstick left / right on the hand holding the clipboard (on foot; that stick does not walk or turn while the WILD page is up), or a fingertip poke of PREV / NEXT / a dot. The trigger still turns the clipboard's own pages. On the desktop the page is read-only (the new features are VR-only).
- **Hold:** the clipboard's own grip and Pose Lab hold, unchanged; the viewer is a child of the clipboard, so it stays on the page through its whole range of motion.
- **Save:** no new save key. The log is one optional field (`cmp`) in the existing game save; older saves lack it and start with nothing spotted, a damaged field loads as empty, and older builds ignore it. Save version stays 55. A new game starts a fresh log.
- **Not done (next step):** wander / flee behaviour and per-species calls. The lawn animals only have an idle clip (a walk or run would slide), and the calls need a licensed sound set chosen first. Only the species on the lawn can be logged; the other 27 are not built.

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`). **No story restart is needed.**

## v1.30.3 – No more trees popping in at a distance

A pop-in check (simulated flights and truck drives, frame by frame, counting trees that change visibly in a single frame) found about 1,800–4,000 pops per 100 s run at 100–400 m, almost all from the 3D tree system rather than from streaming. Causes, worst first: (1) per-LOD rank caps plus a hard triangle budget moved the farthest trees down one LOD with no fade, re-ranked every pack, so trees flipped between 3D and the flat impostor and between the two lowest LODs; (2) the auto-quality steps changed tree density and detail reach instantly, which on a headset dropped or added thousands of trees beyond 800 m in one frame; (3) above about 100 m altitude the widened LOD fade bands overlapped and left see-through trees; (4) forest-floor props swapped LOD 0 to LOD 1 hard at about 55 m, used flat distance, and hit per-species rank caps at 200–250 m.

Fixes: tree LODs are now chosen by distance alone with a fade-overlap hysteresis, so every hand-over is the existing dither dissolve. Cost is held down by one smooth global LOD-radius scale (it looks 2–4 s ahead and moves slowly) instead of per-tree demotion. Bands are clamped so they never overlap. Auto-quality density and reach are slewed slowly, and density thinning is a per-tree dissolve instead of a hash cut. Props get a dithered LOD 0 to LOD 1 hand-over, 3D distance, and larger shrub caps, with slewed reach. Simulated tree pops: 1771 / 4014 / 2952 / 1931 (truck main road, lodge road, low plane, fast plane) to 0 in all four; auto-quality steps 23.7k to 0. Cost: mean tris equal or lower in the air, up to about 20% higher standing in dense forest, because the old caps hid trees instead of drawing them; the global scale caps the steady load near 220k. Draw calls are unchanged (within one). The 2D bushes, `GFX_DEF`, the 140 / 330 m bush fade and the far impostor dissolve are untouched.

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`). **No story restart is needed:** no new save keys; existing story and free-play saves load as before.

## v1.30.2 – 3D forest-floor and river-bank props

Eleven instanced, vertex-coloured nature props (the same Lambert + sky-fill look as the 3D trees) dress the forest floor and the river banks. The four shrubs — leafy shrub, juniper, berry bush, sage scrub — replace the 2D bush sprites and keep the existing 140 / 330 m fade (or tighter LODs in front of it). Ferns, stumps and fallen logs scatter through the stands; mossy boulders sit on sloped ground in the valleys and hills; willows and driftwood follow the river (and lake shores), never in the water. Placements use `terrainHeight` so nothing floats, a private deterministic yaw / scale, and a hangar / truck / strip exclusion so they do not block the pickup or the building. They have no collision (the physics block is untouched). `?prop3d=0` reverts to the 2D bushes instantly. The 3D trees, carved rivers and hangar-lawn animals are unchanged.

The leafy shrub is kept but flagged weak: the source Rodin is a grounded mound with thin vertical shoots, and those stems stay jagged at the target triangle budget. The berry bush is a usable yellowish mound; the source albedo did not keep vivid red berries.

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`). **No story restart is needed:** no new save keys; existing story and free-play saves load as before.

## v1.30.1 – 10 more hangar-lawn test animals

Ten more life-size Rodin animals on the north lawn of the home hangar (batch 20: black bear, Dall sheep, Canada lynx, wolverine, river otter, porcupine, hoary marmot, common raven on a short post, trumpeter swan and mallard), in new rows further north and a small/east cluster beside the existing ten. Same rules as the first batch: looping 4 s `idle` clip, one `AnimationMixer` each, 1024 textures, Lambert flat shading, lazy-loaded; unused normal/ORM maps are dropped. Binoculars name each species. The first ten lawn animals, the Steller's jays, the 3D forest and the carved rivers are unchanged. The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`). **No story restart is needed:** no new save keys; existing story and free-play saves load as before.

## v1.30.0 – recorded sounds for Walt's pickup

A CC0 sample bank for the pickup (`sfx/truck/`), on top of v1.29.0. CLASSIC, `?nosfx` and `?safe` keep the existing procedural synth; a missing file falls back to that layer only. Samples route through the v1.28.0 graph (engine / effects buses, pooled HRTF panners when you're outside, headset high-shelf on the master). Lazy-loaded, six at a time, two seconds after the audio graph, same as the main pack. No new desktop controls. No gameplay wind.

- **Engine:** a 1.40 s starter one-shot (Gerent's pickup); idle is muted until the engine catches (`eng === 2`), then a 30 ms crossfade into the pitched idle loop. `playbackRate` is `clamp(rpm / 1226, 0.75, 1.55)` — an honest stand-in; there is no clean CC0 on-load loop, so rates outside about 920–1900 RPM are clamped and the timbre stretches. Leftover starter is faded out on catch.
- **Key:** the ignition key turn replaces the generic click (on and off). Lights, wipers and the shifter still use the click.
- **Doors:** a utility-van open and close, split. Close plays on the existing slam hook (when a door finishes shutting).
- **Horn:** a real pickup stab on press; if you hold it past about 0.28 s a looped sustain fades in.
- **Gravel:** a tyre-on-gravel loop when `surf !== 0` (strip or dirt). Sealed road keeps the synth rumble.
- **Unwired:** handbrake on/off and indicator on/loop/off files are in the folder but not hooked — the game has no handbrake (Park is gear 0) and the turn-signal stalk is visual only.

The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`). The 3D forest, rivers and hangar-lawn animals are unchanged. **No story restart is needed:** no new save keys; existing story and free-play saves load as before.

## v1.29.0 – wildlife branch takes in v1.25.0–v1.28.0

The `wildlife` branch now includes main's v1.25.0–v1.28.0 work (POI yard dressing and town fades, the hangar catalog sitting flat on its table, Gus and Pete figures hidden, six new board job types, and the headset sound pass) on top of the 3D LOD forest, physical rivers and hangar-lawn animals. **The 3D forest, impostors, lighting, snags, tree facing, the ten lawn animals, binoculars naming, and the carved river stay as they were on wildlife.** Main's denser MIXED-forest default, and the v1.25.0 save migration that would have moved 3D ONLY to MIXED, are not applied here: the default remains 3D ONLY (TREE3D on; `?tree3d=0` reverts to the sprite forest). Sprite fade stays at 2600 m. No gameplay wind. No new desktop controls. **No story restart is needed:** no new top-level save keys. Existing story and free-play saves load as before; a save that already chose MIXED keeps MIXED.

## Wildlife branch – 10 hangar-lawn test animals

Test placement on the `wildlife` branch (not a main release), with the Steller's jays. Ten life-size Rodin animals stand idle on the north lawn of the home hangar (more −Z than the building: a near row of hare, owl on a short post, fox, beaver and goose; a far row of wolf, goat, bear, caribou and crane). They face +Z toward the hangar, so they are visible when you walk out the door and look left. Each has a looping 4 s `idle` clip, one `AnimationMixer`, 1024 textures and Lambert flat shading. Lazy-loaded; unused normal/ORM maps are dropped. Binoculars name each species (the 40 m minimum is waived, same as the jays). **No new save keys and no story restart.** Existing story and free-play saves load as before.

## Wildlife branch – physical rivers (one shared ground height)

The river is now a real carved channel instead of a painted strip. The fix is for floating trees and bushes and for collision sitting above the drawn ground (up to 5.5 m south of z −2900, where the drawn corridor mesh and `terrainHeight` disagreed).

- **One ground height.** The cells within ~36 m of the river are split into a fine lattice (`RVS`: 5 × 10 m inner, 5 × 20 m outer cells, 467 cells, 39,520 triangles) whose heights *are* `terrainHeight`. The terrain mesh, `groundY` / `gyRun`, wheel and foot contact, the truck, and every tree / bush / rock / prop placement read that one function. The separate corridor mesh and its plug are gone. Edges next to plain cells stay straight, so there are no cracks.
- **Channel.** Sloping banks with a bed 3.4–6 m below them (depth per reach, `RVC.D`). The water surface (`RVC.W`, flat-ish per 12 m reach, never rising downstream) sits ~1.3 m over the bed and a little below the lower bank. The ribbon is draped on `groundY` and shoreline-blended. Bank and wet-sand colours come from the fine triangles themselves.
- **Vegetation.** Nothing stands in the water (`rvWet`: bushes, strip trees and the forest are filtered).
- **Caribou Reach.** The float site gets a shelving beach (~0.5 m above the water), so floats can beach and the driftwood and rocks still place.
- **Water behaviour (unchanged rules).** The bed is solid. The water surface has no collision for wheels, feet or the truck. Floats ride `WATERS.at` buoyancy. A wheeled Cub rolls on the bed (no crash). An amphib landing wheels-down at more than 5 m/s flips, as on the lakes. The truck stops with "TOO DEEP FOR THE TRUCK". On foot you wade on the bed in ~1.3 m of water.
- **Saves.** No new save keys and no story restart. A plane, truck or item saved on a river bank may settle a little lower onto the corrected ground (up to ~5 m in the old south error zone). The world `rand()` stream is preserved, so the seeded world is the same. Part of the 2D shrub / forest scatter near the river re-rolls; nothing saved references it.
- QA: `/workspace/bpt/t1290.js` (drawn ground == terrainHeight == groundY, placements, no wet plants, channel depth, the beach). `t931`'s cache check skips the fine river cells. The Cub md5 is unchanged.

## Wildlife branch – Steller's jays at the home hangar, 3D LOD forest

Test placement on the `wildlife` branch (not a main release). A life-size perched Steller's jay sits on a short post and rail at the home hangar's front-left corner (looking out the door), playing its `idle` clip, and a flying jay circles the base (20 m radius, 9 m up, 9 m/s, banking into the turn, flap/glide crossfades). Both can be spotted with the existing binoculars as STELLER'S JAY (the 40 m minimum range is waived for them). Textures on the in-game copies are 1024. The flyer's `flap` stroke was later increased (upper ±34° → ±60°, tip lag/follow-through, a bit more body bob; loop still 0.30 s; glide unchanged); hangar flap bursts are 2.8 s.

The billboard forest can be replaced in place by a 3D LOD forest (`TREE3D`, on by default; `?tree3d=0` reverts instantly to the cones / sprites). It is built to match the **2D ONLY** billboard forest (the Trees mode that shows 2D trees at every range — the scale, size and coverage Neil plays with), including the 2D-only extra placements; 2D density still follows `fdens`. Each tree uses the sprite's width and height (so crowns match the 2D cards, not just the mesh's native proportions). Foliage is graded to the 2D atlas olives (birch trunks stay cream, snags grey). Lighting on both the meshes and the impostors mixes toward the billboards' sky-facing light (2D cards have normals straight up, which made a Lambert 3D tree read very dark in the headset) with a modest gain, so the stand matches or slightly exceeds the 2D forest under the same sun. The yellower 2D deciduous card (atlas cell 3) reuses the birch with a yellow-green tint; 2D bushes stay 2D. Split-vertex (faceted) trunk shading was smoothed at the source (weld coincident verts, keep topology, recompute smooth normals) and birch trunk vertex colours were eased toward a cream bark mean, so bark reads as consistent colour instead of jagged black/tan triangles. Each 3D tree gets a deterministic world yaw plus a little lean and scale jitter; impostors pick the atlas view relative to that yaw. Snags keep the original model's proportions with a uniform scale from the placement height (they inherit a live-tree billboard's width, and a per-axis fit was inflating the flared base by ~1.7× in the mountain forest and ~3.7× in the valley groves); impostor size uses that same scale. Leafy species still stretch to the 2D card footprint. Impostor quads are cylindrical (world-up, yaw-only) so distant trees stay vertical when the player tilts their head. The 2D crossed-quad forest was already world-upright. L[0] is the darker conifer, L[1] the second conifer, L[2]+L[3] a birch/snag mix, with a few snags and birches among the conifers. 2D bushes stay. Five mesh LODs (1500 / 800 / 450 / 250 / 120, snag LOD4 kept at 150) fade into a hemisphere impostor atlas (raw albedo + camera-space normals, lit with the world's vertex-light and height fog) at far range. Only in-range LODs are packed, with caps so a near-ground view stays well under ~300k tree triangles. Hidden `?treeqa=ground|low|high|fly` aims a camera for headless shots (not a desktop control). The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`). **No story restart is needed:** no new save keys; existing story and free-play saves load as before.

## v1.28.0 – sound pass

A headset-friendly sound pass over the existing WebAudio graph (v0.83 / v1.12) and the local CC0 pack (Settings > AUDIO > Sound: CLASSIC synthesized, or RECORDED). No new files are downloaded; the pack still loads only the repo's `sfx/` Oggs. Physics is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, the same as v1.27.0). **No story restart is needed:** old saves load cleanly, with no new top-level save keys (volume sliders were already in `GFX`). No gameplay wind. No new desktop controls. The in-VR AUDIO sliders (master, engine, cockpit wind, footsteps, ambient, effects, music, CLASSIC/RECORDED) were already there and are unchanged; job cues and the shop bell sit on Effects.

- **Engine:** firing note and prop thrum still follow rpm and load; idle now has a gentle lope so a hot idle and a climb are easier to tell apart in the headset, without raising the level.
- **Wind:** cockpit slipstream still follows airspeed (louder with a window open). There is no gameplay wind that pushes the Cub.
- **Stall warning:** a gated beep (about 3 Hz) a couple of degrees before the break, quieter than the old continuous horn.
- **Gear and terrain contact:** a tyre thump on touchdown, scaled by sink rate and softer on rough / meadow than on the mown strip; snow still uses the ski whump, water the floats' splash. Tyre rumble on the roll is unchanged.
- **Ambience:** day / night beds, water at the shore (positional), and the town murmur are the existing loops, still ducked under the engine.
- **Interactions:** grabs, doors, switches and cash were already synthesized (or CC0 in RECORDED). The shop counter **bell** now dings when you strike it.
- **Job cues (v1.27.0 types):** pulling the red drop handle plays a handle click, then a cable zip on release; a medevac patient breathes softly from the rear seat and gives a strained breath after a hard landing; a charter passenger rustles from the rear seat when the ride gets rough.
- **Mix and performance:** a gentle high-shelf cut on the master (−3 dB at 5.5 kHz) so the graph is less fatiguing in a headset; world one-shots share a pooled HRTF panner (12 on the effects bus, 4 for footsteps) so they no longer leak nodes or allocate a panner per event. Loops still use no per-frame allocations.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8` unchanged, W&B pass, lint 25, favicon-only 404. tsnd1280 17/17 (graph, sliders, pooled panners, new kinds, stall / wind / engine automation, shop / drop / gear / job hooks). tperf2 submit vs v1.23.1 (same cameras, forced every-other-frame shadow, world batch settled at 406 draws / 37 groups on both): cockpit 3.94→4.15 ms, 400 m 3.34→3.35, job board 3.50→3.41, lake 2.78→3.09 (draws 153/99/108/70 → 159/105/113/78, triangles 390k/370k/343k/264k → 532k/514k/485k/414k). All four views are under the same-harness v1.23.1 + 0.5 ms budget (4.44 / 3.84 / 4.00 / 3.28). g1240 default PCVR paths under 32 B/frame (0.01 / 15.63 / 24.61 / 12.22 / 13.86 / 12.83); optional grass LOW 51.09 B is the same known fail as v1.23.1. handsexact EXACT `348cc2f00f0127fc393fb0bc0b5e6bc1` 5/5. t91 4/1 (known keys.length; all 64 holds max skin-matrix diff 0; live rifleSupL / roundL / binoL 0.00000). t911 4/0. After WARM.done, 329 shader programs on v1.23.1 and 331 on v1.28.0, none after that. tsave1280 7/7, no new top-level save keys.

## v1.27.0 – new board job types

Six genuinely new job types on the valley boards, in the story once the relevant strips are unlocked and in free play. Each has its own loop, board card, fair pay and a clear fail. The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, the same as v1.26.0). **No story restart is needed:** old saves load cleanly. New fields live on the job offers (`ms`); no new top-level save keys. The v1.26.0 ordinary-cargo reserve still holds, so hunt, airdrop, special cargo and these missions cannot fill every slot. New jobs do not need a visible person at the home board or hangar (Old Pete and Gus stay hidden). No gameplay wind. No new desktop controls.

- **Medevac:** pick up a patient at a remote strip and fly them to Dry Fork within the time limit. Hard landings and high g cut their condition and the pay; if the clock runs out or they become critical, the job fails with no pay.
- **Aerial survey / photo:** fly a marked route at a posted altitude band. Points log automatically when you pass them in band.
- **Supply drop:** drop a bundle on a marked camp from low and slow. In VR, pull the red drop handle by the right cabin door (the existing door-throw airdrops are unchanged). Paid by distance; a miss or a missed deadline fails.
- **SAR spotting:** search a marked box for a downed party or signal. Look at them, or use binoculars if you own them, then land back at the posting strip to file the report.
- **Tourist charter:** a scenic loop over landmarks with a passenger on the rear seat. Keep bank and g easy for a tip; a rough ride can abort the job.
- **Fuel run:** haul several heavy drums to a remote cache. The weight is real and will change the take-off roll and climb.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8` unchanged, W&B pass, lint 25, favicon-only 404. tjobs1270 7/7 (board reserve and inbound trust still hold). tms1270 42/42 (accept, complete, fail, pay and board text for all six types, in story and free play). tperf2 submit vs v1.23.1 (same cameras, forced every-other-frame shadow, world batch settled at 406 draws / 37 groups on both): cockpit 3.96→4.00 ms, 400 m 3.32→3.27, job board 3.65→3.49, lake 2.75→2.89 (draws 153/99/108/70 → 159/105/113/78, triangles 390k/370k/343k/264k → 532k/514k/485k/414k). All four views are under the same-harness v1.23.1 + 0.5 ms budget (4.46 / 3.82 / 4.15 / 3.25). g1240 default PCVR paths under 32 B/frame (0.01 / 15.40 / 25.02 / 12.84 / 14.01 / 12.85); optional grass LOW 49.65 B is the same known fail as v1.23.1. handsexact EXACT `348cc2f00f0127fc393fb0bc0b5e6bc1` 5/5. t91 4/1 (known keys.length; all 64 holds max skin-matrix diff 0; live rifleSupL / roundL / binoL 0.00000). t911 4/0. After WARM.done, 329 shader programs on v1.23.1 and 331 on v1.27.0, none after that. tsave1270 7/7, no new top-level save keys (mission state lives on the job offers).

## v1.26.0 – missions and jobs (VD-14)

Neil's t302 / VD-14 brief, on top of v1.25.0 (c7668e3), plus the hangar-catalog spine clip from t308u. Every job board always keeps at least one ordinary cargo offer, and in the story a town you are winning over always has ordinary inbound cargo on some board. The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, the same as v1.25.0). **No story restart is needed:** game-save keys are unchanged. A save whose boards happened to be all hunt, airdrop or special cargo will have an ordinary delivery filled in on load.

Hunting jobs, airdrops and special cargo (fragile, perishable, live) can still appear, and every board still carries a heavy freight job, but they can no longer occupy all three slots. After a delivery or when the story's current trust town changes, the boards are checked again. That is the Halvorsen / North-West Shore finding from the v1.24.0 playthrough: those towns sometimes had no ordinary inbound cargo, so trust had to be topped up by hand. The story page already said the valley would post more work for the town you are winning over; it now actually does. New jobs do not need a visible person at the home board or in the hangar (Old Pete and Gus stay hidden, as in v1.25.0; their hello, thanks and story lines still play).

The hangar catalog still clipped through the table along the spine: v1.25.0 sat the group origin 1.2 cm above the top, but the binder spine reaches about 7 mm below that origin. The book now sits by its world-space bounding box, so the lowest mesh — the open gutter, the spine, or a cover — is 1 mm above the tabletop (open, after a put, after a drop, and in mid-turn or covers-down poses). Titles still face the hangar floor.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8` unchanged, W&B pass, lint 25, favicon-only 404. tjobs1260 7/7 (28 boards reserved, inbound to NW Shore holds). tcat1260 PASS, min-y − top = 0.001 m in every pose (open, put, drop, mid-turn, covers-down). tperf2 submit vs v1.23.1 (same cameras, forced every-other-frame shadow, world batch settled at 406 draws / 37 groups on both): cockpit 4.00→4.16 ms, 400 m 3.49→3.53, job board 3.54→3.87, lake 2.95→3.19 (draws 153/99/108/70 → 159/105/113/78, triangles 390k/370k/343k/264k → 532k/514k/485k/414k). All four views are under the same-harness v1.23.1 + 0.5 ms budget (4.50 / 3.99 / 4.04 / 3.45). g1240 default PCVR paths under 32 B/frame (0.00 / 15.37 / 24.83 / 12.37 / 13.59 / 12.45); optional grass LOW 51.22 B is the same known fail as v1.23.1. handsexact EXACT `348cc2f00f0127fc393fb0bc0b5e6bc1` 5/5. t91 4/1 (known keys.length; all 64 holds max skin-matrix diff 0; live rifleSupL / roundL / binoL 0.00000). t911 4/0. After WARM.done, 329 shader programs on v1.23.1 and 331 on v1.26.0, none after that. tsave1260 7/7, no new save keys.

## v1.25.0 – POIs and forests (VD-12)

Neil's t302 / VD-12 brief, on top of v1.24.0 (d9adebd), plus three hangar/board items. Forests are noticeably denser and airstrips, towns, lodges, huts and shops have more yard dressing, still with the existing 2D billboard trees and bushes (no new 3D or Synty tree models). Far scenery fades instead of popping. The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, the same as v1.24.0). **No story restart is needed:** a saved copy of the old Trees default (3D ONLY + NORMAL 2D density) moves once to MIXED + NORMAL; anything you had changed is kept. Game-save keys are unchanged.

**Trees** now default to MIXED (3D meshes near you, 2D billboards past about 270–500 m, thinning from about 2 km so the 2.6 km lod cut is a fade). **2D density** stays NORMAL (~50k billboards) so PCVR submit stays within v1.23.1 + 0.5 ms; DENSE (about 2×) missed that budget on all four tperf cameras, and remains a setting. 2D bushes fade a little farther out. Towns and other big sites stay drawn out to 10 km (past the haze); smaller signs and dressing keep their own far and fade in the last stretch. Yard clutter — crates, drums, woodpiles, benches, lean-tos, hitch rails, pallets — is one merged mesh (about 27k triangles, one draw). Lean-tos stay off hangar doors and off the Fuel Depot.

The hangar catalog sat in a slanted lectern and clipped through the top (the group origin is mid-book). The lectern is now a flat table; the book rests pages-up on it, open or closed, and a grab-and-release or a drop on the table lands on the top, titles toward the hangar floor. Gus the hangar mechanic and Old Pete at the home job board (Lily's grandfather; the Baldy SAR story) are no longer standing there. Walking into the hangar still plays Gus's catalog hello, and a purchase still gets his thanks. Walking up to the home board still plays Pete's hello, tier lines and the Lily / Baldy story. Other board folk and town shopkeepers are unchanged.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8` unchanged, W&B pass, lint 25, favicon-only 404. tperf2 submit vs v1.23.1 (same cameras, forced every-other-frame shadow, world batch settled at 406 draws / 37 groups on both): cockpit 4.59→4.54 ms, 400 m 4.00→3.71, job board 4.06→3.47, lake 3.33→3.03 (draws 153/99/108/70 → 155/105/113/78, triangles 390k/370k/343k/264k → 530k/513k/483k/413k). All four views are under the v1.23.1 + 0.5 ms budget (5.09 / 4.50 / 4.56 / 3.83). g1240 default PCVR paths under 32 B/frame (1.79 / 15.66 / 25.15 / 12.57 / 13.32 / 13.93); optional grass LOW 51.48 B is the same known fail as v1.23.1. handsexact EXACT `348cc2f00f0127fc393fb0bc0b5e6bc1` 5/5. t91 4/1 (known keys.length). t911 4/0. 347 shader programs after warm-up, none after that. tsave276 7/7, no new save keys.


## v1.24.0 – story playthrough (VD-13)

Neil's t302 / VD-13 brief, on top of v1.23.1 (9f8d385). An automated full story playthrough (every chapter and GOAL step, the truck start, shop purchases, hunting, a medevac or SAR call, Dr Kane's Moosehide Hill chain, day and night, save/load at checkpoints) using the desktop simulated-hands harness (`HANDS.force`). The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, the same as v1.23.1). **No story restart is needed:** v1.23.1 story and free-play saves load on the same step with the same save keys.

The run (92 checks, 0 fails, about 3 minutes) goes through the game's own triggers: a new story starts in Walt's pickup on the ridge lane at dawn (GOAL 17); parking on the hangar pad opens the bank letter; the letter, Walt's logbook and the photo, the six town clues, the glint, Pete's call, the wheel-skis at the hangar catalog, the search cache, the ski-shelf landing, the Norseman and Voss's ending all fire as designed. Rifle, binoculars and ammo buy at the Dry Fork hardware counter (a new story owns none of them). All five Moosehide jobs post and complete after three ordinary deliveries. Hunting and emergency jobs accept and finish. Night over the north ice tells you to wait for daylight; the cowling only glints with the sun up. Mid-drive, post-clue and epilogue save/load keep the GOAL step, cash, ownership and Moosehide progress.

No game bugs turned up that needed a code change. (A first harness pass failed to fit the wheel-skis only because the Cub was still rolling after a teleport next to the hangar; with it stopped, engine off and you on foot at Home, buy + fit works.) Halvorsen and North-West Shore sometimes had no ordinary inbound cargo offers during a busy playthrough, so trust was topped up there; the gossip still played. That is reported as a design question, not a change.

Checks: physics md5 `39464a9a5ad7a3d48197f5b9b5be85e8` unchanged, W&B pass, lint 25, favicon-only 404. tstory1240 92/0 in 179 s. tperf2 submit vs v1.23.1 (same cameras, forced every-other-frame shadow): cockpit 3.91→3.77 ms, 400 m 3.30→3.18, job board 3.55→3.31, lake 2.64→2.66 (draw calls 153/99/108/70 and triangles 390k/370k/343k/264k unchanged). g1240 default PCVR paths under 32 B/frame (0.01 / 15.59 / 25.00 / 12.67 / 13.71 / 13.13); optional grass LOW 50.78 B is the same known fail as v1.23.1. handsexact EXACT `348cc2f00f0127fc393fb0bc0b5e6bc1` 5/5. t91 4/1 (known keys.length). t911 4/0. 329 shader programs, none after warm-up. tsave276 7/7, no new save keys.

## v1.23.1 – submit cost (south-river corridor)

Neil's t300 perf pass, on top of v1.23.0 (af7ff3f). The Cub's physics block is untouched (md5 `39464a9a5ad7a3d48197f5b9b5be85e8`, the same as v1.23.0). **No story restart is needed.**

v1.23.0's south-river corridor was one uncullable 3 km mesh, so every view paid an extra draw and about 7k triangles (headless submit about 0.2–0.6 ms above v1.22.0 on the four swiftshader cameras). The punched hole is still there, and the close-up corridor is unchanged, but the mesh is frustum-culled and hidden when the camera is more than 2 km away. A cheap plug (a few hundred triangles) fills the hole at a distance so there is no sky gap on the horizon. Close up, only the detail corridor draws (the plug would have made a coarse land bar).

On the same four swiftshader views, with a forced shadow refresh every other frame (the same harness as v1.23.0): cockpit 3.91→3.84 ms, 400 m 3.03→2.64, job board 3.00→3.02, lake 2.12→2.24 (draw calls 152/98/108/69 → 153/99/108/70; triangles 389k/369k/341k/265k → 390k/370k/343k/264k). All four sit at or below the v1.22.0 figures reported for v1.23.0 (3.94 / 3.09 / 3.18 / 2.65). The extra draw on three of the views is the cheap plug.

A second harness that calls `gfxShadowFollow` each frame and does not force a shadow refresh (static camera, Cub mode, so the ~2-texel test applies) recorded 0 map updates in 40 frames and a lower submit time than the forced every-other-frame pass on the same cockpit camera (4.06→3.27 ms in that session).

## v1.23.0 – four fixes (southern river, submit cost, shop-rack grips, idle in flight)

Neil's t299 brief, on top of v1.22.0 (089dfa4), local-only build (GitHub Pages is off; play via `play-local.bat`). The Cub's physics block changes on purpose for idle-in-flight only: md5 `0a80428d014f1e1d8152a83cb8a1ed05` (v1.18.0–v1.22.0) becomes `39464a9a5ad7a3d48197f5b9b5be85e8`. W&B still passes. The v1.18.0 ground idle roll-out (`IDLE_ROLL_K`) is unchanged. **No story restart is needed:** v1.22.0 story and free-play saves load on the same step with the same save keys.

- **Southern rivers.** South of about z −2500 the river was still the old floating ribbon (the v1.22 carve faded out so the 120 m terrain ring stayed uncut). The channel, lake-style waterline and shore foam now run all the way down the south gorge. A denser corridor fills the punched 120 m (and the last 80 m of the 40 m grid, where the cell size sat on the banks and bridged the trough). They join cleanly at the inner/outer seam with no step, gap or z-fight.
- **Submit cost.** v1.22.0 added about 0.5–1.6 ms/frame of headless submit, mostly from refreshing the Cub's shadow map every frame while you taxi or fly. The map now updates in plane mode only when the focus has moved about two shadow-map texels. That saving does not show up in the static swiftshader cameras (they force a refresh every other frame). The south-river corridor is its own mesh, so those views pick up one draw call and a few thousand triangles.
- **Shop-rack grips.** The Dry Fork hardware rack (rifle, binoculars, ammo) and Cutler's staged items now pick up in a Pose Lab hand grip in VR and stay attached through the hand's range of motion. Poke, or desktop **E**, still hops the item onto the counter to pay at the bell, as in v1.22.0. No new Pose Lab keys (t91 / t911 / handsexact stay on the same convention).
- **Idle in flight.** Idle on the ground was already a touch slower (v1.18.0 rolling resistance). The request was in the air: at idle throttle the Cub now decelerates more readily, so slowing to flap VNE is easier. Airborne at idle, thrust is cut 10% and windmill drag is about 70% higher; the mix fades out by 10% throttle and does nothing on the wheels. A 102→70 mph idle decel is about 9% quicker (11.58 s → 10.58 s). Cruise, takeoff, idle-at-rest and the rest of the physics block are unchanged aside from tiny landing-energy differences.

On the same four swiftshader views as v1.22.0, final submit is cockpit 3.94→4.14 ms, 400 m 3.09→3.46, job board 3.18→3.69, lake 2.65→3.25 (draw calls 152/98/108/69 → 153/99/109/70, triangles 389k/369k/341k/265k → 396k/376k/349k/270k). The extra draw and triangles are the south-river corridor.

## v1.22.0 – six fixes (truck chassis, Cub flicker, clouds, rivers, shops, bushes)

Neil's VD-9 brief: six things that were still wrong after v1.21.0, on the local-only build (GitHub Pages is off; play via `play-local.bat`). The Cub's physics block is untouched (md5 `0a80428d014f1e1d8152a83cb8a1ed05`, the same as v1.18.0–v1.21.0; the river trough is only in the valley floor, not on the physics test's path). **No story restart is needed:** v1.21.0 story and free-play saves load on the same step with the same save keys. The rifle / binoculars flag `hunt.ow` is unchanged (a save from before v1.18.0 still means you own both).

- **Walt's pickup.** The rear tray no longer floats. Chassis rails, bed bearers, a rear axle tube, leaf springs, U-bolt plates, shackles, a rear diff and a driveshaft now tie the tray, the cab and both axles into one vehicle.
- **Cub flicker.** The shadow map was only refreshed every 2nd or 3rd frame once auto quality stepped up, so the Cub's self-shadows lagged and popped. In the Cub, the map updates every frame while you are moving, and the sun target is snapped to light-space texels so the shadows don't crawl.
- **Distant clouds.** The remaining edge z-fight when you turn your head (already better in v1.18) is finished: the half-blend band that made puff seams swim is now a short 40 m ease starting at 500 m (it was 100 m at 1000 m).
- **Rivers sit in the ground.** Like the lakes, the main river now has a shallow channel carved into the terrain (up to 3 m, 30 m wide, the valley's own shape kept) and a flat water surface level with the lower bank. The waterline and shore foam come from the real mesh, with a wet sand/gravel bed. South of about z −2500 the old ribbon remains, where the carve fades out.
- **Shops.** The rifle and binoculars at Dry Fork hardware could not be bought: they sat on a plank behind the counter and Hank, the VR grab never reached `storeGrab` unless you already owned the rifle, and the desktop hint crashed on an undefined `msg` as you walked in. Every shop now works the same way. Items sit on racks and benches with paper price tags. In VR, grab or poke an item and it hops onto the counter; poke the bell to pay (grab the item again to put it back). On desktop, look at an item and press **E**, then **E** on the bell. Cash comes off the wallet and the keeper says the total. A box of .44-40 is on the hardware rack too; ringing the empty Dry Fork bell still buys one, as before, and **Z** still takes a waiting box into your pouch.
- **2D bushes.** Each bush was painted as a dark lower clump with a separate lighter crown that floated above it (a gap that alpha-test opened, with berry dots on the crown). The atlas is now one grounded mound per bush, so every card meets the ground, including on slopes.

On the same four swiftshader views as v1.21.0, draw calls are unchanged and the river mesh adds a few thousand triangles. Submit cost is about 0.5–1.6 ms/frame higher; the synced raster is about 10–30% slower, mostly that denser water. Real PCVR frames are not measured here.

Play stays local: double-click `play-local.bat` in a clone of the repo (see `PLAY-LOCAL.md`).

## v1.21.0 – PCVR graphics pass and real-world boards (Build D of the PCVR run)

Neil's Build D brief: a PCVR graphics overhaul where it is affordable (shadows, lighting, terrain and water, foliage, cheap post effects) and real-world boards in place of computer-style ones. The Cub's physics block is untouched (md5 `0a80428d…`, the same as v1.20.1). **No story restart is needed:** v1.20.1 story and free-play saves load on the same step with the same save keys, and the truck stays where you left it.

- **PCVR defaults.** BALANCED (the default) now has **Shadows LOW**, **Terrain shading FULL**, **per-pixel Cub + building light** and the new **Colour FILM**. The old defaults dated from Quest standalone: no shadows, FAST+GRAIN ground and per-vertex light. If your saved settings are an untouched copy of the old BALANCED, they move to the new one once. Anything you changed (for example PERFORMANCE, or shadows you turned off yourself) is kept. QUALITY, PC ULTRA and PERFORMANCE are as before, plus FILM.
- **Sharper shadows on LOW.** The shadow map is now 2048 px over ±32 m (it was 1024 px over ±28 m), with less peter-panning. The Cub, the trees, the hangar and the boards sit on their shadows, and at sunset the undersides of the trees no longer glow.
- **Colour FILM (Settings > GRAPHICS > Colour, FLAT / FILM).** Sun-lit highlights roll off softly instead of clipping to flat white, and colours are about 6 % richer. Everything below the highlights is unchanged. It is worked out per pixel inside every material (three's custom tone-mapping slot), so there is no extra full-screen pass, which suits VR. The river and lake shader is included. FLAT is the old look.
- **Water.** With Water FULL, a soft foam lap moves along the lake shores, and the water is tone-mapped like the rest of the scene.
- **Real-world boards instead of screens.**
  - **Job boards** are cork boards. Each job is a paper notice pinned up, with the job's colour on a strip of tape down its left edge (its pin matches). ACCEPT and CANCEL are dashed tear-off stubs printed on the notice, and a job you have taken gets a red TAKEN stamp. The strip name and your cash are on a card pinned at the top, and the rep line and the hint are on a card at the bottom.
  - The **Halvorsen board** (before Dry Fork vouches for you) is a typed letter pinned to the cork.
  - The **service and upgrade boards** are price sheets pinned up.
  - The **emergency signs** are radio-message forms on a wooden frame.
  - The layout is the same, so poking a notice's stub and the desktop keys 1–3 / 4 work exactly as before.
  - The paper keeps taking the scene's light (the v1.11.18 night light): as drawn in daylight, and at night readable where your torch, a lantern (one stands by the home board) or the landing light falls.
- **The VR GRAPHICS tab.** With 21 rows, the last row (Cub + building light) was drawn over Haze. The tab now has two columns of 11 (with Colour added), so every row has its own place. The other tabs are unchanged.
- **Foliage.** Grass stays OFF by default. Its rebuilds now reuse one buffer pair instead of a new 0.5 MB pair each time, so LOW and HIGH are cheaper to leave on.
- **Play locally on Windows.** Double-click `play-local.bat` in a clone of the repo (see `PLAY-LOCAL.md`). Public Pages stays up until that is confirmed working. The game itself is unchanged.

- **Performance:** frame cost, measured with the loop stopped, fixed cameras and settled chunks (headless Chrome, software GL, 960×540, 40 frames per view). CPU (JS plus GL submission) per frame, b402e9b → v1.21.0: cockpit down the strip 4.68 → 5.16 ms, 400 m over the valley 3.89 → 3.83, at the home job board 3.57 → 4.40, lake shore 3.17 → 3.16. v1.21.0 with the old settings: 3.78 / 3.09 / 3.31 / 2.51. Draw calls are unchanged (152 / 99 / 113 / 69); the extra CPU is the shadow pass's casters. Software-rasterised totals (CPU-bound here, so only a relative guide): +18 % to +50 % with shadows and FULL terrain on, about −5 % to +1 % with the old settings. A real GPU draws a 2048 px depth pass in well under a millisecond. Auto quality still drops shadows first if a headset cannot hold the rate. No new shader programs after warm-up. Garbage (bytes a frame, g1210):
  - Default path, no-inlining JIT: standing at a board 14.9, walking 21.2, in the Cub 12.6, flying 14.0, FLAT + HIGH shadows 13.8.
  - Default path, normal JIT: 1.2–15.8.
  - b402e9b in the same harness: 235–310. Its terrain-light key was a fresh string every frame; now it is a number.
  - Grass LOW, optional: 50 (no-inlining) and 13.7 (normal JIT).
  - The half-second board, map and kneeboard repaints are unchanged code (about 540 B a frame in normal JIT).
- Checks: chk md5 `0a80428d014f1e1d8152a83cb8a1ed05` (unchanged), W&B pass, lint 25, only the favicon 404; handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1` (5 runs, 0 differing scenes, pack = base); Pose Lab holds all 0 diff (t91: 4 pass, 1 fail = the old keys.length quirk); t911 4/0; no new programs after warm-up (245 → 245 on the old defaults, 329 → 329 with the PCVR defaults); t1210 22/0; tsave272 56/0 (v1.20.1 story saves at every step and free play load on the same step, no new top-level save keys; a v1.20.1 save keeps the truck where it was; a saved copy of the old BALANCED moves to the PCVR defaults once, a customised one is kept).

## v1.20.1 – the pickup's dash and hands, a half-ton seat, the ridge lane at dawn, the hangar pad, and a tidier yard

Neil's lists (t272u / t273u the dash, the hand poses and the Cub's indicators; t274u the truck's scale, a longer cinematic drive-in, the hangar parking pad, the cabin's z-fighting, leftover 3D models and the shrub billboards). The Cub's physics block is untouched (md5 `0a80428d…`, the same as v1.20.0). **No story restart is needed:** v1.20.0 story and free-play saves load on the same step. A save from before this version (no `trk.v`) parks the truck on the new pad beside the hangar, nose in to the stop log, engine off, in P. A save made in v1.20.1 keeps the truck where you left it.

- **A solid dashboard.** The cluster sits in a binnacle on a continuous dash (a prism, not a floating hood), with a pad on top, a knee roll, the column shroud and boot, a radio set into the face, a glovebox lid and demister slots. Nothing floats, and there are no gaps around the instruments from the seat or from outside the open doors.
- **A half-ton seat.** The cushion is at 0.95 m, the eye at 1.70 m (75 cm above it). The wheel (a 17-inch rim, tilted 34°) is 34 cm below the eye and 42 cm ahead; about 8 cm of roof clearance. The body and the physics are unchanged.
- **Cub grips and indicators on every truck control.** The wheel rim (one or two hands), the key (pinch and twist), the column lever, the headlight knob, the wiper switch, the horn hub, and the inside and outside door handles all use the Cub's wrap / pinch grips. The hands stay on the control through its full travel (measured drift in the control's frame: 0 mm). A yellow hover ring and a label tag (the Cub's style) show what a squeeze will take; a grab pulses the same way. The Pose Lab holds and the existing hand-exact items are unchanged.
  - The key is held while you twist it to crank (it will not shut a running engine off without being held). The light knob and the wiper switch follow a pull or a flick, and a tap still toggles them. A door swings with the hand on its handle and latches when it comes back to shut.
- **The ridge lane at dawn.** A new story starts further out, on the crest at (186, −566), heading east-north-east into a 6:36 sunrise over the valley. The gravel ridge lane is about 860 m, down to Walt's gate and on to the hangar; it is on the map (dashed), it is a drivable road surface, and trees and bushes are cleared off it. Songbirds keep playing over the ridge; the first-drive music swell is unchanged. The GOAL marker leads you waypoint by waypoint (the ridge, the gate, the lane past the cabin, the apron, the pad).
- **A marked parking pad** beside the hangar's south wall (1.9 m further south than the old unmarked spot, clear of the rolled-back door). White logs down both sides, a solid stop log at the west (nose-in) end, a "WALT'S PICKUP / PARK HERE" sign, and a gravel bed. Arrival is on the pad, at rest, lined up with it (backed in counts too). Standing nearby off the pad does not count.
- **The cabin floor and the table.** The east road's surface used to run through the cabin (it sat 1 cm over the plank floor with a polygon offset, and looked like a gravel rug). The mesh now starts at the back wall; the road's points (the poles, the map) are unchanged. The table's legs stop under its top (they used to be coplanar with it and flicker); the bunk's legs end inside its frame.
- **Leftover camp props.** The Survival Pack fire was 2.7 m across; it is about 1.3 m now, and the sitting logs are in proportion. The pack axe that stood on its end is gone (the cabin's own axe by the wood pile stays). The walking rabbits from the v1.15.0 animal pack are gone (the stream is still drawn, so every other animal is where it was).
- **Shrub billboards sit on the slope.** Each 2D bush's foot goes down to the lowest ground under its four arm ends, and it is made a little taller so the top stays put. At every density: 0 of 79,922 bushes have more than 5 cm of air under an arm (was 47,324 of 79,933).

- **Performance:** no new shader programs. The hover rings and the tag only redraw when the highlighted control changes, and they are off unless you are in VR (or the hand debug force) and in or beside the truck.
- Checks: chk md5 `0a80428d014f1e1d8152a83cb8a1ed05` (unchanged), W&B pass, lint 25, only the favicon 404; handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1` (5 runs, 0 differing scenes, pack = base); Pose Lab holds all 0 diff (t91: 4 pass, 1 fail = the old keys.length quirk); t911 4/0; no new programs after warm-up (245 → 245); ttrk 20/0, tvr 9/0, ridge-lane-to-pad 90 s and 0 thuds (66 s on the lane, all on the road surface); tsave271 54/0 (v1.20.0 story saves at every step and free play load on the same step, no new top-level save keys; a save without `trk.v` parks the truck on the new pad, nose west, off, in P; a v1.20.1 save keeps it where it was; a new story starts on the ridge).

## v1.20.0 – Walt's hangar fitted out, the pick-up catalog, shops with interiors and shopkeepers (Build C of the PCVR run)

Neil's list (t268, items 5 and 9). The Cub's physics block is untouched (md5 `0a80428d…`, the same as v1.19.0). **No story restart is needed:** v1.19.0 saves (story at any step, or free play) load on the same step with everything kept. Nothing new is saved: the catalog goes back on its stand when you load.

- **5 The hangar, fitted out.** Steel Warren roof trusses, ribbed walls with high windows, the big doors rolled back along the front on their rail, four pendant lamps (and one over the catalog), a flat-four engine on a red stand with a drip pan, a spare prop on the back wall, stocked parts shelving by the door and behind the catalog, red and blue drums, an air compressor, a tool cart, a pedestal grinder, a vise on the bench, a wing panel on trestles with its fabric half doped, a yellow safety line, an extinguisher and first-aid box, and signs (PARTS + SERVICE, NO SMOKING, WALT'S SHOP RULES). **GUS the mechanic** works there: he turns to you, says something useful (repairs needed, a bought part waiting on the floor, the 100-hour due, or where the catalog is) and thanks you when you buy. The rolled-back doors and the big props are solid on foot and to the truck.
- **5 The catalog replaces the two boards out front.** An open ring binder on a lectern inside the hangar: the **left page is the service sheet** (oil, tyres + brakes, repairs, the 100-hour, with the hangar account) and the **right page is the parts sheet** (the five parts and the two gear kits). They're the same live sheets, prices and rules as the old boards (the Cub still has to be home and shut down for service), and the old boards are gone.
  - **VR:** grip it anywhere and it comes off the stand into your hand, held up to read; poke a price with your other hand (the holding hand never pokes). Let go over the stand and it goes back. Let go anywhere else and it drops onto the floor (or whatever is under it) and waits there; grip it to pick it up again.
  - **Desktop:** look at a page and press 1-4 (service) or 1-7 (parts), or press **E** looking at it to hold it up, **,** / **.** to turn between the pages, then E to put it back. Walk off with it and it goes back on its stand.
  - It goes back on its own when you're 40 m from where you dropped it, get in the Cub or the truck, or load a save. Every message and objective that said "the hangar board" now says the catalog, and the GOAL pin for the wheel-skis points at it.
- **9 Shop interiors and shopkeepers.** Every building you can walk into in Cutler, Dry Fork and Hollis is furnished.
  - General stores: all three shelves stocked (cans, boxes, jars, sacks), the till, scales, candy jars and newspapers on the counter, apple barrels by the door, a pot-bellied stove with a checkers barrel and two chairs on a rug, drinks coolers, feed sacks, a painted plank, pictures and a clock.
  - Diners: booth backs and benches, two tables with chairs, the back counter with coffee urns, a grill and hood, cups, a menu board, the pie case, napkins and ketchup, a jukebox, red pendant lamps.
  - Gas stations, feed stores, the sheriff's office, the houses, the church and the school have their own (oil-can pyramid, map rack, hay bales, sack truck, filing cabinets, cell cot, kitchen, beds, sofa, wardrobe, pulpit, teacher's desk, globe, bookshelf and so on).
  - **A keeper behind every shop counter:** Cutler MAGGIE / LOU / EARL / DOT, Dry Fork IRMA / SAL / WES / OTTO, Hollis RUTH / BENNY / CLEM. They use the townsfolk's own animated figures, turn to face you, wave and say hello as you walk in, and thank you when you buy tackle there.
  - **The Dry Fork strip hangar's hardware counter** (where the rifle and binoculars are sold) is stocked: shelves of goods, a drawer cabinet, the till, nail kegs, a pegboard of tools, axes and shovels against the wall, a stove with chairs, feed sacks, a rug, lamps over the counter, and a DRY FORK HANGAR – HARDWARE – TACKLE – FEED sign over the door. **HANK** stands behind the counter. He tells you what the rifle and binoculars cost until you own them, and thanks you for each buy (rifle, binoculars, a box of ammo).
- **Performance:** no new shader programs (the dressing uses the props' own material, and the lamp bulbs and signs use unlit materials the game already has). Each town's interiors are one merged mesh plus one for the bulbs, culled by distance with the town; the hangar is one mesh plus one. The catalog and keepers cost about 0.006 ms a frame. Measured garbage (bytes a frame, after JIT warm-up): far away 1.1, at the catalog with Gus 0.01, catalog held up 0.5, in a VR hand 0.2, on the floor 0, in a shop with the keeper turning to you 0.
- Checks: chk md5 `0a80428d014f1e1d8152a83cb8a1ed05` (unchanged), W&B pass, lint 25, only the favicon 404; handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1` (5 runs, 0 differing scenes, pack = base); Pose Lab holds all 0 diff (t91: 4 pass, 1 fail = the old keys.length quirk); t911 4/0; no new programs after warm-up (245 → 245); t1200 18/0 (the catalog on desktop and in VR: hold, page, buy, poke from the hand, drop, pick up, put back; 13 keepers greet and turn; Hank's thanks); tsave270 53/0 (v1.19.0 story saves at every step and free play load on the same step, no new save keys, the truck exactly where it was saved).

## v1.19.0 – Walt's pickup truck, and the story starts at the gate (Build B of the PCVR run)

Neil's list (t268, item 4). The Cub's physics block is untouched (md5 `0a80428d…`, the same as v1.18.0): the truck has its own physics path. **No story restart is needed:** v1.18.0 saves (story at any step, or free play) load on the same step with everything kept, and the truck is parked beside the hangar. The only new save data is one small `trk` entry (where the truck is, whether you're in it, gear, engine, lights). **The new opening only plays in a new story** (menu NEW STORY), because an existing story is already past it.

- **The story now starts in Walt's old pickup at the gates of the strip.** A new log-and-plank gateway on the lane in from the east has WALT'S STRIP – HOME VALLEY AIR SERVICE on its sign, swung-open gates, a three-rail fence each way and a mailbox. It's a late-summer morning. Songbird flocks wheel over the gate, the lane and the strip, and the music swells and stays up (the game's own procedural score, no new audio files) until you reach the hangar.
- **First objective: DRIVE WALT'S PICKUP TO THE HANGAR.** It's on the GOAL page with bearing and distance, the map pin and the GOAL prompt, plus a stuck-hint with the controls. Pull up on the hangar apron (in the truck or on foot) and the story moves on to the bank's letter, as before. The truck stays where you leave it and you can use it any time after.
- **The truck.** A 1970s-style half-ton pickup with a cab you can see out of (the glass is clear from inside, like the Cub's), a bench seat, a bed with a crate and a jerry can, mirrors, working wipers, headlights that light the road at night and brake lights.
  - **Key ignition:** turn the key on, then twist and hold it to crank. It catches after about 0.8 s. It only starts in P or N. Grabbing the key while it runs switches it off.
  - **Column gear lever: P R N D**, with detents. It won't go into R or D against the way you're rolling, or into P while moving.
  - **Steering wheel:** grab the rim with one or both hands and turn it. Hand-over-hand works, about 1.2 turns each way. Let go and it self-centres as you roll. In VR without a hand on the wheel, the left stick steers.
  - **Pedals:** right trigger is the gas, left trigger the brake (desktop W / S). The pedals move.
  - **Switches:** the headlight knob (pull it), the wiper switch, and the horn (the wheel hub, B, or H). Gauges: speedometer (mph), P R N D lamps, oil / battery lamps with the key on, a lights lamp.
  - **Doors:** grab a handle (outside on foot, inside in the seat) to swing that door open or shut. Y / F gets in (it opens the door for you) and out (stop first; it drops into P).
- **Driving physics (its own path, the Cub's integrator isn't touched).** A bicycle model on the real terrain: the four wheel contacts set ride height, pitch and roll on a damped spring (you feel bumps, it doesn't hop). An automatic-gearbox engine feel (rpm and engine note follow the shifts), creep in D, brakes, a grip limit in turns, and rolling resistance by surface: the gravel roads are fast (about 90 km/h after 8 s), the mown strip slower, rough grass slowest (about 40 km/h). Slopes slow you or roll you. Fences, walls, the hangar, strip trees and the parked Cub are solid. Deep water stops it.
- **Sound:** a procedural V8 note (it follows rpm and throttle), the starter, tyre rumble by surface and speed, a two-tone horn, door clunks. It's quieter and fades with distance when you're outside.
- **Performance:** no new shader programs (the headlights reuse the game's one spot light). The truck code costs about 0.007 ms a frame on the desktop CPU while driving. Measured garbage (normal JIT, bytes a frame): parked and you far away 0.9, standing beside it 7, idling in P 7.5, driving on the strip 28, on the road with lights and wipers 13, VR both hands on the wheel 3.6. Most of what's left is the occasional water probe ahead of the bumper. The truck sleeps when you're more than 400 m away.
- In the seat your body is hidden and the gloves stay (the body model only knows the Cub's seat).
- Checks: chk md5 `0a80428d014f1e1d8152a83cb8a1ed05` (unchanged), W&B pass, lint 25, only the favicon 404; handsexact `348cc2f00f0127fc393fb0bc0b5e6bc1` (5 runs, 0 differing scenes, pack = base); Pose Lab holds all 0 diff (t91: 4 pass, 1 fail = the old keys.length quirk); t911 4/0; no new programs after warm-up (245 → 245); tsave269 53/0 (v1.18.0 story saves at every step + free play load on the same step with the truck parked at the hangar, off, in P; a new story starts in the truck at the gate); truck tests ttrk 18/0, tvr 9/0, gate-to-hangar 15.3 s and 0 thuds; g1190 as in Performance.

## v1.18.0 – reloading fixed, a steadier rifle, the cabin turned round, roads with a surface, bought gear (Build A of the PCVR run)

Neil's list (t268, items 1, 2, 3, 6, 7, 8, 10, 11, 12). **The Quest 3 target is dropped: the game is full PCVR from here.** Shader and triangle limits for Quest no longer apply, but nothing here adds per-frame garbage and the frame time stays the same. **No story restart is needed:** v1.17.0 saves (story or free play) load on the same step; the one new save field is `ow` in the hunt block (see 8). The physics block changes in one place only (3), so the md5 is now `0a80428d014f1e1d8152a83cb8a1ed05` (was `eee6637e…`); the only lines that differ are ground roll-outs.

- **1 Reloading, the stock, the roll.** (a) Reloading: v1.12.0's rifle fix had set the touch-load radius to -1, which turned touch-loading off and left only the A / X button. Bring a round to the gate and it snaps in; into an empty shut action it chambers (the case of a spent round is ejected first) and says CHAMBERED - READY. (b) The virtual stock now takes you fully onto your dominant eye line: the rear notch and front bead are on the eye's line at every distance from the shoulder pocket (the pull-in zone is 16 cm, full weight inside 7 cm, and it holds to 11 cm: off the sight line by 0 / 0.2 / 17 / 49 / 86 mm at 0 / 3 / 5 / 7 / 9 cm before, 0 at all of them now). (c) Rolling the **trigger** hand twists the rifle about its barrel too much: the rifle's roll is now 45 % of the hand's roll, lightly smoothed. It is not levelled or locked upright, and yaw and pitch aim are untouched.
- **2 Ground clutter.** The 3D stumps, logs, rocks, ferns, bushes and berries from v1.15.0 are gone again (the 3D trees and camp props stay, and every tree is exactly where it was). In their place are **2D billboard bushes**, built the way the 2D trees are (crossed quads on one atlas, per-bush distance fade, 4 instanced draws, about 80,000 of them at MAX). They follow the same settings: **Tree density** thins them (OFF = none) and **2D density** NORMAL / DENSE / VERY DENSE / MAX gives 1x / 2x / 3.5x / 6x. Unlike the trees they show in 3D ONLY too, since they replace the 3D cover.
- **3 Idle roll-out (physics).** With the throttle closed the rolling resistance on the ground is 16 % higher (fading out by 10 % throttle): 15 to 3 m/s takes 20.1 s, was 22.1 s (deceleration 0.544 to 0.598 m/s², +9.9 %). Braking, flight and takeoff are unchanged.
- **6 Clouds at the edge of view.** Root cause: v1.12.0's per-puff depth sort was eased in by the cloud's *view depth*, which shrinks off-axis, so a cloud 1.5-2 km away at 45-50° off the view axis (the edge of a headset's view) dropped out of the sort and turning your head moved it across the threshold: the seams flicked on and off. It is now eased by true distance (rotation-proof) and starts at 1.0 km (was 1.45). Flicker pixels at the edge of view (clouds only, 46° off-axis): 463 / 416 / 261 before at 1.2 / 1.6 / 2.0 km, 163 / 144 / 108 now (the on-axis floor is about 127 / 102 / 71: edge aliasing).
- **7 The cabin is turned round:** the door faces the strip (west). The shell, interior, stove light, corkboard, rifle rack, supply crate, camera stand, cot, the yard (fire, logs, crates, axe, shovel, tent), the porch lamps, the stove crackle and the fishing guide all turn with it (180° about the cabin centre). Walls are solid and the door open where they should be (the cabin test, mirrored, is 28/0 like before).
- **8 Bought gear.** The rifle and the binoculars are on a plank above the Dry Fork hardware counter's bench ($180 / $45; VR: grab it, desktop: look at it + Z). Nothing is left lying about: no rifle on the cabin rack, no binoculars in the Cub or on your belt until bought, no ammo stump outside the cabin. A new game owns neither; a save from before keeps both (no `ow` in its hunt block). Ammo, the scope and the tackle are sold at the counters as before. Bought: the rifle is slung on your back, the binoculars on your belt.
- **10 The wrist watch** shows only your money, a live message, the MENU button and (survival) the gauges. Jobs, fuel, engine / speed, the clock, maintenance warnings and the board line are on the clipboard's JOBS page header.
- **11 The clipboard's home in the Cub** is 2 cm higher (clear of the knee).
- **12 Roads** have a subtle procedural surface in the road material's own shader (no texture, no new draw call): gravel speckle, pale and dark stones, mottling, two compacted wheel ruts on the 4 m roads, a ragged edge that breaks up into the grass with a slightly greener tint. Detail fades with distance so it does not shimmer.
- Checks: chk md5 `0a80428d…`, W&B pass, lint 25, only the favicon 404; handsexact `69aa9aad…` identical in all 5 runs (0 differing scenes); Pose Lab 64 holds all 0 diff.

## v1.17.0 – Moosehide Hill and Dr Kane's moose study

A new bush strip and a five-job side chain (t267 B). The physics block and the terrain are untouched (md5 `eee6637e…`). **No story restart is needed:** a v1.16.3 save (story or free play) loads on the same step. The only new save data is one small `mh` entry inside the delivery save. An older save has no entry, so it starts with nothing done, and the chain posts once you've flown 3 jobs.

- **MOOSEHIDE HILL, a new hillside strip** in the empty basin about 2.2 km SSE of Dry Fork: 130 m of rough grass running east-west, 5 % uphill to the east. It's one-way: land uphill (090), take off downhill (270). The ground keeps rising about 54 m past the top end, so there's no go-around on short final. The approach from the west is over lower ground, with a slough about 230 m to the south-west. There's a wingspan of clear air either side and an open funnel off each end. The camp is a moose study: wall tent, field hut, cook fly, fire ring, fuel drums, a canoe on horses and trail-camera stakes. Wheel tracks, a limp windsock (no gameplay wind) and painted corner rocks are all made from the existing props.
- **Dr Kane's chain (5 jobs).** After 3 jobs the Dry Fork board posts DR KANE 1/5. Taking it puts the strip on your map. The jobs: camp gear from Dry Fork; trail cameras from Home (fragile); lick blocks from Dry Fork (heavy); samples out to the Dry Fork clinic fridge (perishable); a telemetry mast and generator from the Lodge (heavy). Each delivery brings her words (Nurse Okafor's for the samples), a journal line and the next job on its board. The last one pays a $600 thank-you, earns her rep, and puts up the mast at the camp.
- **Dr Rosa Kane** stands by her board (the same folk model as the other customers), with a hello for each step.
- **Where it shows:** a teal DR KANE n/5 tag and line on the board. A SIDE JOB box on the GOAL page with bearing and distance (in free play the GOAL page now shows FREE FLIGHT with the box). A teal `dr kane n/5` pin on the map. The strip is labelled on the map like the other sites.
- **Optional, and it doesn't touch the story.** No story step, gate or text changes. Before the chain opens, Moosehide is not on the random boards and can't be found by flying over it. Afterwards it works like any other bush site. The other sites' dressing, trees and camps are unchanged: the new strip is placed last on each seeded stream.
- Checks: tchain 25/0 (all five jobs, the bonus, the journal, the save round trip, a mid-chain save, a v1.16.3-shaped save). tsave 43/0 (v1.16.3 story saves at every step and a free-play save). An autopilot run in the unchanged physics: an uphill landing touches down about 6 m past the threshold at 44 mph and stops at 64 m of the 130; a full-power downhill takeoff lifts off at 100 m. mhTick makes no garbage at any stage. No new shader programs (241 → 241). Hands are byte-exact.

## v1.16.3 – polish: less garbage, a frame-budget pass, floppy papers with snap ghosts, a full story playthrough

An overnight polish build (t267). The physics block is untouched (md5 `eee6637e…`). **No story restart is needed:** nothing in the save changes (same keys as v1.16.2). A v1.16.2 save loads on the same step, with cash, aircraft, upgrades, items, settings and the journal kept.

- **Less per-frame garbage (smoother on Quest).** The fuel hose (about 1.4 KB a frame down to about 5 B) and the wildlife (about 700 B a frame down to about 50 B) now reuse their memory instead of making new objects every frame. So do the fish and the net. The ground height lookups they use give exactly the same answers as before (56,000 points checked, bit-identical).
- **Frame-budget pass.** The trees and brush in each area of the map are now skipped when they are off-screen. Separate props that are lost in the fog or too small to see are no longer drawn (they come back for the binoculars, the scope and the camera). Draw calls: town 211 → 185, a stormy night in town 213 → 141, thick forest 175 → 169, the home strip and valley a few fewer. No new shaders. Screenshots of each scene are pixel-identical apart from moving sparkle and animals.
- **The other papers flex and show the yellow ghost.** The checklist card bends a little in your hand (it is stiffer than the map). Walt's logbook, the photo, Gordon's logbook and Gordon's letter flex gently while you hold them in VR. Each one shows a yellow ghost of where it lives when you bring it within 13 cm of that spot, and snaps home on release as before. The grips stay exactly on the Pose Lab holds.
- **Story playthrough fixes (an automated run from a new save to the ending, 68 checks passing).**
  - The GOAL page now says to fly jobs **to** a town to win its trust. Only deliveries that end there count; the old text said "to and from".
  - Winning Halvorsen's or NW Shore's trust was a long grind, because a job bound for one particular town came up only about 1 time in 17. In a story game before Act 2, about a third of new offers now go to the town the GOAL page names. Offers already on the boards are not changed.
  - Checked and correct: every step's GOAL text and map pin, plus the directions in the story text (the north ice about 6 km north-west of Home, the shelf about 650 m NNW of the cowling, the wreck south-east and about 150 m up). The glint, Pete's calls, the skis, the cache, the shelf, the wreck, the letter and the ending all play through with no soft-locks.

## v1.16.2 – the paper map is slightly floppy

The held paper map now flexes a little, as Neil asked (t266). The physics block is untouched (md5 `eee6637e…`). **No story restart is needed:** nothing in the save changes. A v1.16.1 (or v1.16.0 / v1.15.1) save loads on the same step, with cash, aircraft, upgrades, items, settings and the journal kept.

- **A slight physical flex while you hold the map.** The corner in your fingers stays exactly where the Pose Lab hold puts it (the glove and the hold are unchanged). The free part of the sheet sags a little under gravity and lags or springs when you move your hand, settling in about half a second, with the bend capped at about 18° so the map stays readable. The printed map, the GOAL pin and the job marks bend with the paper (they are on the same texture). Hold it with both hands and it stretches flatter. Put it back in its holder, leave it on the desk, or snap it onto the yellow ghost, and it is fully flat again — the ghost itself stays a flat slab at the stowed pose.
- The flex is a few damped springs written into a modestly subdivided sheet (no new shaders, no per-frame garbage, cheap enough for Quest at 90 fps).

## v1.16.1 – paper ghost only when it will snap, a fairer clue gate, the glint in daylight, missed calls retry

A short follow-up (t265) to the leftovers from v1.16.0, which Neil asked us to do. The physics block is untouched (md5 `eee6637e…`). **No story restart is needed:** a v1.16.0 mid-story save loads on the same step. If it had already reached six clues under the old count (when the Creek lead still counted), that progress is kept; a new story no longer counts that lead toward the six.

- **Paper ghosts:** the yellow ghost of the checklist, the kneeboard or the map now shows only when you are within 13 cm of the holder — exactly when letting go will snap it home. The fainter 20 cm stage is gone.
- **The cabin on the hidden lake is a dead end.** Prospector Joe still tells you Gordon asked about it, and it still pins on the corkboard (marked DEAD END), but it is not one of the six clues that open the north ice. The GOAL page, the journal and Pete's check-in skip it. Walt's map note calls it a dead end once you have it.
- **The glint needs daylight and a clear line of sight.** Flying or walking up to the cowling at night no longer finds it (the unfound cowling stays hidden in the dark). Wait for the sun, then come in low. If you are already there in the dark, a message and the GOAL hint say to come back in daylight — no soft-lock.
- **A missed radio call no longer blocks Act 2.** You can still key the mic to call back; if you don't, Pete (or whoever called) rings again after about 90 seconds, or on your next landing. The GOAL line says he'll ring again.

## v1.16.0 – story quality check, a GOAL page (what to do next, and where), paper ghosts

A quality pass on the whole story (t262), plus two things Neil asked for: guidance for the player (t262u) and a yellow ghost when putting a paper back in its holder (t263u). The physics block is untouched (md5 `eee6637e…`). **No story restart is needed:** the new objective is worked out from the flags a v1.15.1 save already holds (letter / log / photo read, paid, the clues, glint, Pete's calls, the cache, wreck, logbook and letter, the end), so a save from any point in the story lands on its right step with cash, aircraft, upgrades, items, settings and the journal kept. The only new keys are three sticky flags inside `said` (`o_job`, `o_skis`, `o_load`), which are re-derived if absent. Save keys are the same set as v1.15.1. Tested with v1.15.1 saves at seven points in the story, a free-play save and a brand-new story.

**Story audit – what was wrong, and fixed**
- **Walt's last logbook page was clipped** at its right edge and was dated Sep 01, the day the game starts. It now fits, is dated Aug 28 ("the day he flew out") and the clue text says so.
- **Wrist and radio messages lost their last pages in VR.** The time a message stayed up ignored wrapping at 22 characters per line, so long ones were replaced before the last pages were read. Duration is now from the wrapped length (2 lines per page, 2.6 s), the radio call timing the same, and Pete's 205-character call is split in two.
- **Wrong directions in the story text.** The north ice is north-west of Home (bearing 320°), not "NNW"; Walt's ski shelf is about 650 m north-north-west of the cowling (the old text said half a kilometre north). The Dawson radio line, Pete's call and check-in, the shelf-landing message, the journal, the map notes and the hints now say what is true.
- **Pete's "half" line** talked about hospital runs and flowers that don't exist; it now points at the lodge and medevac calls.
- **Voss's fee text** told the player to get two towns to vouch after the fee was charged; the wording now says "next time", and the closing line mentions the vouch rule.
- **"1 DAYS"** (and similar) plurals fixed on the radio, board, kneeboard note, pay message and season line.
- **Clue hints** for Walt's logbook and photo read "read Walt's logbook on his desk" and "look at the photo on Walt's desk"; Pete's check-in grammar is fixed; the corkboard shows "Ask: …" only for clues you get by asking someone.
- **The journal dropped older entries without saying so;** it now shows "+ N earlier entries".
- **There was no objective anywhere.** See below.

**The GOAL (guidance)**
- **Clipboard tab 7, GOAL:** the current step in one line, who/where to go to, a bearing, distance and height ("NW 321° 5.9 KM", ground ft and ft above/below you), the note owed and days left, a ticked list of steps done, and a hint box that appears when you have been stuck for about 4 minutes (again at 14).
- **A short wrist message** (not head-locked) when the step changes: "GOAL: …" with the bearing and distance. It waits for any message in progress. **Settings > COMFORT > Story hints** (ON by default) turns the wrist messages and the stuck nudge off; the GOAL page still shows the current step.
- **Walt's chalkboard** shows "NEXT: …" in place of the static footer, and **the paper map** gets a blue dashed pin with a "GOAL: …" label (an arrow at the edge when it is off the map). The bearing, distance and elevation use the job board's compass and ground heights.
- It runs 4 times a second on numbers only; the strings are built when the step changes and the page redraws only when what it shows changes. No per-frame garbage and no shaders.

**Paper ghosts (t263u)**
- The checklist card, the kneeboard and the map each show a **yellow transparent ghost** at their exact stowed pose while you hold them within 20 cm of their holder; it turns stronger inside the snap range (13 cm, was 12) and the ring turns yellow. Let go and the paper snaps to the ghost's exact pose; outside the range, behaviour is as before (stays where you leave it in the cockpit, home when well outside). Pose Lab placements are unchanged.
- The ghost is a pooled filled slab with two shared materials compiled at load (no shader compile later, no garbage). **Fixed an old bug on the way:** the clipboard's ghost outline was about twice its real size because the bounding box was transformed twice.

## v1.15.1 – lighter far trees, denser 2D forest, quieter fauna tick

A follow-up (t261) after v1.15.0: Neil wanted to keep the 2D trees, and to try them at higher densities, plus the far Quaternius pines were too heavy. The physics block is untouched (md5 `eee6637e…`). v1.15.0 saves load as they are; no new save fields. A v1.15.0 graphics save is unchanged (3D ONLY / MIXED / 2D ONLY stays on the same `forest` key); the new **2D density** row (`fdens`) defaults to NORMAL when the key is missing.

- **Lighter distant trees:** the near Quaternius pines, birches and snags are unchanged. Past about 110 m they switch to a complementary low-poly stand-in (same positions, same sway material, three extra instanced draws) so the triangle count at the home cabin and in thick forest comes back near the v1.14.3 figures. No new shader programs after warm-up.
- **2D forest density:** MIXED and 2D ONLY still work alongside the new 3D trees (off by default: 3D ONLY). A new Graphics row, **2D density**, goes NORMAL / DENSE / VERY DENSE / MAX — MAX is about 6× the old MIXED sprite count, still four instanced billboard draws. Tree density (OFF / SPARSE / MEDIUM / FULL) still thins both the 3D and 2D sets.
- **Wildlife tick:** faunaTick no longer allocates on the frame, including when a model is first assigned or the swag-night wolves appear (pre-pooled meshes, preallocated camp wolves, root pose written without `.set()`).

## v1.15.0 – trees, wildlife and camp from Quaternius CC0 packs

A large build (t260): Neil asked for all three. The physics block is untouched (md5 `eee6637e…`). v1.14.3 saves load as they are; no new save fields.

- **Trees and ground cover:** varied pines, birches, dead snags, stumps, fallen logs, rocks, ferns and bushes (Ultimate Nature Pack, June 2019, CC0) replace the simple trunk-and-cone trees around the home strip and dress lakeshores, bush sites and the cabin yard. They are instanced and distance-culled (and the MIXED / 2D-ONLY forest sprites are unchanged, so the dense-forest setting behaves as before). They stay off runways and the ski-shelf landing, and they add no new collision — a wing still only meets a tree at Tall Timber's spruce wall. Packed as `assets/world/veg.bin`.
- **Wildlife:** hunting still uses the deer and stag (hitboxes, jobs and the t_rifle / hunt tests are the same) but their animation is a baked 20 fps pose table like the townsfolk, with no per-frame garbage from a mixer. Ambient elk (a slightly larger stag — Quaternius has no moose), wolves, foxes and rabbits wander and graze, and they flee when you walk up or buzz them in the Cub. Birds wheel over the valley and flush when approached. Packed as `assets/animals/fauna.bin` (Ultimate Animated Animals, July 2021, CC0; the rabbit is a Quaternius CC0 model from Poly Pizza).
- **Wolves at a swag camp:** at night, with the swag rolled out (and you not in town or at the cabin), a pair of wolves keep a fair distance (~38 m), circle and howl. Walk up within 16 m, fire a shot, or buzz them and they bolt. They do not attack.
- **Camp props:** a tent, campfire, sitting logs, crates and tools (Survival Pack, September 2020, CC0, plus two Quaternius CC0 crates) dress the home cabin yard, the hunting cabin, Walt's ski shelf (off the landing centre, inside the wands), the airdrop camps and the bush sites.

## v1.14.3 – less garbage per frame (no behaviour change)

A small performance build (t256). Nothing you see, hear or save changes; v1.14.2 saves load as they are. The physics block is untouched (md5 `eee6637e…`).

- **Weather (overcast nights, storms, rain fronts):** the cloud and rain-front material colours are now read through cached references. Reading them every frame kept knocking the front, weather and sky updates out of the optimiser, so they ran slowly and created ~2 KB of garbage a frame. The weather's per-key fade now uses plain field writes. Result: the weather update drops from ~1.4 KB to ~35 B a frame and the sky update from ~650 B to ~70 B. The rain-front shafts write their matrices in place, bit-identical to before.
- **Cockpit switches:** the park-brake hand check and the knob loop no longer build a new array every frame (~145 B down to ~25 B).
- **Music:** the story-beat count no longer builds key arrays every frame.

## v1.14.2 – a filleted fish is gone, only the pack swings, fish in the Pose Lab

Neil's 3 points (t253). The physics block is untouched (md5 `eee6637e…`). v1.14.1 saves load unchanged (same pack, same layout); no story restart needed.

- **Filleting:** with the rod stowed (so the knife could be in your other hand), a filleted fish stayed in your hand or on the grass. The fish draw was skipped once the fish was gone, so its mesh never got hidden. Now it's hidden at once, whether the fish was in your hand, laid on the ground, or filleted on desktop (L). The fillets go to your hand, the pack or your feet as before. The same fix covers a fish kept in the creel or eaten with the rod stowed. Creel fish are only counted (nothing is drawn), so there's nothing there to fillet.
- **Swing:** pack and belt items in your hand are rigid on their Pose Lab holds again; the v1.14.1 swing is gone. Only the backpack swings now, when you carry it by its top handle. It's a damped pendulum about the handle in your grip, so the handle stays in your hand. It settles back exactly onto its Pose Lab hold (packL / packR). The 40% bigger pack and exact placement are kept.
- **Pose Lab: fish.** The landed fish is a holdable in the Pose Lab (FISHING > FISH (LANDED), left and right hands). It's a 0.4 m trout, and its default is the game's own hold. A saved code becomes `POSE_LAB.fishL` / `fishR`, and the game then holds the fish exactly there: fish at grip × HOFF × w × T, the glove on w, the fingers from the code's joints. A bigger or smaller fish is scaled about the point in your grip, so that point stays in your hand. With no entry the fish is held as before. The Pose Lab is refreshed (anchors primeL 0.00272 / flapR 0.175).

## v1.14.1 – one rod tip, fish hang straight, left-shoulder stow, a haptics verdict, a bigger pack that keeps things where you put them

Neil's 5 points (t252). The physics block is untouched (md5 `eee6637e…`). v1.14.0 saves load (see Saves below); no story restart needed.

- **Rod tip:** under heavy tension the bend used to pile up in the last fifth of the blank and curl through 90°, so the tip hooked back and read as a second tip. The bend is now spread along the blank as one smooth arc and capped at 60°.
- **Fish:**
  - A fish lifted out of the water hangs straight down off the hook, head up the line, its back away from you. It used to lie level.
  - With a landed fish in your hand (or the net), letting go of the rod, or stowing it, no longer makes the fish vanish. The rod drops (or stows), and the fish stays in your hand until you let go of it (then it's kept or released as before).
- **Left-shoulder stow:** let the rod go behind or over your left shoulder and it goes into the pack's side slot. Let the rifle go there and it's strapped to the side of the pack (with no pack on, it's slung).
- **Haptics:** Neil's panel showed `oculus-touch` with XR NONE / VA NONE on both hands. That profile name is the one Chrome/Edge on a **PC** report over Link / Air Link / SteamVR (the Quest Browser reports `meta-quest-touch-plus` / `oculus-touch-v3`). Chromium's PC OpenXR code exposes no vibration motor to web pages, so no page can buzz there.
  - The test panel now shows the browser, the 'in' checks on each live gamepad (`IN H-` / `-V` / `--`) and a verdict line. **NO WEBXR HAPTICS IN THIS (PC) BROWSER - PLAY IN THE QUEST BROWSER** means use the headset's own browser. MOTORS FOUND means it should buzz.
  - As a last resort, a buzz also tries any plain gamepad (`navigator.getGamepads()`) with a rumble motor on that hand.
- **Pack:**
  - The pack is 40% bigger: 18% wider and 18% taller (the same depth on your back). The side slots and the swag moved out with it.
  - Exact placement: an item you let go inside stays exactly where it is and at its turn. It's only nudged by up to the 1.5 cm overlap allowance (plus the 3 mm gap). It's no longer pushed in from a wall by up to 5 cm or turned 90° automatically. If it doesn't fit there it stays in your hand: NO ROOM THERE. The green fit tint is unchanged.
  - Held items hang from your grip and swing (a damped pendulum). This covers the canteen, first-aid kit, rope, tarp, food, tackle box, meat and the swag. Tools you aim or read stay rigid: knife, flashlight, flare, scope, Polaroid, photo, guide, cigarettes. Over the open pack the swing eases off, so your hand sets the angle you place it at.
- **Saves:** v1.14.0 (and older) saves load. A v1.14.0 pack layout keeps every item's x, z, turn and side. Each item is lowered by 8.4 cm so the layout sits on the bigger pack's floor (new saves carry `pack.pk2`). No new top-level save keys.

## v1.14.0 – fishing without the stretch, drops that stay put, hand swaps, pack fit, a haptics test, job board bearings, darker overcast nights and storms

Neil's 8 points (t249). The physics block is untouched (md5 `eee6637e…`). Saves load as before; no story restart needed.

- **Fishing:**
  - Pulling the rod back under tension now moves the hook, with a fish on or snagged. The line no longer stretches out for ever. It only pays out drag while a fish is actually running away. Otherwise the line holds its length and the fish comes toward you.
  - After a haul there is 1.5 s to reel up the slack before the hook can pull out.
  - A snag pulled past the drag is dragged along the bottom toward you, and works loose after about 0.6 m (DRAGGED IT OFF THE SNAG). Reeling against a snag that won't move still snaps the line, as before.
  - No net needed: wind any fish right up to the tip (down to 0.5 m of line) and grab it by hand, any size. The 3 kg hand limit is gone, and the net still works.
- **Drops and auto-return:**
  - Letting go of the rod, the landing net, the binoculars, the rifle or a pack tool away from its holder drops it. It falls (onto a table or prop under it, or the ground) and lies there.
  - Pick it up again by grabbing it.
  - Walk about 8 m away, or leave it out of sight more than 2.5 m away for 4 s, and it goes back to its holder: the rod to the pack, the net to the belt, the binoculars to their case, the rifle to your shoulder (the Cub's holder if you're in the Cub), and a pack tool to a free belt or chest slot or into the pack.
  - Letting go at the holder still puts it straight in.
  - The supports grid no longer counts the things you carry. A held rod used to become a "table" that its own drop landed on.
- **Hand swap:** grip a held item with your free hand and it moves to that hand, on that hand's own Pose Lab grip. The first hand can then let go. This works for pack items (a switched-on flashlight stays on), the rod (on the blank, not the reel), the net and a landed fish. Each hand must have held the item for 0.3 s first, so it can't ping-pong. The binoculars and the rifle keep their two-hand holds.
- **Backpack:**
  - Items packed by hand may overlap by up to about 1.5 cm. Auto-packing still leaves its gap.
  - An item held over the open pack where it would fit takes a very subtle green tint. The tint is written into the item's own vertex colours, so there is no new shader.
- **Haptics:**
  - Every buzz now goes out on every API the controller has: the WebXR `hapticActuators[0].pulse` and the Gamepad `vibrationActuator.playEffect('dual-rumble')`. The effect dictionary is reused.
  - Settings > Controls has a **HAPTICS TEST**. It buzzes each hand on XR PULSE, RUMBLE, VA PULSE and LIVE SOURCE in turn, one a second, and announces each one. It then lists what each call returned, plus the controller profile and actuator counts.
  - **API: ALL / XR PULSE / RUMBLE** picks the path, and it is remembered.
- **Job boards:** each offer shows the destination's direction (cardinal plus true bearing) and its elevation in feet, where known. A bush site you haven't found yet shows the bearing to its search area and no elevation. Airdrops show the bearing and elevation of their X.
- **Cockpit:** the map light's knob gets the yellow interact ring and a 4.5 cm reach. The park brake's ring and grab zone grow from 5 to 6.5 cm.
- **Radio mic cord:** the jack moved from mid-air (5 cm proud of the panel) to under the lower-right corner of the info screen's bezel. It sits on a small block bracket tucked against the panel.
- **Weather:** overcast nights are very dark. Cloud cover hides the stars and moon, cuts the moonlight and sky light, and darkens the sky and the clouds. Thunderstorms, with their lightning and distance-delayed thunder, can now build out of any weather, day or night (a 9 % chance at each change).

## v1.13.1 – the 22 left-hand Pose Lab grips mirrored onto the right hand

Neil: "Can you mirror all the hand poses we just did to the right hand also". The physics block is untouched (md5 `eee6637e…`).

- **Right-hand grips:** the 22 pack items that got Neil's left-hand Pose Lab grips in v1.13.0 now use the same grips in the right hand, mirrored: the open and closed tackle box, the fillets, the knife, the venison, the scope, the field guide (closed and open), the photo, the polaroid, the swag, the pack, the torch, the canteen, the first aid kit, the jerky, the beans, the chocolate bar, the cigarettes, the flare, the rope and the tarp.
  - They are mirrored the way the Pose Lab's MIRROR TO button does it, and the same way as the fishing rod's grips: the item's sideways offset and the y / z parts of its rotation are flipped, and every finger joint is the same.
  - The left hand is unchanged, and each hand only ever uses its own grip.
  - The Pose Lab's defaults are refreshed from the game, so the Lab draws each right-hand grip exactly as the game does.
- **Smoother frames:** the finger pose for a Pose Lab grip no longer makes a little garbage every frame when the browser doesn't inline the call. The numbers are the same.

## v1.13.0 – a large build: the mic jack, the map light by the flap handle, a dimmer, a bigger mouth zone, the hose on the Cub, more music, call-outs all over the map, sitting townsfolk

Neil: "1. Move the cub radio mic coil attachment to the aircraft be under the dash, not floating. 2. Move the map light up next to the flap handel shining at the player lap (like the torch beam). 3. The cub panel light knob, make it incrementle as opposed to off, low, high. 4. The interaction area for eating and drinking is quite small. Improve the sounds as well if you can. 5. Have the fuel hose physics interact with the cub (wing/wheel etc). 6. Like the music, can we have a few different tracks that play. 7. Make the SAR and Medivac procedurally generatted over the whole map." and "Can you create a sitting animation for the townsfolk". The physics block is untouched (md5 `eee6637e…`).

- **Radio mic cord:** the coiled cord now plugs into a jack on a small L bracket screwed under the dash, instead of ending in mid-air. The cord physics are unchanged.
- **Map light:** the lamp is now up by the flap handle, and its shade points down at your lap. It throws a warm spot cone, like the torch beam, so the map, the kneeboard and the papers on your lap are lit. It uses the cockpit's spot light when the landing light and the torch are off; otherwise it falls back to the old point light. No new lights or shader programs.
- **Panel light dimmer:** the PANEL LT knob is now a smooth dimmer instead of OFF / DIM / BRIGHT.
  - Twisting from OFF gives a click and a buzz, then a light tick every 10 %, with a stop at each end.
  - A quick squeeze switches it off, or back to where it was.
  - The gauges, the glow and the battery draw follow the level. K steps through OFF / 25 / 50 / 75 / 100 %.
- **Eating and drinking:** the mouth zone is now an egg shape round your mouth and chin. It reaches about 20 cm in front and out to the cheeks, but not your chest, collar or forehead. It covers the pack items, the canteen, venison and fillets. Each food has its own synthesised sounds, with no new files:
  - the canteen: gulps;
  - jerky: a tear, then chewing;
  - chocolate: a wrapper, a bite, then chewing;
  - beans: a spoon in the tin;
  - meat: a bite, then chewing.
- **Fuel hose and the Cub:** the hose now lies against, over and round the fuselage, the struts, the gear legs, the tyres, the tail wheel and the tail feathers, as well as the wing. The tyres follow the gear and the tundra or float option.
  - The colliders are simple shapes: 12 fuselage sections, 11 capsules, 2 tyre cylinders and 2 tail boxes, culled by one bounding box.
  - The full check runs on every other solver pass (the last pass included); the wing alone runs on the passes between. It only runs on foot near a fuel drum, with no per-frame garbage.
- **Music:** four tracks in the same procedural style now take turns in shuffled order: HOME VALLEY (the original), HIGH COUNTRY, LONG SHADOWS and RIVER BEND. A track changes after 16–24 chords, at the end of a chord (every 2–4 minutes). Settings > AUDIO > Music still sets the volume, and OFF still stops it.
- **Call-outs all over the map:**
  - Medevac: about two in five are at a meadow out in the bush instead of an airstrip. A meadow is 2.5–13 km from the Dry Fork clinic, with 160 m of flat, dry, landable ground (end slope under 5 %, cross slope under 7 %, no water within 15 m, clear approaches out to 400 m). It is marked by four orange panels and a windsock, and trees are cleared while the call is live. It is named like "MEADOW SW OF HOME STRIP" and pays a little more.
  - SAR: about two in three are a procedurally placed party, 2–12 km from Home, with pay scaled by distance. A party is either hikers on dry, flat ground or a canoe party on a river or lake bank, never on a cliff or in a lake.
  - Story calls stay where they were, and saves with the old fixed call-outs load as before.
- **Sitting townsfolk:** the townsfolk now have authored sitting animations, with gentle breathing and a seated wave. The 62-bone pack has no sit clip, so they are posed in the page with leg and arm IK.
  - The medevac patient in the Cub's rear seat is now the animated figure, with a blanket over the knees and the rear belt across the lap.
  - A casualty waiting at a site sits up on the stretcher.
  - There are bench sitters by the boards at Dry Fork and the Lodge, who wave as you walk past.
  - They use the shared material and the prewarmed skinned program. Every clip (idle, walk, wave and the sitting ones) is baked to a pose table at load (30 frames a second) and played back by a small player that blends between frames and cross-fades between clips without making garbage, still throttled with distance.
- **Townsfolk models:** the standing townsfolk are now the skinned Farmer, Worker and Casual Character from Quaternius's Ultimate Modular Men Pack (CC0 1.0, credited in `models/CREDITS.md`), recoloured to the game's 1950s work clothes, with idle, walk and wave clips. They load from `assets/npc/folk.bin` (about 650 KB); if it fails to load, the old box townsfolk are kept.
- **Left-hand grips:** 22 pack items now have a proper left-hand grip in the game and in the Pose Lab, mirrored to match the right hand instead of reusing it: the open and closed tackle box, the fillets, the knife, the venison, the scope, the field guide (closed and open), the photo, the polaroid, the swag, the pack, the torch, the canteen, the first aid kit, the jerky, the beans, the chocolate bar, the cigarettes, the flare, the rope and the tarp. The Pose Lab's defaults and item meshes are refreshed from the game (anchors unchanged: primeL 0.00272, flapR 0.175).
- **Smoother frames:**
  - The cloud cards are compiled for every panel-glow / spot light combination behind the loading screen, so switching on the map light or landing light no longer compiles shaders mid-flight (6 more programs at load, none after).
  - The wing's surface lookup no longer allocates, which removes about 5 KB a frame of garbage while the fuel hose lies on a wing.
  - The townsfolk, the bench sitters, the casualty and the Cub's patient make no per-frame garbage: three's animation mixer (about 120 bytes per update per figure) is replaced by the baked player, and each figure's timers live in a typed array. The medevac condition check and the EMERGENCY sign check no longer build arrays or strings every frame.

## v1.12.0 – one large build: new story in VR, things rest on tables, the Cub's rifle in reach, a swag camp, sound sliders, positional sound, switch sounds, a title screen, input, clouds + rifle

- **New story / load without leaving VR:** in a headset, the menu's NEW STORY, NEW FREE PLAY and LOAD used to reload the page, which ended the VR session. They now reset the game in place: your hands let go, every system starts fresh (or loads the save), you stand at the start and the view recentres. On desktop it still reloads.
- **Things rest on what they land on:** a dropped or thrown item, the pack, cargo and the rifle now come to rest on the cabin tables, stumps, shop counters, the Cub's floor, wings and cargo bay (the CUBC) as well as the ground.
  - A thing in the Cub rides along when it moves; one lying on a wing slides off once the Cub passes about 1.5 m/s.
  - Anything that ends up under the ground, falls for more than 6 s or leaves the world comes back at your feet.
  - One grid of the static meshes is built once (about 13 ms); a landing costs one short ray, and a resting thing only re-checks after it moves 8 cm. No per-frame garbage.
- **Lean into the Cub:** with a door open you can lean further into the cockpit (head and arm allowance extended by 20 cm), and the rifle in the floor holder takes a hand up to about 25 cm off it.
- **Pack over the LEFT shoulder:** reaching back over your left shoulder anywhere in a wider zone (behind and above the shoulder) takes the pack; with the rifle slung, the right side of your back stays the rifle's.
- **Darker nights:** the night sky light and the moon are 30 % dimmer, so torches, lanterns and the map light matter.
- **The swag (bedroll):** strapped under the bottom of the pack (4.5 lb).
  - VR: grip it under the worn pack, then trigger rolls it out on the ground in front of you (needs a flat, dry bit). A hand on it + trigger sleeps in it when you're tired: REST comes back and the night skips to dawn like the cabin cot, then the game saves ("SAVED AT YOUR CAMP"). Grip it to roll it back up; let it go at the pack's bottom to strap it back on.
  - Desktop: Shift+I unrolls it, sleeps (when tired) or rolls it up.
  - The camp is saved.
- **CC0 models:** the swag is Kenney's "Survival Kit" bedroll (packed and rolled out); the flashlight and the first aid kit are Quaternius models (from Poly Pizza). All are CC0, baked into the pack-item batches with vertex colours (no new draws, textures or programs), scaled to the old items' sizes so every grip, the torch beam and the Pose Lab holds are unchanged. Sources and licences: models/CREDITS.md.
- **Volume sliders:** Settings > AUDIO now has **Engine**, **Cockpit wind** and **Footsteps** next to Master, Ambient, Effects and Music, each 0–100 % and saved. The in-cabin slipstream has its own bus now, so the engine slider no longer turns the wind down with it.
- **Directional sound:** panners are HRTF on a PC (and PCVR) and equal-power on a standalone headset (cheaper). The river and lake water comes from the nearest shore, the rifle shot from its muzzle, the Cub's door from the door, and the home cabin's stove crackles from the stove. The engine heard on foot, birds and animals were already positional.
- **A sound for each cockpit control:** master (a heavy toggle), the mag key (detents), fuel valve (a thunk and fuel moving), primer (plunger), carb heat and mixture (cable knobs), panel lights (rheostat tick), landing light (a snap toggle) and the starter (solenoid clunk). All synthesised, no new files.
- **Title screen:** before play the page shows BUSH PILOT over slow cinematic shots of the Cub where it stands (an orbit, a low dolly to the prop, a crane, a wide pan; slow fades), with CONTINUE (when there is a save), NEW STORY (asks before replacing a save), SETTINGS and ENTER VR. It is on the flat page only, so the headset never shows it and there is no forced motion in VR. ENTER VR (it lights up once the browser confirms VR) goes straight into your game. In the headset the wrist MENU's NEW STORY and LOAD now work without leaving VR (see above). Keys don't move you while it's up. ?notitle skips it.
- **Haptics on Quest 3:**
  - Every buzz now has a floor of 14 ms and 10 % strength. The Quest 3's motor dropped anything shorter or weaker, which is why most small ticks (the 6–10 ms crank, detent and UI ticks) were never felt.
  - When a controller has no WebXR actuator, the buzz goes through the standard Gamepad vibration actuator instead (for example over Link).
  - An actuator that throws is counted and skipped, never fatal.
  - Settings > Haptics says "NO MOTOR FOUND" if neither actuator exists. If you once cycled Haptics to OFF, it stays saved as OFF: cycle it back on there.
- **New ticks:**
  - A light tick when a hand comes onto something it can take: a cockpit control (its ring moves to it), a full belt or chest slot, an item in the open pack, or something on the ground (a pack item, the pack, the rifle, the map, cargo, a story item).
  - A grab that took something without buzzing now gets a grab tick, and the same goes for a let-go.
  - Getting hurt buzzes both hands, harder the more it hurts.
  - Reach ticks are rate-limited, and the throttle detents are unchanged.
- **Analog crouch:** pull the right stick down and you crouch as far as you pull it, from a small deadzone to full depth near the bottom, at the old crouch speed. Push up to hop, as before. A mostly sideways push (turning) never crouches, and desktop C is still a full crouch.
- **Hold-B grab ray (VR, on foot):** hold B with an empty right hand for a 3 m beam. When it points at something you could pick up, the tip lights green; squeeze grip and it comes to your hand.
  - A short tap of B does what B did before.
  - With the rifle in that hand, B works the lever at once, as before.
- **B / Y audit:** only two places in the code read these buttons.
  - Right B: in the cockpit, the restart hint. On foot: the rifle lever on the rifle hand, otherwise a tap gives the restart hint and a hold gives the ray.
  - Left Y: in the cockpit, climb out. On foot: the rifle lever on the rifle hand (left-handed), otherwise climb in.
  - A / X recentre, and load the round in that hand.
  - The help text no longer says B resets the flight (that moved to the wrist menu).
- **Distant clouds no longer z-fight (VR Dev 3):** past about 1.45–1.55 km each cloud's puffs are drawn in painter's order through the depth test (in the vertex shader: no CPU work, no extra draws). Flicker at 2–4 km dropped from about 2,500 to about 100 changed pixels a frame; the rain fronts' dark bases get the same fix.
- **Rifle (VR Dev 3):**
  - Shouldering: the stock zone is exact inside 4.5 cm and its outer ramp is 11 cm (was 8), so the stock settles in reliably.
  - Roll damping: while shouldered or raised in two hands, roll about the aim line is filtered (exact once your hand is still).
  - Button-only actions: B / Y on the rifle hand works the lever; take a round from the belt pouch and press A / X with it within 25 cm of the gate to load. Grabbing the lever loop, the down-flick and touching a round to the gate no longer do anything (they misfired).
- **Pose Lab:** every item you can hold now has its own left and right grip in the Lab, including all pack items (by category), the open tackle box and field guide, the pack itself and the swag. Codes saved in the Lab are taken by the game. See posetool/.
- No physics change (md5 unchanged), no new shader programs after warm-up, no per-frame garbage.

## v1.11.18 – night lighting: signs and papers need light, a cockpit map light, lanterns at home, a creased map

- **Signs and papers take the scene's light.** Signs, boards, shop tags, the field guide and tackle card, and the cockpit papers (checklist card, kneeboard, map) no longer glow in the dark. In daylight they look exactly as before. At night you can only read one when something lights it: your torch, the landing light, a lantern, the panel glow or the map light.
- **Cockpit map light:** a small warm lamp on the left wall by your shoulder, shining on your lap.
  - VR: grip its knob and twist to dim it (a tick every quarter turn). A quick squeeze with no twist switches it off, or back on at the last level.
  - Desktop: Shift+K steps it through OFF / 25 / 50 / 100 %.
  - It needs the master switch, draws up to 0.3 A from the battery, dims with the bus, and is saved with your game.
- **Lanterns at home:** five on posts (both sides of the cabin door, the path, the HOME STRIP board and the tie-down pad). Their glass glows from dusk, and the nearest one really lights the ground and the boards around it.
- **The map** has soft fold creases and sags a little when you hold it: the far side droops away from your hand, less when you hold it with both hands.
- No new lights, no new shader programs, and no per-frame garbage.

## v1.11.17 – backpack rework: free placement inside, side slots for the rod and rifle (VR Dev 3)

- **Free placement inside the open pack:** an item you let go inside the bag stays exactly where you put it, at the angle you held it. Tilted more than 45° it lies on its side. If it pokes through a wall it gets pushed back in, and if it clips another item it gets nudged up to 5 cm clear. When there is no room it stays in your hand with a buzz and NO ROOM THERE; move it somewhere free or take it back out of the opening.
- **Honest capacity:** the old litre limit is gone. The bag's real inner space (a 16.5 L box) decides what fits. Opening the pack says how much the items take up and how full the bag is (for example "6 ITEMS (4.2 L, THE BAG 38 % FULL)").
- When nobody places an item (auto-stow, the supply crate, older saves), it is packed into the lowest free spot, upright where it fits.
- **Side slots, which ride with the pack (worn, held or on the ground):**
  - **Right side:** the fishing rod, telescoped down to 0.45 m. Grip it there to take it out at full length; let it go anywhere and it snaps back in.
  - **Left side:** the rifle, strapped upright with the muzzle up. Let it go near the strap to strap it, and grip it there to take it. The over-the-shoulder sling still works as before.
- Things the cabin or Polaroid module takes when you let go (for example a print pinned in the cabin) still go there first. Prints let go inside the pack go in like any other item.
- Saves keep each item's place in the pack and whether the rifle is strapped to it. Older saves load and are packed automatically.
- No new draw programs and no per-frame garbage.

## v1.11.16 – hunting knife field dressing and a 4x rifle scope (VR Dev 2); binocular and zoom view fixes

- **Field dressing:** carry a knife and a deer with no job can be dressed where it lies: 4 strokes give 4 venison cuts on the grass. A hunting job still takes the carcass and leaves 1 cut for you.
  - Venison: +35 food at the mouth, $10 a cut at Cutler (80 % at Dry Fork); 2 lb / 1 L per cut.
  - A landed fish let go low over dry ground with a knife on you lies on the grass. 3 strokes fillet it: 1 pair per ~0.8 kg, at most 4. Fillets: +25 food, $6 a pair at Cutler (80 % at Dry Fork).
- **Rifle scope ($120, Dry Fork hardware counter):** grab the one on the cradle (desktop: L at the counter buys and fits it). It mounts on the left of the receiver. With your eye 5–13 cm behind the eyepiece you get a 4x view in that eye, zeroed at 100 m.
- **Binoculars:** the black mask is now opaque everywhere and covers your whole field of view (no see-through edges or stencil artifacts). The 7x picture has 4x anti-aliasing, and smoke and signal puffs show at their real size in the zoomed view (they were about 5x too big).
- **Zoom views cost less:** the binocular and scope passes no longer re-walk the scene graph, skip your own body and kit, and sort without making garbage. Each uniform now gets its own setter for its value type. Per pass, garbage went from 14.1 KB to 3.2 KB for the binoculars and from 16.1 KB to 3.2 KB for the scope; three's own render-list push (~1.4 KB) is the main part left. The scope view is 320 px.
- **Desktop L:** L stays the field guide's key, except at a store counter (buy the scope) or with a fish landed (fillet it), where it is the hunt's.
- Turning shadows on now also prepares the hidden point sprites (the stars, gun smoke and puffs), so dusk or your next shot no longer compiles a shader.
- (v1.11.15 also made the rudder pedals and the door animation garbage-free.)

## v1.11.15 – tackle box and the bush pilot's field guide (VR Dev 2)

- **Tackle box:** a tackle box comes with your first lure. It goes in your pack, or at your feet if the pack is full, and older saves that own lures get one when they load. It shows what you actually own (lures, line, bobber, split shot), with the shop's names and prices.
  - Hold it and pull the trigger to open it in your hand: five lure trays in front, spools, bobbers and split shot behind, and a card in the lid.
  - With your free hand, squeeze in a tray to take a lure, then touch it to the rod tip, line or lure to tie it on (the rod must be idle). Or dip the dangling lure into a tray.
  - Squeeze a spool, bobber or split shot to rig it. This is the same setting as the Settings menu rows, which still work.
  - Let go of an open box to set it down open, on the ground or the cabin table; squeeze its rim to pick it up. Let go of it in the pack opening to pack it.
- **Field guide:** a 12-chapter handbook in your starter kit, with a second copy on the cabin table. It covers the hangar note, flying the Cub, checklists, jobs and cargo, weight and balance, pack/rig/belt, fishing and tackle, hunting, food/water/rest, crashes and the flare, and battery and weather.
  - Hold it and pull the trigger to open it facing you. The trigger again turns to the next spread, and it closes after the last one.
  - Your other hand's trigger on the right or left page turns forward or back.
- **Desktop (on foot):** L opens or puts away the guide (or takes the cabin copy within 2.5 m), and , / . turn its pages. \ shows the open tackle box, and \ again ties on the next lure you own.
- **Cost:** no per-frame garbage, and the pages are redrawn only when you open or turn them. Draws: +2 with the box or book open in VR, +4 mid-turn, +0 set down or far away. No new programs after loading. The load warm-up now also compiles the shadow depth variants, so turning shadows on later stays flat. The physics checksum is unchanged.
- **Garbage fixes:** the cockpit latch drawing no longer makes about 60 B of garbage every frame (it rebuilt its key list and a lookup name for each window and door every frame). Holding the checklist card no longer makes a new string every frame.

## v1.11.14 – doors fixed (Neil), lean in through an open door, and the papers' home spots show where they go

- **The pilot door is back to how it was in v1.11.10.** On foot it's open, with the lower half out at 1.35 rad and the window up under the wing; it shuts when you sit in. v1.11.11's fold-right-down version clipped through the wing struts.
- **Rear right side: a passenger door and a new baggage door, with one pillar between them.**
  - The passenger door is beside the rear seat, from the B-pillar back to a single vertical pillar at the seat back. It's a lower half that hinges down and a window that hinges up.
  - The baggage door is behind that pillar, beside the baggage bay. It's a tall door that runs from just under the wing down to the bay floor, hinged on its aft edge, and swings out.
  - Nothing crosses either opening any more: the rear-window posts, the sill, the diagonal and the wood stringers on that side are gone, so each opening is clear from top to bottom.
  - The cabin's flat sides now run back to the baggage bulkhead, and the rear fuselage taper starts there.
- **Opening and closing:** on foot, one squeeze at a door opens or shuts it. That's the passenger door's handle or its window's lower edge, or the baggage door's handle at its front edge. Sitting in shuts both rear doors.
- **Cargo** goes in through any open opening, the baggage door included.
- **Lean in:** with a door open, your head can go into the cabin through that opening, up to about 27 cm past the skin, so you can look inside or reach for cargo. Your body stays outside, so you still can't walk through the fuselage. While you're leaning in, your head stays within that opening, and a shut door or the pillar keeps it out.
- **Papers going home:** while you hold the checklist card, the clipboard or the map near its home spot, a ghost outline of it shows there. Once it's close enough to snap home, the ghost and the yellow ring turn bright green and you feel one tick in that hand. Let go and it snaps home.
- **Cost:** no per-frame garbage in the new code, no new shader programs (the ghost reuses the ring's material type), and the physics checksum is unchanged.

## v1.11.13 – a Polaroid camera and a cozy home cabin (VR Dev 2)

- **The home cabin has an inside now:** the cabin by the strip is a log cabin you can walk into. The door in the east wall faces the road and stands open, and the west window looks out at the strip, the Cub and the mountain. The walls are solid, so you go in through the door.
  - Inside: a wood stove with a kettle and wood pile, a bunk, table and bench under the window with a lamp, mug and logbook, rugs, a bookcase, a wall map, a calendar, a corkboard, trophies and coat pegs.
  - The stove's fire flickers, and while you're inside it lights the room warmly, stronger at night. The light never leaks outside.
  - The survival cot (your sleep spot) moves inside to the bunk corner.
- **Polaroid camera ($35):** it sits on a stump by the supply crate. In VR, grip it to buy; on desktop, press P near it.
  - Hold it in either hand and pull the trigger to take a picture through the lens (at night with a flash). The print slides out of the front slot; take it with your other hand. It develops from grey-green to the picture over about 7 seconds.
  - Pin prints on the cabin's corkboard: let go of one near the board and it snaps on with a coloured pin. Squeeze a pinned print to take it back down.
  - On desktop, P takes a picture from your eyes (the print goes into your pack), and P at the corkboard pins your newest print.
  - Up to 24 pictures are kept. Past that, a new photo replaces the oldest unpinned print. Pictures and where they're pinned are saved; older saves load with an empty album.
- **Cost:** 1 extra draw outside (the cabin shell), 2–4 inside the cabin, no new lights or shadow casters, no new shader programs when you take a picture, no garbage per frame, and the physics checksum is unchanged.

## v1.11.12 – recorded sounds (a CC0 sound pack), with a switch back to the classic sounds

- **Recorded sounds:** 52 sounds (119 short Ogg Opus files, about 457 KB in `sfx/`) now play over the synthesized Web Audio ones.
  - **Loops:** the engine (4 recorded loops crossfaded and pitched by rpm, heard from the cowl), cockpit wind by airspeed, rain, rivers, crickets at night, a daytime bird bed and the fishing reel while you crank.
  - **One-shots:** switches, latches, doors, cargo by material, the rifle, splashes, eating, axe, straps, cash, the radio, thunder and crash damage. Footsteps on foot change with the ground: grass, gravel in town, wood, snow and water.
  - The volume sliders, windows, weather, towns and time of day still drive every sound. Anything without a recording stays synthesized.
- **Sound: RECORDED / CLASSIC:** a new row in Settings > AUDIO switches between the recordings and the original synthesized sounds, live and saved. It's handy for an A/B, especially the engine, which is pitched from race-car loops.
- **Loading:** the files load quietly in the background 2 s after start, from the game's own `sfx/` folder and nowhere else. Until they've loaded, or if a file fails, the classic sound plays. `?nosfx` (or safe mode) turns the pack off.
- **Credits:** every sound is CC0 (public domain) or made for the game. Sources and authors (Kenney, OpenGameArt contributors) are listed in `sfx/CREDITS.md`, and the CC0 legal text is in `sfx/LICENSES`.
- **Cost:** no garbage per frame, no new shader programs, and the physics checksum is unchanged. Each sound event creates a few Web Audio nodes, like before.

## v1.11.11 – the right-side doors work like a real Super Cub's

- **Two openings, one B-pillar:** the right side now has two openings: the main door by the seats, and the rear door behind it back to the baggage bay. Only a narrow vertical B-pillar (8 cm) separates them. The rear window and the rear door are now the full width of the rear opening, so the old strip of skin between the window and the door post is gone.
- **The lower halves fold right down:** both lower doors swing about 163° on their bottom hinge and hang down against the fuselage side (they used to stop about 77° out). The upper windows still swing up under the wing.
- **One squeeze each:** on foot, squeeze once at either half of an opening (the lower door's top edge or the window's lower edge) and that whole opening opens: door down, window up. Squeeze again to shut both halves. The main door opens by itself as you climb out, and sitting in shuts both openings.
- **Cargo through either opening:** a held piece goes into the cabin through whichever opening is open. A shut door or the B-pillar stops it, just like the fabric (if you let go there, it drops outside). Walking into the Cub is blocked the same way with the doors open or shut.
- **Cost:** no garbage per frame, no new shader programs, and the physics checksum is unchanged.

## v1.11.10 – fishing: the line hangs from the rod tip, the hook sits in the fish's jaw, one continuous rod tip

- **The line hangs from the tip:** under water the line no longer lies flat on the surface and then drops straight down to the lure. It runs from the rod tip down into the water to the lure along the line between them, and a wet line slowly sinks toward that line.
- **The lure sinks on its line:** with the bail closed, a sinking lure (spoon, spinner, plastic, bait) now sinks on an arc in toward under the rod tip, at its own sink rate, and doesn't creep out on extra line. With the bail open it still angles in toward the tip as it sinks and pulls some line off the spool. Reeling and rising tension bring it in toward under the tip as before. Flies and bobbers behave as before.
- **The hook is in the fish's jaw:** a hooked fish now hangs from its snout, which stays on the lure for the whole fight. A running fish swims nose-first where it's going. As it tires, or when the line comes tight, its head turns toward you, and a played-out fish comes in head-first. Before, the hook sat behind its head and a tired fish came in tail-first.
- **One continuous rod tip:** under a heavy bend the line inside the guides was drawn as straight chords between the far-apart tip guides, which looked like a second tip splitting off the blank. It now follows the bent blank through every guide and leaves from the tip ring.
- **Cost:** no garbage per frame, no new shader programs, and the physics checksum is unchanged.

## v1.11.9 – heavy cargo feels heavy, papers stay where you put them (VR Dev 3)

- **Heavy cargo feels heavy:** carried pieces (one hand, or each hand of a two-hand piece) now lag and sag more the heavier they are.
  - A piece starts a little below your hand and comes up slowly, over 0.3 to 1 s depending on its weight. You get a thump in the controller on pickup, stronger for heavier pieces.
  - A pack or pack item you let go of flies off slower when it's heavy.
  - The rifle and empty hands feel exactly as before, so the shouldered zero and the Pose Lab holds don't move. With Item weight OFF everything behaves as it used to.
  - This only changes what's drawn: every grab, drop, load and stack still uses the controller's real pose.
- **Papers stay where you put them:** the checklist card, the kneeboard and the paper map stay where you let go of them in or near the cockpit, and they ride with the Cub.
  - While one is away from home, a small yellow ring marks its home spot. Let it go within 12 cm of the ring and it snaps back home.
  - Let go well outside the cockpit and you get the old behaviour: the card and kneeboard go home, and the map clips in the plane (or drops to the ground on foot).
  - Where they are is saved with the game. Older saves load with everything at home.
- **Cost:** no garbage per frame, no new shader programs (the rings reuse the map margin's material), and the physics checksum is unchanged.

## v1.11.8 – battery and voltmeter, OAT gauge, thunderstorms, fog and cloud flying, carb ice (VR Dev 3)

- **Battery and voltmeter:** the Cub now has a 25 Ah battery, and a voltmeter on the panel reads the bus while the master is on.
  - The master, radio, panel lights and landing light all draw from it. Electrical time runs 10× fast, so a master left on flattens the battery in about 1.5 hours of play.
  - The alternator charges from 1000 rpm and holds 14.2 V. Parked with the engine off within 30 m of the hangar or a fuel pump, ground power charges it.
  - A weak battery cranks slowly. Below 7.8 V while cranking the engine won't turn over at all, below 11 V the radio goes dead, and the lights dim as the volts sag.
  - The landing light and the panel glow now need the master on and a live battery.
  - A new game (and the story start) begins with a healthy battery (92 %). The charge and any carb ice are saved with the game.
- **OAT gauge:** an outside-air thermometer on the panel. It reads about 13 °C at sea level, swings with the time of day, drops 6.5 °C per km of height and drops in rain, mist and storms. The bulb takes about 12 s to settle.
- **Thunderstorms:** a new weather state (+TSRA, low cloud base around 330 m, heavy rain). It can grow out of an overcast or drizzle; `?wx=storm` forces one.
  - Lightning strikes every 5–23 s up to 7 km away, with a flash, a visible bolt below the cloud deck and thunder that arrives at the speed of sound.
  - Fog banks can also roll in after dark now (they used to come only at dawn).
- **Flying in cloud (IMC):** inside a cloud, under a front's dark base or in the storm deck, the view closes to a few metres of grey. The sky, sun, moon and stars fade out.
- **Bumps:** storms, cloud and fronts shake the Cub (up to ±1.1 m/s vertical, small rolls and pitches). The bumps average out to nothing over time, and there's no wind.
- **Carb ice:** in cool, damp air (about −4 to 18 °C with high humidity, worst at low power) ice builds in the carburettor.
  - The engine loses power (an iced Cub at full throttle makes about 900 rpm less), runs rough and pops, and the wrist says so.
  - Carb heat HOT (pull the knob, or H) clears it in about 22 s; then push it back in (COLD) for full power.
  - Carb ice and bumps go through the control-input wrapper, outside the physics block. The physics checksum is unchanged.
- **Old saves:** saves from before v1.11.8 (6 weather entries) still load; the new storm channel starts at zero.
- **Less garbage in the base game:** the weather tick and the fire tick no longer build iterators every frame (weather 682 → 334 bytes per frame, fire 87 → 23), and the crash flare no longer allocates while it burns.
- **Cost:** 3 more draw calls in the cockpit (the two gauges and their needles) plus the bolt while it shows. No garbage per frame, no new lights or shadow casters, and every new shader is compiled at load.

## v1.11.7 – airdrop bundles show where they are going

- **Bundle labels:** airdrop bundles now carry the drop site's name on their shipping label, for example DEEP WOODS. Search-and-rescue supply bundles carry the search area's name. Before, both showed the strip they were loaded at. Other cargo is unchanged and still shows its destination strip.
- **Cost:** drawn once, when the job is accepted. Nothing changes per frame.

## v1.11.6 – crashes you can survive, visible damage, a flare and waking up (VR Dev 3)

- **Two kinds of crash:** an impact of about 15 g or more (roughly 16 m/s, 32 kt, into the ground) is fatal. Anything softer is a minor crash: you are hurt (4–50 % health) but alive. Health is one shared value with the survival stats, and it is the only way you can die.
- **After a minor crash:** a flare gun sits on the glare shield. In VR, grip it and pull the trigger; on the desktop, press **G**.
  - A rancher sees the flare, and 3 hours later a flatbed brings you and the Cub home. You pay the recovery bill plus $35 for the flare.
  - **You can climb out of the wreck (v1.11.6):** Y in VR, F on the desktop, as always. Walk around, wait, or fire the flare. A flare from your pack works anywhere; desktop G works within 6 m of the Cub. Y / F climbs back in.
- **After a fatal crash:** the screen fades and you wake 14 hours later on the cot in Walt's hangar, at 25 % health. The salvage crew and the clinic ($900) go on the account, and the story notes it.
- **Damage you can see and hear:** gear, belly, wings, cowl, prop and windscreen show their damage on the Cub, and the prop bends. A hangar repair clears it all. Knocks and hard landings make a crunch scaled to the impact.
- **Restart moved to the menu:** B no longer restarts the flight. Use MENU > RESUME > RESTART FLIGHT and press it twice to confirm. On the desktop, press R twice within 4 s. A crash no longer resets the flight by itself after 2.5 s.
- **Cost:** no garbage per frame, the new damage, flare and fade meshes are compiled at load, and the physics checksum is unchanged.
- **Tests:** t_crash 35/0 (new: climb out after a minor crash, walk, climb back in; desktop flare on G). t55 now reads the crash bill from the pending recovery bill, since the module charges it when you are recovered. Also fixed: the rifle-shouldered obstacle check no longer allocates (the bodyTick garbage test is 0 B/frame in every state).

## v1.11.5 – survival: food, water, rest and usable items (VR Dev 2)

- **Food, water and rest:** water falls about 3.6 % an hour, food about 3.6 % an hour and you get tired faster at night. All of it runs on the game clock. Starting full at 08:00, nothing is critical within a day. When you are hungry, thirsty or exhausted, you heal more slowly. With no food or water left your health sinks to 10 % but never kills you. You get a message when you are thirsty or tired. Tiredness above 70 % closes a vignette in, and when you are exhausted you get heavy blinks.
- **Wrist gauges:** a small FOOD / WATER / REST / HEALTH plate under the watch's MENU button. It only shows while the watch faces you, and it flashes when a value is critical.
- **Eating, drinking and smoking:**
  - Raise the canteen to your mouth to drink. Dip it under a lake or river to refill it; its level is saved.
  - Raise jerky, a tin of beans or a chocolate bar to eat it.
  - Raise the cigarettes to your mouth to light one: a lighter flick, about 10 s of smoke, and less tiredness.
- **Items you trigger:** a first aid kit heals over 5 s. A flashlight turns on and off, using the game's one spotlight, so it adds no new light. A tarp lets you rest anywhere. A signal flare is for after a crash: until the crash module ships it only says so and stays in your hand.
- **Sleep:** grip the blanket on the new camp cot by the home cabin. At night you sleep until about 06:00: the screen fades out, the clock moves on, and it fades back in.
- **Supply crate** by the home cabin: beans $3, chocolate $2, jerky $4, cigarettes $6, first aid kit $25 and flare $15. Grip an item with a free hand to buy it into that hand.
- **Saves:** older saves load with water at 80 %, a fresh rest and a full canteen.
- **Cost:** no garbage per frame, no shader compiles in flight (the gauges, cot, crate and items are warmed at load, and with shadows on as well), at most one extra draw call, and the physics checksum is unchanged.

## v1.11.4 – Neil's second left-hand rod grip

- **Rod grip:** the fishing rod in your left hand now sits exactly as in Neil's second Pose Lab code. The rod is 10 mm lower and 27 mm further forward in the fist, and it is tilted 27.6° forward. The finger joints are his: middle and ring fingers wrapped further round the cork, the index finger's tip relaxed. A rod in the right hand uses the mirror of the same grip. The crank stays on the side away from the rod hand, with its knob facing out.
- **Cost:** pose data only. No garbage per frame, no new shader programs, and the physics checksum is unchanged.

## v1.11.3 – the rear door opens with its window, the Cub is solid, rudder pedals

- **Rear door with one squeeze:** on foot, squeeze once at the cargo door handle, or at the rear window above it, and the whole rear opening opens. The cargo door folds down and the right rear window, now hinged, swings up under the wing with it. Squeeze again to shut both. When you climb into the seat, the rear door and window swing shut by themselves. In the seat, key 5 still works both.
- **The Cub is solid on foot:** you can no longer walk through the fuselage, tail, wings, struts or the prop. You slide along them instead. It costs nothing when you are more than 8 m from the Cub.
- **Cargo goes in through a door:** a hand holding cargo, or anything else, that pushes in through the fabric is blocked. If you let go there, the item falls outside the Cub with a message. Load through the open main door, or through the rear door once it is open.
- **Rudder pedals:** two pedals on a torque tube on the cabin floor, where your seated feet rest. They follow the rudder (one in, one out) and tilt with the brakes.
- **Cost:** no garbage per frame, no new shader programs, and the physics checksum is unchanged.

## v1.11.2 – quick fixes: stow spots clear of your legs, a clamshell pack, a held-item tag, a cast that leaves, subtle throttle detents

- **Stow spots clear of the IK body:** the clipboard now lies flat on top of your left thigh, with its clip toward the knee. It used to sit inside the leg. The things you carry on your body are hung off the pelvis, so they follow your hips and stay out of your legs standing, walking and crouching: the knife sheath sits flat on your right side, the canteen pouch behind your left hip, the cartridge pouch front right and the binocular holster on your left side. The cockpit radio mic was already about 15 cm clear of your legs and has not moved.
- **The backpack opens like a clamshell:** the panel against your back swings open from its bottom edge, and you reach in through that side. The top stays closed. In your hand it hangs from its handle with the open side turned toward you. Set down, it lies on its front with the open side up.
- **The pack puts itself back on** if you walk off and leave it on the ground: about 3.5 m away it is back on your back, with a message. Things you dropped beside it stay where they are.
- **Smaller over-the-shoulder grab:** to take the pack off your back you now have to reach right to its top edge, behind your shoulder (within about 15 cm). Before, a hand anywhere near your ear could take it.
- **A tag naming what you hold (VR):** when you pick something up, a small card in the shop-tag style shows its name just above that hand for about 2.5 seconds, then shrinks away. It is one draw, it is only redrawn when the name changes, and it adds no new shader.
- **No W&B card on the cockpit wall:** it is on the clipboard now.
- **Casting in VR:** letting go of the trigger now casts reliably instead of dropping the lure under the tip.
  - Let go a little early, as the forward flick starts, and the line slips at the flick's peak.
  - Let go late, up to about 0.9 s after the flick, and the flick still counts.
  - A back-cast no longer counts as the flick.
  - A natural overhead or sidearm flick lands about 10–25 m out; a gentle one lands closer.
  - Squeezing the trigger again by reflex just after the cast no longer stops the line.
- **Throttle detents:** a very small tick at every 10 % while you hold the throttle, set just above the engine rumble so you can feel it. There is a little hysteresis, so it does not chatter when you hold it on a detent. The firm stops at idle and full are unchanged.
- **Cost:** no garbage per frame, no new shader programs, and the physics checksum is unchanged.

## v1.11.1 – chest-rig pockets and belt slots: grab things off your body and snap them back

- **Four fixed slots on your body:** two small chest-rig pockets (left and right, for small things: the knife, the flashlight, jerky), a canteen pouch at the left back of your belt and a knife sheath on your right hip. They sit on the IK body (chest and hips), so they move with you and show in the mirror and third person. With Body set to HANDS ONLY they sit in the same places under your eyes.
- **Take and put back (VR, on foot):** squeeze grip at a filled slot and the thing comes into that hand. Let go of a thing at an empty slot that takes it and it snaps in (a click and a tick in the hand). A slot that does not take it (the canteen at a chest pocket) leaves it where you let go, so it drops. Things move freely between the pack and the slots: take the flashlight out of the pack you are holding and pocket it, or put the knife back in the pack.
- **A new game** starts with the canteen on your belt and the knife in its sheath; the other things are in the pack. A v1.11.0 save keeps its pack and starts with empty slots.
- **The cartridge pouch (front right) and the binocular holster (left hip) are unchanged** and keep their own reach: a slot never answers where the pouch or the holster is nearer.
- **Weight:** what is in the slots counts as weight you carry in the W&B, like the pack.
- **Save:** the slots are saved and loaded with the game.
- **Cost:** the rig and the belt are one batched draw each, on foot only (not drawn in the Cub). They use the existing item material, so there is no new shader program. No garbage per frame, and the physics checksum is unchanged.

## v1.11.0 – a backpack you pull over your shoulder, with the things inside it (Ghosts of Tabor style)

- **On your back from the start:** a small canvas rucksack rides on your back (on the IK body's chest frame, so it moves with you). In the mirror and in third person you see it; in your own view it is not drawn while it is on your back, so nothing gets in the way.
- **Pull it over (VR, on foot):** reach over your shoulder with either hand and squeeze grip. You get a tick in the hand when you are in reach, and the pack swings off your back into that hand by its top handle. If the rifle is slung, the left side of your back is the pack's and the right side is the rifle's: the pack comes over your left shoulder and the rifle over your right (or behind your neck), as before.
- **Put it back on, or drop it:** let go with the pack by your shoulder and it goes back on. Let go anywhere else and it drops, falls and lands upright on the ground with its open top toward you. Grab its handle to pick it up again.
- **What's inside:** while you hold the pack in front of you (or it stands on the ground), it is open and the things are physically inside it as small models: tarp, rope, first-aid kit, canteen, sheath knife, flashlight and two pieces of jerky (a new game, or an older save, starts with this kit). Reach in with the other hand (or either hand when it is on the ground) and squeeze to take one out. Let go of it inside the opening to put it back. Let go anywhere else and it falls to the ground, where you can pick it up.
- **Room and weight:** the pack holds 14 L. A thing that does not fit stays out (**NO ROOM IN THE PACK**) and drops. Its weight never blocks you: past 30 lb you get a **HEAVY** warning. The pack (3 lb empty) and everything in it, plus a thing in your hand, count in the W&B as weight you carry, so the OVER GROSS warning works as before. A pack left on the ground does not count. A held pack or item weighs on that hand like the other items do.
- **Canteen and jerky:** raise the canteen to your mouth for a drink, and the jerky to eat it (one less in the pack).
- **Desktop:** **I** sets the pack down open in front of you (it lists what's inside), and puts it back on when you are within 2.5 m.
- **Boarding** with the pack or a thing in your hand puts the thing back in and the pack on your back.
- **Save:** where the pack is (on you, or on the ground where you left it), what's inside, and the things lying on the ground are saved and loaded with the game.
- **Cost:** the pack is 1 draw; its contents are one batched draw, only while it is open; things on the ground share one more. A thing in your hand is 1 draw while held. All of them use the existing item material, so there is no new shader program. The pack makes no garbage per frame. The physics checksum is unchanged.

## v1.10.12 – your own body: arms, torso and legs under the gloves (IK), by VR Dev 2

- **A full body (VR Dev 2's IK body):** you now have shoulders, sleeves, a waxed-canvas jacket, trousers and boots, which follow your headset and the two gloves. The arms are solved by IK each frame. The elbows pick a natural down-and-out bend and stay clear of the torso, the cockpit walls, the held rifle and the rod. The sleeves tuck into the gauntlets. The torso hangs from your head with a lagged body yaw, and the legs walk, crouch, kneel and jump with you on foot. The gloves themselves are unchanged and exactly where they were.
- **The head is not drawn for you** (nor for the binoculars), but it still casts its shadow. In the mirror and in third person you see all of it: the ball cap and the David Clark-style headset.
- **First-person polish (new in this version):** in your own view, any part of the body within 13 cm of your eyes, plus the collar and shoulders (within 28 cm sideways and less than 30 cm under your eyes), is no longer drawn. It fades out over 2 cm. Looking straight down, you now see your sleeves, belt and boots instead of a flat wall of jacket across the bottom of the view. The rifle's cheek weld no longer has a shoulder slab in it. This replaces the earlier "near-plane guard", which flattened the jacket onto your eyes. The mirror, third-person view and shadow are unchanged.
- **Note:** the brown band seen in the earlier first-person test shots was the old church road under the test spot near the home hangar, not the body.
- **Settings > CONTROLS > Body:** HANDS ONLY / ARMS / FULL (default FULL). Auto quality step 4 drops the body's shadow, and step 5 drops it to ARMS.
- **Cost:** one skinned mesh, about 1.9k triangles, 1 draw call (+1 shadow-depth draw with shadows on). It makes no garbage per frame and uses no new shader program after the start-up warm-up. The physics checksum is unchanged.

## v1.10.11 – local roads: gravel roads and dirt tracks to the places that should have them

- **Audit (Neil: "check it makes sense with regard to roads"):** I checked every town, strip, camp, POI, vista and story place against the road network. The three towns were already joined through the crossroads. The farms, the gas station, the motel, the checkpoint, the bridge and the Dry Fork strip were on roads. But the sawmill, the lodge, the ranger station, Halvorsen station, the East Lake campground and every cabin, ranch, homestead and mine camp had no way in. The church road also ran 40 m down a creek bed where it meets the creek mouth.
- **5 gravel roads (4 m, like the old ones):** the sawmill (a log road off the north road), the lodge road (up the west bank of the river from the church road, past the medevac crash), the ranger station (off the lodge road), Halvorsen station and the paddock (from Hollis), and East Lake (to the campground).
- **15 dirt 2-tracks (two wheel ruts):** the East Lake boathouse and fishing lodge, the ranch and its strip, the homestead (Dogleg Flat), the bee yard (Blind Hogback), the NW Lake trapper cabin, hunting cabin (it fords the lake's creek) and canoe outfitter, the fish camp, the church, the grain elevator, the Dry Fork hangar, Elk Meadow camp and the Lost Lode mine, which climb the slope in switchbacks.
- **How they were laid out:** routed on the game's own ground. Gravel roads stay under 7 % and tracks under 12 %, except the two mine tracks, which climb in switchbacks with short steep pitches of up to 25 %. No road enters a lake or crosses the river (the old bridge is still the only river crossing), and none crosses a strip. They hug the ground like the old roads, with the same depth offset.
- **Fly-in only, by design:** the ridge strip and fire lookout, Eagle Shoulder, Knife Saddle, High Col, the Silver King mine (1050 m up: it would need about 10 km of switchbacks), Oxbow Bar, Tall Timber (uncut forest), Deadman Box, Hanging Valley, Table Mesa, Caribou Reach, both glaciers, and the vistas and story sites (the falls, the hidden lake, the fjord, the arch, the icefall, the glint, the CF-GMR wreck).
- **Map + cost:** the paper map (and so the fog-of-war map drawn from it) shows the gravel roads dashed like the old roads and the tracks dotted. Every new road is part of the one existing road mesh: no new draw call, no new shader. The 164 trees, bushes, fence posts and fence wires that stood on the new roads are cleared at load. The world itself is unchanged (the forest and farm placement, the physics md5).

## v1.10.10 – no more z-fighting on the far glacier, clouds and trees

- **Cause (Neil: flicker in the clouds, the distant glacier and the trees):** the near plane was 5 cm with the far plane at 7-14 km. That left the depth buffer about 1 m apart at 1 km, 7 m at 2.5 km and 30 m at 5 km. Surfaces closer together than that flickered as you moved. That included the North Icefall's ice, which lies 0.6-3 m over the slope, the shallow joins between a cloud's puffs, and the tree bases and roads on the ground.
- **Near plane 10 cm** (the WebXR default): twice the depth precision at every range, at no cost. The binoculars now hide when they are inside 10 cm of your eyes, the same rule as before.
- **The icefall:** the ice (tongue, seracs, snout) and the crevasses are now two small meshes of their own, pulled forward in depth over the ground. The pull is counted in depth-buffer steps, so it holds at any range. They use the same material and programs, and add 2 draws only when the icefall is in view. The ice looks the same up close. From 1-6 km the ground no longer shows through it: in the sim, flickering pixels on the glacier went down 3-5x, and what is left is serac edges.
- **Clouds:** each puff of a cloud is drawn a little nearer along its own view ray (0.3 % per puff), so the outline is unchanged and one puff always wins where two meet at a shallow angle. The striped "comb" along the joins is gone, at no cost.
- **Roads:** a constant depth offset as well as the slope one, so a road seen flat from far off no longer flickers on the ground.

## v1.10.9 – price tags in the tackle shops

- **Shop labels (Neil):** every item in the Cutler tackle shop and on the Dry Fork bench now has a small tent card in front of it with its name and price in large type, plus the pack size or line length. The rods on the Cutler rack have cards above them. A card goes green when you own the item (OWNED, or HAVE n for lures) and updates as soon as you buy. The cards are readable from where you stand in VR, about 1 m away.
- **Cheap:** each shop draws all of its cards from one 1024x512 canvas as a single mesh, with the same unlit textured material as the shop signs, so no new shader and one extra draw per shop. The canvas only redraws when you walk up or buy something.
- The fuel boards, the upgrade board and the hardware counter already had prices.

## v1.10.8 – casting and the retrieve: no more lure stuck at the surface

- **Stuck lure (Neil):** reeled in close, a lure was held at the water surface under the rod tip. The rod tip is 1.5-3.5 m above the water, so the line could never get short enough to bring the lure to the tip. The drag slipped and the lure sat there for good. In the headless sim every lure, bait and the bobber rig got stuck this way. Now, once the lure is under the tip, it comes up out of the water with a little splash and hangs on the line, and reeling on brings it up to the tip, ready to cast.
- **Lures run at a real depth:** the depth under the lure now follows it. It used to be frozen at the splash spot, so a lure could never sink deeper than where it landed, and it ran through the lake bed as the bank shelved up. The pull along the line lifts a lure more as the line steepens near you. The extra planing lift on a retrieve is now per lure and small (spinner 0.14, spoon 0.12, plastic 0.06, bait 0.03 m/s per m/s). Before, it pinned bait, plastics and spinners 2 cm under the surface for most of the retrieve; in the sim they now spend none of it there. At a fair pace a lure rides over a shelving bed, and it only snags when you drag it slowly along the bottom.
- **VR cast:** the line now goes with the flick's peak tip speed and direction from the last 0.35 s, so letting go of the trigger a moment late still casts. Before, the release used the tip speed at that instant. A natural flick that slows at the end was below the 2.5 m/s threshold, so the lure dropped at your feet. In the sim an eased flick went 2 m before and 19.5 m now, on time or up to 0.12 s late. A flick that's too slow says how to cast.

## v1.10.7 – Neil's left-hand rod grip, the crank on the right with its knob facing out

- **Neil's rod hold:** his Pose Lab code (FISHING ROD, left hand, every finger joint) is now the game's hold: `POSE_LAB.rodL`, with the right hand mirrored as `rodR`. The rod sits 4 cm further up the fist than the old default, and the fingers wrap as he posed them. The Pose Lab parity check shows no difference.
- **The reel's crank:** with the rod in the left hand, the crank is on the RIGHT of the reel (looking down the rod), and its cork knob now faces OUT, away from the reel. Before, the knob pointed in at the reel body. With the rod in the right hand, the crank is on the left. The knob is its own mesh now, so it no longer uses a mirrored scale. The reel hold (the other hand's pinch) follows the knob round, and circling it reels in as before. The Pose Lab shows Neil's setup: rod in the left hand, crank on the right.

## v1.10.6 – PC Link: classic XR layer forced at the XRSession prototype

- Belt and braces for v1.10.5: the layers API is hidden from three.js on every XRSession off Quest Browser (prototype getter), not only on the session the shim wraps.

## v1.10.5 – PC Link fix: classic XR layer on PC (no more "page isn't responding")

- Found with Neil's tests: on PC Link, three.js r160 draws through the WebXR layers API (a projection layer) and the runtime never delivers a frame, so the headset shows "The page isn't responding". A raw WebXR page using the classic XRWebGLLayer runs fine. Off Quest Browser the game now hides the layers API from three.js so it uses XRWebGLLayer (Quest Browser unchanged; `?xrlayers` restores the old path). Link's own ~55 s start-up wait is separate and outside the game.

## v1.10.4 – PC Link diagnostics: which XR layer, and whether the runtime ever delivers a frame

- Neil's headset video: on PC Link the raw WebXR test reaches its scene after Link's ~55 s wait, but the game shows Meta's "page isn't responding" (no frames). The boot log now records the XR layer type three.js set up and whether the runtime delivers the first frame callback, to find where frames stop.

## v1.10.3 – PC Link: XR-compatible context, desktop view paused while VR starts

- Neil's logs: Link still took 55 s to grant the session with no optional features at all (`?xrf=`), while the WebXR sample entered at once. The WebGL context is now created XR-compatible (as the samples do), and the desktop render loop pauses from the XR request until the session is granted or refused, so the GPU isn't drawing the full world at 3440×1440 while Link starts.

## v1.10.2 – PC Link: Enter VR no longer waits 55 s

- **Fixed (Neil, Edge + Quest Link):** Link took 55 s to grant the VR session while the WebXR sample entered at once. three r160's VRButton asks for the optional features `local-floor bounded-floor hand-tracking layers`; on PC (not the Quest browser), `layers` and `bounded-floor` are now dropped from the request. The Quest browser keeps the full list. The boot log prints the features requested.
- **`?xrf=a,b`** overrides the optional features for testing (e.g. `?xrf=local-floor` or `?xrf=` for none).

## v1.10.1 – boot log, a lighter start to VR (Link), ?safe skips more

- **Boot log:** every start-up stage is printed to the console as `[boot 1234ms] stage (+56ms)` and listed in a box at the top left. The log covers page start, the GPU/renderer (with whether parallel shader compile is on), terrain, the Cub, world, water, strips, towns, the cloud grid, the map, each compile batch, vistas, life, the shader warm-up, the first frames and BOOT COMPLETE. It also logs any slow shader (over 150 ms) or slow frame (over 300 ms) in the first 2 minutes, plus errors and WebGL context loss. Each line is saved in localStorage, so if a start hangs, the next start says which stage it stopped after. The box hides 12 s after BOOT COMPLETE; add `?boot` to keep it up.
- **Entering VR:** the log times the XR request, how long the runtime (Link) takes to grant the session, sessionstart, and the first 300 XR frames, each with its time and its gap since the last frame. It prints a summary at frames 60 and 300. The first 3 XR frames are cheap: the warm-up backdrop goes out straight away while any program not linked yet is finished behind it. The auto-quality governor now waits 5 s (was 3) and rebuilds nothing at session start. setSize, setPixelRatio and setFramebufferScaleFactor never run while presenting; they're applied when the session ends. This fixes the "Can't change size while VR device is presenting" warnings.
- **Fixed:** the deer's colours were cloned from the GLB's interleaved buffer, which gave 2 de-interleave warnings. They're now copied directly.
- **Shader warm-up:** a program the driver never reports ready is finished by hand after 3 s, so the warm-up screen can't hang.
- **?safe** now also skips the vistas, ambient life, music and shadows (on top of default graphics and no PC ULTRA).

## v1.10 – fishing: real fish, fish that stay off the banks, a rod that bends under load, a proper grip and a hand on the reel

- **The fish look like fish:** each species is a low-poly fish of about 175 triangles: a rounded body tapering to a slim tail wrist, a forked tail (rounder on a pike), a dorsal fin (a tall sail on grayling, set far back on pike), an adipose fin on trout and salmon, pectoral, pelvic and anal fins, and eyes. Each has its own colours (back, belly and side stripe; rainbows get their pink band). The tail beats in the vertex shader: fast in a fight, slow when the fish is played out, and a landed fish flaps and then tires. The fish cruising the shallows use the same mesh in one instanced draw, each in its species' colours (pike slimmer).
- **Fish keep off the banks:** fish read the water depth. A hooked fish heading for shallower water than it likes (lakes 0.55 m, rivers up to 0.4 m, creeks 0.25 m) turns for deeper water. Your pull can still lead it into the shallows, but never onto land: it slides along the bank instead of sticking in it. A fish pinned against the bank while you pull from a bad angle gets pulled free ("IT CAME OFF THE BANK..."). After a few tries it slips the hook ("...SLIPPED THE HOOK") and your lure comes back. A fish played out at your feet can still be led up the shallows to land it, as before. Fish swimming free turn away from the shallows before they reach the bank.
- **The rod bends with the line's pull:** a light pull curls just the tip, and a heavy one works the bend down toward the butt. The bend follows a segmented curve that keeps the rod's length and never bends past the line. There are 4 guides on the reel's side and a tip ring the line leaves from, and the line now runs from the spool up through the guides.
- **A proper rod grip:** the rod is now rigid in your fist. You close a full fist on the cork rear grip with your index finger by the reel seat, and the reel hangs below. It's a new Pose Lab item (FISHING > FISHING ROD, hold 'rod'), so Neil can tune it.
- **The other hand on the reel:** squeeze grip at the crank knob and your hand takes the knob (Pose Lab: FISHING > REEL HANDLE, hold 'reel'). Turning it round the spool's axis reels in, as before. Desktop is unchanged (RMB reels).

## v1.09.1 – fix: "page isn't responding" on desktop Edge (PC / Quest Link)

- **Cause:** three.js compiles each shader program as soon as it's set up, but only checks the link the first time it draws with it. At load, about 200 programs (about 330 with PC ULTRA) were all checked in the first frame, and on Windows (ANGLE/D3D11) each one can take tens to hundreds of ms. Together with one long start-up script and the PC ULTRA prewarm, which blocked for 5 s when picked and about 15 s at load, the main thread stalled long enough for Edge to show "page isn't responding".
- **Shader warm-up over frames:** a "Preparing graphics" progress bar runs at load and when PC ULTRA is picked. Programs are checked within about 20 ms of each frame. Where the browser has KHR_parallel_shader_compile (Chrome/Edge on Windows), it waits until each program is ready instead of blocking on it. The PC ULTRA compile and shadow passes run as small jobs, one per frame (25 shadow casters a time).
- **Start-up split up:** the long start-up script now yields 19 times. On the test machine the longest task at load dropped from 3.9 s to about 0.9 s. Picking PC ULTRA used to block for 5.1 s; the call now takes 0.4 s, and no later task runs over about 0.5 s.
- **Safe fallback:** if a PC ULTRA start never finishes, the next load comes up without it and says so ("PICK IT AGAIN IN SETTINGS"). **`?safe`** in the URL forces the defaults (BALANCED) and ignores saved graphics settings.
- **Opened from a file (file://):** a red banner explains that the browser blocks the 3D models and points you to the live site or a local server (`python -m http.server` → http://localhost:8000). The rifle uses its built-in model and the deer are skipped. A failed model load never holds anything up.
- **Console warnings gone:** "color undefined" (material cache) and the 10× toNonIndexed warnings (rocks).

## v1.09 – PC ULTRA (a PC graphics tier for Quest Link / Air Link)

- **What it's for:** playing on a gaming PC through Quest Link or Air Link, in desktop Chrome or Edge (Neil's RTX 5080 / 7800X3D). The PC draws every frame, so there's far more headroom than on the Quest itself.
- **Offered, never forced:** on a desktop GPU (NVIDIA, AMD or Intel, read from the WebGL renderer string), Settings > GRAPHICS gets a 4th preset button, **PC ULTRA** (on the desktop menu too). On the Quest's own browser (Adreno), or any phone, Mac or software renderer, nothing changes: same three buttons, same settings, same code paths. Picking PERFORMANCE / BALANCED / QUALITY leaves it. `?pc=1` forces the offer, for testing.
- **What PC ULTRA turns on:**
  - **Shadows everywhere, in 2 zones:** a sharp 4096 px zone (96 m) round you, plus a second 4096 px zone covering 2.5 km. The far zone redraws every 1.5 s or when you move 150 m. It's a shadow-only second sun: it adds no light. Trees, buildings, rocks and the mountains themselves cast; every ground tile receives. The two zones blend over the edge of the near one.
  - **A 3D forest out to about 1.1 km:** the 2D tree sprites start at about 1.1 km instead of 380 m. Inside that ring, the same trees stand as 3D cones and crowned trees, swaying, with the same dithered hand-over, so nothing pops. This applies when Trees is MIXED, which the preset picks.
  - **Render scale 150 %, foveation off, MSAA on, 120 Hz** where the headset/Link allows it, otherwise it says what it supports. Draw distance FAR, high clouds, FULL terrain shading, per-pixel Cub and building light.
  - **Grass out to 40 m** (about 3x the HIGH count).
  - **Water glitter carries to 2.4 km.**
  - **1.75x the ambient life** (birds, smoke, insects, motes), with bigger pools on a PC.
- **No mid-flight shader compiles:** picking PC ULTRA compiles every program it needs there and then (it says "PC ULTRA - COMPILING"), including the shadow passes. The same happens at load if it was your last choice.
- **Not done (and why):** there's no real post-processing (bloom or tone-map passes aren't XR-safe in three r160; the v1.07.3 sun bloom stands in). There are no planar water reflections (the water mirrors the sky colours). There's no new terrain LOD (the ground mesh already reaches the 6 km haze edge).
- **Auto quality still runs** and holds the frame rate by thinning first.

## v1.08 – ambient life (VR Dev 2's module), and one breeze for trees and life

- **The valley is alive.** VR Dev 2's ambient-life module (from /workspace/v2-life, applied unchanged by its own apply.py):
  - flocks of small birds, raptors circling the ridges, ducks and geese on the lakes (they flush when you walk up or the Cub passes low), fish jumping;
  - smoke from 18 chimneys and 3 campfires;
  - butterflies and dragonflies by day, fireflies at dusk, sun motes, falling leaves;
  - dawn mist on the lakes, snow sparkle and spindrift up high.
  - It follows the clock and the weather (rain grounds the insects, fronts stir the leaves), and keeps clear of the Gordon wreck site.
- **Setting:** Settings > COMFORT > Ambient life FULL / LOW / OFF (FULL by default; the PERFORMANCE preset picks LOW). Auto quality drops it to LOW at step 2 and OFF at step 4.
- **One breeze:** the tree and grass sway from v1.07.2 now leans harder under overcast skies, in rain and as a front comes through, and the same breeze drives the drifting smoke, leaves and motes (LIFE.wind). In clear weather the sway is exactly as before. There's still no gameplay wind.
- **Cost:** at most 2 extra draws whatever you look at (one instanced mesh for every creature, one points draw for every soft effect). It allocates nothing per frame, and its programs compile at load.
- **Known, left as is:** a goose looks a bit boat-like up close, and the spindrift is subtle.

## v1.07.3 – sun bloom and rays, water glitter, moonglow and twinkling stars

- **Sun bloom:** a soft glow round the sun that grows when you look toward it, and at golden hour.
  - It's drawn behind the ground, so ridges and clouds cut it off like the real thing. There's no post-processing pass.
  - At midday it only shows when you look toward the sun, so it adds no fill the rest of the time.
- **Sun rays:** with a low sun in a clear sky, faint rays fan out from behind the ridges. They turn slowly.
- **Water glitter:** the small wavelets catch the sun (or the moon) and twinkle, close in. This is on the HIGH water setting only.
- **Night sky:** the moon has a face (maria and craters) and a soft glow. The stars vary in size, with a few bright ones, and twinkle.
- **Weather and auto quality:** the effects fade out under grey skies. The auto-quality governor switches the bloom, rays and moon glow off from its step 3, because they cost fill.
- **Cost:** 1–2 extra draws, only while an effect is showing. All their programs compile at load.

## v1.07.2 – a breeze in the trees and grass (visual only)

- **The trees and grass sway.** This is visual only: there's no gameplay wind, as before.
  - What moves: the strip conifers, the forest cones, the grove crowns, the distant sprite forest and the grass blades (when the grass setting is on).
  - Each tree sways from its base, with the top moving most: about 10–15 cm on a full-grown tree, and a few cm at the tip of a grass blade.
  - A slow gust wave rolls across the valley, and neighbouring trees move out of step.
- **Cost:** a few sums per tree vertex, in the shaders the trees already use. All swaying trees share one program per lighting combination, compiled at load, including tree groups that aren't in view yet. No shaders compile during play.

## v1.07.1 – terrain variety: rock, snowline, meadow patches, wet sand

- **The ground has more variety.** It's all baked into the ground colours at load, so it costs nothing while you play. It uses its own noise, so the world's random sequence isn't touched: every tree, rock and height is exactly where it was (checked by a hash in t1071).
  - **Snowline:** ragged instead of a clean contour, with snow streaks running down the steep faces above it.
  - **Rock:** banded strata with warmer and cooler patches, and paler scree at the foot of the faces.
  - **Forest slopes:** stands vary, from yellow-green larch and aspen patches to darker spruce.
  - **Upland meadows:** drier and lusher patches, with the odd patch of yellow flowers.
  - **Valley fields:** a gentle light and dark mottle inside each field.
  - **Lakes:** a wet sand rim just above the waterline.
- **Perf:** no change while you play; the ground's colours take a few ms longer to build at load.

## v1.07 – light and air: a colour script for the whole day, and height fog

- **The day's colour script.** The sky, haze, sky light, ground bounce, sun and clouds now follow one set of colours keyed to how high the sun is.
  - Midday is unchanged: the same sky, the same sun (2.0) and the same sky light (1.2).
  - **Golden hour** (sun below about 13°): the sun turns warm gold, and stronger (2.3) because it hits the ground at a slant. The shadow side gets a cool blue light from the sky and a warm bounce off the ground, and the haze goes honey-coloured.
  - **Sunset:** a rose horizon, salmon-lit clouds, and the dome's glow round the sun.
  - **Blue hour:** after sunset the land goes deep blue instead of black (sky light about 0.5), and the clouds keep a mauve afterglow.
  - **Night:** a touch more moonlight (0.45, was 0.35) with a cool sky light. The moon, stars and aurora are as before.
  - Every step is smooth: under 0.02 change per 15 game seconds.
- **Height fog and aerial perspective:** the haze is thicker down in the valleys and thinner over the peaks, so from altitude the high country reads crisp and the valleys sit in haze.
  - Along a sight line, the haze strength follows the height halfway along it: ×1.15 on the valley floor, down to ×0.55 over the summits.
  - It fades back to the normal fog toward the far fog, so the edge of the world stays fully hidden.
  - It's built into three.js's own fog code, so every material, and the water's own fog, gets it with no new shaders or settings. It costs one value passed to the pixel shader and a few sums per pixel.
- **Perf** (desktop, 240 frames): CPU, draws, triangles and shader programs (177) are the same as v1.06.2, and no shaders compile during play.
- The version shown in the menu was stuck at v1.04; it now reads v1.07.

## v1.06.2 – the cloud floor from v1.06.1 now costs nothing per frame

- **Perf fix:** v1.06.1 kept the valley clouds off the hills by checking terrain heights around every cloud, twice a second. On the desktop perf run that cost about +1 ms CPU and +48 KB of garbage per frame.
  - Now, on the first cloud update, the game builds one 100×100 grid (120 m cells) holding the highest ground-mesh vertex in each cell. It takes about 8 ms, once.
  - The ground is made of flat triangles, so that grid gives the exact top of the ground. Each cloud just reads the cells under its footprint, with no height lookups and no garbage.
- **Same look as v1.06.1:** no cloud base sits inside the ground and there's still no blob over the Hidden Lake. A few more clouds lift a little over the high country.
- **Perf vs v1.04 (desktop, 240 frames):** CPU, draws, triangles and per-frame garbage are back to v1.04 levels. Shader programs stay at 177 (no new ones).

## v1.06.1 – no more cloud blob over the Hidden Lake; the landmark rocks and cabins are solid on foot

- **The Hidden Lake white blob is fixed.** It was a valley cumulus. Those clouds drift at fixed heights (460–910 m), so over the high country a cloud ended up sitting inside the hills around the lake, and from the look-out you saw a flat white wall on the water.
  - Each valley cloud now keeps its flat base at least 50 m above the highest ground under its whole footprint. That footprint is checked at 34 points: the centre plus rings at 0.35×, 0.68× and 1.5× its width, every half second.
  - When the ground under a cloud rises, the cloud lifts straight away. When the ground drops, it settles back down slowly. Over the valleys nothing changes.
  - Snow-cap clouds are unchanged. There are no new meshes or shaders, and the cost is about 3,000 height lookups a second.
- **Solid on foot:** the landmark crags, rock towers and cabins (the same shapes the Cub already crashes into) now stop you when you walk into them, at knee, waist and head height.
  - Open ground and the paths between them are unaffected. If you were ever standing inside one, you can still walk out.
  - The Cub's crash collisions are unchanged.

## v1.06 – Act 3 and the finale: the Norseman CF-GMR on the north ice, Gordon's last logbook and letter, Voss at Walt's board, the MacRae Air Service epilogue

- **The wreck** sits on the ridge's west flank at (-3820, -4870), about 200 m up from the shelf's south end and 330 m from the cowling.
  - It shows up once the search cache is pitched (the end of Act 2). Before that there is nothing there to find.
  - What's there: a silver Norseman, nose into the slope, half buried in drifts. The bare radial engine is showing (its red cowling is the one up on the ridge), the prop is bent, one wing is snapped with its outer half in the snow, it is still on its October skis, the cabin door hangs open, and the fin stands out of the drift lettered **CF-GMR** (also down the fuselage).
  - A trail of red fabric scraps, a strut and a seat cushion leads up to it from the shelf.
- **The reveal (Act 3):** walk within ~30 m, or stop the Cub within ~70 m.
  - You get the story stinger and a 75 s **music swell**, a banner, the journal entry, and "NORSEMAN CF-GMR – found" on Walt's map (under the cowling note).
  - Story jobs go back to normal pay from Act 3 on (the 1.6× pre-winter rate ends).
- **On the mail sack by the door:** Gordon's logbook and a letter. Read them like Walt's logbook: VR grip it, trigger turns the page; desktop look at it, E, then , and . to turn pages.
  - **The logbook, 2 spreads:**
    - Oct 2: the mail and medicine run, then north on Harold Voss's charter ("note squared"). The engine went rough, he lost it over the ridge, tried for the snow shelf, and caught the crest (the cowling).
    - Oct 3–5: a broken ankle, the radio dead, the flare fired on the clear night (Halvorsen's flare), the letter in the sack.
    - The last page: "North ice."
  - **The letter to Walt:** "You can stop now. Fly the valley." Harold Voss's card is pinned to it: *"CF-GMR note settled in full on this flight. – H.V."* Reading it starts another swell.
- **Radio:**
  - Pete: "I found him, Pete." / "Thirty years… bring the logbook home."
  - Eleanor Voss: "Meet me at Walt's board."
  - Check-in hints guide each step: walk up the flank, read what he left, take the letter to Voss, then "fly for fun for once".
- **The resolution at Walt's board:** walk up to the board with the letter read. Voss is there, and six lines play: her father never recorded the settlement, and the bank rolled Gordon's note into Walt's.
  - **Note still owed:** Valley Credit **writes off** what's left on note 1147. It is saved as `STORY.said.wo`, and `storyOwed()` subtracts it.
  - **Already paid off:** she refunds **$12,000** of interest instead.
  - Either way the story goes to act 4 with a final stinger and a 70 s swell, and the epilogue goes in the journal. The journal page now reads "THE END – MACRAE AIR SERVICE FLIES ON".
- **The epilogue board:** Walt's chalkboard becomes the MACRAE AIR SERVICE board. It shows:
  - Gordon – Walt – you;
  - a chalk Norseman;
  - "found on the north ice <date> – Gordon came home";
  - note 1147 written off, or paid with interest back;
  - "the hangar stays in the family";
  - the season: days, jobs flown, clues, places found and % mapped;
  - cash on hand;
  - "THE BOARDS ARE FULL. FLY ON."
- **Free flight continues:** the boards, jobs, weather and everything else carry on. Save and load keep the epilogue.
- **Perf:** the wreck is 2 meshes (ITEM_VM vertex colours, plus a Lambert-map decal for the letters, the same program as Walt's boards), the trail is 1 mesh and the sack is 1 mesh. They are prewarmed at load: 0 new shader programs when it first comes into view (tested). The papers use the v0.99 readable-item pattern.
- The physics block is unchanged (md5 identical). New test t106, 9 checks. t99 was updated on purpose: the wreck's papers are hidden readables until Act 3.

## v1.05 – Act 2: the north ice. Walt's ski shelf, the wheel-skis and the search cache

- **When it starts:** once you have found the cowling (the glint) and have six clues on the corkboard. You get a journal line, the story stinger and a banner: "the north ice: Gordon's Norseman is up there". The story act goes to 2 (or stays 2 if the note or the snow already got it there).
- **Walt's ski shelf:** a snow bench under the ridge, about 0.4–0.7 km north-north-west of the cowling, at (-4020, -5160).
  - About 480 x 120 m, sloping 3 % uphill to the north. You land northbound, uphill. Elevation is roughly 1,008 m at the south end and 1,022 m at the north end.
  - It is cut into the ground in rawHeight (snow, so skis work there). The cowling itself has not moved: still (-3750, -4550).
  - Markings: Walt's orange-topped wands down both edges, a windsock at the south-west corner, an orange dye threshold bar, and centre-line dashes you can see from final approach.
  - Tested: a touchdown at 18 m/s with the engine idling and no brakes rolls about 170–245 m and stops inside the wands.
  - **The skis freeze in:** stopped on the shelf on skis with the engine off, the Cub stays put. Without this it crept back down the slope, because skis have no brakes. Starting the engine frees it.
  - On wheels the landing doesn't count, and you're told the shelf needs the wheel-skis.
  - Landing on skis there logs it in the journal and sketches it on Walt's map.
- **Radio beats:**
  - **Pete (after the cowling call):** Walt staked the only flat ice up there. Land it uphill. He chips in half on the wheel-skis: in story, from Act 2 until you buy them, they cost **$1,300** on the hangar board (was $2,600; free play is unchanged). And nobody searches that ice without a cache.
  - **Eleanor Voss:** her father, Harold Voss, chartered Gordon's last flight. He was the man at the Lodge. "Bring me any papers first."
  - **Pete again** when you land on the shelf, and when the cache is pitched: "now walk that ice, from the shelf up to the cowling".
  - **Check-in (key the mic):** in Act 2 Pete tells you the next step: buy or fit the skis, fly the cache, then walk the ice.
- **The search cache, a supply run:** Pete stacks it on the Home pad after his call. It is two fuel cans, a tent crate and a grub sack, 150 lb in all, labelled NORTH ICE CACHE.
  - It is a story job, not a board job, so the boards' seeded jobs are untouched.
  - Fly it up, land inside the wands and set every piece down in the snow. The cache is then pitched where you put it: an orange ridge tent, the cans on the crate, and a flag pole.
  - **Cache fuel:** park the Cub by the tent, shut down, and stand at the cans. About 10 gal pours into the tanks (or as much as fits; the rest keeps).
  - The pieces survive a save and load mid-run. If they are lost, Pete stacks another set.
- **Walt's map:** the cowling note gets a line under it: "ski shelf ½ km N", then "landed", then "cache in".
- **Physics block:** only the terrain formula gained the shelf. physics-test md5 is identical (eee6637e…), and the flight model is untouched. The new meshes reuse ITEM_VM, so there are no new shaders.
- New test t105, 15 checks.

## v1.04 – signature vistas (by VR Dev 2): Oxbow Falls, the Hidden Lake, Sentinel Fjord, Needle Eye Arch, the North Icefall, the northern lights

- **Five landmarks and the aurora** come from VR Dev 2's standalone vistas module (`/workspace/v2-vistas/vistas.js`). It is patched into index.html inline by its own `apply.py --repo`, between the `// >>> V2 VISTAS BEGIN` / `// <<< V2 VISTAS END` markers just before the animation loop, with `vistaTick(dt)` after the loop's first `updateWater(dt)`. The patch is idempotent: re-running it replaces the block.
  - **Oxbow Falls**: a 150 m fall at the head of the west drainage, with cascades, meltwater and spray mist.
  - **The Hidden Lake** and the trapper's ruined cabin, far south-west.
  - **Sentinel Fjord**: a west-coast inlet with sea stacks. Fly into a stack and you crash.
  - **Needle Eye Arch** (south-east): a rock arch you can fly through. The gap is about 80 m wide low down and 65 m clear height; the walls collide.
  - **The North Icefall**: seracs above the North Icefield strip. The ground south and east of the strip is left clear for Gordon's story.
  - **The northern lights**: clear nights only (not in overcast, rain, mist or under a front), looking north.
- **Look and game side only.** The physics block is unchanged (md5 identical). Everything is prewarmed at load, so no shader compiles mid-flight. Cost: at most +5 draw calls in the worst view, about 17.7k triangles built, about 14.8k extra triangles drawn in the worst view.
- **Discoveries go through the v1.01–v1.03 hook.** The module calls `discoverLandmark(id, {name, x, z, note})` the first time a landmark is properly seen: in view, in range, with a clear line of sight. The aurora is found at night looking north. Each one:
  - goes in the journal;
  - plays the discovery stinger;
  - pays $150;
  - is sketched on Walt's map, or drawn as an edge arrow when it is off the sheet: the falls, the Hidden Lake and the icefall are past the sheet's edges;
  - inks in the map around it in story mode.
- **Known caveats** (noted, not fixed yet):
  - On foot you can walk through the landmark rocks.
  - Clouds can park on the falls.
  - Grass grows right to the lake edges.
- New test t104 (the 6 discoveries x journal / map / reward). VR Dev 2's test/tvista.js passes on the integrated build.

## v1.03 – Walt's map fills in as you fly: fog of war, pins, Walt's and Gordon's notes, discoveries

- **The paper map starts mostly blank in story mode.**
  - Only the country within about 1.5 km of Home is drawn. The rest is aged paper with a faint 1 km survey grid and a pencilled north arrow.
  - Wherever you go, the full hand-drawn map is inked in with soft edges. In the Cub the inked radius is 350 m + 1.2 × your height above ground (up to 2.2 km); on foot it is 250 m.
  - The mask is 256 × 192 (about 39 m a cell), updated every second. The map is recomposited at most every 3 s, and only while it is changing.
  - Free play keeps the whole map.
- **What's written on it:**
  - **Walt's pencil notes** (blue-grey) appear as you reveal the places they are about. For example: "pm: lift on the ridge, rotor on the lee side", "Mrs A – flowers pay double", "not the Norseman. checked 3x" by the wreck, "shut 1961 – shafts, stay out" at the mine.
  - **Gordon's notes** (faded brown ink, signed G.M., copied off his old sheet) appear as the matching clues turn up:
    - "north sheet – ask Mae";
    - "cache 2 cans at the turn?";
    - "over the ridge, then north";
    - "old cabin, hidden lake – where?";
    - "Tues – meet H. at the Lodge".
  - **Red pins** mark each town that told you something, strung to **the north ice**. The north ice is off the top edge of the sheet; Walt pencilled an arrow there: "N. ICE – off the sheet, ~6 km NNW of home", "glare all day". Dawson's radio report adds a dashed "Dawson's flash?" circle, and finding the cowling adds a red X and "CF-G – red cowling!".
  - **Discoveries** are sketched where they are (a star, a peak, or a lake), or as an arrow on the edge if they are off the sheet.
  - The map shows "mapped n % – found n" in the corner.
- **Discovery rewards** (story mode):
  - **Named places.** Every named place more than 1 km from Home (fire lookout, plane wreck, Silver King mine, Halvorsen station, …) is discovered by flying within 220 m below 350 m AGL, or walking within 60 m. Each pays +$60, goes in the journal, plays the stinger, and is sketched on the map.
  - **Lakes.** The two lakes pay +$40 each.
  - **Mapping milestones.** Inking in 25 / 50 / 75 % of the sheet pays $250 / $400 / $600, with a journal line and the stinger.
- **The landmark hook.** `discoverLandmark(id, 'Name')` (the vistas module's form) now works as well as `discoverLandmark(id, {name, x, z, …})`. A discovery also inks in the 350 m around it. Landmarks registered with `story: true` are only auto-found in story mode.
- **Saving.** The inked-in mask is saved as a small PNG (`fog`, under 40 KB). An older story save starts with just Home inked in.
- Physics untouched (md5 identical). New test t103.
- **The north-ice glint is easier to see.**
  - Its sun flash is now a gold-haloed star with long rays, about 3× bigger at range. It used to be white and additive, and disappeared against bright snow.
  - It is only drawn when there is a clear line of sight over the ground. When there is, it shows over the snow hollow it sits in.

## v1.02 – the story on the radio: calls over the hand mic

- **People call you while you fly.** This is story mode only, in the Cub with the master switch on. Callers are Pete at Home, the towns, and Eleanor Voss at Valley Credit.
  - Each call opens with the squelch and "… CALLING THE MACRAE CUB – KEY THE MIC TO ANSWER".
  - **Key the hand mic** to take it: in VR, take the handset off its clip and squeeze that hand's trigger; on desktop, hold **'** (quote).
  - The conversation then plays line by line, your replies included. Each line has a subtitle and a radio-voice burble (a band-passed buzz that "talks" in syllables, plus hiss, pitched per speaker), and the music ducks under it.
  - If nobody answers, the call rings again at 12 s. At 30 s it becomes a **missed call** ("KEY THE MIC TO CALL BACK"); calling back plays it.
  - If the master goes off or you leave the Cub mid-call, the call is cut and kept as a missed call.
- **The calls**, each once per story:
  - Pete's hello on your first flight (read the logbook).
  - A word when your first payment lands.
  - At 3 clues, Pete on Walt asking the same questions.
  - At 4 clues, **Dawson's flash on the north ice**: north-north-west of Home, about 6 km, the high shoulder. It goes in the journal and the v1.03 map.
  - After you find the cowling, Pete on "Gordon's ship. Thirty years."
  - When a town first TRUSTS you, it calls you over.
  - Halfway to the snow, the debt check.
  - Voss two days out.
  - The first snow.
  - Voss when the note is paid in full.
- **Call Home.** Key the mic with nothing waiting and Pete reads you the day, the days to the snow and what you owe, then nudges you toward the next clue you haven't found. Free play gets a plain radio check. Calls are limited to one every 45 s.
- The trigger of the hand holding the mic no longer brakes (same as the clipboard hand).
- Physics untouched (md5 identical). New test t102.

## v1.01 – Walt's corkboard, ten clues, the glint on the north ice, the journal, and a hook for discoveries

- **Walt's corkboard.** A cork board now hangs on the hangar's back wall over Walt's bench, next to his chalkboard. It only appears in story mode.
  - It has ten card slots around a centre card: "NORSEMAN CF-GMR – G. MACRAE – LAST MAIL RUN – NEVER FOUND".
  - Each clue you find is pinned up as a written card, tied to the centre card with red string. Unfound clues show as dashed "?" outlines.
  - A count (CLUES n / 10) sits at the top, and the bottom line says where to ask next.
- **The ten clues:**
  - Walt's last log entry and the photo of Gordon with the Norseman, both from v0.99.
  - What seven towns tell you once they TRUST you (from v1.00): Pete's extra fuel cans, Dawson's "turned north", the stranger at the Lodge, Mae's north survey sheet, the Halvorsen flare, Trapper Bill's red fabric, and Joe's question about the cabin on the hidden lake.
  - The **glint on the north ice**:
    - It is on a snow shoulder at about 1,050 m, roughly 5.9 km north-north-west of Home, past the top edge of the old paper map.
    - From the Cub, with the sun up and within about 3.5 km, a star-shaped sun flash winks on the snow.
    - Fly within about 230 m of it below about 380 m AGL (or walk within 18 m) and you find a strip of red cowling painted "CF-G".
  - Each new clue is announced ("NEW CLUE PINNED ON WALT'S CORKBOARD … (n OF 10)"), a few seconds after the gossip line so it doesn't cover it, and goes in the journal.
  - At six clues the journal notes that everything points to the north ice.
- **The journal.** The clipboard has a 6th page, LOG, in story mode only. It lists your story log newest first, under the date, clues found, and discoveries.
- **Discoveries (the landmark hook).** These work in both story and free play and are saved with the game (`disc`).
  - `discoverLandmark(id, info)` runs the first time a place is found. It:
    - writes a journal line;
    - plays the discovery music stinger;
    - pays a small reward (default $150, optionally plus town trust);
    - shows "DISCOVERED: NAME +$n – SKETCHED ON YOUR MAP" (the sketch itself arrives in v1.03).
    - It returns false if the place was already found.
  - `registerLandmark(id, {name, x, z, r, agl, foot, note, reward, rep, icon})` marks a place to be found automatically when you fly within r (default 250 m) below agl (default 600 m), or walk within foot (default 40 m).
  - `onDiscover(fn)` adds a callback.
  - All three are on `window` for the vistas / landmarks module.
- Physics untouched (md5 identical). New test t101; t99 updated on purpose (the story clipboard now has 6 pages).

## v1.00.1 – fishing meets the new water: real depths, the current, snags, fish you can see, rings on the surface

- **The rig sits on the water you see.** On rivers and creeks the lure, bobber and line used to float 0.4 m under the new drawn surface. Now they float on it: the river's surface is the ground + 0.7 m, creeks + 0.45 m, and lakes are unchanged. Float physics heights are untouched.
- **Real depths.**
  - Lakes use the real carved bed from v0.98: about 12 m in the middle, the 2.5 m shelf at the edge, and the gravel slope between.
  - Rivers and creeks use the same depth profile the water shader draws: about 2.1 m mid-river, shallow at the banks; creeks about 0.6 m.
  - Lures sink to that bottom, and a fish in a fight can't dive below it.
- **Depth zones.** On a lake each species' bite rate is weighted by the bottom depth under the lure. Lake trout want the deep basin (6 m+). Pike want the shallows (0.5–4 m). Grayling want 0.1–1.5 m. Rainbows don't care. This is on top of v0.97's lure / speed / time / habitat keenness.
- **The current.** The river's flow speed and direction now come from the same polylines the water shader flows along: faster mid-stream and on steeper reaches, slower at the banks.
  - A floating rig (bobber, dry fly) drifts at about 90 % of the flow, a sinking lure at 50 %.
  - With the bail closed, a cast across the river **swings downstream** on a tight line.
  - The line lying on the water **bellies** downstream.
- **Snags.** A sinking lure dragged along a stony bottom (the river bed, or the lakes' gravel slope at 1.3–4.5 m; sand and silt much less) can catch.
  - The lure stops, reeling only loads the rod, and nothing bites.
  - A sharp lift frees it about 40 % of the time (VR: jerk the rod up; desktop: click).
  - Keep the rod loaded for 3 s and the line parts: the lure is left on the bottom.
- **Fish you can see.** Up to 10 fish cruise the clear shallows (0.35–3 m deep) within about 25 m of you, under the semi-transparent surface and above the bed. They are low-poly, one instanced draw, and vanish past 35 m or when you aren't on foot by the water.
  - The species fit the water: pike and rainbows on lake shelves, lake trout where it's deeper, grayling, rainbows and salmon in the river (holding facing upstream), grayling in creeks.
  - They **turn and follow** a moving lure (or a still bait) within 5 m, and the nearest one **takes it** when you get a bite.
  - They **bolt** from a lure's plop (a heavy spoon spooks them from about 3.5 m, a fly hardly at all), from a jumping fish, or when you wade in.
- **Rings on the surface.** A plop or splash (droplets and two rings), a bite (a ring at the lure or bobber), fight swirls while the fish is within 0.7 m of the surface, and a jump (a splash). It's one instanced draw of up to 24 rings.
- **A landed fish drips:** droplets fall from it, and little rings appear on the water under it.
- The lure is visible under water through the new transparent surface.
- New test **t1001** (9 checks). t97a–d pass unchanged. **Shots:** `qa-v1001/grid-v1001.png` (fish in the lake shallows, line drift across the river, a fight swirl, the lure in the current). Physics md5 unchanged.

## v1.00 – adaptive music and town trust

- **A score that follows the flight.** It's procedural WebAudio built at load, with nothing downloaded: slow pads walk a modal chord loop (D major / lydian by day, B minor and E minor colours at night), with a soft bass, sparse pentatonic bells and a long cross-fed delay "hall".
  - **Quiet while you work:** refuelling, carrying cargo, fishing, the engine running on the ground.
  - **A gentle bed** on foot and in cruise.
  - **It swells** at scenic moments: your first takeoff of a session, cresting a ridge (the ground falls away more than 250 m within about 25 s), sunrise and sunset when you're outside or flying, and story beats. Then it fades back over about a minute.
  - **Stingers:** a rising bell figure for each story beat (the letter, the logbook's last page, the photo, the first snow, the note paid in full, a town telling you about Gordon).
  - **Ducking:** it drops to about a third under an incoming COM-radio call-out, and to half while a radio or story line is on screen.
  - **Over a running engine** it plays a little louder, so it isn't masked.
- **New setting: Settings > AUDIO > Music**, OFF / 25 / 50 (default) / 75 / 100 %. OFF schedules nothing at all.
- **Town trust** builds on the v0.56 reputation:
  - **Greetings:** walk up to a strip's board and its keeper greets you by how they feel about you. UNHAPPY: "board's there, don't be late". NEW: wary ("Another MacRae, eh? Walt was a good man. We'll see about you." in a story game). KNOWS YOU: a nod. TRUSTED: a wave. REGULAR: "the coffee's on".
  - **Fuel discount at that strip's red drum:** 5 % at KNOWS YOU (35+), 10 % at TRUSTED (55+), 15 % at REGULAR (75+). It shows on the fuel board ("10% OFF FOR YOU"), at the nozzle and on the paper map, and the pump charges it.
  - **Story: the valley remembers Gordon.** Once a town TRUSTS you, its keeper tells you one thing about his last flight. This works at the home strip, Ridge, the Lodge, Dry Fork, Halvorsen, the NW shore and the creek. Each one is logged in the story log, and v1.01 pins them on Walt's corkboard.
- New test **t100** (8 checks). Sample of the score (45 s, with a swell at 12 s): `qa-v100/score-sample.mp3`. Physics md5 unchanged.

## v0.99 – the story begins: Walt's hangar, the bank's note, the debt tracker

- **A new game is now the story** (the first chapter of the campaign outline). You wake on foot in Walt MacRae's hangar facing his chalkboard. **The bank's letter** is on your clipboard (new 5th page, NOTE): Valley Credit holds a **$40,000 note** on MacRae Air Service and wants it **before the first snow, 14 game days away** (Sep 1 to Sep 14).
- **Walt's chalkboard** (the hangar's back wall, over his desk): the note, what's paid, a progress bar, the days to the snow, the date, your cash, three **PAY $500 / $1,000 / $5,000** boxes, and the last payments chalked up. VR: poke a box with a fingertip. Desktop: stand near the board and press 1, 2 or 3.
- **Walt's desk:** his **logbook** (two spreads, his last entries; the last line reads "Still looking. North ice.") and a **photo** of your grandfather Gordon beside the Norseman that never came home. VR: grip to pick it up, trigger turns the page, let go puts it back. Desktop: look at it and press E, then , and . to turn pages; E again puts it down (or walk 4 m away).
- **Story jobs pay ×1.6** (the same seeded jobs as free play), roughly $2,400 per real hour, so the note is reachable in a few evenings.
- **First snow, never a game over.** At the snow Eleanor Voss grants a **10-day winter extension**: free if you've paid half and two towns know you (reputation 55+), otherwise with a **$2,000 fee**. When the extension runs out she says so and lets you keep paying. (The snow itself, and Act 2, come later.)
- **Free play stays.** Settings > SAVE / LOAD now has **NEW STORY** and **NEW FREE PLAY** (poke twice to confirm); the line under them says which kind this game is. The choice is remembered for later new games.
- **Old saves load as free play**, unchanged. Story progress (paid, payments, the clock, extension, fee, what you've read, a short story log) is saved with the game (save v55, new `story` field; older readers ignore it).
- The game clock only moves the story days when the day / night cycle is on (Settings > day length); with it off the board says the clock is stopped.
- Tests and `?nosave` sessions stay free play; `?story` forces a story game, `?free` a free one.
- New test **t99** (11 checks). **Shots:** `qa-v099/grid-v099.png` (opening view, the letter, the logbook, the photo, the board after payments, the hangar) and `qa-v099/menu.png`.
- Physics md5 unchanged.

## v0.98 – real water: see-through rivers and lakes, depth colour, sky reflections, flow and rapids

- **One new water shader for every river, creek and lake, in a single draw** (it was a flat Lambert sheet at 88 % opacity).
  - **Depth colour and opacity:** clear in the shallows, so you see the bed, turning teal and then dark blue-green in deep water.
  - **The shoreline fades out softly** where the depth reaches zero, with no hard edge.
  - **Fresnel reflection of the sky:** the water mirrors the scene's sky colour at the horizon and the dome's zenith colour overhead, so it follows the day / night cycle and the weather greying. It is mirror-like at low angles and you see into it when you look down. There is a sun glint by day and a moon glint at night.
  - **Ripples** from a 256 px tiling normal map (built at load, nothing downloaded), with a second, larger layer on FULL. They fade with distance so far water doesn't shimmer.
  - **Rivers and creeks flow** north to south (creeks from their heads to their mouths), faster where the bed is steeper. The ripples move with the current (two-phase flow mapping, so no stretching on the bends).
  - **Foam** on rapids, where the bed drops steeply.
- **Lake beds are real and deeper.** The lakes keep their old 2.5 m shelf at the edge, then drop off to about 12 m in the middle. Under the water the ground is coloured wet sand at the edge, gravel and stones on the slope, and dark silt in the deep, in every Ground style.
- **River beds:** the ground grid is 40 m, too coarse to dig an 18 m channel, so the river ribbon carries a depth profile across its width (about 2.2 m in the middle of the river, 0.75 m in creeks). It draws a stony bed (sand, gravel, rounded stones, a little refraction) seen through the water.
- **Unchanged:** the water surface heights (lakes at the lake level − 0.2 m; the river ribbon as before; the float physics still reads the same water heights), floats, docks, the float deck, fishing, the water sound. The physics md5 is unchanged.
- **New setting: Settings > GRAPHICS > Water**, SIMPLE or FULL (default). SIMPLE uses a plain bed colour and one ripple layer; the PERFORMANCE preset uses it.
  - To make room, **FPS counter** moved from GRAPHICS to the end of the COMFORT tab.
- **Cost:**
  - Draws, CPU time and program count are the same as before (perf A/B below).
  - The water mesh goes from ~7k to ~29k triangles.
  - Per water pixel: up to four texture reads and about 70 ALU ops on FULL, two reads on SIMPLE.
  - The program count stays at 165, and nothing compiles through a whole day.
- New test **t98** (4 checks). t45 now finds the FPS counter on either tab. t97b's fight set-up now always sets the hook: it failed about one run in eight when the random 88 % strike missed.
- **Shots:** `qa-v098/grid-v098.png` (v0.98) and `qa-v098/ab-v098.png` (v0.97 above v0.98): shore, shallows, river bank, low over the river, low over the lake, high above, sunset, night and rapids.

## v0.97 – realistic fishing: a tackle shop, a rod and reel you really cast and crank, five species, fights, the net

- **Tackle shops.** The Cutler store has a full tackle counter, a rod rack on the wall and a TACKLE sign. Dry Fork has a small bench of stock.
  - Prices: light spinning rod (2.0 m) $45, heavier casting rod (2.3 m) $80, reel with adjustable drag $35.
  - Line: 4 / 8 / 14 lb for $6 / $7 / $9.
  - Lures: spoon ×2 $7, spinner ×2 $7, soft plastic ×3 $5, dry fly ×3 $5, bait hooks + worms ×6 $4.
  - Terminal tackle and keeping: sinker $2, bobber $3, landing net $25, creel (6 kg) $18, cooler (30 kg) $40.
  - VR: touch an item to buy it. Desktop: look at it and press E. Everything you own is kept in the save.
- **Worn gear.** The rod rides in a tube behind the right hip, the net behind the left hip, and the creel on the pack.
- **The rod and reel (VR).**
  - Hold the rod in one hand. The trigger opens the bail and pins the line; flick the rod and let go to cast.
  - The cast follows the rod-tip speed and the lure's weight. A spoon goes about 32 m. A bare dry fly only goes about 2 m, but about 25 m on a bobber.
  - Crank the knob in a circle with the other hand: 0.78 m of line per turn. The drag slips at its setting.
  - The **line** is a 24-node verlet rope. It sags in flight, settles on the water and lies on the ground.
  - **Lures:** each has its own sink rate. Retrieve speed changes the action: slow, a spoon wobbles and a plastic drags the bottom; fast, a spinner spins. A bobber holds the bait at its depth.
- **Species**, each with its own habitat, lure choice, retrieve speed, size and fight:
  - **Rainbow trout:** lakes, rivers, creeks; 0.3–4 m deep. Likes spinners and flies. Jumps.
  - **Lake trout:** lakes only, 5–40 m deep, up to 12 kg. Likes spoons. Fights deep and heavy.
  - **Arctic grayling:** creeks and rivers. Takes flies. Darts.
  - **Northern pike:** weedy lake shallows. Takes spoons, spinners and plastics. Head-shakes, and can **bite through line under 14 lb**.
  - **River salmon:** rivers, up to 14 kg. Long runs.
  - **Bite rate:** dawn and dusk are best (×1.5–2.4), midday is slower, night is poor.
  - **Spots:** the salmon run at Fish Camp Bar (×1.8) and the new docks (×1.6).
  - **Lake depth:** the lakes model a fish depth that grows with distance from shore (0.5 m at the edge up to 30 m).
- **Bites and fights.**
  - A bite shows as a bobber dip or a rod-tip twitch, with a haptic tap on the rod hand. Set the hook with a lift (VR) or LMB (desktop).
  - The fight is a spring model: the fish's pull, line stretch in series with the rod's bend, and the drag slipping. The rod bends with the load.
  - **The line breaks** if tension stays over its rating (lb × 4.45 N) for more than 0.25 s. **The hook pulls out** if the line goes slack.
  - A fish that takes all 100 m of line is gone.
  - When it tires it comes in. A tired fish in the shallows beaches itself.
- **Landing and after.**
  - Net it, or lip a fish of 3 kg or less by hand.
  - Then choose:
    - **Keep it:** hand to the creel, or desktop E.
    - **Release it:** dip it back in the water, or Q.
    - **Eat it:** hold it to your mouth for 1.2 s, or H. Eating restores **hunger** (+40 per kg).
  - **Selling:** fish keep fresh for 8 h in the creel or 36 h in the cooler. Sell them at the hanging scales in the shops: Cutler pays full price, Dry Fork 80%.
  - **Hunger** drops 5 per game hour. Below 10% you walk slower.
  - **Lodge orders:** a FISH WANTED sign beside the LODGE board asks for a species, count and size. Deliver within 6 m of it to get paid.
- **Where to fish.** From shore, from the new docks on East Lake and NW Lake, or from the **float deck**. Step out of a floatplane on deep water and you stand on the right float, 0.44 m above the water; Y / F climbs back in.
- **Settings > CONTROLS** gets fishing rows: tied on, line, drag, bobber, sinker.
- **Cost:** everything is built from vertex-coloured parts in the existing item material, so there are no new shader programs. tour97 shows 165 programs and 0 new compiles. Perf numbers are in the release notes for this version.
- New tests **t97a** (casting, 7 checks), **t97b** (bites, fights, landing, keep/sell/eat, orders, docks, save; 11 checks), **t97c** (simulated VR: cast, crank, haptics, lift strike, net, creel, stow; 8 checks) and **t97d** (float deck and shots; 5 checks). Shots: `qa-v097/grid-v097.png` (shop, cast arc, bent rod, fight POV, landed fish, dock, float deck).

## v0.96 – a full day and night: the clock runs, a sky that changes with the sun

- **The clock runs.** New setting **Settings > GRAPHICS > Day length**: FIXED, 24 MIN, **48 MIN** (default) or 96 MIN for a whole day and night.
  - At 48 MIN, one game hour takes 2 real minutes. The day (06:00–19:00) lasts 26 minutes and the night 22.
  - **Time of day** now sets the clock, and the clock runs on from there unless Day length is FIXED. FIXED is the old behaviour.
  - The save keeps the time, as before.
- **The sun's path is smooth all round the clock:** 13 hours of day (sunrise 06:00 east, sunset 19:00 west) and 11 hours of night below the horizon.
  - The old formula jumped at midnight; that never showed while the time was fixed.
  - The moon rises opposite the sun and is high around midnight. Its light comes from where it is. The stars turn slowly through the night.
- **A sky dome:**
  - The fog colour up to about 13°, so the far hazed ridges still melt into it.
  - Deeper blue overhead by day, and a dark indigo-to-near-black overhead at dusk and night.
  - A warm glow around a low sun.
  - The gradient is worked out per vertex (a 48 × 24 dome) and only the sun glow per pixel: one draw, a few ops per sky pixel. It's 7 km out, inside the nearest far plane; a 9 km dome lost a patch round the sun to far clipping.
  - Weather greys it like the old sky colour.
- **A sun disc** with a soft halo, orange when low and pale yellow high. It sets behind the hills (it is depth-tested).
- **The time on the wrist** (line 3: `ENG RUN 2300  85 KT  14:05`).
- **Gloves** moved from the GRAPHICS tab to CONTROLS to make room for Day length; no other row moved.
- **Unchanged:** everything that already followed the time works with the moving clock. That covers the lights, the panel glow, the terrain's per-vertex light, shadows (re-aimed as the sun turns), birds by day, owls and crickets at night, and morning fog in the weather.
- **Cost:** 3 draws (the dome, the sun and its halo; the moon and stars as before). There are no compiles through a whole day: the dome, sun, moon and stars are compiled at load, and t96 renders 48 times through 24 h with the same program count.
- New test **t96** (7 checks). Shots: `qa-v096/grid-v096.png` (pre-dawn, dawn, morning, noon, late, sunset, dusk and night from the strip; sunrise, a low sun from 900 m and sunset, looking at the sun).

## v0.95 – simpler Cub and building light (per-vertex), with an A/B setting

- **New setting: Settings > GRAPHICS > Cub + building light**, PER-VERTEX (default) or PER-PIXEL.
  - Presets: PERFORMANCE and BALANCED use PER-VERTEX; QUALITY uses PER-PIXEL.
  - It's the last row of the GRAPHICS tab, so the other rows don't move.
- **What goes per-vertex:**
  - the Cub's merged mesh (11.5 k triangles: the skin, wings, struts, tail and the static cockpit shell);
  - the world's merged cells (hangar, strips, props);
  - the town and site meshes (93 meshes, 112 k triangles).
  - Each gets a twin material that works out the same Lambert maths per vertex, not per pixel: diffuse / π × (hemisphere + sun × max(n·l, 0)). The fragment only multiplies.
  - Flat faces come from face normals (rebuilt on the merged meshes; flat Lambert never used them). Both sides are lit, and the fragment picks by facing, like the flat Lambert normal.
  - Smooth-shaded parts (cones, round markers) stay per-pixel.
- **What stays per-pixel:** the instruments, gloves, rifle, moving controls, doors and anything else not merged.
- **It switches itself back to per-pixel when needed:**
  - with **Shadows** on (it can't take shadows);
  - with the **landing light or torch** on (everything);
  - with the **panel glow** on at night (the Cub only, so the cockpit glow stays right; towns stay per-vertex).
  - Both looks are compiled at load for each light combination, so a switch never compiles a shader.
- **Same look:**
  - Per-pixel vs per-vertex, 6 views (Cub front / side / rear-high, the cockpit, a town, the hangar): the mean channel difference is 0.00, and no view has more than 0.001 % of pixels over 6/255.
  - Max single-pixel difference: 0–25/255, on a few anti-aliased edges.
  - Shots: `qa-v095/grid-v095.png` and `qa-v095/*-pixel.png` / `*-vertex.png`.
- **Cost:**
  - Same draw calls (120 in the test view). Fragment work on those pixels drops from about 29 to about 8 shader ops (about 47 with the panel glow, which falls back anyway). The vertex shader gains about 15 ops, on far fewer vertices.
  - Coverage: the Cub's mesh is 32 % of the cockpit view; the world set is 32 % of a town view.
  - **Estimate on Quest 3:** about 0.1–0.2 ms of GPU per frame saved in the cockpit (1–2 % of the 11.1 ms budget at 90 Hz). The headset A/B (OVR Metrics GPU %) is the real test.
  - CPU: nothing per frame (a two-flag check).
- Fix: a world mesh with no normals (a flat Lambert never needed them) gets face normals before it is lit per vertex.
- New test **t95** (8 checks).

## v0.94 – spray, wake and ripples on the floats; snow puffs and ski tracks; float jobs

Looks and sounds only: nothing here feeds the physics (md5 unchanged), and nothing changes on the stock wheels.
- **Floats on the water:**
  - **Spray** comes off the forward-most wet point of each float, scaled by speed. It is heaviest through the hump (3–9 m/s), before she gets up on the step.
  - A **bow wake** trails each float. The two arms spread out into a V as they age and fade over 5 s.
  - **Touchdown on the water** (over 6 m/s): a burst of spray along both floats, a spreading **ripple ring**, and a splash sound. A harder sink rate gives a bigger burst.
  - A rush-of-water **hiss** rises with speed. Tyre rumble is muted on the water.
- **Skis on snow:**
  - **Snow puffs** kick up off each ski, scaled by speed.
  - **Ski tracks** stay in the snow for about 2.5 minutes, then fade.
  - Touchdown on snow gives a puff burst and a soft **whump**.
  - A high **hiss** while sliding. Tyre rumble is softer on snow.
- **New float jobs** at the three float sites:
  - **East Lake Cove (Fishing Lodge):** boat motor + fuel, kitchen groceries on ice.
  - **NW Lake West (Canoe Outfitter):** paddles + dry bags, canoe repair kit.
  - **Caribou Reach (River Guides):** coolers + first aid, raft pump + spares.
  - **Lake hops between float sites:** fresh fish on ice, guests' gear.
  - Each job's pick is fixed by its id, so it doesn't change on reload.
- **How it's drawn:**
  - All particles go into one pooled Points draw (256) on the existing smoke-sprite material, so there's no new shader.
  - The wake and tracks are one pooled ribbon mesh (4 × 96 segments).
  - There are 3 ring meshes, drawn only while they spread.
  - No garbage per frame, and the meshes are prewarmed at load (no mid-flight compile).
  - Nothing new is emitted when you are more than 600 m from the Cub.
  - **Cost:** flxTick averages 0.035 ms; at most 5 extra draws while effects show, 0 otherwise.
- **Fix:** the rifle's muzzle-flash sprite is compiled as soon as the rifle model loads. The GLB can land after the load-time prewarm, and one tour run caught a shader compile on the first shot. The next tour run showed 0 mid-flight compiles, with 153 programs, all at load.
- New test **t94** (11 checks). Shots: `qa-v094/grid-v094.png` (float side / rear / low front / above, touchdown side / high, ski side / rear / above).

## v0.93.2 – crisp signs and labels at a slant

- **4x anisotropic filtering by default** (`THREE.Texture.DEFAULT_ANISOTROPY = 4`) for every texture that doesn't set its own. 87 textures were 1x before: the strip / bridge / town signs, building and board labels, placards and paper. Their text now stays readable at a slant instead of smearing. Textures that already chose a level keep it: the ground tiles (2x / 4x by Terrain shading), the 2D trees (4x), and the boards at 8x / 16x.
- **Cost:** next to nothing on Quest 3. The textures are small (mostly 256 px), with no new memory and no new shaders.
- Before / after: `qa-v0932/cmp-sign.png`, `crop-sign.png` (the BRIDGE LOAD LIMIT sign from 9 m to the side).

## v0.93.1 – less garbage per frame (physics md5 unchanged)

- **The terrain height no longer makes garbage.** The flight model asks for the ground height many times a frame, through V8's `Math.hypot`, and that builtin boxes its arguments and result: about 0.5 KB per height.
  - The physics now uses **hyp2 / hyp3 / hyp4**, the same algorithm V8 uses (scaled by the largest; the Kahan loop for 4), as plain arithmetic.
  - They match `Math.hypot` bit for bit: 5 M random samples in node and Chrome, and 300 k in t931 incl. 0, -0, NaN and Infinity.
- **Vertex height cache.** `terrainHeight` reads its 3–4 grid vertices through a 4096-entry cache of exact vertex heights (on once the lakes are dug at load). The wheels and feet ask about the same few cells all frame. The numbers are the same, with much less work. physics-test runs in 2.8 s (was 5.6 s).
- **`rawHeight` reads plain constants for the meadow / paddock.** V8's Maglev kept deoptimising it on `MEADOW.x` (~50 times in a few seconds).
- **`qRot` / `qRotInv`** build one array per call, not six, with the same arithmetic in the same order.
- **Item weight (v0.92)** no longer allocates per frame: no `[kg, kind]` arrays, no filter, pooled weighed-object entries and pooled saved poses (no matrix / vector clones).
- **Physics md5 unchanged** (`eee6637e…`). W&B pass.
- New test **t931**: bit-identity of hyp2/3/4, qRot and qRotInv, and cached vs uncached terrain heights (120 k points), plus the pooled item-weight state.

## v0.93 – 90 Hz by default; auto quality drops detail before sharpness; no shader compiles on foot or in mist

- **Defaults are now 100 % render scale at 90 Hz** (were 90 % at 72 Hz). A saved copy of the old BALANCED defaults (90 % / 72 Hz) moves to the new ones once. A scale or rate you choose after v0.93 sticks.
- **Presets:** all three now run at 90 Hz. PERFORMANCE is 80 % (was 70 %), BALANCED is 100 %, and QUALITY is 120 % (was 100 %).
- **Auto resolution is now Auto quality** (Settings > GRAPHICS, default ON). When frames run over budget it gives up detail before sharpness. It has 6 steps (was 4):
  1. forest 80 % and forest detail distance 85 %, with foveation HIGH;
  2. forest 60 % / 70 %, and the shadow map refreshes every 2nd frame (with Shadows on);
  3. only now the eye viewport shrinks: 90 %;
  4. 80 %, with shadows every 3rd frame;
  5. 70 %.
  
  It steps back up the same way as before. PERF line 3 shows the step, the view %, the forest % / distance %, and the shadow rate.
- **No mid-flight shader compiles.** A tour of the game (on foot, cockpit, panel and landing lights, forest MIXED / 2D, town, rain front, rifle) used to compile 3 programs while playing:
  - the gloves on the first frames you're on foot, and again when the panel / landing lights first came on;
  - the valley mist at the first rain front.
  
  The gloves and the mist are now made and compiled at load, with every light combination. The tour now compiles 0.
- Physics md5 unchanged.
- Tests:
  - new **t93**: gloves and mist made at load, no new programs with gloves / lights / mist, the shadow-rate rule, and the defaults;
  - **t48** updated for the new defaults, presets and steps, plus the v0.93 migration;
  - **t491** accepts the newer save version.

## v0.92.1 – 2D trees without the shimmer

- **2D tree sprites (Trees MIXED / 2D ONLY)** no longer crawl and shimmer at their edges. There were two causes:
  - **A dark fringe in the mips.** The atlas canvas stores black under its empty texels. The GPU-built mips averaged that black into every tree edge, and bilinear filtering pulled it in, so every edge had a dark rim that flickered as you moved.
  - **A hard one-pixel alpha cut** that stair-stepped.
- **The fix:**
  - **sprAtlas** builds the atlas's own mip chain at load. Each level is a 2 x 2 box of the one above, in premultiplied linear light. The colour is grown 2 texels out under alpha 0. The four 256 px cells sit on 256 px boundaries, so a level never mixes two trees, with no bleed between cells.
  - **With Anti-aliasing MSAA (the default), alpha to coverage.** The alpha cut is spread over one pixel (fwidth) and MSAA turns it into coverage, so edges are antialiased like geometry. With MSAA OFF it's the old alpha test, on the cleaner mips.
  - **4x anisotropic filtering** (was 2x).
  - The v0.88 distance fade, the mip-aware alpha boost and the cut are unchanged.
- **Measured** (headless, 1280 x 720, MSAA 4x, 2D ONLY; mean colour change per pixel when the view turns 0.02°, the trees' share once the no-sprite baseline is taken off):
  - near: 0.76 -> 0.32;
  - mid: 1.51 -> 0.76;
  - far: 1.76 -> 0.94.
  - So about half the shimmer is gone. Pixels flipping hard (> 60 levels) went 0.31 / 0.59 / 0.72 % -> 0.26 / 0.26 / 0.29 %.
  - Distant conifers look a touch lighter, because the black rim is gone.
- **Cost:** nothing per frame on Quest 3. Alpha to coverage is resolved on-chip with the MSAA that is already on. It adds one fwidth per sprite fragment, and 4x anisotropy on one 512 px texture. One-off: about 0.1 s at load to build the mips (desktop). Texture memory is the same as before.
- Test **t921**:
  - the 10-level chain, trilinear, 4x;
  - no black under empty edge texels (levels 0 and 3);
  - nothing on the cell seams down to level 4;
  - A2C on with MSAA and off without it;
  - a clean console.

## v0.92 – item weight

- **What you carry has weight (VR).** A held item now trails your controller on a critically damped spring, so a heavier item follows more slowly, and it sags by its weight. Your glove is drawn on it the whole time.
  - The spring runs in the rig frame, so the Cub's motion doesn't drag it. Stiffness is 140 / sqrt(1 + kg / 3) rad/s; sag is 4 cm x kg / (kg + 15); the lag is capped at 6 cm and 15°.
  - In a quick 30 cm swing, an 8 lb parcel trails 1.4 cm and a 55 lb cement bag 3.6 cm. Held still, a 50 lb sack sits 2.4 cm low.
  - Covered: cargo (a carried stack counts all its pieces), drop bundles, hangar parts and the rifle (3.4 kg, 7 mm of sag).
  - A two-hand piece (outboard, generator, deer) takes half its weight in each hand and is drawn with both hands' average. Both gloves stay on it.
  - The rifle in two hands trails less (1.2 vs 1.6 cm), and there's **no offset when shouldered**, so the cheek weld and sight line stay exact. A hand on the lever loop rides with the rifle.
  - Rounds, binoculars, the map, the card, the mic and cockpit controls weigh nothing.
- **Drawn only.** The weighed-down poses are set just for `renderer.render` and put back straight after (wtApply / wtRestore). Every grab, aim, shot, load, stack and drop test still uses the controller. The physics md5 is unchanged.
- **Settings > CONTROLS > Item weight** ON (default) / OFF, saved. OFF draws exactly what v0.91.3 drew.
- Test **t92** (14/14):
  - the default and the menu row;
  - the sack's sag, straight down, while its real pose stays in the hand;
  - OFF gives an exact zero offset;
  - mid-swing, the glove is drawn on the item exactly as it holds it;
  - heavy trails more than light, and both settle;
  - letting go clears the offset;
  - two-hand: half the weight a hand, both gloves on it;
  - the rifle: one hand vs two hands, and shouldered = none;
  - nothing heavy = nothing offset.

## v0.91.3 – a smaller virtual-stock zone

- **Rifle (VR):** the virtual stock now starts to pull the rifle onto your cheek only when the grip hand comes within **8 cm** of the shoulder point (20 cm in front of the eye, 6 cm below it), and it is fully in within 2.5 cm. It was 14 cm and 4 cm, so a rifle carried near your face no longer snaps to the shoulder. The spring, rate caps and cheek weld are unchanged (GUN.stockEngage 0.08, stockFull 0.025).
- Test **t913**: fully shouldered at 0 and 2 cm; partly at 5 cm; none at 10 and 13 cm in any direction, where v0.91.2 still pulled it in (0.32 at 10 cm). t844's cheek weld still passes.

## v0.91.2 – a smaller ammo-pouch zone

- **Belt pouch (VR):** the grab zone that hands you a round is now a 10 cm ball round the pouch (it was 24 cm, a 48 cm ball round a 9 x 8 x 4 cm pouch). A grab low across the belt now gets the rifle or nothing instead of a round. The same zone serves the keep-squeezing reload.
- Test **t912**: a grab on the pouch or 8 cm off it takes a round; 13 cm and 20 cm off (where v0.91.1 still gave one) does not; the rifle's forend held low across the belt is grabbed as the forend. t771's sloppy-hand reload now reaches 7 cm round the pouch (was 14 cm).

## v0.91.1 – the version in the menu header

- The menu's tab row now ends with the game's version (**v0.91.1**), right-aligned in the header. The tabs are a little narrower (140 px) to make room. The desktop info line shows the same version (it still said v0.84).
- One constant, `BP_VERSION`. Test **t911**: it equals the newest CHANGELOG entry and the info line, it sits clear of the last tab, and every tab still hits.
- The Graphics > Trees note is shorter (*MIXED: 3D near, 2D far; 2D ONLY: all 2D*). Since v0.88 it had run under its button.

## v0.91 – Pose Lab holds look in the game exactly as in the Pose Lab

Physics untouched (md5 unchanged). Neil's report: the left hand on the rifle forend (his Pose Lab picture), the binoculars and the round look different in the game.
- **Root cause:** the glove mesh is built in its bind pose with fingers straight and the thumb resting (`gloveBuild`: curls 0, thumb 0), and the game skins it on that pose. Pose Lab 2 builds the same mesh but takes its bind frames from its posing state (`mkSt`: curls 0.2, thumb lifted). So the lab drew every finger and thumb segment off its bone, by up to 4.6 cm at the tips. The pose data was never wrong: the game's bones match Neil's codes to the digit (his forend code = `POSE_LAB.rifleSupL`). What he saw and what the game drew just disagreed.
- **The fix (game side, so nothing he posed changes):** while a Pose Lab hold is on, the glove's finger and thumb bones (2–16) are skinned on the lab's bind frames, eased in and out with the hold (0.1 s, or with the grip blend for the park brake). The bones themselves, and so every contact, hit test and tip, are unchanged. The joint quaternions are now normalised as the lab reads them. Cost: 15 extra matrix products per hand per frame, only while a Pose Lab hold is held.
- **Park brake:** the game no longer pulls the coded thumb onto the T-bar (v0.88.3), because the lab never showed that pull. It is drawn as Neil posed it: fingers on the bar, thumb about 9 mm off it.
- Test **t91** compares all 18 POSE_LAB holds, every bone's skin matrix in hand space: game vs the Pose Lab is now 0.00000 (it was up to 0.63). The rifle forend L, the round and the binoculars also go through the live controller path. t46 now measures and prints the park brake like Neil's other holds.

## v0.90.1 – suite fixes after v0.90: stepping out of the Cub, the Caribou Reach site, kit-site dressing

Physics untouched (md5 unchanged). Found by the full suite run after v0.90.
- **Getting out of the Cub (bug from v0.90):** the v0.90 deep-water check in `exitPlane` swallowed the line that puts you beside the plane. Stepping out left you wherever you last stood on foot, and you faced the wrong way. The line is back, and t90 now checks that you stand by the Cub after beaching (it fails on v0.90).
- **CARIBOU REACH** moved down the river to (-42, -4360). It was 629 m from the LOWER RIVER airdrop camp, and drop sites keep 900 m+ from any strip; it is now about 1.1 km away, on the same 17 m river straight.
- **Kit-site dressing:** float beaches get beach dressing (rocks and bleached driftwood, no grass border or stumps). The snow strips get rocks only (no grass, stumps or logs on a glacier).
- Tests (outside the repo): t50/t52h/t56 expect 28 boards; t52/t76 count the 5 kit sites (camp mesh budget 14k tris, 29 strip dressings) and leave them out of the wheel-strip loops; t52h flies a full 250 lb+ feed load, because the first FEED job drawn changed with the v0.90 job pool (the physics is the same: 295 lb rolls 192 m, as in v0.89).

## v0.90 – gear kits: amphibious floats and wheel-skis

Physics for the stock wheels untouched (md5 unchanged). Everything new runs only when a kit is fitted (`a.gk`).
- **Hangar board rows 6-7:** the amphibious floats ($7,800) and wheel-skis ($2,600) are now on sale. Buy one and the crew fits it with **FIT**; **WHEELS** puts the stock gear back. It works only at home, stopped, with the engine off and the cargo out. The kit, owned kits and the wheel switch are saved.
- **Floats physics:** two pontoons with 10 keel points each. Each point gets:
  - buoyancy and heave damping;
  - planing lift (forebody stronger than the afterbody);
  - skin drag plus wave drag with a hump near 5 m/s that falls away on the step;
  - keel side drag, plus water rudders at the sterns.

  On land the floats skid on their keels. Hard water entry (over about 800 fpm) breaks the struts, and a wingtip, prop or airframe in the water is a crash.
- **Floats weight and drag:** +250 lb at +9 in, CD0 +0.018. Measured in gk-test:

  | | Wheels | Floats | Skis |
  |---|---|---|---|
  | Full-power cruise | 106 mph | 93 mph | 102 mph |
  | Takeoff | strip 121 m | water ~220 m / 19.5 s, liftoff 53 mph; strip (wheels down) 167 m | — |
- **Amphibs:** the wheels retract into the floats (**;** or the blue cockpit toggle). Wheels down onto water above 5 m/s flips the Cub. Wheels down at a walk is the ramp, rolling on the lake bed.
- **Water:** the lakes and the main river (17 m ribbon) count as water for the floats. You can't step out into water deeper than 0.6 m: beach it and wade ashore. The old "ran into the lake" crash now applies only without floats.
- **Wheel-skis:** +55 lb, CD0 +0.005. On snow faces (the terrain's own snow rule), the skis take over: mu 0.45, rolling 0.03, and no brakes. On other ground the tyres roll as normal.
- **Models:** low-poly vertex-coloured models:
  - aluminium pontoons with a blue stripe, N-struts, spreader bars and water rudders;
  - amphib wheels that slide down and up over 1.5 s;
  - skis riding the axles, with a steering tail ski.

  The stock legs hide under the floats.
- **Five kit sites** (offered as jobs only once you own that kit, so a stock Cub's job pool is unchanged):
  - **Floats:** East Lake Cove (Fishing Lodge), NW Lake West (Canoe Outfitter) and Caribou Reach (River Guides, on a straight 260 m reach).
  - **Skis:** North Icefield (Glacier Survey) and West Glacier (Heli-Ski Hut, 5% uphill).
- **Tests:** new **gk-test.mjs** (physics, 13 checks) and **t90** (game, 15 checks). t57 is updated for the kits being on sale.

## v0.89 – near shadow casters for trees, rocks and town props

Physics untouched (md5 unchanged).
- **Only what is near you casts:** with Shadows LOW / HIGH, the streamed 3D trees, rocks and town buildings/props used to draw *every* uploaded instance into the shadow map (thousands of trees for a ±28 m box). Each set now has a small shadow-only copy holding just the instances inside the (padded) shadow box. It is refilled when the box re-tests (every half box) or the chunks rebuild, which takes about 0.1 ms. In the main pass the copy draws no instances, so it adds no GL draws. The full sets stay vertex/near-lit as before, and only take shadows while one of their pieces is inside the box. Scenery batch cells cast only when near. Clouds (1 km up) never cast.
- **Shadow pass, headless (calls / triangles), v0.88 → v0.89:**

  | Spot | LOW | HIGH |
  |---|---|---|
  | Home strip | 76/178k → 56/42k | 77/178k → 62/53k |
  | Among trees | 31/156k → 13/24k | 34/159k → 21/29k |
  | Town, 8 m up | 32/135k → 13/32k | 32/135k → 16/32k |
  | 30 m | 67/175k → 51/44k | 77/177k → 62/57k |
  | 300 m | 31/145k → 9/24k | 31/145k → 9/24k |

  The main pass is unchanged (same calls and triangles). The picture is pixel-identical to v0.88 at every spot.
- New test **t89** (55 checks): pixel diff vs v0.88 casting, every in-box instance is in its copy, main pass unchanged, far sets don't receive, no clouds, and OFF → LOW toggling.

## v0.88.3 – park brake: Neil's fist back, thumb on the bar (corrects v0.88.2)

Physics untouched (md5 unchanged).
- **What t46 really measured:** a Pose Lab hold skips the grip solver, so the shape the test measured against was the *previous* control's. The "1.6 cm inside" was not real. Measured against the T-bar itself, Neil's fist touches it, wraps it (2 fingers in contact) and nothing is inside. Only the **thumb floated 1.6 cm off** the bar.
- **Fix:** his fist and hand frame as coded, with the thumb tip pulled onto the bar (0.5 mm). The same applies to either hand, and the hand rides the handle's frame over the whole pull. v0.88.2's re-curled fingers (a straight-fingered hook) are undone.
- **t46** rebuilds the control's shape for Pose Lab holds before measuring. It applies its contact rules to the solver's grips and to the grip-state park brake hold. Neil's per-joint holds (his own fingers, checked by t871) are only measured and printed: nozzle, clipboard, map R, rifle forend, binoculars R. Nozzle t45: unchanged from v0.88.2 (a test fix; the game was right).
- Tests: t46 15/15, t871 64/64, t845 19/19, t84, t45.

## v0.88.2 – the park brake grip; t45 / t46 fixed

Physics untouched (md5 unchanged).
- **Park brake T-handle (superseded by v0.88.3):** in v0.87.1, Neil's grip-mode-G hold put his hand frame on the handle but kept the old frame's fist, so the fingers sank 1.6 cm into the T-bar and the thumb 9 mm. Now the game curls the fingers and places the thumb onto the bar from his hand frame, the way mode G means. They touch it, wrap it (3 fingers in contact) and stay out of it. The hand rides the handle's frame, so the grip is the same over the whole 3.5 cm pull. His hand position is unchanged. (`gripCurl` is split out of `gripSolve`; only grip-state Pose Lab entries use it, and only pbrk L / R has one.)
- **Fuel nozzle (test fix, the game was right):** t45 put the *hand* where the old hold had the spout. With Neil's v0.87.1 nozzle hold, that left the spout 15 cm off the far cap and the hose end past its 9 m, so the hose let go. The test now puts the spout in the cap, pointing down with the hose toward the drum, and the hand goes wherever his hold puts it. From the default home parking, the far (right) cap is reachable with 0.54 m of hose to spare. It fills to 36 gal and stops when pulled out, and is refused when the Cub is 400 m away.
- Tests: t46 15/15, t45 15/15, t871, t845, t84, t844.

## v0.88.1 – carry a stack of parcels

Neil couldn't stack packages while carrying them. This was never broken: in-hand stacking was never built. v0.74 / v0.77.9 stack only in the Cub's bay. A hand that held a piece refused any second grab, and the free hand just took a second piece of its own. Neither the v0.84.2 grip-only change nor the v0.87.1 Pose Lab holds is involved. Physics untouched (md5 unchanged).
- **Carry a stack (VR):** while one hand carries a piece, grab another with your free hand and it goes on top of the carried one. The free hand is empty again, so you can keep going.
- **Overloading only warns:** HEAVY over 35 lb, OVERLOADED: SLOW GOING over 80 lb, TALL STACK over 1.1 m. Walking slows to 0.8x / 0.5x as in v0.52.
- **Taking pieces off:** a free hand takes the top piece off the stack (a piece lying nearby wins over your own stack's top).
- **Letting go:** over the Cub, every piece loads and stacks in the bay (v0.77.9 placement; W&B counts all of it). On the ground, they land as a pile: falling pieces now come to rest on a piece under them. Lifting the bottom of a pile drops what was on it, and save / load keeps a pile.
- Two-hand pieces and desktop E carrying are unchanged.
- Test t881: grab-based, through handGrab / handRelease: stack 2, 3 and 4 pieces (107 lb overload), the stack rides the hand, take the top off, a pile on the ground, save / load, lift the bottom, let go over the rear seat (all 3 load, stacked, W&B), and a single carry as before. Bay stacking: t74, t779.

## v0.88 – Trees: 3D ONLY / MIXED / 2D ONLY, and close 2D trees no longer pop

Neil saw the DENSE forest's close 2D trees vanish and come back. Physics untouched (md5 unchanged).
- **Causes (three):**
  1. **A packing bug from v0.47.** When a chunk re-packed its visible instances, the slots past the new count kept stale copies. Some trees were drawn twice while others were dropped until the next rebuild.
  2. **Auto resolution in VR.** Each forest step (75 % / 55 %) re-thinned *all* sprites, so 20–36 % of the close ones vanished at once.
  3. **The near ring and the 2D LOD were decided on the CPU** in 40 m rebuild steps, so whole groups switched at once as you walked or flew low.
- **Fix:** each sprite's visibility is now decided per frame on the GPU: its own near fade (MIXED), the far thinning and the auto-res fade past 900 m, all smooth with distance. The CPU only uploads a superset that covers every point until the next rebuild, and the packing bug is fixed. Turning your head never rebuilds anything.
- **Graphics → Trees** (replaces v0.78 Forest NORMAL / DENSE; saved in `bp_gfx`; the default is unchanged):
  - **3D ONLY** (default): today's NORMAL look.
  - **MIXED**: the old DENSE, 3D trees near you plus about 50k 2D trees farther out.
  - **2D ONLY**: every tree is 2D, about 1.5x denser than DENSE. Fewer draw calls, since the 3D tree meshes are gone.
  - The old "Trees" density row is now called **Tree density** (OFF / SPARSE / MEDIUM / FULL).
- **Cost** (headless, the same spot, calls / triangles):

  | Mode | On foot | Aerial |
  |---|---|---|
  | v0.87.2 DENSE | 31 / 226k | 31 / 218k |
  | MIXED | 31 / 262k | 31 / 258k |
  | 2D ONLY | 23 / 243k | 23 / 246k |
  | 3D ONLY | 27 / 151k (unchanged) | 27 / 145k (unchanged) |

  A sprite rebuild takes about 3–7 ms on the CPU, at most every 40 m (more when high). The GPU cost per hidden sprite is 8 collapsed vertices and no fragments.
- Test t88: walking 150 m in 1 m steps (MIXED and 2D ONLY), head turns, auto-res steps, low flight at 60 m, the superset check (nothing the shader shows is missing), the packing check, the modes and budget, and the saved setting. t78 is updated for the new row.

## v0.87.2 – Neil's clipboard hold; his left-hand binocular and round codes

Three more Pose Lab codes from Neil, through the same `POSE_LAB` table. Physics untouched (md5 unchanged).
- **Clipboard (left hand, every joint, mirrored for the right):** the board sits in your hand where Neil put it (still drawn at 1.2x), and the glove pinches its lower outer corner. The trigger still turns the pages, and the desktop reading view is unchanged. **Reading in VR:** with this hold, the page faces you when you raise the controller about 80–90° (it used to face you with the controller level, as in v0.84.3).
- **Binoculars (left hand, mode G):** the same p, q and joints as v0.87.1. Mode G is only the lab's "as game" finger button and changes nothing in the lab or the game: the lab renders are pixel-identical. The zoom view and the thumb-side eyepieces are as before.
- **Rifle round (left hand, mode G, every joint):** now Neil's own left-hand code instead of the mirror of roundR. It has the same values, so nothing moves (pixel-identical in the lab). Loading at the gate works with either hand.
- **Fix (v0.87.1):** with the map in both hands, the sheet again sits between the two pinches, level and facing you, as in v0.87. v0.87.1 placed it halfway between the two one-hand holds, which could turn it away from you. Each glove still rides its corner in Neil's hold.
- Tests: t871 covers the clipboard (both hands, the pinch grip, 1.2x, the pages). t843 checks that Neil's clipboard hold reads face-on and upright when raised. t772 allows Neil's map pinch (5.4 cm from the old pinch point, still on the margin).

## v0.87.1 – Neil's Pose Lab holds in the game (8 poses + mirrors)

Neil set eight holds in the Pose Lab (posetool.html) and sent the codes. The game now reads them through a new hook: `POSE_LAB` (item in glove hand space + 15 per-joint finger rotations J, or grip-state fingers), `plSolve` (replaces gripSolve for a gripped control that has an entry) and `plFingers` (the J bones after buildHand, eased in and out over 0.1 s). Every hold is mirrored for the other hand (p.x = −p.x, q = (x, −y, −z, w), the same J). Holds with no entry are exactly v0.87's. Physics untouched (md5 unchanged).
- **Rifle round (right hand, set by Neil):** pinched in the curled fingers, the tip ahead. The round now sits where the lab put it (it was RND_HOLD); loading through the gate is as forgiving as before.
- **Rifle forend (left hand):** the support hand sits 33 cm down the bore from the grip (v0.87: about 27 cm). Neil slid it about 6 cm toward the muzzle; it is still on the wood (the forend runs to about 45 cm, the muzzle is at 70 cm). It is not a frame or sign mismatch: the game and the lab render match. Letting go of the wrist still leaves the rifle in the forend hand.
- **Binoculars (left hand):** the same place as v0.84 (eyepieces on the thumb side, q = [1,0,0,0] = the game's own turn, no flip); only the fingers are new. The binocular view still comes up at your eyes.
- **Map (left hand):** the glove on the sheet's lower-left corner (right hand: lower right). Held in both hands, the sheet sits halfway between the two one-hand holds.
- **Checklist card (left hand):** the card now rides the hand where Neil put it (still drawn at 1.3x). It no longer turns to face your eye.
- **Hand mic (left hand):** MIC_HOLD's turn, 8.8 mm toward the back of the hand, with Neil's fist. The coiled cord stays on the handset. (The mic still doesn't transmit; nothing about push-to-talk changed.)
- **Park brake T-handle (left hand, grip mode G):** the game's fist on Neil's hand position. The hand stays on the handle through the whole 5 cm pull.
- **Fuel nozzle (left hand, every joint):** the nozzle hangs off the controller where the lab put it. The hose inlet and the spout ride it, so the hose stays on and refuelling at a wing cap works as before.
- **Pose Lab:** refreshed from v0.87.1. Its defaults are now these holds (per-joint J), so opening an item shows what the game does.
- Tests: new t871 (every pose lands as coded, the fingers are Neil's joints, the mirrors, and with no entries every hold matches v0.87). t82 allows the 9 mm mic offset; t845's palm proxy allows Neil's brake hold (bar 2 cm further into the fingers); t771 checks the forend hand is on the wood instead of palm-up.

## v0.87 – Ground texture: five real tiling surface textures

Neil, on v0.86: "I mean actual different texture tiles not just colours." Graphics only; physics untouched (md5 unchanged). The default (GRAIN) is exactly v0.86: same materials, same shaders.
- **New setting:** GRAPHICS → **Ground texture** (under Ground style): GRAIN (current), MEADOW, RED GRAVEL, LUSH, PAINTERLY, DRY GRASS. Saved in `bp_gfx`; `?gtex=1`…`5` picks one for testing. It shows with Terrain shading FAST+GRAIN (the default) or FULL.
  - **MEADOW:** dense grass blades; soil with small stones and stray blades; rock with lichen flecks and cracks.
  - **RED GRAVEL:** spinifex hummocks on sand; dense angular red gravel; cracked, banded sandstone.
  - **LUSH:** clover, broad leaves and lush blades; wet leaf litter; mossy basalt.
  - **PAINTERLY:** a stylised low-poly tile made of flat-toned jittered triangle facets with brush dabs, and big angular facets on rock.
  - **DRY GRASS:** leaf litter and moss under the green; dry tussock and straw with a few fallen leaves; scree.
- **How it works:** each set is one 512 px RGB tile. R is the surface for green ground, G for warm ground (soil, gravel, straw) and B for grey ground (rock). The ground still takes **one** texture sample a pixel, the same sample the grain used. The face's vertex colour picks the channel (saturation for rock, green over red for grass), which costs a few ALU ops. Each channel is normalised to the same mean and contrast, so from a distance it averages to the same brightness as the grain look, with no repeat pattern. There are no low-frequency blobs in the tiles, plus mipmaps, and anisotropy stays at 2 or 4 as before.
- **Assets:** all five sets are drawn procedurally in code (blades, pebbles, leaves, cracks, facets, brush dabs and tileable noise). Nothing is downloaded and there are no third-party files or licences.
- **Cost:** draw calls and triangles are identical to GRAIN. There's one extra texture on the GPU: 512 × 512 RGBA with mipmaps, about 1.4 MB. The inner tiles and the ring share it through one Source, and it is freed when you go back to GRAIN. The patched ground shaders compile once when you first pick a set (8 programs, built before the swap, async where the browser can), and changing sets after that compiles nothing. Measured at the home strip cockpit and about 210 m up, with shadows OFF and LOW: render time is equal or lower within noise on this box (a software renderer).
- **No hitch:** the tile is drawn in a Web Worker with an OffscreenCanvas (there's a main-thread fallback). The texture is uploaded, the shaders are compiled, and only then are the materials swapped. The heaviest frame was about 3 ms on this box. A set chosen at load (saved, or from `?gtex=`) is built before the first frame.
- Strips, roads, rivers and the grass tufts keep their own textures and colours.
- Test: `t87` (new) covers the default being untouched, each set built over frames and swapped only when ready (+1 texture, same draws, no new programs after the first set), every terrain and shadow setting staying stable, shadows LOW tile crossings compiling nothing, the texture being freed on return to GRAIN, a change mid-build landing on the last choice, saving from the menu, and `?gtex=2`.

## v0.86 – Ground style: five looks for the land, same frame cost

Neil: "Could we look at sampling different ground textures? Can you send me 5 different styles but I don't want to compromise frame rate." Graphics only; physics untouched (md5 unchanged). The default (VALLEY) looks exactly as before.
- **New setting:** GRAPHICS → **Ground style** (under Terrain shading): VALLEY (the current look), OUTBACK, TROPICAL, FACETED, GOLDEN. Saved with the other graphics settings (`bp_gfx`). `?ground=a`…`e` picks one for testing.
  - **VALLEY:** the original green patchwork, conifer slopes, grey rock and snow.
  - **OUTBACK:** red earth, ochre, spinifex and saltbush paddocks, dusty eucalypt scrub, red rock faces, bleached sandstone in place of snow, and pale gravel roads.
  - **TROPICAL:** sugar cane, lush pasture and red volcanic soil, dark rainforest slopes, wet basalt, moss in place of snow, and red-dirt roads.
  - **FACETED:** a flat-shaded, low-poly look with no colour jitter. Forest is banded by height and slope, rock by slope, the paddocks use three flat tones, and the grain is flat so each face reads as one colour.
  - **GOLDEN:** straw, wheat, stubble and fallow paddocks, autumn forest (rust, gold and evergreen), warm grey rock, snow, and pale gravel roads.
- **Why it costs nothing:** a style only rewrites the ground's per-face vertex colours, swaps the 64 px grain image inside the same texture object, and sets the dirt-road colour. There's no new texture, sampler, material, shader program, pass or draw call. It works the same with FAST, FAST+GRAIN and FULL, and with the v0.85.1 near-shadow tiles. Measured with `renderer.info` at the home strip cockpit and about 210 m up, with shadows OFF and LOW: programs (133 / 160), textures, geometries, draw calls and triangles are identical to v0.85.1 for every style. Render time is the same within noise.
- **No hitch:** a switch recolours about 3000 ground faces a frame (`gsTick`, from `vlTick`), and each whole tile swaps when it's done, in about 20 frames. Switching back to VALLEY restores the saved build-time colours and the original grain canvas exactly. The world's `rand()` stream is untouched (each style has its own hash). A style chosen at load (saved, or from `?ground=`) is applied before the first frame. The first switch keeps one copy of the original colours in JS (about 3 MB); GPU memory is unchanged.
- Strips, rivers, lakes, trees, towns and the grass tufts keep their own colours. The strips stay readable on every style.
- Test: `t86` (new) covers the default being untouched, every style changing colours over several slices with the same programs, textures, geometries and draws, five distinct looks, an exact round trip back to VALLEY (even mid-switch), no new programs across all terrain and shadow settings, saving from the menu, and `?ground=c`.

## v0.85.1 – cheaper shadows: only near the shadow box (perf audit #8)

Neil: "Go 8". Graphics only; physics untouched (md5 unchanged). Shadows OFF (the default) is unchanged.
- **What changed:** with Shadows LOW / HIGH the ground used to go per-pixel Lambert everywhere, and every ground tile and static-scenery batch cell ran the shadow lookup, though the shadow box is only ±28 m (LOW) or ±64 m (HIGH). Now `shNearUpdate` (called from `gfxShadowFollow`) tests the five ground meshes (four 3 km inner tiles and the outer ring) and the world's batch cells against the shadow camera's box, both in light space and in world bounds. Only the ones it touches get `receiveShadow`, and only those ground tiles go per-pixel; the rest stay on the vertex-lit `vlTwin`.
  - Cheap: it re-tests only after the box moves half its size or the sun turns, with the box padded so nothing is missed in between. That is 32 bounding-box tests, and `receiveShadow` is a uniform in three r160, so there's no recompile.
  - `vlWant()` no longer looks at shadows; the per-tile choice is in `vlApply`. FAST + shadows uses a grain-free Lambert twin (`vlLam`) under the box, so it matches the grain-free vertex-lit tiles around it.
  - `shPrewarm` compiles all four ground looks when shadows or Terrain shading change, so crossing a tile edge in flight never compiles a shader (tested: program count constant).
  - The Cub, props, trees and towns receive exactly as before.
- **No seam:** the vertex-lit ground uses the same maths as Lambert. Rendering the same frame with the far tiles vertex-lit and with every tile per-pixel differs by at most 0.08 % of pixels: scattered depth-precision specks on far fence or power lines, nothing along the tile edge.
- **Measured (SwiftShader, 800×450, frozen sim):**
  - Per-pixel ground tiles with shadows on dropped from 5 of 5 to 1 over open country, 2 at a tile corner and 4 at the home strip. The home strip sits on the corner of the four inner tiles.
  - World batch cells taking shadows dropped from 27 to 0–3.
  - Desktop frame times are within noise. The gain is GPU fill on Quest and needs a headset check.
- **Tests:** new t851 (13 checks: near-only receive at the home strip, over terrain and over the ring; nothing in the box missed; HIGH; no compile crossing tiles; no seam; OFF/LOW/HIGH and FAST/FULL round trips). t48's "shadows force Lambert" check is updated to the new rule.

## v0.85 – the new rifle model on the v0.44 rifle

Neil: keep the v0.84.4–v0.84.7 rifle interaction exactly as it is, but bring the new Synty-style model back. Visuals only: no mechanic, point or number changed (GUN, RECOIL2, RF, EYE_R, grips, lever, gate, bolt).
- **How it is mapped:** the v0.44 groups (Lever, Hammer, Trigger, LoadingGate, bolt, Muzzle) still do the work. `rflSkin` loads assets/lever-rifle.glb, hides the v0.44 meshes and maps each GLB part into v0.44 rifle space:
  - The rear notch and front bead land exactly on the v0.44 sight line (uniform scale 0.967, +12 mm up). The eye relief therefore stays v0.44's.
  - Behind the stock wrist the buttstock is stretched to the v0.44 butt (same length of pull).
  - The lever's arm is lengthened so it pivots on the v0.44 lever axis with its loop where the v0.44 loop was, which is where the lever hand's grip lands.
  - The hammer sits on its own pin and turns with the v0.44 hammer, its top cut 5 mm under the sight line.
  - The trigger blade sits on the v0.44 trigger pin (mirrored fore-aft as in v0.67). The loading gate is centred on the v0.44 gate.
  - The muzzle flash stays at the v0.44 muzzle, 4 mm inside the model's barrel end. The v0.44 bolt stays (the model has none) and slides out of the receiver's rear.
  - If the file fails to load, the v0.44 model stays.
- **Trigger hand:** on the model's narrower wrist, the middle, ring and little fingers now curl until they touch it (`rflCurl`, as the cockpit grips do), never less than the lab pose.
- **Parking brake:** the yellow ring now rides the pulled-out T-handle (it stayed at the home spot).
- Tests: t845 has a new ring check (19/0). Rifle tests unchanged and passing (see the commit). Physics md5 unchanged.

## v0.84.7 – binoculars in the headset: the frame goes to the headset again

Neil: on v0.84.6 the binoculars were still broken in VR when the 7× view came up. Desktop tests didn't show it. A code review of the XR path against three.js r160 found:
1. **(root cause) The 7× pass dropped the XR framebuffer.** Each XR frame, three.js binds the headset layer's framebuffer with `setRenderTarget(xrTarget)` before our loop runs. binoRender drew the 7× picture into its render target and then called `setRenderTarget(null)`. In a headset that sent the rest of the frame, the whole scene and the mask, to the page canvas instead of the headset. So whenever the view was up, the headset got no new frame: it froze or judder-reprojected the last one. On desktop, null *is* the canvas, which is why no desktop test caught it. Fix: save the render target we found and put it back.
2. **The raise test used last frame's head.** `camera` only gets the XR pose inside `renderer.render()`, so the 12 / 16 cm test compared this frame's controllers with last frame's head. That's noise at the threshold whenever you move your head. Fix: it reads this frame's XR viewer pose (`binoHead`, the same as the 7× camera).
- Checked and fine: the 7× pass turns `xr.enabled` off (a plain camera into the render target, no ArrayCamera); the mask is a camera child, and three's `updateCamera` updates its children before drawing, so it's this frame's pose; the picture is rendered every frame (the 0.4 s timer is only the deer/site readout); the picture is mono from the eyes' midpoint; the shadow map is not re-rendered for the pass; foveation only affects the XR layer.
- Tests: t846 has 2 new checks (11/0; the v0.84.6 build fails both). t671 15/0, t7710 11/0, t53 34/0. Physics md5 unchanged.

## v0.84.6 – binoculars: no jitter at the eyes; rifle finger curl fixed

Neil: the grip is right now, but raising the binoculars to the eyes made the view jitter.
- **Hysteresis and debounce:** the 7× view comes up inside 12 cm and now stays up out to 16 cm (was 15). Either change needs 0.12 s of net "wanting" it; frames that don't want it count the timer back down. With ±1.2 cm of noise and a one-frame 6 cm tracking spike every 9th frame, v0.84.5 changed state 42 times in 5 s; v0.84.6 changes twice (up, then down when you lower them). See qa-v086-bino-threshold.png.
- **Steadier view:** it is still rendered from your head every frame. The slow hand nudge (a quarter of the turn, at most 3°, 0.45 s lag) now follows the binoculars' own line of sight, which is also right for a two-hand hold. Since the v0.84.1 flip the controller's -z points back at your face, so it no longer feeds the nudge. Its time step is capped at 1/30 s, so a slow frame can't let a chunk of hand shake through.
- **Rifle fix (v0.84.4 bug):** in rflLabSolve the glove finger angles, thumb target and cuff bend, and in the forend-only hold the stock reset, were on the same line as a trailing comment, so they never ran. The rifle gloves held flat hands. They are on their own lines now, and the fingers curl round the wrist and forend again.
- Tests: new t846 (9/0; the v0.84.5 build fails 4: debounce, the 16 cm exit, the tracking-spike blink). t671 waits out the debounce. t7710 drives the nudge through the binoculars' pose and measures it against their own turn. Physics md5 unchanged.

## v0.84.5 – the parking brake slides on its shaft

Neil: pulled out, the T-handle floated in the air, detached from its mount.
- **Shaft and sleeve:** a sleeve runs from the bezel back through the bracket, and the steel shaft is 7.5 cm long. Fully out (5 cm, up from 3.5), 1.5 cm of shaft is still in the sleeve, and the visible stretch connects the T-bar to the collar. The T-bar is now a hand wide (7 cm).
- **Moves with the hand:** while you grip it, the handle follows your hand along the shaft axis, clamped to 0–5 cm. Past 80 % it clicks in to the set detent (sound and haptic); pushed back under 20 % it releases. Let go and it springs to the detent of its state. A grab alone no longer toggles it. Desktop **\\** still toggles.
- **Glove:** one fixed fist pose per hand (overhand, knuckles over the T-bar, fingers wrapped round it), riding the handle through its travel.
- The handle's meshes are kept out of the static cockpit batch, so they are never drawn at the merged (home) position.
- Tests: new t845 (17/0: grab without setting, half out under the hand, set past 80 %, 5 cm stop, shaft still in the sleeve, palm on the bar with the fingers closed, detents, release; both hands). t84 and t7711 now pull the handle instead of tapping it (10/0, 9/0). Physics md5 unchanged.

## v0.84.4 – the rifle: back to the v0.44-full (zombie) version
Neil's headset test of v0.83, item 2. Where the old and new behaviour conflicted, the old wins. The physics block is untouched.
- **Model restored, not kept:** the Synty-style GLB did not map onto the old mechanics. Measured from the grip, its rear sight sat 5.8 cm up (v0.44: 6.2), its eye relief put the eye 10 cm behind the grip (v0.44: 20), its loading gate was 6 cm further forward and its lever pivot was elsewhere, so the sight alignment could not match. The v0.44 carbine is back, built in code exactly as in v0.44-full (`rflBuild44`; `assets/lever-rifle.glb` is no longer loaded): round barrel over a full-length tube, short deep forend, boxy receiver, buckhorn rear sight with a brass bead level 3 cm over the bore, big loop lever, sliding bolt, straight-grip stock, crescent buttplate. Its points are v0.44's: grip (0,0,0), forend -0.3, gate (0.019, 0.002, -0.125), eject port, muzzle -0.705, and the eye (0, 0.062, 0.2). The lever, hammer, trigger and gate are separate moving parts, and the bolt and the fed round move with the stroke as in v0.44.
- **Restored mechanics (v0.44):**
  - **Grip:** the rifle is the controller turned by the grip angle (-40°, adjustable with the right stick in + up / down, 5° steps, saved as `bp_gripPitch`). This replaces the v0.77.5 pose-lab option-B controller-to-rifle offsets.
  - **Two-hand aim:** grip hand to forend hand with `SUPPORT_TILT` (6.1°). The v0.77.1 ease-back blend is gone.
  - **Support grab:** within 30 cm of the forend, instead of "anywhere on the rifle".
  - **Lever by hand:** the other hand can grab the lever loop again (within 7 cm) and stroke it.
  - **Forend only:** with only the forend held, the rifle keeps its exact pose in that hand (v0.44 `forendHold`). The v0.77.6 fixed support offset is gone.
  - **Cheek weld:** the sight line from the eye over the forend hand (or the grip hand), with the eye `CHEEK_Z` behind the grip.
  - **Recoil:** it pivots 4 cm under the grip, moving back to the shoulder pocket as the stock pulls in, with the full rearward kick. This replaces the pivot at the pose-B wrist with a half kick.
- **Kept (identical to v0.44 already, or needed by this game):**
  - The lever stroke (eject at 70 %, lift at 95 %, chamber on close), the B / Y lever button and the flick, the hammer and trigger rules, the 7 + 1 rounds, and gate loading from the belt pouch.
  - Ballistics: 400 m/s, drag, about 2 MOA, zeroed at 50 m (the zero is re-solved for the old sight height). The stock pull, rate caps, blends and one-hand inertia, with the GUN and RECOIL2 numbers unchanged.
  - The Dry Fork ammo counter and economy, deer hunting, the cabin rack, the Cub floor holder and the back slot.
  - The gloves keep the pose-lab hand shapes (finger angles), moved onto the old wrist and forend. They are looks only: the rifle comes off the controller the v0.44 way. The lever-hand pinch is re-pointed at the old loop.
- **Tests:**
  - New t844 (12 checks): the model and points; one hand = controller x grip angle at the grip; grip-angle steps are saved; two-hand bore with `SUPPORT_TILT`; forend-only keeps the pose; regrab the wrist; a full stroke on the loop by hand chambers the next round; the cheek weld puts the eye on the notch-bead line; the 50 m zero; fire, recoil and settle; a B / Y stroke ejects; clean console.
  - t67, t672, t775 and t776 checked the GLB model's nodes and the option-B offsets. They are retired as SUPERSEDED by t844 (originals in bpt/superseded/), as t774 was.
  - t771 A: the support grabs are now near the forend.
  - Two binocular checks still expected the head-aimed binoculars that v0.84.1 removed; they now check the v0.84.1 thumb-side pose (t771 B, t53).

## v0.84.3 – the clipboard held as in Neil's photo
Neil's headset test of v0.83, item 3 (reference: a hand holding a clipboard at its lower-left edge).
- **New hand pose (`gripFixed('board')`, the clipboard only; the paper map keeps its corner pinch):** the board's edge sits in the hand like a controller handle. The finger stack runs up the edge, the thumb is on the front face, the fingers are round the back, and the palm faces in. The left hand holds the lower-left edge and the right hand the lower-right, about 2 cm in from the corner and 5 cm up.
- **Readable at a neutral pose:** the old pinch frame put the page facing away and upside down with the controller level (the page faced the eye at -0.18, its up axis at -0.58). The new frame leaves only the hand's 0.6 rad tilt, less 11°, and a 20° inward turn between the controller and the board. With the controller level, 30 cm below and ahead of your eyes, the page faces you (0.93). Raise it about 45° (forearm up from below, as in the photo) and the board stands upright (up 1.00, no roll), clip at the top. It still turns 1:1 with your hand.
- The knuckles stay outside the board's edge, and the thumb stays off the printed area. The trigger of the holding hand still turns pages.
- **Tests:** new t843 (9 checks): a level controller faces you; raised 45° it is upright and unrolled; the hand is at the lower outer corner; the trigger turns pages; clean console. The v0.84.2 build fails 6 of them. t772: the clipboard pinch is checked against its new point, and the knuckle probe is mirrored for the left hand (10/0). t46 checks the left-edge hold with the left hand (15/0).

## v0.84.2 – cockpit controls need the grip; the parking brake mounted, with its ring
Neil's headset test of v0.83, items 4 and 5.
- **No more AUTO pokes (item 5):** a fingertip pushing into a cockpit control no longer works it. Before, the MASTER rocker, the landing-light toggle and the START button (hold) went off by touch (`ckPoke`), and so did the COM radio's face for a call-out. That code is removed. Every cockpit control now needs a **grip squeeze while the yellow ring is on it**, with either hand: switches, knobs, the mag key, primer, fuel valve, mixture, carb heat, panel light, START (hold grip), the landing light, the parking brake, flaps, trim, stick, throttle, windows, door, the clipboard, the hand mic and the COM radio. The ring is still the hover indicator, and your hands still stop at the panel.
- **COM radio:** with a call-out on the air, your hand on the radio's face shows the ring; grip takes the job (C still works on the desktop). A touch alone does nothing.
- **Parking brake (item 4):** it hung about 4.5 cm under the switch strip with nothing behind it. It now sits on a small black bracket plate that hangs from the strip's lower edge, flush with the panel face, and your hands stop on it like the rest of the panel. It gets the same yellow ring as the other controls (it was the one grip target in the cockpit with no ring).
- **Audit:** every cockpit grip target (`ckTargets`) now has a ring in `hoverRing`. The parking brake was the only one missing; the COM radio was the only other touch-only control and is now a grip target too.
- **Text:** the help line ("every cockpit control needs the grip") and CONTROLS.md (landing light, MASTER, START, COM radio, the parking brake, and a new "v0.84 grip only" paragraph).
- **Tests:** new t84 (10 checks). Fingertips swept through MASTER, the landing light and START without the grip flip nothing and never crank (the v0.84.1 build cranks 72 times). MASTER rings and flips on a grip. The brake rings for each hand and only a grip pulls it. The bracket reaches the strip and is flush with it. The radio ignores a touch and takes the call on a grip. The help text and the console are checked. t44's "fingertip poke flips master" now checks that it doesn't.

## v0.84.1 – binoculars: eyepieces on the thumb side of the hand
Neil's headset test of v0.83, item 1.
- **Back to one fixed pose per hand (v0.77.1), turned end for end:** the binoculars no longer aim from your head through your palm (v0.77.6). Each hand holds them in one fixed pose relative to the controller: its own barrel in the palm, body along the fist, **eyepieces on the thumb / index side**. They are turned 180° about the hand's x axis, so when you bring your thumb ring to your eye (forearm up from below), they are upright and look where your hand points.
- **The glove matches:** the authored hand frame for the binocular grip (`gripFixed('bino')`) gets the same turn. The glove wraps the barrel with the thumb at the eyepiece end. Before this fix it was drawn on the old frame, so the hand looked upside down. With one hand or two, each hand keeps its own side's barrel (right hand on the right barrel).
- **7x view:** unchanged. It comes up within 12 cm of the eyes (7 cm to the side, about 40°), with hysteresis to 15 cm, and the steady head-anchored view and slow hand nudge from v0.77.10 are kept. Because the pose is fixed again, turning the hand about 70° away now takes the view down.
- **Tests:** t69 (12/0) checks that the eyepieces are on the thumb side (body +z along the hand's -Z) and the right hand is on the right barrel. t671 (15/0) zooms at 12 cm with the hand in the thumb-to-eye pose; the head-aim check is replaced by "turned 29°: still up; 69°: down". t7710 (11/0) holds the hand thumb-to-eye. t65 (14/0) and t66 pass. Screenshots: qa-v084-bino-raising.png, qa-v084-bino-side.png, qa-v084-bino-zoomed*.png.
- The help line reads v0.84.

## v0.83 – sound pass: engine, rain fronts, cargo, towns
Neil's approved queue, item (b). Everything is WebAudio synthesis, as before: no audio files. It adds 4 looping noise sources and 2 slow oscillators to the graph; the rest are short one-shots, rate-limited. updateAudio stays well under 0.25 ms a frame. Only sound changes: the physics block is untouched and the md5 is unchanged.
- **Engine:**
  - **Prop thrum:** low noise pulsed at the two-blade pass rate (rpm / 30), rising with power, on the engine's 3D position. It's louder with the windows or door open.
  - **Cabin muffle:** with the windows shut, the engine note is a little duller (low-pass x0.78).
  - **Exhaust pops:** a sharp throttle chop at high rpm (over 1700) gives 2–4 pops from the exhaust stack. A gentle throttle change, or a chop at low rpm, doesn't.
  - **Cooling ticks:** after a run, the hot engine ticks as it cools (metal pings from the cowl), spacing out over 90 s.
- **Rain, tied to the v0.79 fronts** (and the weather's own light rain, through the same `WX.E.rain`):
  - **Drumming:** under a front, rain drums on the Cub's fabric. It's louder at speed (up to 2.5x) and a quieter patter on foot.
  - **Cabin muffle:** in the cabin the rain hiss is duller and lower (low-pass 2.6 kHz). It opens up when you open a window or the door.
  - It fades in and out with the front, and it's dry above the cloud base or outside a front, as before.
- **Cargo:** each piece sounds like what it is and what it weighs: wood (crates, dog and hen crates), metal (fuel cans, nail kegs, the outboard, the generator), soft (sacks, cement and feed bags, the venison, drop bundles), card (parcels, fragile boxes) and hard cases (medicine case, cooler). There are separate sounds for picking it up, setting it down or loading it, and dropping it hard (over 2.5 m/s). Heavier pieces are lower and louder. The belt and the baggage net make a webbing, ratchet and buckle sound.
- **Towns:** within about 220 m of CUTLER, DRY FORK or HOLLIS, on the ground or low (under 60 m), there's a quiet town murmur. Every 3–10 s you hear someone at work somewhere in town: hammering, a screen door, an axe, a dog, hens. It's quieter in the evening, and at night only the odd dog or door. It's ducked under a running engine like the other ambience.
- **Tests:** new t83 (18 checks: the graph; drumming and muffled hiss under a front in the cockpit; windows open = brighter and louder; on foot = open hiss and quieter patter; no rain = no drum; pops on a chop and not on gentle / low-rpm changes; cooling ticks that stop; the Cub state untouched; prop thrum off with the engine off; cargo materials and weights; straps; load and a hard drop; town sounds in CUTLER, fading at the edge, none at home; cost; console). t43, t50, t51, t54, t75, t79 and t82 pass.
- The help line reads v0.83.

## v0.82 – a hand mic with a coiled cord in the Cub
Neil's request: a push-to-talk handset clipped in the cockpit, on a coiled cord that moves with the aircraft. It's visual only: the physics block is untouched and the md5 is unchanged.
- **Where:** the handset hangs on a small clip under the right end of the panel, by the radio, within easy reach of either hand. The cord plugs into a jack under the radio stack. The handset is low-poly: a body, a grille, the red PTT bar on its side and a strain relief.
- **The cord:** a 12-link verlet chain, 2 substeps and 6 constraint passes a frame. It's springy when stretched, soft when bunched, can stretch to about 5x its length before it goes hard, and rests on the floor. It's drawn as a 3-turn-per-link helix of thin wire round a Catmull-Rom curve through the chain: 3-sided rings, about 1.3k triangles, one draw call, rebuilt in place (dynamic buffer, no garbage). It costs about 0.05 ms a frame.
- **It moves with the Cub:** the chain feels gravity minus the Cub's own acceleration, measured from its velocity change and turned into the cabin's axes. So it swings out in turns, sags in pull-ups, floats in pushovers, jiggles in turbulence and bounces on rough ground and touchdowns. Only what you see changes.
- **Grab it:** squeeze either hand on it (the hover ring shows) and it rides in your fist with the cord stretching after it. Let go anywhere and it snaps back onto its clip in about 0.14 s (with a clack). The other hand can take it over without dropping it. A reset (R) and climbing out also put it back on the clip.
- **Tests:** new t82 (17 checks: on the clip, a grab target, the tube's size; at rest pinned and sagging; either hand grabs and the handset follows; the cord stretches and stays attached; snap-back; hand-over; a 3 g side pull swings it the other way and it settles; a pull-up sags it; a bump bounces it; the Cub state untouched; cost; reset and climb-out; console). t42, t44, t46, t511, t772, t7711, t778 and t64 (cockpit grabs) pass.
- The help line reads v0.82.

## v0.81 – low-risk Quest performance fixes (no visual or physics change)
Neil approved items 1–6 of the perf audit (/workspace/perf-audit/report.md). Items 7 and 8 are skipped. The flight model isn't touched: its allocations stay as they are and the md5 is unchanged.
- **#1 single-pass ribbons and shafts:** `forceSinglePass` on the three strip-ribbon materials (Dry Fork, Halvorsen, the bush-site ribbons) and on the rain-front shaft material. three r160 drew each transparent double-sided mesh twice (back faces, then front faces). The ribbons are flat on the ground and the shafts are see-through, so it doesn't change how they look.
- **#2 fuel hose:** the ground height under each node is looked up once per substep, not once per constraint iteration (that was 242 KB of garbage a frame on foot). The hose also sleeps once it has lain still on its hook for 30 frames. It wakes when you grab it, when the pump runs, or when the hose is reset.
- **#3 dense sprites:** the DENSE forest's flat trees use the vertex-lit material (the same lighting as the vertex-lit ground), draw after the opaque scenery (renderOrder 1, so less overdraw), and use anisotropy 2 instead of 4.
- **#4 garbage outside physics:** no per-frame arrays, closures or destructuring in the hand poses (`buildHand`), the hover rings, the panel-stop check, the rain-front lookups or the fuel gauge text (the text is only rebuilt when the reading changes).
- **#5 static scenery:** the ground tiles and every town / site mesh (and its children) stop rebuilding their matrices every frame (`matrixAutoUpdate` off once they're placed). Nothing in that set ever moves.
- **#6 texture uploads and stencil:** redrawn canvas textures (wrist, map, kneeboard, tips, FPS, PERF, settings, job / upgrade / emergency boards, labels, W&B card, gauge faces) go through `texDirty()`, and are uploaded with `renderer.initTexture` before the eye pass instead of inside it. The renderer is created with `stencil: false` (nothing used it).
- **Measured (v0.80 build vs v0.81, the audit's scripts, SwiftShader):**

  | | v0.80 | v0.81 |
  |---|---|---|
  | Draw calls: home cockpit / on foot / town CUTLER strip | 94 / 75 / 102 | 92 / 73 / 99 |
  | Draw calls: forest DENSE 150 m / inside rain / rain front from 3 km | 93 / 96 / 98 | 90 / 94 / 96 |
  | Triangles (thousands): home cockpit / forest DENSE 150 m | 283 / 341 | 278 / 335 |
  | Garbage per frame: cockpit | 208.5 KB | 180.6 KB |
  | Garbage per frame: on foot | 438.9 KB | 177.0 KB |
  | Garbage per frame: hoseTick (on foot) | 242.3 KB | 6.1 KB |
  | Garbage per frame: hand poses / three render (cockpit) | 20.4 / 50.2 KB | 11.4 / 29.2 KB |

  About 104–109 KB a frame of what's left is the flight model (`stepAircraft`), which stays as it is for the md5.
- **No visual change:** before/after screenshots at the same spots with the sim frozen (home cockpit, home on foot, DENSE forest at 150 m, a rain front from 3 km, Dry Fork strip). The only differences are the spinning prop and sub-pixel shimmer.
- **Tests:** t42, t43, t44, t45 (hose), t46, t461, t52, t53 and t57 (boards), t58 (emergency signs), t68 (wrist), t76, t78 and t781 (dense forest), t79 (rain fronts), t7710, t80 and t792 pass on the v0.81 build. The t52 / t76 failures in the v0.79.2 suite log were stale: the tests were updated to the v0.80 counts (23 boards, 24 strips) while that suite was still running the v0.79.2 page. On v0.80 / v0.81 they pass 29/0 and 11/0. t78 now runs on the harness's page (it pointed at a scratch `_t78.html` that no longer exists, so it timed out). t43 prints no summary line, so the suite shows it blank; it has 0 FAIL.
- The help line reads v0.81.

## v0.80 – four more tricky destinations, each with a job hook (+ the home ammo carton is open and empty)
Neil's approved queue, item (a), with the v0.79.2 loose end folded in.
- **Sites (18 in all):** a new terrain search (in the page, on `terrainHeight`: the ground the gear rolls on) away from every strip (1.1 km), town (900 m), airdrop (700 m), herd and road. Nothing is flattened and the physics block is untouched.
  - **DEADMAN BOX** (1900, 3300): a box canyon, 220 m, one-way. The high end runs into a 160 m headwall within 400 m: land uphill, no go-around past short final. Canyon geologists' camp with core boxes and a drill tripod.
  - **HANGING VALLEY** (4400, -1900): 380 m up, 220 m at 4 % uphill into a 77 m headwall, one-way. Goat counters' tent, antenna and solar panel.
  - **BLIND HOGBACK** (1050, 700): 200 m with a 4.3 m hump in the middle. From the threshold at eye height you can't see the far end. A beekeeper's honey house and hives.
  - **TABLE MESA** (4271, -671): 170 m on a mesa top at 394 m. The SW end is the lip of a 28 m escarpment. A fire lookout on 7 m legs, plus water drums.
- **Job hooks:** each new site has a `hook` (title + cargo kinds). A plain light job sent there carries that customer's own work instead of a generic parcel run: CORE SAMPLES (crate + fragile box), COLLARS + BATTERIES, HIVES + HONEY, LOOKOUT RATIONS. Special, heavy, hunting and airdrop jobs are as before. Pay goes by difficulty as in v0.77: x1.8 for the three diff-3 sites, x1.6 for the hogback.
- **Seeds and saves:** the new boards come after the v0.77 ones and the camps / strips are built after the older ones, so the older boards keep their index and the older camps their shapes. Saved offers load as saved. New offers anywhere can now also go to the four new sites (as in v0.77).
- **Home ammo carton (v0.79.2 follow-up):** the carton on the stump is now open and empty (dark floor, four walls, the lid folded back).
- **Tests:** new t80 (13 checks: 4 sites / kinds / boards / briefings / hooks; box + valley headwalls, the hogback's hidden far end, the mesa lip; hook cargo on the plain runs and other strips unchanged; pay; the FOUND text; no trees; save / load; the open carton; console). t52 (now 23 boards / 18 sites; the hogback is judged by cross slope since its hump is the point; the Cub runs prove it lifts off and stops on every new strip, empty and at gross), t76 (24 dressed strips) updated. t77, t50, t51, t52h, t56, t58, t53 rerun.
- The help line reads v0.80.

## v0.79.2 – ammo only at Dry Fork; R keeps your fuel
Neil's two loose ends.
- **Ammo economy:** the home ammo box no longer sells ammo (it was $10 for 20, against $35 for 20 at Dry Fork). The carton on the stump is empty: walking up to it, grabbing it or pressing Z by it says "AMMO BOX EMPTY - BUY .44-40 AT THE DRY FORK HANGAR HARDWARE ($35 / 20)". No purchase and no restock. The free starter supply is the existing one: a new game starts with a full tube and 20 rounds in the pouch. The "pouch empty" messages and the help line point to Dry Fork. With the rifle in hand, Z by the box now loads a round instead of trying to buy. Saves are unchanged: the pouch is saved as before, and nothing was saved for the home box.
- **Reset (R / B / crash reset):** no more free top-up. The old floor (fill to at least 25 %, about 9 gal) is gone: a reset keeps the fuel aboard and the cash. Fallback: if less than 5 gal is aboard (main plus aux), the tank is topped up to 5 gal (about 30 min of cruise, enough to get to a job or a drum) and the gallons are charged at the home drum price ($6.40/gal, at most $32). If you're broke it goes on the hangar account (the wallet goes negative), the same safety net as the home drum. Cargo, the pieces' places and the W&B state aren't touched by a reset.
- **Tests:** new t792 (home box doesn't sell or change cash/pouch by Z or grab, Dry Fork still sells at $35; R keeps fuel and cash at 20 gal; R at 1 gal tops up to 5 gal and charges $26; cargo and W&B unchanged across R).
- The help line reads v0.79.2.

## v0.79.1 – t67 pickup-blend check made deterministic (no game change)
- **Finding:** the full suite flagged t67's "pickup blends from the rack pose" check with d = 1.05 m. It isn't a pop in the game. The rifle's pickup blend (`rflHoldBlend`, `GUN.pickupBlend` 0.12 s) starts exactly at the pose it lay in. On the first frame it's 4 cm from the cabin rack, and 1–2 cm from the Cub's floor holder for a 60 cm lift toward the door. The test grabbed in one `evaluate` and measured in the next one, so whenever the live render loop ran more than 0.12 s in between (often under SwiftShader load), the blend had already finished. It failed in 1 of 2 serial runs.
- **Test:** the grab, the hand move and the first `rflPose` now run in one `evaluate`. The check also covers the v0.77.12 floor holder in the Cub, as well as the cabin rack. The first frame has to be within 25 cm of where the rifle lay, and 20 frames later it's in the hand. t67 passes 19/19 (3 runs). t53, t65, t69, t671, t672, t773, t775, t776 and t7712 pass.
- **Suite:** t78, t781 and t79 are added to suite.sh. The test harness gets `BP_HTML` (lib.js) and `mkx.sh` to run the tests on another build without touching `_t.html`.
- The help line reads v0.79.1. Nothing else in index.html changed.

## v0.79 – rain fronts drifting across the map (no wind)
Neil's batch, item 12.
- **Fronts (`FR`):** there are two squall lines of 6–8 rain shafts each, 260–460 m in radius and about 3 km long, set across their direction of travel. Their own seeded RNG leaves the world `rand()` stream untouched. They drift along the clouds' direction (`FR.D`, the same as `CLOUDS`' 2.2 / −1.1) at 5–9 m/s each. When one leaves the map on the downwind side (`FR.WRAP` 8.2 km), it comes back in upwind at a new lateral offset. At load they start upwind and off the map, so the first reaches the home valley after about 12 minutes. That also keeps short sessions and tests dry.
- **Look:** two instanced draw calls for everything. The shafts are open cylinders with a custom shader: see-through, soft at their silhouettes, denser toward the cloud, faintly streaked, faded within 150–650 m of you and into the fog. Two dark cloud blobs sit on top of each shaft (`CLOUDS`' geometry, darker material), at 760 m. Shaft and cloud colours follow the time of day. That's about 500 triangles of shafts plus about 11k of cloud.
- **Under a shaft (`frAt`, `frTick`):** the rain is on top of the map-wide weather state. The camera's rain amount (up to 1 at a shaft core, smooth to 0 at its edge) raises `WX.E.rain` (the streaks, the rain sound and wet effects), plus mist, grey and dim. It lowers visibility (fog distance) by up to 62 %. Above the cloud base it does nothing. There's no wind: the physics are untouched (md5 unchanged) and the METAR still reads 00000KT. The METAR adds VCSH (a shaft edge within 9 km of home) or -SHRA (over home).
- **Saves:** `wxSave` adds `F` (each front's position). Older saves without it leave the fronts where they start. They're off with Weather OFF, and also with a forced `?wx=` so the weather tests stay deterministic. `?front=x,z` puts front 0's middle shaft at x, z and shows it regardless.
- **Tests:** new t79 (11 checks): 2 fronts of 6+ shafts in 2 draws; dry at home at load, with the first front over 4.5 km off; the METAR has no wind and shows VCSH; after a minute each front has moved 5–9 m/s with the clouds; one that crosses the map wraps back upwind; under a shaft it rains (streaks on, greyer, visibility < 0.65); 2.5 km to the side it's dry and clear; Weather OFF turns it all off; save and restore work and an old save is fine; no rain above the cloud base; clean console. Screenshots: /workspace/qa-v079-rain-front-{from-the-strip,from-the-air,inside}.png.

## v0.78.1 – softer strip colours, feathered edges
Neil's batch, item 11.
- **Colour:** every runway texture (home, the meadow, Lodge, Dry Fork, Halvorsen and the v0.76 / v0.77 bush strips) is toned down. It mixes in 25 % of its own grey and drops 5 % in brightness (`RWY_TONE`). The vertex-coloured bush ribbons are 8 % less saturated and 2 % darker. The home strip's white paint is unchanged.
- **Feathered edges:** the runway textures now carry alpha. It ramps in over about 6 px across the sides (ragged on the bush strips, so the fade wanders) and about 10 px at the ends, which stays clear of the home threshold bars. The plain bush ribbons (sandbars, shores, and the two-track meadow / ridge / shoulder / saddle / alpine strips) get per-vertex alpha instead (RGBA vertex colours). It fades over 2.5 m at the sides, 0.25 m on each edge of a wheel track, and 10 m at the ends. The extra vertices for this are added without any `R()` calls, so site placement is unchanged. All strip materials are now `transparent` with `depthWrite: false`. They were never batched (they have maps), so the draw calls are the same. The plain ribbons now sample the texture centre (`[0.5, 0.5]`) instead of its edge, which is transparent now.
- **Unchanged:** the ground (`surfaceAt`, physics surfaces), where everything is placed, saves, and the md5.
- **Still easy to spot from 2 km** (t781 measures the strip against the ground 10–55 m around it, from 2 km out and 320 m up). The RGB colour difference went from before to after as follows: HOME 26 → 15, RIDGE 37 → 28, LODGE 59 → 60, HALV 44 → 51, SHOULDER 46 → 46, DOGLEG 26 → 28. Saturation fell on all of them (for example HOME 0.48 → 0.37 and RIDGE 0.48 → 0.37). Dry Fork, Elk and Bendbar were hidden by terrain or haze from that spot in both versions.
- **Tests:** new t781 (6 checks): every strip visible from 2 km still stands out (≥ 12 / 255), none is more saturated than before, the textures are opaque in the middle and feathered to near 0 at the sides and ends, the ribbon alpha runs 0 → 1, the materials blend, and the console is clean. Run it on the v0.78 build first (`_t780.html` writes the baseline). t52, t63, t75, t76, t78 and reload pass. Screenshots: /workspace/qa-v0781-{before,after}-{ridge,home}-2km.png and /workspace/qa-v0781-{before,after}-{ridge,home,lodge,halv,dogleg}-final.png.

## v0.78 – dense forest: 2D tree sprites far out
Neil's batch, item 10. Applied from patches/p78.py (the help-line match was changed from v0.77 to v0.77.15).
- **New Graphics row, Forest: NORMAL / DENSE** (`GFX.forest`, default NORMAL, saved in `bp_gfx`). The old tree-density row is renamed **Trees**. DENSE adds about 43,000 flat trees (`FOREST2.n`) in 4 instanced meshes. They are cross-quads, alpha-tested, from one 512 px 4-cell canvas atlas: two low-poly two-tone spruces and two faceted broadleaf crowns. The spruces cover the mountain slopes up to the treeline, a little denser, higher and flatter than the 3D forest. The broadleaf woods spread up to 260 m out from each valley grove.
- **Only far out:** the sprites draw only past about 270–500 m, dithered per tree so there's no hard ring. Near you it's still the 3D trees. None land on strips (+20 m), roads, towns or lakes. They're decoration only, not in the bullet / prop-strike tree hash. They use their own seeded RNG, so the world's `rand()` stream (terrain, the 3D trees, sites) is unchanged and saves are compatible.
- **Perf (headless SwiftShader at 960×720, `renderer.info`, NORMAL → DENSE).** Draw calls: grove 125 → 103, valley 85 → 97, mountain 41 → 45, home 105 → 109. The totals wobble with cloud culling, and the sprites themselves are never more than 4 draws. Triangles: grove 222k → 277k (+55k), valley 220k → 312k (+92k), mountain 173k → 248k (+75k), home 255k → 333k (+79k). Rebuilding the visible chunks costs 1.2 ms of CPU. Load time goes from 3.6–3.7 s to 4.3 s (+0.65 s for placement), and JS heap from about 62 MB to about 88 MB. That memory is spent even on NORMAL, because placement runs at load.
- **Quest caveat (not measured on a headset):** the sprites are alpha-tested (discard), which is costly on Quest's tiled GPU with MSAA, especially over large screen areas of distant forest. That's why it's off by default. If DENSE costs too much there, the knobs are the sprite count cap (42k), `near` (380 m), and the chunk LOD (`lod: 2600`).
- **Tests:** t78 (8 checks): the default is NORMAL with no sprites; DENSE in the Graphics menu with 25k+ sprites in 4 meshes; nothing on strips, roads, towns or lakes; at most 4 extra draws; DENSE really adds distant trees; no sprites near the camera; the setting is saved and NORMAL hides every sprite; not in the tree hash; clean console. Screenshots: /workspace/qa-v078-{home,valley,grove,mountain}-{normal,dense}.png.

## v0.77.15 – the wrist menu bar is turned 90° clockwise
Neil's batch, item 9.
- **Pose:** `wristPose` now multiplies its basis by `WRIST_TURN`, a turn about the face normal. On the left wrist (the default watch) that's −90°, clockwise as you look at it. The face normal, the spot 6 mm proud of the inner cuff, and the show/hide test (`wristFace`) are unchanged. The text that used to run along the forearm now runs across the wrist, and its top points toward the fingers. The MENU button and its poke box are children of the screen, so they turn with it and stay just below it, toward the elbow.
- **Right wrist (left-handed setting):** both hands' bases are right-handed, but the old layout was mirrored between hands (it read with the fingers away from the other hand). A clockwise turn there too would have pointed the top at the elbow, so it would read upside down in the same raised-forearm pose. The right wrist gets the mirror-image turn (+90°) instead, and the top points toward the fingers on either hand. Flip `WRIST_TURN[1]` if you want literal clockwise on both.
- **Tests:** new t7715 (8 checks). Each hand keeps the same face normal and position and a proper rotation. The left wrist is exactly 90° clockwise from the front (its old reading direction is now up and its old down is now right). The right wrist is the mirror image. On both, the top points toward the fingers. The turned screen still shows when the wrist faces you. Clean console. t62, t45, t68, t772 and t773 (the wrist MENU and hand tests) pass. Screenshots: /workspace/qa-v07715-wrist-bar-{before,after,after-right-hand}.png. Before and after use the same left-hand pose.

## v0.77.14 – the propeller is a see-through disc when it's running
Neil's batch, item 8.
- **Disc:** the running prop is drawn as a mostly transparent disc (`PROP_TEX`, a 128 px canvas texture made once at load). It has a faint grey sweep, a little denser near the hub, two soft blade streaks that turn with the prop's aliased spin, and a faint yellow band where the painted tips run. Average alpha over the disc is about 7 % and nowhere above 30 %. Before, it was a flat 20 % grey disc.
- **Blades:** the solid blades are drawn only below `PROP_SOLID` (650 rpm), so stopped, cranking and coasting down you see real blades. The disc fades in from 300 to 800 rpm. Above 650 rpm only the disc is drawn. The prop code is now one function, `propTick(dt, rpm)`.
- **Quest cost:** it's the same mesh as before (a 24-segment ring, 48 triangles, one pass, no depth write) plus one 64 KB texture. When running, the blade mesh (120 triangles) isn't drawn, so it's slightly cheaper than v0.77.13.
- **Lint:** 24 problems (was 25). `blade` was an unused variable and is used now. No new warnings.
- **Tests:** new t7714 (9 checks): mostly see-through (mean alpha < 12 %, max < 35 %); the tip arcs are at least twice as strong as mid-blade and are yellow; cheap (128 px, ≤ 48 triangles, single pass, no depth write); stopped and 150 rpm show blades with no disc; 500 rpm shows both; 800 and 2300 rpm show only the disc; clean console. Screenshots: /workspace/qa-v07714-prop-{stopped,running-2300,running-from-seat}.png.

## v0.77.13 – a right cargo door
Neil's batch, item 7.
- **Door:** a second hinged panel on the right side, aft of the door post and under the rear window (`CARGO_LO`, 0.63 m long × 0.57 m tall). It's cut out of the right skin and hinges along its bottom edge on the same line as the lower door (`cdoor`), so it folds down and out. It has the yellow skin, a piece of the black stripe, seams at its front and back edges, and a handle inside near its top edge (`rcgH`).
- **Works like the lower door (`rcg` key everywhere: `WIN`, `WIN_MAX` 1.35 rad, `LATCH`, the latch lever instance, hover ring, grip pose, labels):** it's shut and latched by default. VR in the seat: grab the handle, roll your wrist about 35° to free the latch, then push it out. Let go past halfway and it drops onto its stop. Pull it shut and let go, and it latches. Desktop: **5** in the seat (the latch is worked for you). On foot: squeeze within 16 cm of the handle from outside to open or shut it (`cargoGrab`). It adds to the cabin draught (`WIN.open`) like the other openings.
- **Tests:** new t7713 (8 checks): shut and latched by default; the cut-out sits inside the cabin outline and clear of the main door and the rear window; VR hover ring and grab; a latched door won't swing, the twist frees it and then it swings; let go past halfway and it opens fully; desktop 5 opens it and 5 again shuts and latches it; on foot it opens and shuts at the handle, and a hand 60 cm away does nothing; clean console. t44 now expects 5 latch instances. Screenshots: /workspace/qa-v07713-cargo-door-{closed,open}.png.

## v0.77.12 – the Cub's rifle holder is on the cabin floor
Neil's batch, item 6.
- **Holder:** the two wall brackets behind the front seat are replaced by a floor holder (`RACK.cub`). The rifle lies lengthwise on its side on the cabin floor right of the front seat, muzzle forward and lever loop toward the wall. It's pitched to follow the floor (`RACK.cub.rx`), so nothing goes through it. It sits in two cradles.
- **Latched:** a leather strap with a red tab lies over the barrel while the rifle is in (`RACK.latch`). It flips open when the rifle comes out and closes again when it goes back.
- **Easy to grab:** grab any part of the rifle (as before, `GUN.grabR`) from the door. Let go within 45 cm of the holder and it goes back in, latched. Climbing in with the rifle puts it there. Messages say FLOOR HOLDER.
- **Known:** the butt runs under the front seat's right edge. The receiver and lever are clear of it.
- **Tests:** new t7712 (9 checks): lengthwise on its side, muzzle forward, along the floor; at least 4 mm of clearance at every vertex and inside the right wall; latched; each hand takes it 6 cm off the wrist (the latch opens) and puts it back (latched); climbing in stows it; clean console. Screenshots: /workspace/qa-v07712-rifle-holder-{seat-view,from-door}.png.

## v0.77.11 – Cub parking brake
Neil's batch, item 5.
- **The handle:** a T-handle with a red band, in a bezel under the left of the panel and below the switch strip (`PB.P`). It slides 3.5 cm out when set. VR: grab it with either hand to toggle (a 'pbrk' cockpit target, 5 cm). Desktop: **\\** in the seat.
- **Indicator:** a red lamp beside the handle, and PARK BRAKE (red) on the status line in place of BRAKES.
- **Effect:** `pbApply()` sets the brake input to full only while the wheels carry weight (`ECO.wow`), before `ecoIn()`. That goes through the normal brake input, so wear, lock and skid behave as usual. In the air there is no brake input. The physics block is untouched (md5 unchanged).
- **Default and saves:** off by default and not saved (saves unchanged).
- **Known:** the toe brakes are differential by rudder (physics), so full rudder pedal still frees one wheel partly with the parking brake set.
- **Tests:** new t7711 (9 checks): off by default; from 4 m/s on the ground it stops in under 60% of the free roll and stays stopped; ground braking only; left and right hand set and release it; desktop \\ sets and releases it; the handle travel and the lamp; clean console. Screenshots: /workspace/qa-v07711-parking-brake-{set,off}.png.

## v0.77.10 – a binocular holster on the left hip; a steady 7x view
Neil's batch, item 4.
- **Holster:** on foot in VR the binoculars sit in a leather case on your left hip (`BINO.hol`, `B_HIP`: 20 cm left of and 68 cm below your eyes, in the head-yaw frame, so looking down at it doesn't move it). They sit objectives down with the eyepieces just out of the top. Either hand takes them out (squeeze within 16 cm of the case top). Let go anywhere and they go back in. It replaces the chest harness (`BINO.place` 'chest' > 'hip'). The case shows only in VR on foot. In the Cub they're still in the holder by the right door. One extra draw call while on foot.
- **The 7x view jitter, causes:** (1) `binoRender()` took the camera's pose, which in XR is only updated inside `renderer.render()`, so the zoomed picture was always a frame behind the head-locked ring. (2) It rendered every other frame, so the picture judders against the ring at 36 Hz.
- **The fix:** `binoHead()` reads this frame's eye poses (three.js sets the XR eye cameras' matrices before our frame runs). The view is placed at the midpoint of the eyes, in the rig's frame. The view renders every frame, at 384 px (was 448, which keeps the cost about the same as before).
- **Hand influence is slow:** `binoHandNudge()` lets a hand turn since you raised them nudge the view: a quarter of the turn, capped at 3 deg, eased in over 0.45 s. Hand shake never shows, and the head moves the view at once.
- **Tests:** new t7710 (11 checks): holster placement; it stays put when you look down; either hand takes them out and let go puts them back; it shows only in VR on foot; the XR eye-pose head (against faked eye cameras); 2 s of ±2 deg hand shake moves the view under 0.05 deg a frame; a steady 10 deg hand turn eases to 2.5 deg, and 40 deg caps at 3; a head turn follows the same frame; renders every frame; clean console. t53 / t65 / t69 / t771 / t776 now take them from the hip. t671's two v0.67 checks, which v0.77.6 made impossible, are updated: they now find the hand position by search, the controller is turned 57 deg, and the controller is sideways at the face. Screenshots: /workspace/qa-v07710-holster-{side,look-down}.png.

## v0.77.9 – parcels stack reliably by hand
Neil's batch, item 3.
- **Top-surface snap:** `cgPlace()` finds the piece that would carry the new one (`cgUnder()`, the highest one under its footprint). If more than 30% of the footprint is on it, the new piece squares up on its top when within 8 cm in x or z, so hand-built stacks are straight columns. If only an edge is over it, the piece slides off beside it when that spot is inside the zone and lower.
- **Let go anywhere in the cabin:** `cgZoneAt()` used to drop a piece through to the ground when it was let go just outside a zone's box, e.g. high over a stack or between zones. Now anything let go inside the cabin (the floor up to the roof, front floor to the back of the baggage bay) goes to the nearest zone along the cabin.
- **A full spot:** on foot, a full zone now tries the other zones (`cgLoadAny()`, as in the seat) instead of falling through the floor.
- **Collision between loose pieces:** `cgPush()` stops a sliding piece at any piece beside it in the same zone that overlaps it in height. It moves back along the shallower axis, and that component of its speed stops (a knock). Before, pieces slid through each other and then popped up on top.
- **Stacks stay put:** unstrapped stacks hold through taxi bumps and turns (up to 0.25 g). Hard landings still shift them, as in v0.74.
- **Saves:** the format and positions are unchanged. Physics md5 is unchanged.
- **Tests:** new t779 (9 checks): 4 parcels let go by hand a few cm off stack squarely, in the rear seat and the baggage bay; the stacks stay put through taxiing; an edge-only drop slides off beside the piece; a full rear floor sends the next piece to another zone; side-by-side loose pieces thrown both ways at 0.7 g bump and never interpenetrate or pop on top; clean console. t50 / t51 / t511 / t52 / t52h / t54 / t57 / t74 still pass. Screenshots: /workspace/qa-v0779-stack-{rear,bag}.png.

## v0.77.8 – the map and clipboard turn with your hand
Neil's batch, item 2.
- **1:1 with the hand:** held in one hand, the clipboard and the paper map are now rigidly attached to the controller at the lower-corner pinch. `paperHeld()` places the sheet at the inverse of that hand's fixed corner pinch (`gripFixed('paper')` plus `GDEF.kbL/kbR/mpL/mpR.pc`). They follow every rotation of your hand exactly. They aren't billboarded toward your eyes (v0.77.3) and aren't locked to the Cub.
- **Glove on the controller:** because the sheet hangs off the pinch, the glove sits exactly on your controller.
- **The map in two hands** still spans between the two pinches, level and facing you (unchanged).
- **Desktop** (M / N held up in front of the camera) is unchanged.
- **Tests:** new t778 (10 checks): the clipboard and the map, each hand, keep the same pose relative to the controller at 16 random rotations; the glove pinch is on the controller; the two-hand map still faces you; the console is clean. t772 still passes (corner pinch, thumb in front, nothing over the content). Screenshots: /workspace/qa-v0778-{clipboard,map}-{left,right}-{reading,tilted}.png.

## v0.77.7 – fuel hose over the wing, a real nozzle in your hand
Neil's batch, item 1.
- **Pistol-grip nozzle:** a new model with a body, a spout angled 16 deg down with a ring, a raked grip with the hose swivel at its base, a red trigger lever under the body (it squeezes up while you hold the trigger or fuel flows), and a guard (`NOZ` holds the dimensions).
- **Held fixed in your hand:** the nozzle is now attached to the controller (`nozInHand()`, the grip along the knuckle line, in the palm) instead of following the hose end. The glove uses a wrap grip on it (`GDEF.noz`, fixed frame through gripFixed), so the glove stays exactly on your controller. The spout points about 25 deg below the controller's forward. Putting it in a cap no longer snaps the nozzle out of your hand: the spout tip just has to be in the cap.
- **Hose drapes over the wing:** each hose particle near the Cub is pushed out of the wing volume (span, chord, flat bottom `wy()` and the upper-surface thickness from `AFT`). It goes over the top or under the bottom, whichever side it came from, with a little friction on top, so it lies over the leading edge and along the top. It's only checked when the hose is within reach of the Cub.
- **Resting:** on the hook or the ground the inlet sits on the hose end. In a cap (let go, or desktop G) the spout sits in the cap.
- **Tests:** new t777 (8 checks): the nozzle-to-controller transform is the same at 12 random controller orientations; the glove grip is 'noz' and on the controller; the hose is carried across the wing and drapes on top, with no particle inside the wing, before and after it settles; the console is clean. t73 still passes (pumping, receipt, length, hook, desktop G). Screenshots: /workspace/qa-v0777-{hose-over-wing,nozzle-in-hand,nozzle-on-ground}.png.

## v0.77.6 – no regrip on release; binoculars never backwards
Two bugs Neil found on the Quest after v0.77.4.
- **Rifle, no role promotion:** if you let go of the stock while your other hand holds the forend, that hand **keeps its forend grip**. Its pose is the same and isn't re-solved. The rifle now hangs off that controller at the fixed support offset (`RIFLE_POSES.GRIP_OFFSET[].fq / .fp`, from the option-B forend frame), blended over 0.08 s. While the forend hand holds it alone, the trigger and the lever are dead.
- **Taking the stock:** you take the stock only by actively grabbing it: squeeze within 15 cm of the stock wrist (`GUN.stockR`). Then the forend hand stays where it is as the support. A squeeze anywhere else does nothing.
- **The other way round:** let go of the forend and the stock hand just keeps the stock. Let go of the forend while it's the only hand on the rifle and the rifle is put down, racked or slung like any release.
- **Binoculars, no promotion either:** when one of two hands lets go, the other keeps its own barrel.
- **Binoculars backwards, the cause:** v0.77.1 still took the pair's orientation straight from the controller (the objectives along its -z). That is only right when you hold the controller pointing forward. Raise them with your fists upright, or take them off your chest with your hand pointing down, and they came up turned away, or never came up to 7x at all.
- **Binoculars, the fix:** `binoOne()` now aims them from your head out through the hand's palm. Within 15 cm of your eyes they look where you look, and from 40 cm out they look along the head-to-hand line. They are level with your head. The barrel stays in the palm and the hand keeps its fixed pose on it. The eyepieces face your eyes whatever the controller's rotation.
- **Every attach path uses it:** the chest harness pickup with either hand, the Cub holder, the second hand joining, handing them from one hand to the other, and re-grabbing after the zoom view. They aren't saved, so there is no restore path. The v0.69 flip (`B_FLIP` / `binoFlipFor`) is gone.
- **Live copy:** GitHub Pages was checked serving v0.77.5 at 20:07 AEST (cache max-age 10 min).
- **Tests:** new t776 (20 checks): both rifle rules for both hands, plus 144 random XR-style controller poses over 6 binocular paths (eyepieces always nearer the eyes, facing them) and the Cub holder. The 7x view comes up at the eyes with any controller rotation. t67 / t771 now expect no promotion, and t65 has a looser two-hand span. Screenshots: /workspace/qa-v0776-*.png.

## v0.77.5 – the rifle pose is option B
Neil picked option B from the pose lab (`/workspace/pose-lab/lab/final/option-B.json`). It is now the one fixed rifle pose per hand, mirrored when the hands swap, and it replaces the v0.77.2 Sniper Elite numbers.
- **Primary (stock) hand:** the upright trigger hand, with the cuff along the stock and the thumb on the left side of the wrist. The index sits high in the guard, the middle finger is in the lever loop, and the ring and little fingers rest on the loop's lower back corner.
- **Support hand:** a palm-up cradle under the forend.
- **RIFLE_POSES loads from the JSON:** `RIFLE_POSE_SRC` is option-B.json verbatim. `rflLoadPoses(src, solve)` builds both hand frames from its mcp / c, Z, arm and dev, exactly as the lab's labpage.js does. `RIFLE_POSE_SOLVE` holds the finger joint angles and the thumb target the lab fitted against the real mesh. The headset doesn't solve anything: `rflLabSolve()` just sets them.
- **Controller-to-rifle offset matches B:** RF.grip / Q_GRIP and RF.fore / Q_SUP come from the B hand frames (controller = hand x HOFF^-1), one set per side (`rflSide()`). The glove on the stock is exactly where your controller is, and two hands aim exactly like one. Right hand: the controller sits 9.6 cm behind and 4.8 cm below the trigger, and the muzzle points 22 deg down and 12 deg right of the controller's forward (v0.77.1 was 40 deg down, 0 right).
- **Trigger 3 cm back:** the trigger blade moves 3 cm back in its guard (`TRIG_BACK`), so the index finger fits in front of it, as in the lab.
- **Cuff wrist bend:** buildHand bends the glove's cuff bone sideways by the pose's dev (`st.dev`, capped at 35 deg, eased in and out with the grip): 0.25 rad on the stock, 0.6 rad on the forend.
- **Sights:** with the rifle shouldered, the eye > notch > bead line clears both gloves. The test requires 4 mm; the right-handed hold clears it by 2.2 cm.
- **Tests:** new t775 (28 checks: 24 random approaches per grip and side give the one B frame; the offset; the glove on the controller; the finger tips; the thumb side; the cuff bend; the trigger; two-hand aim; sight-line clearance; left-handed mirrored). t672's thumb / index checks are now B's. t774 (the v0.77.2 spec) is retired. Screenshots: /workspace/qa-rifle-poseB-*.png.

## v0.77.4 – the watch is on the inside of the wrist
Neil: the wrist menu came up at the wrong times. Now the watch face (the wrist screen and its MENU button) is on the **inside** of the off-hand wrist, on the palm side of the forearm, like a watch worn face-in.
- It shows only when that face points at your eyes (its normal dotted with the direction to the headset > 0.7, about 45 deg) and it is within 60 cm. It hides below 0.55 or beyond 65 cm (hysteresis). The back of the wrist toward you, the stick, the throttle and hands at rest never show it. The whole watch hides, not just the button.
- The left-dominant setting mirrors it onto the right wrist.
- **Tests:** new t773 (13 checks: 600 random wrist orientations against the rule, plus stick, throttle, rest, back-of-wrist and inner-wrist poses, both hands). t62 / t68 updated. Screenshots: /workspace/qa-wrist-*.png.

## v0.77.3 – clipboard and paper map held by the corner
Neil: the hand holding the clipboard or the map covers what's on it. Now there is one fixed hold per hand: the left hand pinches the extreme **lower-left** corner and the right hand the **lower-right**. The thumb is on the front in the corner margin, the fingers are behind, and the board sits off the hand so the page is clear of it.
- **Kneeboard** (`kbL` / `kbR`): held up at 1.2x, pinched at its corner, 9 mm in from both edges (`PAPER_IN`). The content was already inside that margin.
- **Paper map** (`mpL` / `mpR`): the sheet got a 1.5 cm cream border (`MAP_SHEET_B` 0.43 x 0.33 m) and the map stays inside it. One hand pinches its lower corner. With both hands, each hand holds its own lower corner and the sheet spans between them.
- The hand frame is fixed (`fix: 'paper'`), and the pinch grips ignore the holder's scale (`ns`).
- **Tests:** new t772 (10 checks: random approaches for each corner and hand, pinch point at the corner, hand clear of the content). Screenshots: /workspace/qa-board-hold-*.png.

## v0.77.1 / v0.77.2 – one fixed grip per hand, fixed binocular pose, pouch loading that works
Neil's headset report: the binoculars could still be picked up the wrong way, the rifle couldn't be loaded from the pouch, and "there should be just one grip for the right hand and one for the left". v0.77.1 and v0.77.2 (the Sniper Elite VR pose spec, put into the new RIFLE_POSES table) share this commit because the table is the mechanism.
- **Rifle, two fixed grips:** the hand that takes the stock first is the primary hand and gets ONE pose on the stock wrist. The other hand always gets ONE pose on the forend. The rifle hangs off the primary controller by one fixed offset (`RIFLE_POSES.GRIP_OFFSET`) however the hand came in. The procedural wrap solver no longer picks the hand frame (`GDEF fix: 'grip' / 'fore'`, `gripFixed()`). The other-hand lever-loop grab, the v0.68 free-forend mode and the wrist-angle variants are gone. Left-handed is the exact mirror image.
- **Generous zones:** squeezing anywhere within 15 cm of the held rifle takes the forend. Letting go of the stock while the forend hand holds makes that hand the primary hand (it snaps to the stock pose).
- **RIFLE_POSES table:** all the pose data is in one place: `.primary` (stock wrist: back of hand out, thumb over the wrist, index in the guard, three fingers through the lever loop), `.support` (palm under the forend, fingers up the side) and `.GRIP_OFFSET`.
- **Two-hand aim:** if the forend hand comes too close to the grip hand or goes behind it, the aim eases back to the one-hand aim instead of flipping.
- **Binoculars:** one fixed pose per hand. The body points along the controller's forward and the eyepieces face you, whatever way your hand came in. With two hands, the second hand takes its fixed pose on the other barrel and the pair sits halfway between where each hand alone would hold it.
- **Pouch loading fixes:** (1) a squeeze at the pouch was taken as a forend grab whenever the rifle was within reach; the pouch now wins. (2) The pouch was placed from the camera's look direction, so looking down at it moved it; it now uses head yaw only: 12 cm right, 62 cm below the eyes and 15 cm forward, reach radius 24 cm. (3) The gate check needed the tip within 6 cm, pointing forward; now it's any orientation within 10 cm of the loading gate. (4) Click + haptic on each round, and a wrist hint (A/X TO LOAD) while a round in hand is near the held rifle. (5) Fallback: press **A/X** on the round hand within 25 cm of the gate to load it.
- **Tests:** new t771 (32 checks: 24 random approaches each for the stock, forend and binoculars, with the same final hand-to-object pose, left-handed too; the whole pouch-to-gate flow with random hand orientations; the A/X fallback; haptics). t67 / t672 / t69 updated for the fixed grips and the wider load range. Screenshots: /workspace/qa-grip-*.png.

## v0.77 – six tricky destinations
Neil's list: more destinations, several genuinely tricky. These are six new v0.52-style bush sites (14 in all). Each has a customer camp, a job board with 3 offers, a pad, and a one-line briefing in the FOUND message. They follow the unprepared-site rules: found by flying or walking past, then drawn on the map, with FIND IT / SEARCH jobs before that. The sites are on real ground found by a terrain search. Nothing is flattened, and the physics block is untouched.
- **EAGLE SHOULDER:** a mountain shoulder, 740 m up, 200 m long. One-way at 10 % uphill.
- **OXBOW BAR:** a gravel bar in a river bend, 180 m long, with water 6 m off the edge.
- **KNIFE SADDLE:** a crest strip only 12 m wide, 170 m long. One-way at 5.5 %, cross slope up to 18 %, and the ground drops away both sides.
- **TALL TIMBER:** a 250 m mown clearing in the south-east lowlands. About 120 spruce 18-27 m tall stand 90-150 m off both ends and along the sides. Clearing them needs about 17 deg from the threshold, so you come in steep. **They are solid.** `tallTick()` makes a wing or prop strike on one a crash ("Flew into the trees at TALL TIMBER"). Elsewhere the forest is still decoration.
- **DOGLEG FLAT:** two mown legs (120 m + 110 m) with a 26 deg kink. The second leg is surface, tree clearing, dressing and a map line too.
- **HIGH COL:** the highest strip at 1057 m, 140 m long, one-way, rough and in the snow. Air density is constant in this flight model, so it is hard for its shortness, slope and roughness, not for density altitude.
- **Pay:** jobs to or from a bush site pay x(1.2 + 0.2 x difficulty): BAR x1.4, CLEARING / DOGLEG x1.6, SHOULDER / SADDLE / COL x1.8. The other sites are unchanged at x1.2.
- **New camps:** climbers hut, raft guides, radio relay mast, timber cruisers, homestead, survey camp. All are in the one merged camp mesh (still 1 draw call, now ~10k tris).
- **Boards:** the new sites' boards come after Halvorsen, so the older boards keep their index and job seeds. Two airdrop X's moved so that every drop is still 900 m+ from any strip: BALDY RIDGE (-2700,900) to (-2200,1400), which the new high col was 400 m from. (Lower River stays.)
- **Tests:** t50 / t51 / t52 / t52h / t56 / t76 updated for 14 sites (the diff-3 mountain sites allow bumps < 1.7 m and cross slope < 25 %, and the Cub runs in t52 prove they are usable). New test t77 (14 checks). Screenshots: /workspace/qa-v077-<site>-{approach,ground}.png and qa-v077-map.png.

## v0.76 – rugged bush strips
Neil's list: make the airstrips look like real bush strips. Visual only: groundY / surfaceAt at every strip are unchanged (checked against v0.75), so the gear rolls on exactly what you see; the physics block is untouched (md5 `eee6637e…`).
- **Rugged runway textures** (`runwayTex('bush' / 'dirtb' / 'grayb')`): patchy colour from smooth value noise, bare dirt spots, ragged edges in drier rough grass, wider and darker wheel ruts that wander a little, and no painted bars. The v0.63 height cues stay: mowing bands, tyre tracks, grain. Used by Ridge, Lodge and Dry Fork, the Halvorsen gravel strip, and the 8 bush sites' surfaces. **Home keeps the tidy v0.63 texture**, with threshold bars and aiming blocks.
- **Dressing beside every strip** (13), one merged vertex-coloured mesh per strip (own seed, so world rand() is unchanged), distance-culled at 2.6 km:
  - Tall grass tussocks (7 thin blades) along both edges, 1-3.6 m out.
  - On the side away from the buildings: rocks (some half-buried boulders) and stumps. Driftwood logs on the river bars and lake shores instead of grass.
  - White half-buried tyres every 60 m down the edges, orange cones at the four corners, two oil drums at one end. Limp windsocks (no wind) at the bush sites that had none.
  - Nothing is on the surface or within 120 m of either end. Pieces skip spots too steep to sit on.
  - **Home stays tidier:** short sparse grass, 6 small rocks, 4 cones.
- Slopes and undulation: none added. The strips already follow the real ground, and any visual-only bump would disagree with groundY.
- **Cost:** +1 draw call per dressed strip within 2.6 km (2 at home: home + Ranger), 1-4k triangles each (home ~1.4k).
- t63 updated (the rugged dirt / gray kinds replace the plain ones). New test t76 (12 checks with the before build). Screenshots: /workspace/qa-v076-{ridge,lodge}-rollout.png and qa-v076-before-ridge-rollout.png (from the threshold, before/after), qa-v076-{ridge,elk,dryfork}-ground.png (the dressed edge), qa-v076-{ridge,lodge,elk,creek,home}.png (short final), qa-v076-home-ground.png, qa-v076-before-ridge{,-ground}.png.

## v0.75 – weather, no wind
Neil's list: subtle weather that can cut visibility. Only the look and sound change; the physics block is untouched (md5 `eee6637e…`) and there is no wind.
- **States:** clear, haze, light overcast, low cloud + valley mist, light rain, and fog banks at dawn only (EARLY). Each picks a neighbour when it ends, weighted to fair weather (clear + haze are ~2/3 of the time, rain under 10 %). States last 8-25 min (clear 15-25); a change blends over ~4-6 min (2 min time constant).
- **What it does:**
  - Fog distance x0.3-0.6 in poor weather, never closer than a 2.3 km fog end (no whiteout, even on THICK haze + NEAR draw), and the sky / fog greyed.
  - Sun and sky light dimmed up to 30 %, clouds greyer, the valley cloud deck lowered up to 260 m.
  - Mist: 26 flat see-through patches on valley floors (never within 450 m of a strip), grown and faded with the weather.
  - Rain: 1400 streaks in a box round the camera, moved in the vertex shader (no per-frame CPU work), none within 1.6 m so the cabin stays dry; a filtered-noise rain hiss on the ambient bus.
- **Cost:** +2 draw calls in rain (streaks + mist), +10k triangles; clear weather costs nothing extra (both hidden).
- **Saved** in the save (`wx`: state, time left, blend), still save v55, so older saves load and start clear.
- **Settings > GRAPHICS > Weather OFF / ON** (OFF = the v0.74 clear-sky look).
- **Clipboard PERF page:** a METAR-style line (`HOME AUTO 00000KT 3000 -RA BKN012 OVC020`) and the trend.
- Test hook `?wx=drizzle` (or clear / haze / over / mist / fog) holds a state.
- New test t75 (21 checks). Screenshots: /workspace/qa-v075-ground-{clear,haze,over,mist,drizzle,fog}.png (the same view, 170 m up, 1.6 km out), qa-v075-states-grid.png (all six), qa-v075-valley-{clear,mist}.png, qa-v075-clipboard-perf.png (the METAR line). t45 updated: the WX name and a no-wind Weather row are allowed now (ac.wind still checked zero).

## v0.74 – stack it to the roof
Neil's list: stack cargo higher in the rear seat and the baggage bay, so you CAN overload the Cub if you choose. The physics block is untouched (md5 `eee6637e…`); the W&B maths already flies every piece at its station.
- **Stack heights** (above the seat / floor): rear seat 0.60 → **0.82 m**, baggage bay 0.46 → **0.78 m**, rear floor 0.32 → **0.45 m**. Each zone also gets a roof (`ceil`: 0.86 / 0.90 / 0.70 m, measured against the cabin and the turtle deck) that a bouncing loose piece hits, instead of the old top + 25 cm.
  - Parcels: 4 high on the rear seat (was 3). Sacks: 3 high in the bay (was 2). Cement bags: 6 on the rear seat (330 lb).
- **Overload is your call:** nothing refuses a load for weight. Over max gross, aft CG and over 50 lb in the bay all still show on the loading line ("OVER GROSS", "OUT OF LIMITS", "BAGGAGE OVER 50 LB"), on the W&B card and in the throttle reminder.
- **Strapped stacks** stay exactly where they are however tall (a strapped piece is never moved). The belt and net are drawn over the top of the stack. A loose stack still slides and hops, never through the roof.
- Not done: pieces aren't turned 90° to fit two across, so a zone still holds one column of parcels side by side; the extra room is upward.
- New test t74 (15 checks). Screenshots: /workspace/qa-v074-strapped-stack.png (6 cement bags strapped on the rear seat, seen from the front seat), qa-v074-loose-after.png (the same stack loose after a hard shove).

## v0.73 – a real fuel hose
Neil's list: a physics fuel hose at the drums, with a nozzle you carry to the wing cap. The physics block is untouched (md5 `eee6637e…`). The fuel economy (price per gallon, credit and the receipt) is unchanged.
- **The hose:**
  - A 9 m verlet rope: 24 segments, 2 substeps and 14 constraint passes a frame, drawn as 24 instanced tube pieces (1 draw call). It runs from the pump outlet on the nearest red drum (any of the 4 strips, within 30 m).
  - It sags under gravity, lies on the ground with a little friction, and never goes through it.
  - The nozzle (spout, handle, red lever) hangs on the drum.
- **VR:**
  1. Grip the nozzle to take it, then carry it to a wing cap. Within 15 cm it snaps in: "NOZZLE IN - SQUEEZE THE TRIGGER TO PUMP".
  2. Fuel runs only while the trigger is held, at the usual 3 L/s, paid as it flows, with the same small haptic.
  3. Let go of the grip and the nozzle stays in the cap. Take it again to carry on.
  4. Pull it out (30 cm) and the session ends with the receipt.
  - Past 9 m from the drum it slips out of your hand ("TAXI THE CUB CLOSER"). It then falls and lies on the ground; pick it up again from there.
  - Let go within 45 cm of the drum and it goes back on its hook.
- The old "grip at the cap = nozzle in" is gone. Gripping a cap without the nozzle tells you to bring it.
- **Desktop:** G at a cap works exactly as before, and the hose now runs to that cap (the old thin line is no longer drawn).
- New test t73 (15 checks). Screenshot: /workspace/qa-v073-hose-to-cap.png.
- t45 (VR cap fill) and t72 (cap from the tyre) now carry the drum nozzle to the cap instead of gripping the cap.

## v0.72 – climb on to the Cub to reach the wing caps
Neil's list: the wing filler caps are 2.16 m up. Step up on the main tyre to reach them, easily and without jank. The physics block is untouched (md5 `eee6637e…`): this is on-foot code only, and the flight model is unchanged.
- **Standable surfaces on each side** (body frame, so they follow the parked Cub's attitude):
  - a step plate on the main-gear leg, 44 cm up (new small dark plate);
  - the tyre top, 80 cm up.
- **Feet:**
  - Your feet now track their own height (`FOOT.fy`). The highest surface within your footprint that is no more than 45 cm above your feet supports you.
  - Stepping up on to the Cub is eased at 2.6 m/s, so it's a short lift, not a cut.
  - Terrain and building floors snap as before.
  - Walking off the tyre starts a fall, and you land with the usual thump (a clack on metal).
  - Ground → step → tyre works; ground → tyre in one go doesn't (too high).
- **Hop:** 0.55 m within 3.2 m of the Cub, 0.4 m elsewhere.
- Moved from outside (getting out, a reset, a load, a test teleport): your feet go straight to the ground, as before.
- On the tyre the cap is about 0.7–0.9 m from your eyes, at chest height. The VR cap grab and the pump are unchanged.
- New test t72 (12 checks). Screenshots: /workspace/qa-v072-on-step.png, qa-v072-on-tyre.png (a stand-in body), qa-v072-cap-view.png (from the tyre top).

## v0.71 – the slung rifle is easy to reach
Neil's list: the rifle on your back should be easier to grab. The physics block is untouched (md5 `eee6637e…`).
- **Before:** the grab only counted within 30 cm of the stock's wrist, a point you can't see.
- **Now** (`rflBackReach`) either hand takes the rifle anywhere in a zone behind and over the shoulders. The zone is measured in your head-yaw frame, so it turns with you:
  - from 6 cm in front of your eyes backwards;
  - from 45 cm below your eyes to 30 cm above;
  - up to 42 cm to either side and 55 cm out.
  - Anywhere within 16 cm of the slung rifle's length also counts.
  - Reaching across with the left hand over the right shoulder works.
  - Hands out in front, down at the hip or far out to the side don't count.
- **Haptic hint:** a free hand gets one short tick when it enters the zone, then again after it has left and come back. It doesn't buzz every frame.
- New test t71 (11 checks). Screenshot: /workspace/qa-v071-back-grab-zone.png (the zone drawn in green on a stand-in body).

## v0.70 – ammo for sale at Dry Fork
Neil's list: a general store or hardware counter in one town selling rifle rounds by the box. The physics block is untouched (md5 `eee6637e…`). The world RNG is unchanged: the counter is plain geometry in the existing hangar, with no extra random draws.
- **Where:** a HARDWARE counter inside the Dry Fork strip hangar (right-hand wall). It has a sign (".44-40 AMMO - 20 ROUNDS $35 - RING THE BELL"), shelves with display cartons, and a brass bell.
- **VR:**
  - Tap or grab the bell to buy a box of 20 for $35 from your wallet. A green carton lands on the counter.
  - Grab a carton and its 20 rounds go into your belt pouch (60 max). With the pouch full, the box stays put.
  - Up to 3 boxes can wait on the counter.
- **Desktop:** Z at the counter takes a waiting box, or buys one if none is waiting.
- Not enough cash, or a full pouch: you get a message, nothing is charged, and you feel a soft haptic.
- **Saved:** boxes left on the counter (`hunt.sb`, capped at 3). Old saves load with none.
- The home ammo box by the cabin ($10 / 20) is unchanged.
- New test t70 (12 checks). Screenshots: /workspace/qa-v070-counter.png, /workspace/qa-v070-hangar.png.

## v0.69 – binoculars always come up the right way round
Neil: the binoculars were picked up backwards. The physics block is untouched (md5 `eee6637e…`).
- **One hand:** before, the binoculars simply copied the controller, with the eyepieces toward the hand's +z. Grabbing with the hand turned round (from the chest, say) left the objectives facing you.
  - Now the grab checks which way the eyepieces would face. If that's away from your headset, the binoculars are turned end for end about the hand's up.
  - The hand then wraps the other barrel (bL for a right hand), so the pair still sits inboard.
  - The check is made again when the other hand lets go.
- **Two hands:** the right palm stays on the right barrel, and the view axis is always the one toward your headset.
- New test t69 (9 checks): ahead, turned round, and turned 120°; two hands; letting go of one. HEAD (v0.68.2) fails 4 of them. t53 now grabs the binoculars with the hand turned the way you hold them up (it used to grab with the hand sideways, then turn it 90°).
- Screenshots: /workspace/qa-v069-reversed-grab-before-after.png (also -before / plain).

## v0.68.2 – rifle: the trigger hand comes from behind, along the stock
Neil, in the headset: "The wrist should be pointing straight up on the trigger hand. It would come from along the stock." The physics block is untouched (md5 `eee6637e…`). The controller-to-rifle angle (grip pitch −40°) and the recoil are unchanged.
- **Why it was wrong:** the wrist grip wrapped round the bore axis. That made the hand stand on top of the wrist with the palm down and the cuff pointing up, even though the controller hold put it behind.
- **New grip shape:**
  - The hand now wraps a post through the stock's wrist and the lever loop, tilted 16° back from vertical (the same tilt a natural pistol-style controller hold gives). Nothing is forced off your real hand's angle.
  - The forearm and cuff run back along the stock (cuff 16 cm behind the grip, level with it).
  - The back of the hand faces out and the palm lies against the stock. The knuckles stack up the wrist: index on top, little finger 6 cm lower.
  - The thumb lies over the top of the wrist. The index angles down into the guard onto the blade.
  - The middle, ring and little fingers go down through the lever loop and wrap it.
- Left-handed is the exact mirror image (same basis, back of the hand to the left).
- The solver gained a free axis for wrap grips and cylinder shapes (`wd`, `ax`). The other grips are unchanged.
- **Tests:**
  - New test t682 (7 checks): forearm direction, back of the hand, knuckle stack, and the wrist behind the grip, for the right and left hands.
  - t672's thumb check was eased (19 mm up, 66 mm back).
- **Screenshots:** /workspace/qa-v0682-{side-right,side-left,lefthand-side,shooter,behind,lever-mid}.png. Comparisons: qa-v0682-vs-reference.png (Neil's photo), qa-v0682-before-after-right.png, qa-v0682-shooter-vs-reference.png. Reference photos: /workspace/ref-rifle-pexels1.jpg, ref-rifle-pexels2.jpg.

## v0.68.1 – a proper menu: save / load, graphics, comfort, controls, audio
Neil: "...have menus for load/save, graphics and any other options you might think it needs." The physics block is untouched (md5 `eee6637e…`). The world RNG is unchanged.
- The wrist MENU board is now a tabbed menu: RESUME, SAVE / LOAD, GRAPHICS, COMFORT, CONTROLS, AUDIO. The buttons are big (64 px rows on a 0.8 × 0.5 m board). It opens on the tab you last used.
- **Save / load:**
  - SAVE NOW and LOAD LAST SAVE.
  - 3 slots, each with its date and time, the nearest strip and your cash, and SAVE HERE / LOAD buttons. The autosave shows the same info.
  - NEW GAME.
  - New game, load, and overwriting a used slot all need a second poke within 4 s. Load and new game restart the page; saving is held off until the restart.
  - Saves now carry `meta: { cash, loc }`. Old saves still load.
- **Graphics:** every row as before, plus a new QUALITY preset next to PERFORMANCE / BALANCED. The PERF strip shows only on this tab.
- **Comfort:** vignette, turning, stick on release, control labels, and a RECENTRE + SET HEIGHT button.
- **Controls:**
  - Dominant hand: LEFT moves the watch and its MENU to the right wrist and pokes with the left finger.
  - Haptics.
  - A button reference.
- **Audio:** master, engine + flight, ambient, and effects volumes. The engine, wind and rumble go through one bus, and clicks, shots and the horn through another.
- **Pointing:** besides the finger poke, point a controller at the board (an orange dot) and pull the trigger. The rifle can't fire while the menu is open.
- **Desktop:**
  - Esc or F2 opens the same board as a page overlay (click it). Leaving mouse-look with Esc opens it too.
  - ` still opens the old settings list.
- Everything is saved in localStorage (`bp_gfx`, `bp_menutab`, `bushpilot-save-slotN`).
- New test t681 (22 checks). t45 and t48 were updated for rows per tab.
- Screenshots: /workspace/qa-v068-menu-{desktop,vr-board,tab-resume,tab-save,tab-save-filled,tab-gfx,tab-comfort,tab-controls,tab-audio}.png.

## v0.68 – the wrist shows the menu only when you turn it to you
Neil: "Only have the menu context icon show up when the player turns their wrist." The physics block is untouched (md5 `eee6637e…`).
- v0.62 hid only the MENU button. The watch face itself still always drew the grey "MENU BELOW: SETTINGS" bar.
- Now that bar shows only while the wrist faces the headset (the same angle and distance hysteresis as the button), or while the menu is open. The wallet, job, fuel and status lines stay on the watch face all the time.
- New test t68 (5 checks): watch pixels with the wrist turned away and to you, status text kept, button hidden and shown.
- Screenshots: /workspace/qa-v068-watch-away.png, /workspace/qa-v068-watch-facing.png.

## v0.67.2 – rifle: clear sights, a real grip, lever on a button, easy loading
From Neil's headset test, with his reference photo of a hand on a lever rifle. The physics block is untouched (md5 `eee6637e…`). Recoil is unchanged.
- **Hammer in the sights:** with the hammer down, its top stood 6 mm into the sight line (y 57.8 mm against 51.7 mm). The spur is now cut to 5 mm under the sight line (top 46.7 mm; cocked 34.7 mm), so the rear notch and bead are clear either way. The sights are unchanged, so the zero is too.
- **Grip, as in the photo:**
  - The wrist grip shape takes in the lever's top bar, so the middle, ring and little fingers curl inside the lever loop round the wrist and the bar.
  - The palm sits 13 mm lower on the wrist.
  - The thumb wraps over the top of the wrist behind the hammer.
  - The index curls into the guard round the trigger blade (it only feels the blade, and a minimum curl hooks it), and still curls further with the pull.
- **Lever without letting go:** B (Y if the rifle is in your left hand) on the rifle hand works the lever: down and back up, out goes the case, the hammer cocks and the next round is chambered. While the rifle is held, that button doesn't do its usual job (B: reset, Y: board). The hand rides the loop down and back with the lever. The physical lever (support hand on the loop) and the one-handed flick still work.
- **Loading is forgiving:** bring a round's tip within **6 cm** of the loading gate, pointing within about **60°** of forward, from any side, lever open or shut. It snaps onto the gate and slides in (60 ms + 100 ms) with a click, the gate sound and a haptic tick. Before, it had to come from behind and outside the gate, inside 2.5 cm, with the lever shut. The belt pouch now gives a round from **17 cm** (was 12 cm).
- New test t672 (15 checks): hammer under the sight line and the eye-to-bead ray clear, thumb, index and finger placement, the lever button and a full cycle, the hand riding the lever, loading at 5 cm and 46°, no load at 7.6 cm or 72°, loads with the lever open, pouch reach. t67 updated for the new gate rule.
- Screenshots: /workspace/qa-v0672-sights-hammer-down{-before,}.png, qa-v0672-sights-cocked.png (gloves hidden: the sight picture alone), qa-v0672-grip-{right,left}{-before,}.png, qa-v0672-grip-top.png, qa-v0672-grip-vs-reference.png (Neil's photo beside the new grip), qa-v0672-lever-mid.png, qa-v0672-reload.png (a round at the gate, gloves hidden).

## v0.67.1 – binoculars: the view comes up before they reach your face
Neil (on Quest): "Have to put binoculars too close to headset so it clips through the camera." The physics block is untouched (md5 `eee6637e…`).
- **Before:** the 7x view came up when the eyepieces were within 17 cm of the headset in any direction. It was a small ring in the middle of the view, and the binoculars and your hands stayed drawn round it, right at your eyes and through the near plane.
- **When it comes up now:** with the eyepieces **12 cm or less** in front of the headset, measured along your view. They can be up to **7 cm off to the side** and must look within about 40° of where you look. It stays up out to **15 cm**, 9.5 cm to the side and about 57° (hysteresis, no flicker). Eyepieces more than 3 cm behind your eyes don't count.
- **While zoomed:** the binoculars aren't drawn. A head-locked black mask covers the whole view with **two overlapping round holes** (soft edges) showing the 7x picture, so nothing near your face shows round it. The magnification is the same as before.
- **Not zoomed:** the binoculars aren't drawn while any part of them is within **6 cm** of your eyes.
- New test t671 (14 checks): the on and off distances with hysteresis, lateral slop, aim, hidden while zoomed, hidden inside 6 cm.
- Screenshots: /workspace/qa-v0671-bino-{zoomed,zoomed-close,close-sideways}-{before,after}.png.

## v0.67 – rifle: old aim and reload feel, procedural grip, trigger the right way round
Neil: "Rifle: use the old aim/reload code (v0.10–v0.44) on the current model, keep the current recoil, procedural grips, and the trigger is backwards." The physics block is untouched (md5 `eee6637e…`). Recoil is unchanged.
- **Trigger:** the blade curved backwards. It is now mirrored about its pin so it curves forward, and it rotates with your trigger finger (the analog value), not only on a shot.
- **Procedural grip:** the stock's wrist grip shape now matches the measured wrist (and the lever loop below it). The fingers curl joint by joint round the wrist. The index reaches forward onto the trigger and curls a little more as you pull.
- **Ported from v0.9–v0.44:**
  - Pickup blend: the rifle moves from the rack (or the ground, or your back) into your hand over 0.12 s. A change of hold, such as the forend hand going on or off, blends over 0.08 s.
  - Shouldering: the stock's own pull is capped at 3 mm and 0.6° per 90 Hz frame. Hand motion passes straight through.
  - One-hand inertia: the muzzle lags a fast start or stop about the wrist (critically damped, and a steady swing has no lag).
  - Free hold: let go of the wrist while the forend is held and the rifle stays where it was in the forend hand (it can't fire). Grab the wrist again to carry on.
  - Ejected cases carry the rifle's velocity.
  - Loading gate: the round only goes in from behind and outside the gate, pointing forward, with the lever shut. In the last 5 cm it swings onto the gate axis, then slides in over 0.14 s. A full tube says MAGAZINE FULL (at most every 1.5 s) and you keep the round.
- Not ported: the old right-stick grip-angle adjust. The stick is snap turn and crouch now.
- New test t67 (20 checks): trigger direction and travel, index on the trigger, fingers curled, pickup blend, inertia and settle, free hold and regrip, gate cone (wrong angle and backwards rounds don't load), slide-in, MAGAZINE FULL.
- Screenshots: /workspace/qa-v067-rifle-{grip-right,grip-left,fore-left,grip-right-trigger}-{before,after}.png.

## v0.66 – nothing floating at the right door
Neil: "Floating handle on the right cockpit door again." The physics block is untouched (md5 `eee6637e…`).
- **The cause:** not the v0.49.1 batching bug, which is still fixed (every door and window part leaves the static batch when it moves). The floating "handle" was the **front bracket of the Cub's rifle rack** (v0.53). It is fixed to the cabin, but it sat on the right wall 15 cm aft of the handles, which is over the door and window panes. With the door shut it looked like part of the door. With the door or window open it hung in the air in the opening.
- **The fix:** that bracket now sits 2 cm behind the door post, on the fixed wall. The racked rifle doesn't move; it rests on the two brackets 18 cm apart.
- **The latch levers on the right door and window** also stood 2.5–4.8 cm off their panes, beside the handle blocks, with nothing joining them. Their pivots now sit on the door skin and the window glass. The left-side latches are unchanged.
- New test t66 (5 checks): no fixed cockpit part over the right door or window panes (on v0.65 it finds the bracket), and both right latch pivots on their panes, shut and open.
- Screenshots (seated): /workspace/qa-v066-door-{closed,lower-open,upper-open,both-open}-{before,after}.png. Also qa-v066-door-ghost-before/after.png: the door and window hidden, so anything left in the opening is a floater; before shows the bracket, after shows nothing. Plus qa-v066-door-open-wide-*.png and qa-v066-door-rack-*.png.

## v0.65 – binoculars: procedural grip, one hand or two
Neil: "Binoculars: procedural two-hand grip, fingers curl to the body." The physics block is untouched (md5 `eee6637e…`).
- Before, the binoculars hung off the controller with the hand in a generic half-closed 'hold' pose, and only one hand could hold them.
- **Procedural grip:** two new grip shapes on the barrels (GDEF `bR` / `bL`, cylinders r 21 mm). The right hand wraps the right barrel and the left hand the left, using the same solver as the cockpit knobs and the rifle: each finger curls joint by joint until it touches, and the thumb opposes.
- **One hand:** the barrel sits on the palm's grip line, so the hand stays where the controller is.
- **Two hands:** grab the other barrel with your free hand (on foot, or in the seat). The pair then spans both palms: its across axis runs palm to palm, and it looks along the average of both controllers' forward. Let go with one hand and the other keeps them; let go with both and they go back on the chest (in the Cub, their holder).
- Moving between one and two hands re-solves both grips on the new pose.
- New test t65 (14 checks): palm on the barrel axis, curled fingers, two-hand span and centring, hand-over on release.
- Screenshots: /workspace/qa-v065-bino-one-hand.png, /workspace/qa-v065-bino-two-hands.png, /workspace/qa-v065-bino-two-hands-top.png.

## v0.64 – clipboard pages
Neil: "Clipboard pages flipped by the trigger: Manifest, W&B (with graph), damage/maintenance, extras (fuel/endurance/V-speeds), keyboard alternative on desktop." The physics block is untouched (md5 `eee6637e…`).
- The kneeboard has a tab bar and four pages:
  - **1 JOBS**: the existing manifest.
  - **2 W&B**: the station table (the same rows as the loading card), the total against the gross, CG limits, payload left, and the envelope graph with the current point.
  - **3 CUB**: tach, landings, the 100-hour with a bar, oil / tyres / brakes / gear / engine bars, power cap, braking and the last touchdown rate.
  - **4 PERF**: weight, fuel, endurance at 65% and full power (and the current power when running), and the V-speeds scaled to this weight (book PA-18-150 figures × √(weight / 1750)).
- **VR:** the trigger of the hand holding the clipboard steps to the next page, once per pull. While you hold it, that trigger is not read as brake; the other hand's trigger still brakes.
- **Desktop:** with the clipboard held up (N), **.** / **,** turn the pages forward and back.
- The canvas still redraws only when its content key changes. Each page has its own key, so a flip or a change in the shown values redraws it.
- New test t64 (13 checks): desktop and VR flips, wrap-around, no brake from the holding hand, the endurance against the burn rate, the stall speeds below gross.
- Screenshots: /workspace/qa-v064-page-jobs.png, -wb.png, -cub.png, -perf.png.

## v0.63 – strips and roads on the ground, runway texture
Neil: "Some road strips and runways float above the terrain. Conform them to groundY per vertex / subdivide. Add a low-poly runway texture (grass/dirt, markings, edge markers, tyre tracks) for judging height on approach." The physics block is untouched (md5 `eee6637e…`). The world layout is unchanged: the instanced placement hash and the next rand() value match v0.62.
- **The cause:** the ground is drawn as flat triangles on a 40 m grid (120 m beyond 3 km). The ribbons sampled the ground only at their own vertices, every 8–10 m, and sat at fixed offsets, so they bridged dips and cut into rises. Measured against the drawn ground (terrainHeight):
  - Ridge (meadow) strip: a flat sheet, 1.6 m above the ground in places and buried in others.
  - Lodge strip: −0.37 to +0.39 m. Bush ribbons: −0.22 to +0.26 m. Roads: +0.12 m everywhere, up to 0.33 m. Halvorsen: up to 0.12 m.
- **The fix: exact conforming.** A new `conformPoly` cuts each ribbon polygon along the ground's triangle edges (the x, z and x + z lines of the 40 m grid; the 120 m grid lines are a subset). Every piece then lies on one flat ground triangle, and its corners at terrainHeight + offset are the surface itself.
  - Now every strip, runway, bush ribbon and road is within 0.03–0.05 m of the ground at every sample. The new test t63 checks all seven ribbon meshes.
  - Applies to the home strip, Ridge, Lodge, Dry Fork, Halvorsen, all bush-site ribbons and the roads. The Ridge tyre markers, threshold boards and windsock now stand on the ground too.
  - Cost: +1.8k triangles for the roads and +0.6k for the bush ribbons, about +0.8k in total once the strips that dropped triangles are counted. Draw calls are unchanged.
- **Runway texture (`runwayTex`):** one 128×1024 canvas over the whole strip, about 0.3 m a pixel, mipmapped with anisotropy 8. It has:
  - mown bands every ~8 m, which give flow and height cues on short final;
  - two worn tyre tracks, darker in the touchdown zones;
  - rough edges with white edge marks every ~19 m;
  - white threshold bars at both ends and aiming blocks.
  - Variants: grass for the home strip, Ridge, Dry Fork and Lodge (each keeps its own green tint); dirt for Halvorsen gravel; and an untinted gray that the bush ribbons' vertex colours multiply. Mown 'short' bush strips get the pattern; tracks, sandbars and shores get a plain texel.
  - The noise comes from a local generator, and the old grain textures are still drawn for their rand() calls, so nothing else in the world moves.
- Screenshots: /workspace/qa-v063-meadow-before.png / -after.png (the Ridge strip half-buried, then whole), /workspace/qa-v063-lodge-before.png / -after.png, /workspace/qa-v063-home-final-before.png / -after.png (short final with the markings).

## v0.62 – wrist MENU button only when you look at your wrist
Neil: "Wrist menu button: appears only when that wrist is turned toward the face." The physics block is untouched (md5 `eee6637e…`).
- Before, poking anywhere on the left wrist screen opened SETTINGS. A finger brushing the wrist while flying or loading could open it.
- **The MENU button:** a separate gold button now sits under the wrist screen. It shows only while the screen faces the headset.
  - Facing means the screen normal is within ~52° of the line to the eye (cos > 0.62) and the wrist is within 0.6 m.
  - It hides past ~68° (cos < 0.38) or beyond 0.75 m. The gap between the show and hide limits stops it flickering at the edge.
- Only the button opens or closes SETTINGS; the message screen ignores pokes. A fingertip already on the button's spot when it appears has to lift off first.
- The wrist footer reads "MENU BELOW: SETTINGS". The help overlay and CONTROLS describe the new gesture.
- Tests:
  - New t62 (13 checks): hidden turned away, shown facing, 60° stays, 70° hides, coming back from 60° stays off, 0.8 m hides, 0.5 m shows, 0.7 m stays, hidden or screen pokes do nothing, no press when it appears under the finger, the button opens SETTINGS.
  - t45's wrist test now faces the wrist and pokes the button.
- Screenshots: /workspace/qa-v062-wrist-facing.png (button shown) and /workspace/qa-v062-wrist-away.png (turned away, hidden).

## v0.61 – either hand works every cockpit control
Neil: "Both hands can use everything in the cockpit. The left hand can't grab the stick now." The physics block is untouched (md5 `eee6637e…`).
- **Stick and throttle, either hand.** The stick used to answer only the right hand, and the throttle only the left. Now:
  - Whichever hand squeezes on a control holds it.
  - Both can be held at once, in either combination.
  - The other hand can't snatch a control that is already held.
  - The yellow ring, the tip label, the procedural glove grip (wrap on the stick or throttle) and the haptics follow the holding hand.
- **Rudder:** the left thumbstick, or the right one when it is pushed further, so you can fly with the stick in your left hand.
- **Brakes:** the trigger of the hand that isn't on the stick. That is the left trigger, as before, unless the left hand flies.
- Switches, knobs, the flap T-grip, the trim crank, the windows, the map, the kneeboard and the card already worked with both hands; a new test covers every one.
- Tests: new t61 (20 checks). It covers:
  - Left-hand stick: aileron and elevator sense, and the grip pose.
  - Right-hand throttle together with the left-hand stick.
  - No stealing a held control.
  - Brake and rudder mapping, and the default hands unchanged.
  - Every switch ringing for both hands.
  - Master and panel light with either hand, and the windows.
  - t42 and t491 are unchanged and pass.
- Screenshot: /workspace/qa-v061-left-stick-right-throttle.png.

## v0.60 – no more z-fighting on cargo labels and signs
Neil: "Z-fighting on delivery boxes (labels) and shop signs - fix (offset/polygonOffset)." The physics block is untouched (md5 `eee6637e…`).
- **Cargo labels:** every label quad now sits at least 4.5 mm clear of whatever is under it; 6 mm off the face, more where tape or a tag is underneath. Before, the parcel and medkit top labels and the fragile-box front label were 1.5–2 mm from tape or stickers, and the carcass front label was 3 mm inside the body.
  - The cargo shader also pulls each label 0.15 % of its distance toward the eye, along the view ray. On screen it lands on exactly the same pixels; in the depth buffer it wins against the box face at any range, including through the binoculars.
  - Tape, stickers, tags and trim get the same pull, smaller: 0.03 % plus a little more for each later part, so a sticker's icon beats the sticker. This fixed the fragile tape that striped red and brown at 70 m.
  - Still one material, one draw call per piece. Measured gaps: parcel 5.0 mm, fragile 4.5 mm, medkit 5.5 mm, carcass 6.0 mm (it was buried by 3 mm).
- **Signs and boards:** depth-biased toward the eye with polygonOffset, so they stay clean at any range.
  - Painted site and town signs had their backboard face at exactly the same depth; a ray test found gap 0.000 m.
  - Job boards, the service and parts boards, the hangar sign and the emergency signs sat 2 mm off their backing.
  - None of these are batched, so draw calls are unchanged.
- Screenshots:
  - /workspace/qa-v060-labels70m-before.png / -after.png: cargo at 70 m through a 1.2° lens. Before, the fragile tape is striped.
  - /workspace/qa-v060-labels-before.png / -after.png: 14 m.
  - /workspace/qa-v060-sign-before.png / -after.png.

## v0.59.1 – quality pass
Neil: "Can you do a performance and quality pass." This is the quality half. A headless play-through covered every board type, loading and strapping, deliveries, special cargo, a hunt, an airdrop, fuel, rep up to the Halvorsen unlock, fitting an upgrade, and medevac/SAR call-outs. A text checker drew every canvas (boards, kneeboard, wrist, signs, service and parts boards) and flagged text that ran off the edge, was squeezed more than 1.25× or overlapped other text. Every save was reloaded from awkward moments, including damaged saves. The physics block is untouched (md5 `eee6637e…`).
- **Job boards:** the item line and the third line no longer squeeze long text down to about 70 % width. They try shorter versions first, then 2 px smaller, and only then squeeze.
  - Deliveries list "N PIECES" in place of the item list.
  - Hunts read "HUNT AREA: <herd>".
  - Airdrops read "AIRDROP: <who> AT <place> - KM - N BUNDLES".
  - Special cargo shows the bonus without the long explanation.
- **Kneeboard:**
  - Three jobs plus an emergency call is four entries. The fourth used to fall off the bottom; now a compact layout fits all four.
  - The emergency call is listed first.
  - The REQUEST and rep stars moved from the nav line, where they overlapped the distance and heading, onto the short due line.
  - The title, route, nav and cargo lines fit their width; the cargo line was cut at 40 characters.
- **Wrist:**
  - The current message used to show only its first 26 characters, and in VR the wrist is the only place you can read it on foot. It now word-wraps and shows two lines at a time, paging every ~2.6 s.
  - Long messages stay up long enough to page through (3 s minimum, 2.6 s per 50 characters).
  - The wrist shows five lines above the button (it was four, and the fifth drew under the button). The message comes before the maintenance or rep lines.
  - The cockpit info screen pages long messages the same way.
  - Code that set a fixed message time after `say` (radio calls, call-outs, notes, binoculars) now only lengthens it.
- **Messages:**
  - One hard knock on fragile cargo used to post three "JOLTED … DAMAGE n %" messages in three frames. Now one line updates in place.
  - Two deliveries in the same frame are both shown (joined, then paged); the first one used to be lost.
- **Emergency sign:**
  - Medevac calls have the name and the injury on their own lines; they ran together and were squeezed.
  - Shorter pickup line: "PICK UP AT X > DRY FORK CLINIC".
  - Shorter SAR line: "FIND THEM, DROP SUPPLIES OR FLY ONE OUT".
- **Save / load:**
  - A save with a damaged `foot` entry (not a list) threw at startup and the page never finished loading. It is now checked, and so are the Cub position and quaternion (finite numbers only).
  - The whole load is wrapped. A save that still can't be read starts a new game with "THE SAVE COULD NOT BE READ - A NEW GAME", not a blank page.
  - Checked and fine: 195 single-field corruptions of every sub-object, plus saves taken mid-airdrop (the bundle in the air counts as dropped), mid-upgrade fit (the part goes back on the floor), with a cargo piece in your hands (back on the ground), and during field dressing.
- **Zombie-era leftovers removed:**
  - Gone from the v0.40 town dressing and the v0.39/v0.38 sites: the spray paint ("BITTEN INSIDE", "NO SURVIVORS", "K-12?? HALVORSEN LIED"…), the bodies in the street, the body bags, the blood stains, and the plywood QUARANTINE board.
  - The checkpoint signs now read ROAD CHECK / FIRE SEASON / PERMITS PAST HERE and STOP / ALL VEHICLES / SHOW YOUR PERMIT. The ranger station's EVACUATE board now reads NO CAMPFIRES OUTSIDE PITS.
  - The removed helpers still take their random numbers, so every other object in the world is in exactly the same place (checked by hashing the world). This removes 15 meshes, 2.3k vertices, 15 canvas textures and ~2 KB of file.
- The help overlay says v0.59.
- Tests: t52, t53 and t54 accept the shorter board wording (`AIRDROP: …`, `HUNT AREA: …`).

## v0.59 – performance pass
The target is the Quest 3 browser at 72 Hz BALANCED (13.8 ms). Tools in `bpt/p59`:
- per-view draw / triangle / CPU / allocation / GC / texture-upload / shader-link counts, with source-line tags on every draw;
- a scripted 2-minute flight timeline;
- far-draw, program-switch and allocation (CDP heap sampling) probes.

The physics block is untouched.
- **The biggest cost: the towns were drawn everywhere.**
  - The v0.47 static batcher merged the town and site meshes (one mesh each, already distance-culled by `townTick`) into the 250 m cell of their *origin*. That made one 42.6k-triangle batch, always drawn.
  - These meshes now stay out of the batches, keep their own distance culling, and draw only within their range.
  - This takes 33–42k triangles off every view (static batches: 56.8k → 14.2k triangles).
- **Deer:**
  - The instanced far deer have their own material copy. They shared one with the item meshes, which made three.js rebuild the program parameters on every switch.
  - A far LOD past 260 m is a vertex-clustered copy built at load: deer 2098 → 296 triangles, stag 3670 → 430. This saves ~13k triangles over a herd from the air.
  - The terrain height is looked up only when a deer has moved.
  - The skinned-deer shader is compiled at load for all four light combinations. Before, it was a ~200 ms link the first time a herd came within 160 m; it was the only first-sight shader compile in the timeline.
- **Garbage:** `Math.hypot` allocates on every call in V8 (~5 KB a frame in the deer loop alone). All 107 calls outside the physics block now use a plain `hyp()`; the 11 inside it are untouched. Also:
  - the active-job list in the per-frame special-cargo, smoke and drop-hint loops reuses one array;
  - the latch loop no longer spreads a copy of the cockpit hands every frame;
  - per-frame allocation in flight went from ~134 KB to ~43 KB.
- **Distance culling:**
  - Cargo left on a pad: 350 m (2.5 km through binoculars).
  - The racked or dropped rifle: 250 m. Its 5 draws were drawn from 3.7 km away.
  - Boards were already off past 400 m; townsfolk past 200 m.
- **Canvas uploads:** at most one job-board repaint per half second, so arriving at a strip no longer stacks board redraws and uploads in one frame (a 14.6 ms spike in the timeline).
- Lights are unchanged (two dynamic lights, always in the scene, all combinations precompiled).
- Not done: putting the parked Cub's physics to sleep on foot. It is ~50 KB a frame of allocation, but it is the physics block.

Per view, before → after (SwiftShader headless, fixed 1/72 s, BALANCED). CPU is the JS time including the render submit. CPU is within the box's noise (a same-session re-run of the old build gave 1.98 / 1.55 ms for seatHome / climbForest, against 2.16 / 1.65 now):

| View | Draw calls | Triangles | CPU ms | Alloc KB / frame | GC / 120 frames | CPU spikes |
|---|---|---|---|---|---|---|
| seatHome | 80 → 85 | 278.0k → 244.9k | 1.72 → 2.16 | 134.9 → 121.3 | 4 → 5 | 1 → 5 |
| climbForest | 69 → 72 | 256.2k → 212.6k | 1.42 → 1.65 | 133.9 → 42.3 | 11 → 7 | 0 → 0 |
| seatOverDryFork | 87 → 87 | 211.6k → 188.2k | 1.45 → 1.57 | 122.2 → 44.3 | 12 → 8 | 0 → 0 |
| overPine | 48 → 49 | 199.5k → 165.6k | 1.26 → 1.44 | 83.1 → 82 | 12 → 13 | 1 → 0 |
| footHome | 33 → 34 | 165.1k → 129.1k | 1.05 → 1.26 | 64.9 → 65 | 11 → 9 | 0 → 0 |
| footRidge | 33 → 34 | 164.5k → 128.5k | 1.04 → 1.22 | 67.8 → 69.1 | 11 → 12 | 0 → 0 |
| footDryFork | 30 → 30 | 162.7k → 123.4k | 0.98 → 1.35 | 63.2 → 60.9 | 10 → 11 | 0 → 1 |
| herd60 | 49 → 50 | 203.2k → 168.3k | 1.18 → 1.4 | 67.7 → 66.5 | 12 → 12 | 0 → 0 |
| herdBino | 31 → 31 | 168.9k → 129.6k | 1.15 → 1.44 | 69.3 → 69.7 | 10 → 12 | 0 → 1 |
| footUpg | 49 → 51 | 173.2k → 141.5k | 1.15 → 1.37 | 65.5 → 65.8 | 11 → 8 | 0 → 0 |
| footHalv | 32 → 32 | 169.3k → 129.9k | 0.87 → 1.26 | 63.3 → 61.8 | 10 → 10 | 0 → 0 |
| overBurnt | 46 → 47 | 194.1k → 159.2k | 1.16 → 1.38 | 66.5 → 61.1 | 10 → 10 | 0 → 0 |
| footSar | 81 → 75 | 220.6k → 193.4k | 1.51 → 1.63 | 73.5 → 65.6 | 12 → 11 | 0 → 0 |
| sarBinoAir | 46 → 47 | 205.3k → 168.8k | 1.25 → 1.42 | 69.9 → 61.8 | 11 → 10 | 0 → 0 |

2-minute scripted flight (8640 frames: Home take-off, climb over the forest, Pine Flats, a herd, Lodge, Ranger, Ridge, back), before → after:

| | Before | After |
|---|---|---|
| CPU median ms | 1.6 | 1.5 |
| CPU p95 ms | 2.9 | 2.4 |
| CPU p99 ms | 4.9 | 4.6 |
| Spike frames (> 2× median) | 225 | 153 |
| Frames with shader links after load | 2 | 1 |
| GC events | 672 | 383 |
| Alloc KB / frame | 118.8 | 34.5 |
| Texture upload MB (2 min) | 24.1 | 24.3 |
| Draw calls median / max | 71 / 98 | 75 / 94 |
| Triangles max | 302335 | 255301 |

The remaining shader links are all at frame 0 (load). A few ~100 ms outliers in the after run line up with load from another process on the box. In isolation, a board, kneeboard and map repaint at those points costs 2–8 ms.

## v0.58 – townsfolk, medevac and search-and-rescue
Neil: "recurring townsfolk (named, simple low-poly figures at their strips/camps, short notes/radio lines that build small stories across jobs, tied to rep/requests), medevac jobs (stretcher/injured passenger loaded into the rear seat, W&B, time-critical, smooth flying matters), and search-and-rescue (find an overdue hiker/canoe party from the air using binoculars, mark/airdrop supplies or land nearby to pick up)." The physics block is untouched (md5 `eee6637e…`). Emergencies run on their own list, outside the job boards, so every board offer and every pay stays the same as in v0.57 (t54 and t56 pay checks pass unchanged).
- **Townsfolk:** 14 low-poly figures, each one merged body plus a waving arm.
  - One customer stands beside each of the 13 job boards: Old Pete, Foreman Dawson, Mrs Anders, Mae at the feed store, Prospector Joe, Trapper Bill, Ranger Kowalski, Dr Lindqvist, and the rest. Nurse Okafor stands by the Dry Fork pad.
  - They turn to face you within 12 m. Walk within 4 m and they wave and say hello. The hello depends on their rep tier ("OH. IT'S YOU." / "MORNING, NEIL." / "THERE'S MY PILOT!"), adds their current story line, and thanks you if you're carrying their request.
  - A hello waits for a quiet moment, so it never covers a message that is still showing.
- **Stories:** each story has four beats. A delivery or airdrop to that customer moves their story on one beat at rep 35, 50 and 65, then at 80 or after a rescue.
  - Each beat arrives as a NOTE a few seconds after the delivery message.
  - With the COM radio fitted, their latest radio line comes up every few minutes.
  - Beat 3 of four stories is a **scripted emergency**. It is the next call-out, it doesn't expire, and finishing it gives +10 rep and opens the last beat:
    - Old Pete: his granddaughter Lily goes up the Baldy trail alone (SAR).
    - The Ridge Crew: young Tommy and a chainsaw (medevac).
    - Mrs Anders: nephew Erik's canoe party is overdue on the Lower River (SAR, 3 people).
    - Prospector Joe: falls into his own sluice (medevac). His figure is missing from Creek Bar while he's the patient.
  - Mae's story leads to the valley clinic: Nurse Okafor starts work and the kids paint "NEIL'S FIELD". Ranger Kowalski puts you on the SAR roster.
- **Call-outs:** the first comes at 3 min of game time, then every 6–10 min after the last one ends. Unscripted ones expire after 12 min ("THE STATE HELICOPTER HAS THE MEDEVAC - STAND DOWN"). One emergency runs at a time, alongside your board jobs.
  - **The red EMERGENCY CALL-OUTS sign** stands on the left of the Home, Ridge, Lodge and Dry Fork boards. It shows the call, the pay and the time left. Poke it in VR, or press desktop **4**, to accept. When you're on an emergency, the same sign shows its status and a poke or 4 hands it over to the state helicopter (−6 rep; not possible once the patient is aboard).
  - **By COM radio** in the Cub (master on): `RADIO - RANGER KOWALSKI: "ALL PILOTS, MEDEVAC: …" (C TO TAKE IT)`. Press **C**, or poke the radio's face in VR. Without the radio you only hear about call-outs at a sign.
- **Medevac:** pick up at a strip, camp or bush site (bush sites go onto the map), and fly to the **Dry Fork clinic**.
  - Pay is $320 + $70/km + $30/km out from Home, roughly $500–900.
  - Due in 8 + 1.7 min per km.
  - The patient's condition clock runs for 30 + 2 min per km.
  - The casualty sits on a stretcher, waving. Walk up and they lean on you and follow at 1.25 m/s. At the Cub's door, with the Cub stopped and the engine off ("THEY WON'T WALK PAST A TURNING PROP") and the rear seat clear, they climb onto the rear seat.
  - **The patient** is a cargo piece on the rear seat: 140–200 lb, seated, blanket and dressing. Their weight goes into W&B automatically: the rear-seat row and the plan line move. They can't be lifted out, and they count as secured.
  - **Condition** drops 1/life per minute, at half that rate while they wait on the ground. Flying rough (cabin roughness above 0.2) makes it faster: at 0.5 it is ×2.2 and they cry out "FLY SMOOTHER". Flying with no belt (/) adds ×0.5. Warnings come at 50 % and 25 %.
  - **The handover:** shut down within 90 m of the Dry Fork pad and Nurse Okafor takes over. Pay = pay × (0.4 + 0.6 × condition), half if late. Rep goes through the normal job path.
- **Search-and-rescue:** an overdue hiker, hunter, canoe party or kayakers in one of 6 areas: Baldy Trail, Spruce Hills, East Woods, Lower River, Big Bend and East Lake. Each area has 3 spots found at load on flat dry ground or a river or lake bank, with the trees cleared round them.
  - Pay is $380 + $60/km. Due in 16 + 2.5 min per km.
  - Two 15–25 lb supply bundles appear on the pad of the strip you took it from.
  - The map and kneeboard show only a **450 m search circle**. The party is 60–280 m off its centre.
  - **Spot them:** fly within 150 m below 260 m AGL, or look through the **binoculars (V)** from up to 4 km. That gives "SPOTTED: ERIK'S CANOE PARTY - 3 PEOPLE WAVING AT LOWER RIVER, 460 M (BINOCULARS)", and an X on the map.
  - The party is a tent or a canoe and orange tarp, plus 1–3 people who wave at the Cub within 900 m.
  - **Airdrop:** use the v0.52 bundle drop (G, or push one out the door). A bundle that lands within 60 m and not in the water finishes the job: 60 % of the pay and +6 rep. Further away, or in the water: "THEY CAN'T GET TO IT".
  - **Or land nearby:** walk up, and one of the party climbs aboard just like a medevac patient. Fly them to the clinic for the full pay.
- **Map:** the call-out shows as a red ring with a ?, the found party as a red X, a medevac pickup as a red cross, and the clinic as a ring.
- **Kneeboard:** MEDEVAC / SEARCH + RESCUE entries with route, heading and distance to the pickup, search circle, party or clinic, condition, belt and due time.
- **Save** (still v55) adds `emg` (call, active job, story queue, story beats, next call). The patient stays aboard across a reload. A bad save is cleaned up, and no save means a fresh start. Story beats are saved with it.
- **Tests:** a new t58 (20 checks: figures, greeting, beats and notes, scripted call, first call, expiry, sign and key 4, radio and C, board offers untouched, pickup, prop, rear seat, W&B, condition rates, handover pay, SAR circle, proximity and binocular spotting, bundle within/outside 60 m, SAR land pickup, cancel rules, kneeboard, Joe hidden, save) was added to the suite.

- **Perf** (1280×720 headless, v0.57 → v0.58). emgTick (call-outs, casualty, condition, figures, signs) costs 0.005 ms a frame. Draw calls go up by 0–7 for the figures and red signs; triangles barely change. CPU reads +0.1–0.3 ms on most views, including views with identical draw calls (the herd), which is the shared box's run-to-run noise. A first v0.58 run while the box was busy read 0.2–0.6 ms higher everywhere.

| View | Draw calls | Triangles | CPU ms |
|---|---|---|---|
| Seat at home | 77 → 80 | 278k → 278k | 1.66 → 1.83 |
| On foot at the cabin | 54 → 54 | 268k → 272k | 1.12 → 1.40 |
| 60 m from a herd | 52 → 52 | 229k → 229k | 1.30 → 1.59 |
| Same, binoculars up | 38 → 38 | 212k → 213k | 1.28 → 1.59 |
| Over Pine Flats at 120 m | 94 → 94 | 257k → 257k | 1.50 → 1.59 |
| On foot by the home hangar | 60 → 60 | 267k → 267k | 1.33 → 1.46 |
| Over Burnt Hill, drop on | 93 → 93 | 235k → 235k | 1.42 → 1.54 |
| On foot at the Halvorsen board | 28 → 30 | 167k → 167k | 1.05 → 1.17 |
| By the Cub, all 5 parts on | 93 → 96 | 280k → 280k | 1.76 → 1.71 |
| On foot at the home board (Old Pete, red sign) | 61 → 64 | 272k → 270k | 1.55 → 1.60 |
| On foot at Erik's canoe camp (v0.57: empty bank) | 25 → 32 | 178k → 179k | 1.16 → 1.35 |

## v0.57 – plane upgrades: bought at the home hangar, carried out and bolted on
Neil: "plane upgrades bought at the home hangar and fitted physically (reuse full-game v0.32 upgrade code where useful): long-range tank, tundra tyres (rough-field ability, slight drag), cargo pod (extra baggage capacity, drag), LED landing light, COM radio, and plan/stub floats & skis … Effects only through existing W&B/drag/input paths or opt-in paths so the stock Cub physics md5 stays identical. Some upgrades gated by reputation/cash." The physics block is untouched (md5 `eee6637e…`). With nothing fitted, the Cub gets exactly the stock CD0, gear and surface values, and t57 checks that a fly-out after fitting everything and taking it all off again is the same bit for bit.
- **The hangar parts board** stands on the hangar's outside wall next to the service board. Poke a row in VR, or press desktop **1-7** at the board. It has 7 rows. Parts are **cash only**, and three are **gated by rep**:

| Part | Price | Needs | Weight (arm) | Effect |
|---|---|---|---|---|
| LED landing light | $380 | – | 3 lb | Beam 450 m / 0.42 rad / 520 (stock 260 / 0.3 / 220) |
| COM radio | $650 | – | 4 lb (−8 in) | Customers call you with offers. Late jobs cost −4 rep instead of −8 |
| Cargo pod | $1,150 | Dry Fork rep 55 | 30 lb (+42 in) | A closed 100 lb belly locker. CD0 +0.003 |
| Tundra tyres 39" | $1,450 | Ridge Crew rep 35 | 14 lb (−2 in) | Rough ground roll ×0.78 and bumps ×0.4. Hard-landing limit 2.4 m/s (stock 2.0). CD0 +0.002 |
| Long-range tank | $2,100 | Lodge rep 55 | 22 lb (+26 in, right wing) | +16 gal aux that feeds the mains. CD0 +0.001 |
| Amphibious floats / wheel-skis | – | – | – | Listed as NOT IN STOCK YET (a later version) |

- **Fitting is physical.** A bought part waits on the hangar bench or floor. Carry it to the Cub, and a green outline shows its spot. Hold it there and it clicks on loose. Then drive the bolts home: 2 for the light and radio, 4 for the tank, pod and tyres.
  - **VR:** grip the part to carry it. To tighten, grip a bolt head and twist your wrist (270° per bolt, with a ratchet click every 30° and haptics).
  - **Desktop:** press **E** to pick a part up, **E** at the Cub to put it on its spot, then **E** once per bolt.
  - Parts go on and come off only **at the home hangar**: on foot, with the Cub stopped within 45 m and the engine off. The pod must be empty to take it off.
  - The board's REMOVE button puts a part back on the floor. Fuel left in the aux tank is credited at the home drum price.
- **Mounts and models** are ported from the full-game v0.32 upgrade code: the tank under the right wing, the pod under the belly, the light in the left wing's leading edge, the radio under the panel, and the bigger tyres (same axle, +5 cm radius).
- **How each effect plugs in** (all opt-in, outside the physics block):
  - Weights go in as W&B loads. The W&B card gets PARTS, AUX and CARGO POD rows.
  - Drag is added to C.CD0. All five parts take it from 0.050 to 0.056.
  - The tyres change the C.GEAR radius and the SURF roll and bump values off-strip.
  - The light uses the landing-light spotlight's settings.
  - The radio uses the existing rep and message paths.
- **Long-range tank:** the drum fills the mains first, then the aux ("TANKS FULL - 36 GAL + 16 AUX"). With the master on, the aux feeds the mains at 0.25 L/s whenever they drop below 90 %. The HUD fuel line shows `+x.x AUX`, and the aux fuel's weight goes into W&B.
- **Cargo pod:** a new cargo zone. Light pieces up to 100 lb fit (no dog crates). They count as secured and don't slide. In VR, load and unload it by hand. On desktop, press E standing on the left side of the Cub by the pod.
- **COM radio:** static chatter every 20–45 s. Every 75 s or so, a customer calls about the best offer you haven't heard yet, with requests first (`RADIO - MRS ANDERS: "NEIL, WE ASKED FOR YOU - MEDICAL SUPPLIES FROM DRY FORK, $562. SEE YOU AT THE BOARD"`).
- **Plan for floats and wheel-skis (a later stage):** they would swap the gear (C.GEAR contact points and a water or snow SURF type) on the same opt-in path. Floats need a water contact model and docking at lakes, and skis need snow surfaces on the glacier strips. They are on the board as "NOT IN STOCK YET".
- **Save** (still v55) adds `upg` (fitted, owned, aux fuel). Older or bad saves load as a stock Cub. A part that was half bolted on when you saved is back on the floor.
- **Fix:** the v0.57 radio patch (84fe4dc) briefly hid the early-delivery +2 rep bonus behind a comment. It was fixed two commits later.
- **Tests:** a new t57 (21 checks: stock identity, board and gates, desktop and VR fitting, home-only fitting, each effect, the aux fill and feed, pod limits, radio rep and calls, removal, save) was added to the suite.
- **Perf** (1280×720 headless, v0.56 → v0.57). upgTick (parts, ghost, bolts, radio, board) costs 0.001 ms a frame. The Over Pine Flats CPU jump was noise on the shared box: a re-run of that view alone gave 2.09 ms (v0.56) and 2.04 ms (v0.57).

| View | Draw calls | Triangles | CPU ms |
|---|---|---|---|
| Seat at home | 77 → 77 | 278k → 278k | 1.80 → 1.78 |
| On foot at the cabin | 54 → 54 | 273k → 274k | 1.52 → 1.55 |
| 60 m from a herd | 52 → 52 | 229k → 229k | 1.79 → 1.86 |
| Same, binoculars up | 37 → 39 | 211k → 215k | 1.65 → 1.62 |
| Over Pine Flats at 120 m | 94 → 94 | 257k → 257k | 1.69 → 3.29 (re-run: 2.09 → 2.04) |
| On foot by the home hangar | 59 → 60 | 267k → 267k | 1.53 → 1.93 |
| Over Burnt Hill, drop on | 93 → 93 | 235k → 235k | 1.67 → 2.01 |
| On foot at the Halvorsen board | 28 → 28 | 167k → 167k | 1.24 → 1.35 |
| By the Cub, all 5 parts on (v0.56: stock) | 92 → 93 | 279k → 280k | 1.78 → 1.98 |

## v0.56 – reputation and unlocks: per-customer rep, requests by name, the Halvorsen board
Neil: "reputation per town/customer (on-time, condition, accuracy raise it; late/damaged/lost lower it), unlocking new strips/towns (e.g. Halvorsen Station board), bigger and better-paying jobs, and regular customers who ask for you by name. Show rep on boards/kneeboard/wrist. Leave the R reset key as is." The physics block is untouched (md5 unchanged), and R works as before.
- **Rep 0–100 per customer:** each strip's town or crew (THE STRIP STORE, THE RIDGE CREW, THE LODGE, DRY FORK FEED + SUPPLY, HALVORSEN AG-BIO), each bush camp's customer and each airdrop party. Everyone starts at 30 (NEW). Tiers: UNHAPPY < 15, NEW < 35, KNOWS YOU < 55, TRUSTED < 75, REGULAR. Shown as 5 stars.
  - On time +5 (+7 with over 40 % of the deadline left); late −8.
  - Special cargo and venison add (condition − 0.75) × 16, from +9 for perfect down to −4 for broken or spoiled. Heavy freight +1, a request +2.
  - Airdrops: (average bundle share − 0.6) × 25, from +10 on the X down to −15 all lost; −8 more if late.
  - Cancelling −2.
  - The delivery, airdrop and cancel messages name the customer and the change, and any new tier.
- **Better pay:** offers to a customer above 50 pay +1 % per 2 rep (+25 % at 100). At the starting rep every offer is exactly the v0.55 offer (t56 checks 200 bit for bit), so the earlier pay tests are unchanged.
- **Regulars ask for you by name:** at 75+, about 40 % of a customer's freight jobs are **REQUEST** jobs (gold badge, `"ASK FOR NEIL" - MAE AT THE FEED STORE`; `?pilot=NAME` changes the name). They pay +35 % on top, and a light request carries up to twice the load (at most 320 lb, heavy over 120 lb), paid for the weight. Hunts and airdrops are never requests.
  - Average offer: $261 at rep 30, $274 at 60, $358 at 85 (29 % requests, averaging $419 and 121 lb), $381 at 100.
- **The Halvorsen station board (a new strip):** the 13th board, with a pad, across the gravel strip from the fenced Ag-Bio compound. It is appended after the bush sites, so every other board keeps its seeds.
  - It starts **closed**: a "NO CIVILIAN CONTRACTS" notice with a bar for your Dry Fork rep. Its offers can't be taken, no job goes there, and it isn't on the map.
  - At **Dry Fork 55** ("DRY FORK VOUCHED FOR YOU", on the delivery message) it opens and goes on the map. Its jobs (lab samples, seed lots, station stores) and jobs to it pay **+30 %** (an average of $355 from there).
- **Display:** each board footer shows the town's rep, stars, tier and pay bonus, and each offer shows its customer's stars. The kneeboard shows stars and REQUEST on each job. The wrist and HUD show `REP <TOWN> <n> <TIER>` (the board you're at on foot, or your next job's customer in the seat), placed after messages so the wrist's four lines still show them.
- **Save** (still v55) adds `rep` and `unl`, and request offers keep their flag. Older or bad saves load at 30 and locked; a new game resets it all.
- **Tests:** a new t56 (18 checks: lock, default-rep identity, deltas, airdrops, pay, requests, unlock, display, save). t50, t52 and t52h now count 13 boards, and the t54 pay sample uses the 12 original boards.
- **Perf** (1280×720 headless, v0.55 → v0.56). statusText + kbLines with rep cost 0.02 ms a frame.

| View | Draw calls | Triangles | CPU ms |
|---|---|---|---|
| Seat at home | 76 → 77 | 278k → 278k | 1.94 → 1.91 |
| On foot at the cabin | 53 → 54 | 268k → 272k | 1.69 → 1.51 |
| 60 m from a herd | 52 → 52 | 229k → 229k | 2.11 → 1.88 |
| Same, binoculars up | 39 → 38 | 215k → 213k | 1.85 → 1.68 |
| Over Pine Flats at 120 m | 94 → 94 | 257k → 257k | 1.83 → 1.73 |
| On foot by the home hangar | 59 → 59 | 267k → 267k | 1.78 → 1.63 |
| Over Burnt Hill, drop on | 93 → 93 | 235k → 235k | 2.14 → 1.89 |
| On foot at the Halvorsen board | 26 → 28 | 166k → 167k | 1.39 → 1.30 |

## v0.55 – running costs: paid fuel, oil, tach hours, wear, damage, the home hangar
Neil: "fuel purchase at strips with differing prices, oil use, engine hours, tyre/brake wear, hard-landing damage, repairs and 100-hour service at the home hangar; costs balanced against job pay so money matters but the player isn't stuck". The physics block is untouched (md5 unchanged). Wear and damage act only on the pilot's inputs before the physics steps: a throttle cap, a brake scale, a rudder pull on the ground, and the existing engine-out flag when seized. All of these are identity on a healthy Cub (t55 flies the same 5 s bit for bit with the hook on and off).
- **Fuel you pay for at four red drums**, paid as it flows:
  - **HOME $6.40/gal**, **RIDGE $7.30**, **LODGE $8.90** and **DRY FORK $5.80** (the town depot).
  - The new drums sit by the job boards, each with a fuel + oil board, and the paper map prints the prices.
  - When you stop pumping you get a receipt (gallons, cost, wallet). The wallet stays in whole dollars, with cents carried over.
  - Away from home it is cash only. **The home drum always gives 12 gal on account**, even when you are broke past the hangar's limit. That is about 30 km at cruise, enough to reach the farthest job and come back, so you are never stuck.
- **The Cub's log:** tach hours (running 20× real time: 3 min = 1 h), the 100-hour clock, oil, tyres, brakes, gear and engine damage, and landings. It starts at 1262.4 h with the 100-hour due in 37.6 h, 5.5 qt of oil, tyres at 85 % and brakes at 90 %.
- **Oil:** a 6 qt sump using about 1 qt per 12 h.
  - Below 4 qt the oil pressure gauge reads low and the temperature reads high. Below 3 qt the engine wears, and below 2 qt you lose 25 % power.
  - At 0.3 qt the engine **seizes** (engine out). R brings you home, and a repair fixes it.
- **100-hour service:** you are warned at 95 h. Past 110 h the engine runs rough (92 % power) and slowly wears.
- **Tyres and brakes:** tyres wear as you roll, on firm touchdowns and when skidding under hard braking; brakes wear with use. Worn brakes (below 20 %) and bald tyres (below 10 %) brake weaker.
- **Hard landings:** the touchdown sink is measured on the frame the wheels come down. Above 2 m/s (about 400 fpm) the gear bends: 28 % at 590 fpm. Bent gear pulls the Cub to one side on the ground. The physics crash limit (about 790 fpm) is unchanged.
- **Crashes** cost salvage plus a ferry home ($250 + $80/km from home), bend the gear and damage the engine (more for a prop strike or nose over). They can put you into debt.
- **The home hangar:** an open shed on the left of the home strip with a bench, oil, tyres and a tool chest. Its **service board** (poke, or desktop 1-4) shows the log and sells:
  1. An oil top-up ($9/qt).
  2. Tyres and brake pads, priced by wear ($240 + $180 when fully worn).
  3. Repairs ($1,200 × gear damage + $2,600 × engine damage, +$400 if seized).
  4. The **100-hour service** ($420, including an oil change).
  - It runs an **account up to $600**, and job pay clears it. Oil at home is never refused below 4 qt. The Cub must be parked nearby with the engine off.
  - The strip boards sell oil only, at $10–12/qt.
- **The HUD and wrist** get a maintenance line only when something needs attention (OIL LOW, 100-HR DUE / OVERDUE, GEAR DMG, ENG DMG, TYRES WORN, BRAKES WORN, ENGINE SEIZED). The engine log repeats the warnings every 45 s while you fly.
- **Balance:** across 433 sample jobs the average pay is $198. Fuel, oil, the 100-hour reserve and tyre and brake wear come to about $45 per job (23 %), and mistakes (a hard landing $300+, a crash $400+ plus repairs) cost more.
- **Save v55** adds the log (`eco`). Older saves load with the starting log.
- **Perf** (1280×720 headless, v0.54 → v0.55):

| View | Draw calls | Triangles | CPU ms |
|---|---|---|---|
| Seat at home | 75 → 76 | 277k → 278k | 2.29 → 1.87 |
| On foot at the cabin | 53 → 53 | 270k → 270k | 1.46 → 1.49 |
| 60 m from a herd | 52 → 52 | 228k → 229k | 1.98 → 2.00 |
| Same, binoculars up | 38 → 38 | 213k → 212k | 1.64 → 1.72 |
| Over Pine Flats at 120 m | 91 → 94 | 256k → 257k | 1.82 → 1.79 |
| On foot by the home hangar | 55 → 59 | 266k → 267k | 1.43 → 1.58 |
| Over Burnt Hill, drop on | 90 → 93 | 234k → 235k | 1.85 → 1.91 |

  The hangar is one merged mesh plus its sign. Each board adds a draw call within 300 m, and each new drum 1–2. ecoTick costs 0.0008 ms a frame. The box was loaded during these runs, so CPU varies by ±0.3 ms.
- **Tests:** a new **t55** (22 checks):
  - The stations and prices.
  - The healthy-Cub identity and the damaged-Cub difference.
  - Each wear effect on the inputs.
  - Tach and oil rates and the seizure.
  - Synthetic and real-physics touchdowns, brake wear, crash cost.
  - Paid fuel at home and at Dry Fork, cash-only away from home, and the 12 gal home safety net with the range check.
  - All four hangar board buttons, the money and parking checks, and a strip oil board.
  - The map prices, the HUD warnings, the save round trip, the cost / pay balance, and no errors.

  reload and t54 now expect save v55.

## v0.54 – airdrops
Neil: "airdrops (open door/window in flight, push bundles out, streamer bundles fall with physics, scored by distance to a target smoke/X; airdrop jobs on boards to sites/camps you can't land at, e.g. a stranded hiker or fire crew; pay by accuracy and bundle condition)". No weather or wind; the physics block is untouched (md5 unchanged).
- **Five drop sites with no strip**, picked by a terrain search: 900 m or more from any strip, on steep ground, in the woods or on a river bank.
  - The **STRANDED HIKER** on BALDY RIDGE, the **SURVEY PARTY** on EAST SPUR, the **FIRE CREW** on BURNT HILL (burnt snags, yellow shirts), the **TRAPPER** in DEEP WOODS and the **CANOE PARTY** on the LOWER RIVER.
  - Each has an orange panel **X** on the flattest dry spot, and a camp 12 m away with a tent, people waving and packs. All five sites are one merged mesh (5.4k vertices).
  - Trees, bushes and rocks are cleared within 18 m of the X and 10 m of the camp.
- **Signal smoke:** orange puffs rise from a pot beside the X, only while your drop is on and only at the nearest active site within 6 km. It is one Points draw with fog, and no wind. Inside 1.5 km you get a spoken hint.
- **Airdrop jobs** are about 14 % of board offers, from any strip to one of the three nearest sites within 7 km.
  - Each job is 2–4 **streamer bundles** of 15–35 lb.
  - Pay is 90 + lb + 40/km, ×1.25 on a deadline.
  - The board shows a blue AIRDROP badge and `AIRDROP TO THE FIRE CREW AT BURNT HILL (NO STRIP) …`. The map shows an orange X with a smoke puff and a dashed line, and the kneeboard gives `DROP n KM  HDG nnn` and `n/n DROPPED`.
  - You can't cancel once a bundle is out.
- **Out the door:** open both right halves first (the upper window up under the wing, the lower door down; desktop 1 and 2).
  - **Desktop G** pushes the bundle nearest the door. It leaves at the plane's velocity plus 1.6 m/s to the right.
  - **VR:** reach back, grab a bundle, put your hand out through the door and let go. It leaves with your hand's speed. With the door shut it settles back in.
  - Weight and balance lose the bundle's weight as it goes.
- **Fall physics:** fixed 1/120 s steps with gravity and quadratic drag (the streamer gives about 24 m/s terminal speed). Bundles hit trees and the terrain. One that hits a tree is slowed, knocked about and marked "through the trees". The streamer is a camera-facing ribbon that follows the bundle and lies out behind it on landing. Landed bundles stay as decor (the last 16).
- **Scoring:**
  - Accuracy is full within 10 m of the X and falls to 35 % at 150 m. Past 250 m, or in water, the bundle is lost.
  - Condition is 1 − (impact speed − 12)/30, minus 0.1 through trees. A bundle's share is accuracy × (0.5 + 0.5 × condition).
  - When the last bundle is down the job pays its pay × the average share (half if late), and the spoken message gives the average distance and condition.
  - For example, from 30 m AGL at 28 m/s released 55–60 m short, the bundle lands in about 1.5 s, 20–35 m from the X, at about 75 % condition.
- **Save v54:** a bundle in the air when you save is stored as where it will land (predicted). Older saves load.
- **Perf** (1280×720 headless, v0.53.1 → v0.54):

| View | Draw calls | Triangles | CPU ms |
|---|---|---|---|
| Seat at home | 74 → 75 | 275k → 277k | 1.73 → 1.73 |
| On foot at the cabin | 52 → 53 | 266k → 268k | 1.27 → 1.51 |
| 60 m from a herd | 51 → 52 | 226k → 228k | 1.77 → 1.70 |
| Same, binoculars up | 38 → 38 | 214k → 213k | 1.54 → 1.60 |
| Over Pine Flats at 120 m | 90 → 91 | 254k → 256k | 1.71 → 1.62 |
| Over Burnt Hill, drop on, smoke up | 85 → 90 | 232k → 234k | 1.58 → 1.76 |

  The site mesh is +1 draw call (+1.8k triangles), and the smoke + streamer adds up to 4–5 near a site. The smoke tick costs 0.008 ms a frame. CPU differences of ±0.2 ms are within run-to-run noise.
- **Tests:** new **t54** (20 checks: sites, tree clearing, generator and pay, board / accept / kneeboard / map, smoke range, door gating, G drop + W&B, fall + score, cancel block, a lost bundle + finish pay + decor, the scoring curve, water and trees, save mid-fall, VR grab / door shut / hand-speed release, save v54, no errors). **t54clear** has joined the suite. t50, t52, t52h, t53 and reload now leave airdrop jobs out of their generator checks and expect save v54. The full suite passes; md5, W&B and lint (25) are unchanged.

## v0.53.1 – fixes
- **`MYS_SITES.clear`** now indexes the `xz` triples correctly (`xz[i*3]`, `xz[i*3+2]`) at all 4 places. Trees and rocks round the mystery sites are cleared where intended.
- **The venison carcass** is a low-poly deer lying on its side: tied legs, head and neck, and an opened belly. It replaces the game bag; size, weight and label are the same.

## v0.53 – lever rifle, deer hunting jobs, binoculars
Neil: "Put the upgraded gun model and mechanics in. Some missions require hunting deer in the forests. Add binoculars too." No weather or wind; the physics block is untouched (md5 unchanged).
- **Lever-action carbine** (`assets/lever-rifle.glb`, Winchester 1892 style) with the full game's mechanics on the new model: 7-round tube plus chamber, a lever that ejects the case, cocks the hammer and chambers the next round (hammer down = no shot, empty = dry click), a loading gate, and animated hammer, trigger and gate. The sight line runs from the rear blade over the bead top (raised to 0.0517 m so it clears the receiver).
  - **Ballistics:** 400 m/s, drag and gravity in fixed 1/240 s steps, zeroed at 50 m. It hits terrain, trees, the cabin and deer, with dust, wood, leaf or blood puffs and muzzle smoke.
  - **Racks:** one on the cabin wall and one on the Cub's right cabin wall. Climbing in racks a rifle you carry. There's an **ammo box** by the cabin: $10 for 20 rounds.
  - **VR:** grip the stock's wrist, the forend with the other hand, and a virtual shoulder stock when it comes to your cheek. Pinch the lever loop and swing it, or flick the rifle. Rounds come from the belt pouch into the gate. The trigger fires in the rifle hand only. Let go at a rack to rack it, over your shoulder to sling it.
  - **Desktop:** T take / rack / sling, LMB fire, RMB aim down the sights, X lever, Z load.
- **Deer** (Quaternius Deer + Stag back, CC0): six herds (about 20 animals) in forest meadows.
  - **LOD:** an animated skinned pool for the nearest 8 within 160 m (animation at 1/3 rate past 60 m), one instanced bind-pose draw per species out to 900 m, frozen past 1.5 km.
  - **Behaviour:** they graze, look up, and bolt from you (sight scaled by speed and crouch), from a low plane, or from a shot (once its sound reaches them). Head and chest shots drop them; a body shot wounds and they run. Scattered herds respawn.
- **Field dressing:** hold E (VR: hold grip) by a downed deer for 3 s while you have a hunting job. It becomes a **VENISON CARCASS** of 100–150 lb, two-hand cargo that is perishable from that moment. With no job: "NOBODY HAS ORDERED VENISON".
- **Hunting jobs** (about 14 % of board offers) from the lodge, the elk camp, the ranch and the Dry Fork butcher. They pay well (bush ×1.2, deadline ×1.25). The board shows `1 DEER (~100-150 LB) - HUNT AREA ON THE MAP` with a HUNT badge, and the map draws an orange dashed circle with a hoof. The kneeboard shows `HUNT` and the area. You can cancel one until you've dressed a deer for it.
- **Binoculars:** on your chest on foot, in a holder by your right knee in the Cub. Raise them to your eyes for a 7× view, a 384 px render target drawn every other frame with no shadows (desktop V: fov 10). They read out deer count and range, and spotting a bush site within 1.5 km puts it on the map.
- **Save v53** stores the rifle (place, tube, chamber, pouch) and hunting jobs. Older saves still load.
- **Fixes found while testing:**
  - The binocular holder grab used an aliased temp vector, which grabbed the binoculars from anywhere in the cockpit and broke cockpit grabs.
  - Vital hits now register through the body sphere and across bullet steps.
  - The recoil and stock springs are substepped (they diverged at slow frames).
  - Sling-on-release used a clobbered temp vector.
- **Perf** (1280×720 headless, v0.52.1 → v0.53):

| View | Draw calls | CPU ms | Deer ms |
|---|---|---|---|
| Seat at home | 71 → 74 | 1.69 → 1.96 | |
| On foot at the cabin | 45 → 52 | 1.27 → 1.59 | |
| 60 m from a herd | 45 → 51 | 1.29 → 1.81 | 0.16 |
| Same, binoculars up | 45 → 37 | | |
| Over Pine Flats at 120 m | 83 → 90 | | 0.04 |

- **Tests:** new t53 (34 checks: models, ADS sight alignment, zero, lever / gate / dry fire, ammo box, racks + boarding, LOD, flee, gunshot scare, chest / body shots, hunt jobs on board / map / kneeboard, dressing → cargo → paid delivery, save / load, VR grips / lever / gate / trigger / sling, binoculars VR + desktop, bush-site spotting). t45, t51, t52h and reload updated for v53.
- **Known (pre-existing, not touched):** `MYS_SITES.clear` indexes `xz[i*2]` though `xz` holds triples (fixed in v0.53.1).

## v0.52.1 – baggage limit on the W&B status line
- **The W&B card status line now checks the baggage bay limit.** With more than 50 lb in the baggage bay it says **BAGGAGE OVERLOAD** (amber), not WITHIN LIMITS beside the "BAGGAGE OVER 50 LB MAX" footer. The order is OVER GROSS, then CG AFT / FWD OF LIMIT, then BAGGAGE OVERLOAD, then WITHIN LIMITS.
- **The takeoff-roll reminder** (throttle up on the ground) now includes `BAGGAGE OVERLOAD n LB (MAX 50) - MOVE SOME TO THE REAR SEAT`, together with any over-gross, CG or loose-cargo warnings.
- **Tests:** a new t52h check (20 pass) covers the card status, the footer and the spoken reminder. md5, W&B tests, lint 25, t50, t51 and reload all pass.

## v0.52 – bush sites; light and heavy jobs
Unprepared landing spots with customers, found by flying low, marked on the paper map, with jobs to and from them. Neil's cargo-weight decision ships as its own commit: a mix of LIGHT parcel runs and HEAVY freight. No weather or wind; the physics block is untouched.
- **8 bush sites** (`BUSH`, appended to `DLV_STRIPS` with `site: true`). Each was placed by a terrain search (`sitesearch.mjs` plus an in-browser water-distance scan): the centreline stays within slope limits, and sandbars and shores stay 12–55 m from the water without running into it. The ground isn't flattened (`terrainHeight` is unchanged), so the gear rolls on the real slope and the rough surface. Only the two short strips are mown (`MOWN`).

| Site | Type | Customer | Length | Notes |
|---|---|---|---|---|
| CREEK BAR | sandbar | prospector camp | 190 m | |
| FISH CAMP BAR | sandbar | fish camp | 210 m | |
| NW LAKE SHORE | lake shore | trapper cabin | 200 m | |
| EAST LAKE SHORE | lake shore | boathouse | 200 m | |
| GOAT BENCH | mountain ridge bench (about 10 %) | Lost Lode mine | 170 m | one-way, land uphill |
| ELK MEADOW | meadow | elk camp | 220 m | one-way (departing uphill met rising ground) |
| RANGER STRIP | graded short strip | ranger station | 160 m | windsock |
| RANCH STRIP | graded short strip | ranch | 180 m | windsock |

  - **Each site** has a customer camp built for its trade (for example a mine adit with a tin shack, ore cart and tailings; a trapper's cabin with fur stretchers; a corral with saddles at the elk camp; a fire cache at the ranger station; a hay shed at the ranch), a small job board and a yellow pad. The camp side is picked by score (flatness, away from water). Painted corner rocks or a graded ribbon mark the strip, or two worn wheel tracks in the grass on the meadow and the bench.
  - **Trees** are cleared from the strip (+40 m), from a 260 m funnel off each end, and within 24 m of each camp.
  - **All 8 camps are one merged mesh and all ribbons and tracks are another**, so the sites cost 2 draw calls plus a windsock.
- **Discovery.** Sites start unknown. `bushTick` (every 0.5 s) finds one when you're within 400 m and less than 250 m above it, on foot or flying. You get `FOUND CREEK BAR - SANDBAR ~190 M - PROSPECTOR CAMP - ON YOUR MAP NOW`; the bench and the meadow add `ONE-WAY: LAND UPHILL HDG nnn`. Found sites are saved (save v52; v45, v50 and v51 saves still load).
- **Map.** Found sites are drawn by type and labelled with the customer, type, length and `1-way`, with per-site label offsets so they don't overlap. An active job to an unfound site draws a dashed **?** circle (320 m radius) whose centre is 90–210 m off the real spot.
- **Jobs.** From the four airfields, about 50 % of jobs go to bush sites; from a site, 25 % go on to another site. Bush ends pay ×1.2. The board says `(FIND IT)` for unfound destinations, and shows the type and length (`LAKE SHORE 200 M`) on line 3. The kneeboard says `SEARCH 2.9 KM HDG 315` until it's found, then gives the type and length.
- **Measured on the sites** (real flight model, 1/120 s step, gear pitched to the local slope):

| | Empty (pilot + full fuel) | Max gross 1733 lb |
|---|---|---|
| Lift-off distance, all 8 sites | 55–109 m | 129–194 m, no crashes |
| Landing stop (all 8) | 50–127 m | |

  Strip lengths are 160–220 m, so the heavy end is tight on purpose. Watch your weight going into the bench.
- **Light and heavy jobs** (separate commit). Every job is **LIGHT** (20–80 lb; `dlvCapL` trims the light templates) or **HEAVY** (about 150–400 lb).
  - **Heavy templates:** CEMENT (bags), FEED (sacks), BUILDING SUPPLIES (nail kegs and lumber), AVGAS (fuel cans), OUTBOARD MOTOR, GENERATOR. They use the new cargo kinds cement, feed, nails, fuel, outboard and generator. Pieces weigh 34–60 lb; the outboard and the generator are **two-hand** pieces (130 lb or less).
  - **Mix:** about 45 % of new jobs are heavy (`DLV_HP`; measured about 30 % once special cargo takes its share). A board with no heavy job gets one forced when it's dealt (`dlvInit` / `dlvCheck`).
  - **Pay:** heavy pays round((40 + 0.45 × lb + 30 × km) × deadline 1.3 × bush 1.2). 30 % have a deadline.
  - **The class shows** as a LIGHT / HEAVY badge on the board, at the start of the kneeboard line (`HEAVY 241 LB - ...`) and in the top-right corner of every shipping label. Saves from before v0.52 get their class from the weight (over 120 lb is heavy).
  - **Payload warning.** `dlvRoom()` = 1750 − the W&B plan's gross. A job heavier than that shows `OVER PAYLOAD AT n GAL: MAX x LB` in red on the board. The W&B card footer shows `PAYLOAD LEFT x LB`, or `OVER MAX GROSS 1750 BY x LB` (which now takes priority over the baggage-limit line, so it's never hidden).
  - **Carrying.** In VR, one grip on a two-hand piece marks it pending; it lifts when the second hand grips, and rides at the hands' midpoint (5 cm below). Let go with either hand to drop it. On desktop, E puts it ON THE HAND TRUCK. Walking speed drops to 0.8 when carrying more than 35 lb and to 0.5 over 80 lb.
  - **Every heavy job fits physically** in the Cub: 120 of 120 generated jobs, loaded by `cgLoadAny`.

| Template | Weight range |
|---|---|
| OUTBOARD MOTOR | 156–184 lb |
| CEMENT | 196–370 lb |
| AVGAS | 176–259 lb |
| FEED | 198–317 lb |
| GENERATOR | 174–238 lb |
| BUILDING SUPPLIES | 196–316 lb |

  - **What heavy feels like** (HOME strip, full fuel, real flight model):

| Load | Takeoff roll | Climb |
|---|---|---|
| Empty | 129 m | 965 fpm |
| LIGHT 21 lb | 130 m | 938 fpm |
| HEAVY FEED 241 lb | 178 m (+38 %) | 643 fpm (−33 %) |

- **Perf** (swiftshader, the final v0.52 build vs v0.51.1, same views; box load about 6–7):

| View | v0.51.1 | v0.52 |
|---|---|---|
| Seated, facing forward | 66 draw calls, 262.7k triangles, 1.79 ms | 71, 266.7k, 1.79 ms |
| Seated, facing west | 55, 262.2k, 1.61 ms | 61, 266.3k, 1.60 ms |
| On foot at CREEK BAR | 73, 221.7k, 1.56 ms | 79, 225.8k, 1.65 ms |
| Over GOAT BENCH | 16, 160.7k, 1.21 ms | 20, 164.5k, 1.19 ms |

  An isolation probe puts v0.52's own cost at +3 draw calls (the 2 merged site meshes and a windsock); the rest is the extra board, pad and visible terrain or tree chunks in those views. The delivery tick, with the 0.5 s discovery check, is 0.05 ms or less.
- **Tests:**
  - **t52:**
    - Site layout: 8 sites with camps (one mesh), boards and pads.
    - Usable ground: slope, bumps, cross slope; the one-way low end; dry (beside the water, not in it); no trees; graded short strips vs rough.
    - Flying: empty and max-gross lift-off and climb-out from every strip in each allowed direction; heavy loads lengthen the lift-off.
    - Discovery: found by low overflight, not from 600 m up or 1.5 km away; by walking; the uphill heading really is uphill.
    - Map and nav: unfound sites hidden; FIND IT; the search circle has the site inside but off-centre; kneeboard SEARCH, then pad and type.
    - Jobs: about half go to sites (all 8 get some); site jobs mostly go back to the main strips; +20 % bush pay, main pay unchanged; special cargo still about a third; delivery to a site pad pays.
    - Save and reload, including v0.51 saves and junk ids; discovery tick < 0.02 ms and 2 draw calls; no console errors.
  - **t52h:**
    - Weights: 20–80 / 150–400 lb; about 30 % heavy; carryable pieces; pay formulas.
    - Every board starts with a heavy job and refills one; every heavy job fits; heavy clearly lengthens the roll and flattens the climb; light is within 12 % of empty.
    - Payload warning at full tanks (317 lb), gone with less fuel; LIGHT/HEAVY on the board, kneeboard and labels; W&B over-gross and payload-left lines.
    - VR two-hand hold, lift and drop; desktop hand truck and walking speeds; the class saves, and old saves derive it; no console errors.
  - **Updated:** t50 (12 boards), t51 (×1.2 bush pay), t511 (the `LIGHT|HEAVY n LB -` pieces line) and reload (save v52).
  - **All pass:** md5 unchanged, W&B tests, lint 25, feel 5/5, feelpage, t42–t4911, t50, t51, t511, t52, t52h, reload; r404 shows only the favicon.
- **Screenshots:** `deliv-v052-*.png`. For each site, an aerial on approach and the view standing at its board. Also the heavy board, the board, kneeboard and map canvases, the heavy freight on the home pad, the generator and fuel cans in the Cub, and the W&B card.

## v0.51.1 – the paper map is back, kneeboard, shipping labels; cargo-physics check
Neil's headset feedback.
- **The paper map was black. It's drawn again.** Since v0.45 (the blank slate), `drawMap()` had lost its last lines, including `return c`, so the map texture got no canvas and rendered black in the holder and in the hand.
  - Restored: the terrain hachures and contours, rivers, lakes, roads, strips, towns and places, plus the north arrow, scale bar, title, notes and fold creases.
  - The leftover "zeds" notes from the zombie era are gone.
  - **New on the map:** every strip with a job board is marked with a gold square and JOBS. Every active job draws a dashed line in its tag colour from origin to destination, rings the destination pad, and labels it with its number and title.
  - The marks go on a copy of the drawn map, which is redrawn and re-uploaded only when the set of active jobs changes.
- **Kneeboard clipboard** on your left thigh: a board with a metal clip and a lined sheet listing every active job.
  - Each entry shows its tag colour bar, number and title, pay, and FROM > TO.
  - Then the live distance and heading from the Cub to the destination pad (`3.3 KM  HDG 090`), and the pieces and total weight.
  - Then the deadline (`DUE IN 11 MIN`, `LATE - HALF PAY`), or for special cargo its meter (`FRAGILE DAMAGE 0%`, `PERISHABLE FRESH 90%`, `LIVE CALM 100%`).
  - Finally the status: ON THE HOME STRIP PAD, `2/2 IN THE CUB - STRAPPED` (or `n LOOSE` in red), or `n/m DELIVERED`.
  - VR: squeeze grip on it to lift it up in front of your eyes; let go and it goes back on your thigh. Desktop: N in the plane holds it up, and N again puts it back.
  - The sheet is one 512 x 704 canvas, checked every 0.5 s while you're in the plane and redrawn only when its text changes (distance to 0.1 km, heading to 5°). That's 2 meshes.
- **Shipping labels on every piece.** A white label on the front face (the back face for the dog crate, whose front is the wire door) and a smaller one on top. Each shows `TO` and the destination in big letters (RIDGE, LODGE, DRY FORK, HOME), the job colour as a stripe and top band, the weight, and the special-cargo icon: a red wine glass for fragile, a blue snowflake for perishable, a paw for live animals.
  - All labels live in one 1024 x 528 atlas: 16 slots of 256 x 128, plus a white strip for the unlabelled faces. All cargo shares one vertex-coloured Lambert material with the atlas as its map.
  - Each piece's mesh is its kind's shared geometry plus two label quads, merged, so it is still **one draw call per piece**. A slot is drawn once when the piece appears and freed when it is delivered or removed.
- **Cargo and the flight model: verified, nothing was missing.** Every frame the game loop calls `wbUpdate()` before `stepAircraft()`. That turns every piece aboard (at its station; a loose piece at its current spot) into `massProps()` loads, so `ac.mass`, `ac.cgz` and `ac.I` (pitch, yaw and roll inertia about the shifted CG) all reach the flight model.
  - The physics block turns those into acceleration (F/m), moments about the shifted CG (r × F on lift and drag), the angular response (I) and the gear sink limit.
  - New checks in the live page (feelpage): an empty Cub gives exactly 650 kg, cgz 0 and the stock inertias. 150 lb gives 718 kg, cgz +7.4 cm and pitch inertia 1141. A loose 40 lb parcel sliding aft in the bay moves the CG live. A takeoff run on the game's own `ac` (with `wbUpdate` between steps) gives the same roll as the offline numbers.
  - The offline cargo-feel benchmark (feel.mjs) runs the real physics block with the real `massProps` and the same autopilot for every load:

| Load | Weight | CG | Takeoff roll | Liftoff | Climb, full power, 58 mph | Stall (idle, 1 g) | Elevator to trim, 67 mph level | Pitch rate 0.5 s after +0.15 elevator | Roll rate 0.5 s after 0.4 aileron | I pitch / roll |
|---|---|---|---|---|---|---|---|---|---|---|
| Empty (pilot + full fuel) | 1433 lb | +12.96 in | 120 m | 52 mph | 885 fpm | 42.3 mph | +0.005 | 8.5 °/s | 17.9 °/s | 1100 / 950 |
| 150 lb strapped (50 bag + 100 rear seat) | 1583 lb | +15.87 in | 150 m (+25 %) | 54 mph | 758 fpm (−14 %) | 44.5 mph | −0.032 | 9.8 °/s | 18.3 °/s | 1141 / 952 |
| Max gross, aft (50 bag + 267 rear) | 1750 lb | +17.89 in | 191 m (+59 %) | 56 mph | 635 fpm (−28 %) | 46.8 mph | −0.060 | 10.4 °/s (+21 %) | 18.6 °/s | 1161 / 953 |
| Max gross, "fwd" (317 lb on the floor, +25 in) | 1750 lb | +15.14 in | 193 m | 56 mph | 636 fpm | 46.8 mph | +0.005 | 9.6 °/s | 18.5 °/s | 1111 / 953 |

  - Before and after are the same numbers: nothing in the flight model changed, and `node physics-test.mjs | md5sum` is still `eee6637ebfc2fcee37f23c2813779dd9`. That test builds its Cub without `a.mass` / `cgz` / `I`, which is exactly the empty-load reference (`massProps` returns C.MASS, cgz 0 and the C inertias), so zero cargo is bit-identical. It bakes in no payload.
  - Why a load can feel weak: typical jobs are 20–80 lb, which is 1–6 % of the Cub's weight, and the effects scale with it (a 60 lb job adds about 10 % to the takeoff roll). Every cargo station (rear seat +37, floor +25, baggage +57) is aft of the solo CG (+12.96), so cargo can only move the CG aft. The most nose-heavy the Cub gets is solo with nothing aboard.
  - Roll inertia hardly changes because cargo rides on the centreline. Real Cubs behave the same way, and fuel in the wing tanks matters more there.
  - Near max gross the differences are clear: half again the takeoff run, a quarter less climb, 4–5 mph higher stall, nose-down trim, and a livelier pitch with the CG aft.
- **Perf:** (swiftshader, the same seated views on v0.51 and v0.51.1, 3 jobs aboard): looking back at an empty cabin, 51 → 51 draw calls; facing forward, 66 → 66; looking back at the strapped load, 56 → 56 (+12 triangles of labels); looking down at the left thigh and cargo, 60 → 62 (the kneeboard's paper and board). Labels cost no draw calls. The 1024 x 528 atlas uploads only when a piece is created; the kneeboard's 512 x 704 sheet and the map's 1024 x 768 copy upload only when their content changes. The delivery tick, with the 0.5 s map and kneeboard checks, averages 0.01–0.09 ms a frame (t511: 0.007 ms with no change). CPU 1.34–1.89 ms in both versions, which is noise on the shared box.
- **Tests:**
  - t511 (22 checks): the map has paper tone and detail and isn't black; north arrow; job-board squares; the active destination gets marked; the map re-uploads only on job changes.
  - Labels: a unique slot per piece; one shared material; front + top quads merged; slot text drawn; slots freed on delivery and not leaked over a save/reload.
  - Kneeboard: lists every active job with all fields; redraws only on change; on the thigh and in the grab targets; status follows loading and straps; desktop N; a VR grip lifts it and releasing puts it back.
  - Tick cost; no console errors.
  - feel.mjs (5 checks on the table above) and feelpage (5 live-game checks).
  - All earlier tests pass: t42–t4911, t50, t51, reload.

## v0.51 – special cargo: fragile, perishable, live animals
About a third of the jobs on the boards are now **special cargo**. They pay more but come with a condition meter that sets the final pay. Special jobs have no deadline; perishables run on their own clock.
- **Fragile (+30 %): GLASSWARE (2 boxes), RADIO SET (1), EGGS (3).** Cardboard boxes with a red FRAGILE band and a white label (10–28 lb each).
  - Damage comes from jolts: touchdowns, bumps and yanks. The measure is a fast-smoothed load factor (0.08 s) minus a slow one (1 s); anything over 1.2 g above the slow one counts. A steady, eased-in steep turn doesn't hurt, but sustained pulls over 3.5 g wear it slowly.
  - Knocks also count: loose cargo hitting the walls, up to 30 % per knock. So does a drop: a piece landing faster than 1.2 m/s, e.g. dropped 2 m ≈ 60 %. A crash breaks it all.
  - A crunch plays and a message appears at each 25 % step. Pay × (1 − average damage).
  - Measured with the real flight model: a 1.2 m/s touchdown does nothing, and a 3 m/s arrival dents the eggs about 20 %.
- **Perishable (+25 %): FRESH FISH (cooler, 10 min + 2 min/km), ICE CREAM (cooler, 6 + 2/km), MEDICINE (2 med kits, 14 + 2/km).**
  - Freshness runs down in real minutes from the moment you take the job. It runs at half rate while you're airborne more than 150 m above the ground (cool air), so climb.
  - Messages at half fresh and when spoiled. Pay × (0.4 + 0.6 × fresh); spoiled pays 20 %.
- **Live animals (+35 %): A DOG (wire-door crate, 40–65 lb) and CHICKENS (two slatted hen crates).**
  - The animal is visible inside its crate. The dog looks about, the hens bob, and both get livelier when upset.
  - Rough flying upsets them: anything off a smooth 1 g, plus side force from skids. Knocks and drops upset them too, with a bark or cluck each time. They calm slowly in smooth air.
  - Barks and clucks repeat about once a second while it's rough. Pay × (1 − 0.6 × stress).
- **Meters everywhere:**
  - The board shows the special note on each offer (`FRAGILE - KNOCKS + G DOCK PAY (+30%)`, `PERISHABLE - FRESH 22 MIN (+25%)`, `LIVE ANIMALS - FLY SMOOTH (+35%)`) and the live meter on a taken job.
  - The wrist wallet line lists special jobs first, with their meter (`$150  1 JOB >LODGE CALM 76%`, `DMG 25%`, `FRESH 64%`).
  - The delivered message says why the pay is what it is.
- **Straps drawn only when needed:** the rear seat belt is only drawn with cargo on the rear seat or floor, and the baggage net only with cargo in the bay. That's 2 draw calls saved with an empty Cub. A strap with no cargo under it can't be grabbed.
- **Cargo specific force:** with cargo aboard but no measurable acceleration (first frame, teleports), the cabin now reads a resting 1 g instead of a stale value, so a freshly loaded dog isn't startled by a zero reading.
- **Save v51:** special jobs save their type, life, freshness and stress, and pieces save their damage. v50 and v45 saves still load.
- **New sounds:** `bark`, `cluck`, `crunch`.
- **Perf:** (swiftshader, the same seated views on v0.50 and v0.51, best of 8 samples each): looking back at an empty cabin, 53 → 51 draw calls (belt + net hidden); facing forward empty, 66 → 66; looking back at two strapped jobs, 56 → 56; with a dog crate, two hen crates and two med kits aboard, 61 calls (each animal is one extra mesh, so +1 per live crate). CPU 1.25–1.93 ms in both versions, within run-to-run noise on the shared box. The delivery tick with special cargo aboard costs 0.01–0.05 ms a frame (t51: 0.012 ms).
- **Tests:**
  - t51 (34 checks): special share (25–45 %) and all 8 titles; pay bonuses; perishable life formula; no deadline.
  - Pets inside the live crates; straps hidden with no cargo and drawn per zone.
  - Parked frames hurt nothing.
  - Fragile: steady 3 g = 0, a 4.5 g jolt damages and a 2.2 g bump doesn't, jolt damage within 30 % between 72 and 30 Hz, a 1.8 m/s knock = +30 %, a 2 m drop docks the pay to match, undamaged pays the full bonus.
  - Perishable: ground and aloft rates, 70 % pay at half fresh, spoiled 20 %, medicine kits.
  - Live: turbulence upsets the dog and it barks, smooth air is quiet and calming, a knock gives a bark, half calm pays 70 %, hens cluck and the wrist shows CALM.
  - A crash smashes fragile cargo; save round trip; real 1.2 and 3 m/s touchdowns through the flight model; tick cost; no console errors.
  - t50 still passes (25), and the reload test now expects a v51 save.

## v0.50 – bush delivery: job boards, physical cargo, straps, wallet
The zombie theme is gone. This is the first stage of the **bush package delivery** game (Neil's pick: job board, physical cargo loading, special cargo, unprepared sites, airdrops, economy, reputation, upgrades, characters and emergencies; no weather or wind pressure). v0.50 is the core loop: take a job, load and strap the cargo, fly it out, set it down, get paid.
- **Job boards.** HOME STRIP, RIDGE STRIP, LODGE and DRY FORK each have a wooden job board on two posts and a yellow pad with a black X.
  - A board offers three contracts from that strip. Each shows the job, the destination strip and distance, the total weight and the pieces, the pay, and an optional deadline in game minutes (+40 % pay).
  - VR: poke **ACCEPT** with a fingertip. It arms when your finger is clear of the paper and fires once on touch, like the Settings board. Desktop: stand by the board and press 1–3.
  - Up to 3 jobs at once. A taken job turns green and shows where its cargo is and the time left. CANCEL works while all of its cargo is still on the pad.
  - Offers come from a seeded generator, keyed to the running job number, so a reloaded board shows the same jobs.
- **Physical cargo.** Accepting a job puts its pieces on the origin pad:
  - parcels (8–20 lb, taped cardboard);
  - sacks (25–50 lb, burlap with a red band);
  - crates (35–70 lb, slatted wood).
  - Each piece has a coloured job tag that matches the job's bar on the board. A piece is one vertex-coloured mesh with one shared material.
  - VR: squeeze grip on a piece to carry it (either hand) and let go over the rear seat, rear floor or baggage bay to load it there. Let go anywhere else and it falls to the ground or pad.
  - Desktop: E picks up the nearest piece in front of you. E by the Cub loads it (heavy pieces on the rear seat, light ones in the baggage bay, else wherever it fits). E elsewhere sets it down, and E by the Cub with empty hands takes the last unstrapped piece out.
  - Climbing in with a piece in your arms puts it in the back.
- **Strap-down.** The rear seat lap belt and the baggage net from the full-game branch's v0.25 cargo code are the strap anchors. Squeeze the buckle or the net anchor to buckle or undo it. Desktop: / does both.
  - A strapped piece can't be taken out until you undo it.
- **Real weight and balance.** Each piece is a load at its station: rear seat +37 in, floor +25, baggage +57 (50 lb limit).
  - It goes through the existing `massProps()` into `ac.mass` / `ac.cgz` / `ac.I`, the same W&B inputs the flight model always had. The physics block is untouched (md5 unchanged).
  - A piece held in your hands in the seat rides at +11.
  - The laminated W&B card gains REAR SEAT / BAGGAGE / FLOOR rows (LOOSE in red until strapped, baggage red over 50 lb).
  - The full-game W&B reminder is back: one warning when the throttle goes up on the ground while over gross, out of CG limits, or with 10 lb or more of loose cargo.
- **Loose cargo shifts.** This is the v0.25 full-game loose-cargo model, adapted. Unstrapped pieces slide, hop and float with the specific force the airframe feels: hard braking, full power, skids, rough ground, and a hard landing (over 2.3 g makes them bounce).
  - Pieces bump the walls and bulkhead with a thump in the hands, and a piece can slide off the rear seat onto the floor. The CG follows them.
  - Strapped pieces never move.
- **Delivery.** Set every piece of a job down on the destination's yellow pad and the job completes. The customer takes the cargo, the wallet is paid (half pay if the deadline passed), a cash-register ping plays, the game saves, and the board posts a new job.
- **Wallet on the wrist board.** The top line of the left-wrist screen is now gold: the cash and your most urgent job (destination and minutes left, e.g. `$150  2 JOBS >DRY FORK 11M`). It is also the first line of the desktop HUD. The wrist lines are now 16 px (the wallet line 14 px bold) so four fit above the SETTINGS button. New games start with $150.
- **Save v50.** New `dlv` save field: wallet, game clock, job counter, every board's three jobs, every piece of cargo (ground position and yaw, or zone and spot in the Cub) and both straps.
  - Saves soon after a take / load / set-down / strap, and straight away on payment.
  - Migration: a v45 save (v0.45–v0.49.1) still loads its Cub, fuel, time and on-foot spot, and starts a fresh $150 wallet with new boards.
  - A held or falling piece is saved where it is, as lying on the ground.
- **New sounds:** `thud` (cargo set down or shifting) and `cash` (paid).
- **Placement:** the boards and pads are clear of the roads, buildings and windsocks, and the trees, bushes and rocks near them are cleared the same way the v0.38 sites clear theirs. Boards and pads are plain Lambert, so the static batcher merges them. Only the four 512 x 352 paper canvases are extra draw calls, and boards more than 400 m away are hidden.
- **Perf** (swiftshader, the same views on v0.49.1 and v0.50, two jobs accepted): on foot facing the home board and pad, 42 → 49 draw calls (the board's paper plus one per cargo piece; the pad and posts batch), +0.6k triangles, CPU 1.56 → 1.92 ms. Seated facing forward with the cargo loaded, 42 → 44 calls (belt and net), CPU 1.45 → 1.49 ms. Looking back at the load, 67 → 74 calls. The delivery tick costs 0.01–0.04 ms a frame.
- **Tests:**
  - t50 (25 checks): poke accept (once per touch), the 3-job limit, cancel rules, a VR grip carry and release onto the rear seat, desktop E carry and load, gross = 1433 + cargo, baggage at +57, `ac.mass` / `cgz` / `I` equal to `massProps` with the cargo, belt buckle grab, strapped pieces locked, loose baggage sliding to the bulkhead under power, a hard-landing hop, a real flight-model hard landing (loose baggage moves 11–14 cm, the belted load doesn't), delivery and pay, half pay when late, save-field round trip, delivery tick cost, and no console errors.
  - The reload test now expects a v50 save, checks that wallet, jobs, loaded cargo and the belt survive a real reload, and that a v45 save migrates.

## v0.49.1 – stick stays put, thumb fixed
- **The stick stays where you let go of it** (Neil: "Make the stick stay where it is when the player lets go as opposed to centering.").
  - Settings > Stick on release now defaults to **STAYS**. A released stick keeps its deflection: the stick mesh, the aileron and elevator inputs the flight model gets, and the knob position all stay put, and the glove lets go.
  - Re-grabbing picks up from the held position with no jump in inputs or knob.
  - **CENTRES** is still available.
  - Saved settings from before v0.49.1 that hold CENTRES (the old default) switch to STAYS once. Settings now save as version 49, so CENTRES chosen after that sticks.
- **Glove thumb fixed** (Neil: "Some of the glove thumb geometry is not correct").
  - **Twisted thumb.** The thumb bones took their roll from the hand's wrist axis projected across each bone. Between the proximal and distal segments that flipped by 170–260° in every pose, so the blended joint ring twisted into a pinched neck, and the metacarpal rolled 9–60° depending on the pose. Now the metacarpal's roll comes from a fixed nail direction, and the next two bones carry it by minimal rotation. Twist is now 0° in all poses, and the nail side faces out at 50–62° from the back-of-hand plane.
  - **No web.** The thumb came out of the heel of the palm as a separate stalk. Now the index-facing side of the metacarpal and thumb base is drawn onto the palm's thumb-side edge and skinned partly to the palm, which forms a leather web that follows the thumb.
  - **Thumb colours** (leather pad and web, fabric over the nail) now come from the thumb's own frame.
  - **Left-hand bone frames** now mirror the right hand's, matching the WebXR joint convention. In v0.49 a tracked left hand (Quest hand tracking) would have shown its glove rolled half a turn on every bone.
  - Both gloves were checked for inside-out faces (positive enclosed volume) and gaps or spikes at joints.
- **Door and window handles move with their panes** (Neil: "the latch levers on the right door and right window stay floating"). The handle blocks were static-batch members. When several pieces of one pane started moving in the same frame, each batch drop cleared the attribute's pending upload ranges before adding its own, so only the last piece's collapse reached the GPU. The others stayed drawn where the closed door or window had been, with the latch lever apparently left beside them. Now the ranges add up (three.js clears them after the upload). The latch levers are also drawn after the panes move each frame, where before they lagged one frame. All four (right window, door, left front, left rear) are checked.
- **Throttle 4 cm forward, quadrant bar clear of the map holder.** The grey quadrant bar on the left wall (the "armrest") reached 6 cm into the map holder and ran mostly ahead of the knob. It now runs exactly under the knob's travel, which puts it 2.4 cm aft of the holder. The knob sits 4 cm further forward at idle and full. The grab zone, label, haptic stops, procedural grip and travel all follow the knob.
- **Tests.**
  - t491 (13 checks): the default, release holding the inputs, the mesh and the flight-model inputs, the glove letting go, a re-grab with no jump, moving on from the held position, CENTRES still centring, and the migration.
  - t49 has 2 new thumb checks (twist, nail angle).
  - t42 now tests CENTRES explicitly and STAYS as the default.
  - t4911 (13 checks): all four panes' batched pieces are dropped and uploaded in the same frame, the latch levers follow their handles in the same frame, the throttle is 4 cm forward, and the bar runs under the travel and clear of the map holder.

## v0.49 – flying gloves (Neil: "Can you make the hands look like flying gloves.")
- **New glove model.** The 34 boxes are replaced by one low-poly pilot flying glove per hand: 930 triangles, flat-shaded and faceted. It has:
  - a shaped palm and back of the hand (superellipse sections), a thenar pad, and knuckle ridges with a seam across them;
  - tapered six-sided finger segments with knuckle, PIP and DIP bumps;
  - a thumb whose root blends into the heel of the palm to form the web;
  - leather fingertip caps with a seam ring;
  - a short flared gauntlet with a dark strap band, a raised velcro tab and a snap, and a dark inside at the cuff.
- **Colours.** A fabric (Nomex) back and a contrasting leather palm and fingertips, with a small per-panel tone variation. New setting **Gloves: SAGE / BLACK / TAN** (board and desktop panel, saved). SAGE is the default: sage Nomex with a tan leather palm.
- **Same skeleton.** The glove is skinned to the existing 17 hand bones: rigid per-segment frames plus a 50/50 blend on the shared joint rings, with 2-bone blending in the vertex shader (17 matrix uniforms). v0.46 procedural grips, the poke pose, the relaxed idle, the soft stop and hand tracking are unchanged. Every joint ring belongs to both bones, so curling cannot open a gap. Finger and thumb roots are pulled inside the palm, so they stay buried in every pose.
- **Cost.** One mesh and one material per hand (2 draw calls, previously 1 instanced call for both). 1,860 triangles for both, previously 408. Per frame it writes 34 preallocated matrices and allocates nothing. The mesh is built once, lazily, and stays in the cockpit-carried frame (v0.46.1), so there is no far-from-origin jitter.
- **Tests.** t49 (15 checks): triangle budget, draw calls, watertight / no gaps across idle, point, fist, stick, mag key, mixture and primer poses, joints not collapsing, the glove following the bones, the index tip at the poke point, little sinking into held controls, the mirrored left glove, palettes and saving, no per-frame allocations, a hidden hand not being drawn. t46.1 now checks the glove skin matrices.

## v0.48 – Quest GPU pass (Neil: "It was down to 40 after take off")

**Part 1: what gets drawn once you are airborne**
- **The ground is vertex-lit** (Settings > Terrain shading, default FAST+GRAIN). The hemisphere and sun light are worked out per vertex with the same maths as Lambert, and the faces stay flat because the ground already has face normals. The fragment shader only does the grain texture, vertex colour and fog. Per-pixel lights are still needed for the landing light and for shadows, so those switch the ground back to FULL by themselves. Both looks are compiled at load. FAST+GRAIN and FULL screenshots differ only at the spinning prop. The grain texture's anisotropy drops from 4 to 2 unless FULL is set.
- **Scenery instances are culled by size and 3D distance.** Every instanced type (bushes, rocks, posts, bales, tyres, poles, houses as well as trees) is now distance-managed. Small things are drawn out to 900 × their size (about 1.5 px on a Quest 3), measured in 3D, so from 600 m up they simply aren't sent. Previously bushes and rocks were drawn out to 1.8 km, and posts and bales always.
- **The forest thins with height.** The every-3rd-tree band starts closer the higher you are (down to 55 % of the distance by 1200 m AGL), and an every-6th band starts at twice that distance.
- **Fewer, smaller instance uploads in flight.** The cull lists rebuilt every 40 m, which meant about 1 MB of uploads every 0.8 s at cruise. Now they rebuild every 40 m + 0.2 × AGL, and only the drawn part of each buffer is uploaded.
- **No batch hitch when something first moves.** When a batched part starts moving (seen on the takeoff roll), its triangles are now collapsed in place with one small upload. Before, the whole cell was re-merged, which cost 27–35 ms on desktop and probably several times that on Quest.
- **Defaults (BALANCED):** render scale 90 % (it was 100 %), refresh 72 Hz (it was AUTO), Terrain shading FAST+GRAIN. A saved settings copy that still holds the old defaults (100 % / AUTO) moves to the new ones once. The Forest setting gains OFF.

**Part 2: find it in the headset, and cope automatically**
- **PERF strip on the wrist Settings board.** It shows:
  - fps, frame ms, worst frame, CPU ms, draw calls and triangles;
  - the foveation the XR layer actually reports (`fixedFoveation`, or UNSUPPORTED), the layer type and framebuffer size, the refresh rate (and the supported list), MSAA and the render scale;
  - the Auto resolution step, the drawn instance count and the ground shading.
- **Settings board:** 10 rows a column, frame-rate rows first, plus new **PERFORMANCE** and **BALANCED** preset buttons (also on the desktop panel).
- **Auto resolution** (new setting, default ON). After more than 1 s over budget (1.2 × the frame time at the session's refresh rate), it steps down: 85 % viewport + foveation HIGH, then 75 % + forest 75 %, then 65 % + forest 55 %. After about 10 s on budget it steps back up; if it bounces, the wait doubles (up to 80 s).
  - The viewport is reduced live with WebXR `requestViewportScale`, requested just before three.js reads each view's viewport. The PERF strip says whether the headset honoured it.
  - Turning the setting off, or leaving VR, restores full resolution.
- **Audit findings** (desktop, see the tables in the report):
  - The ground was the largest fill cost, and about two thirds of that was its per-pixel shader.
  - Next came small scenery instances that are sub-pixel from altitude, and the forest's vertices.
  - MSAA 4x and shadows are the most expensive switches. Shadows are off and their map is not allocated by default.
  - Per-frame JS in flight stays under 0.2 ms; the panel and wrist redraws are the largest.
  - The heap is flat across a simulated flight (it returns to baseline after GC).
  - The only flight-specific hitches were the cull-list uploads every 0.8 s and a batch re-merge on the takeoff roll. Both are fixed in part 1.
- **Prewarm:** every panel-glow / landing-light / terrain-look combination is now compiled at load. v0.47 only compiled both-on and both-off, so the landing light alone by day still compiled new shaders.
- Tests: new `t48` (22 checks: defaults and migration, shadows not allocated, ground looks and fallbacks, no compile on the landing light, size / height culling, rebuild spacing, in-place batch drops, board hit-tests and presets, PERF strip, Auto resolution step logic).

## v0.46.1 – Headset fixes: steady hands, a primer that stays put

Fixes from Neil's headset test (shipped on top of v0.47 part 2).

- **Hands shimmered and jumped while the Cub was moving.** The glove mesh lived in world coordinates, so its instance matrices carried the aircraft's world position (kilometres) in float32, and so did the view matrix it was multiplied by. The GPU subtracts the two huge numbers and loses the low bits. That makes the hand wobble against the cockpit by millimetres near the strip and more the further out you fly (about 1.6–2.6 mm at 23 km). The cockpit itself was steady because three.js forms its model-view matrix in double precision on the CPU.
  - The hand pose maths was already in sync with the plane: physics, then the plane transform, then this frame's controller poses, then hands, then render. A new test measures the hand-to-cockpit and hand-to-stick offset frame to frame while flying fast and turning, and finds about 1e-11 m of change.
  - Fix: the glove mesh is now carried in your own frame (`xrOffset`, inside the cockpit rig) and its instances are written relative to it, using this frame's plane pose. As drawn, the error is now under 0.0001 mm anywhere on the map.
  - There is exactly one hand mesh; the test checks this.
  - The shadow map (when shadows are on) refreshes every frame again while anything moves. v0.47's half-rate refresh made moving shadows step.
- **The primer flicked between LOCKED and UNLOCKED while pumping.** Root cause: the lock was read from your wrist roll at all times. The unlock reset the twist reference to your twisted wrist, and relocking accepted a 40° twist in *either* direction whenever the plunger was within 4 mm of home. So every time a stroke bottomed out, relaxing or rolling your wrist relocked it. The next roll unlocked it again.
  - Now locking and pumping are separate. While the plunger is out more than 5 mm, the twist reference follows your hand, so wrist roll means nothing.
  - Locking needs the plunger fully home (under 1 mm) and a twist back the way it unlocked: past 30°, with 10° of hysteresis, held for 150 ms. Unlocking needs the same deliberate held twist.
  - Twisting further open just rides the stop.
- Tests: new `t461` (hand rigidity and float32 draw error at speed in a turn 23 km out; a single hand mesh; primer: brief or small twists, ten pump strokes with ±35° jittery wrist roll, twisting with the plunger out, relock and hysteresis). `t44` now holds its primer twists for 150 ms.

## v0.47 – Frame-rate pass (Quest 3: steady 72 / 90 Hz)

Neil: "Do whatever you need to bring it back to a good fps".

**Profile (v0.46, desktop / swiftshader, so the counts are exact but the times are only relative).**
- JS per frame was already small: physics, cockpit, hands, chunks and audio together come to well under 0.1 ms. The big costs were draw-call submission (×2 eyes in VR) and per-pixel shading.
- Every lit pixel paid for four lights, including an unlit point light and an unlit spot light.
- The clouds were alpha-blended for their whole lifetime.
- The far plane was 14 km, while the haze ends at 8.5 km.

**Part 1 changes**
- **Static batching.** Plain-coloured Lambert meshes are baked to vertex colours and merged into one mesh per look: the Cub's parts (cockpit and airframe, not your hands or rig) in one group, and the world's scenery per 250 m cell. The originals stay put on a hidden layer and are watched. The first time code moves, hides, recolours or rewrites one (a knob, a needle, a window), it goes back to drawing itself and its batch is rebuilt without it. So everything that animates still animates. The build takes about 40 ms once, half a second after load. Watching costs about 0.005 ms a frame. `?nobatch` turns it off for comparing.
- **Lights only while lit.** The panel-glow point light and the landing-light spot light are only in the shaders while they are on. Both shader variants are compiled at load, so switching has no hitch. By day, every lit pixel now does two lights instead of four.
- **Opaque clouds.** No blending and no sorting. They fade out with a 4×4 ordered dither when you fly into one, instead of alpha.
- **Far plane at the haze.** The far plane is now just past the fog end (8.75 km at default settings, never below 7.3 km, so the stars and moon stay in). Past the fog end everything is sky colour anyway.
- **Less per-frame work.**
  - Forest / rock compaction no longer allocates a typed-array view per instance.
  - The panel info screen only re-uploads when its text changes (it was every 0.25 s).
  - Instanced scenery has `matrixAutoUpdate` off.
  - With shadows on, the shadow map refreshes every other frame.
- **Numbers.** Draw calls / triangles, v0.46 → v0.47: cockpit 91/277k → 64/305k, 600 m 86/260k → 63/291k, on foot 55/269k → 47/304k, town 131/266k → 84/266k. Render submission (desktop ms): cockpit 1.26 → 0.40, town 0.85 → 0.57. Triangles go up a little where merged cells can no longer be culled piece by piece. That is a deliberate trade: Quest 3 is limited by draw calls and pixels long before triangles.
- **Visuals:** the same. Batched vs unbatched screenshots differ by under 1.3 % of pixels, and only at anti-aliased edges and the spinning prop.

**Part 2 changes**
- **No per-frame shader re-picking.** The prop-blur disc was double-sided and transparent, so three.js drew it in two passes and re-chose its shader program twice every frame. It is now drawn in a single pass, which looks the same for a flat disc. Nothing else re-picks shaders per frame now.
- **One latch material.** The window latches shared a material between instanced and plain meshes, which made the GPU switch programs back and forth. They now have their own copy.
- **Empty scenery chunks are hidden,** so they cost nothing.
- **Tile-split forest and grass: measured and left off.** Splitting the instanced forest, rocks and grass into tiles so that each tile is frustum-culled is available as `?tile=N` (tile size in metres). It cut triangles by only 5–20 %, but multiplied draw calls by 1.5–2.7× (for example, at 1500 m tiles: cockpit 64 → 151, town 80 → 214). On Quest that is a bad trade, so the default is off.
- **No LOD / impostors.** Trees are already 10–60-triangle instances that thin out with distance, and town buildings are merged into the 250 m cells. Impostors would add draw calls and texture fetches for no gain.
- **Defaults kept.** Render scale stays at 100 %, and foveation is already at its maximum (HIGH) by default. If a scene still drops frames, see "Frame rate" in CONTROLS.md.

## v0.46 – Procedural hand grabbing

Neil: "I want the hands to procedurally grab the knobs realistically".

- **Your hand now takes hold of each control by its own shape.** The preset snap poses (fist, pinch) are gone for the stick, throttle, flap T-grip, trim crank, primer T-handle, mag key, fuel valve pointer, mixture, carb heat and panel-light knobs, the MASTER rocker, the landing-light toggle, and the four window / door handles.
- **On grab, the glove lines up with the control.**
  - Wrap grips (stick, throttle, flap T, primer T, trim knob, window handles): the hand's finger-width axis lies along the grip, the palm sits on it at the grip's radius, and it slides along the grip to where your hand is. How far round the grip your hand goes is set by your wrist, so it matches how you reached.
  - Pinch grips (key, valve pointer, small knobs, rocker, toggle): the hand keeps your wrist angle with the knob between thumb and index.
  - A flat handle's depth under the palm is worked out from your hand angle.
- **The fingers close joint by joint until they touch.** Knuckle, middle and tip joints curl in turn until a bone touches the control's shape: a capped cylinder or a box, sized per control. On a pinch, the ring and little fingers tuck. The thumb opposes, pulled onto the far surface with its metacarpal swung round to reach it. Thin grips (primer T, trim knob) close tighter than the fat stick grip.
- **The fingers stay on and roll with the control.** The grip is stored in the control's own frame. The hand turns with the mag key through every detent and into the START spring, comes out with the mixture / carb / primer knobs, tilts with the stick, swings with the flap lever and window frames, and orbits the trim crank's spinning knob without twisting.
- **Blend in and out:** 100 ms smoothstep from your free hand to the grip and back when you let go.
- Unchanged:
  - The idle hand: relaxed, thumb tucked, following your real fingers (trigger = index, grip = lower fingers).
  - Squeezing with nothing to hold still points the index for pokes.
  - START keeps its pointed finger, and the checklist card keeps its hold.
  - Hand tracking.
- **Cost:** one solve per grab takes about 0.06 ms (desktop, swiftshader). Holding costs one matrix product a frame, with no allocations: all scratch vectors and the per-hand arrays are made once. Draw calls and triangles are unchanged (91/277k cockpit, 85/264k at 600 m, 55/269k on foot, 131/266k in town).
- **Tests:** new t46 (15 checks).
  - Every control gets finger contact, with no bone inside the shape and the thumb on the surface.
  - Thin grips close tighter.
  - Stick: blend in partway at 56 ms and done by 125 ms; it rides the stick; solved once per grab; blends back out to the free hand.
  - The hand turns with the mag key, comes out with the mixture, wraps the flap T-grip, and orbits the trim crank.
  - Idle and point poses.
  - Cost, and no console errors.
- Physics md5, W&B, t42–t45 and the reload test all pass unchanged.

## v0.45 – Blank slate: the Cub, the valley and the map

Neil: "Can we create a blank slate. Remove all game mechanics bar the aeroplane and map and systems required to fly the plane. Remove wind."

**The full game is safe.** v0.44 as it was, with zombies, the survival loop, the story and the weather, is tagged **`v0.44-full`** (commit `acd14f3`) and kept on the branch **`full-game`**, both pushed to GitHub. `git checkout v0.44-full` (or `full-game`) brings it all back, `assets/` included. `main` carries on from the blank slate.

**Kept**
- The Super Cub: the flight model (the physics block and its md5 baseline did not change), engine cold start, mixture / carb / primer / mags, fuel burn with sputter and engine-out, gear and tyre physics, and weight and balance (empty plane, pilot and fuel).
- The whole v0.42–v0.44 cockpit: the roof flap handle and trim crank, the 3D panel and gauges, the key, primer, valve, latches, toggles and labels, the gloves, the haptics.
- Walking, getting in and out, the paper map and its cockpit holder, all of the terrain: mountains, rivers, forests, the cabin, lodge, Dry Fork and research station strips, the towns, farms and sites as plain scenery. Sky and clouds. Settings.

**New**
- A new game starts **on foot beside the Cub** at the cabin strip (`?plane` starts you in the seat).
- **Refuel pump:** a red drum and hand pump beside the Cub's parking spot. Taxi back to it, stop, shut down and grip a wing filler cap (desktop G by a cap). It pumps 3 L/s while you hold on. A reset now tops you up to 25 % only.
- **Time of day is fixed:** Settings → Time of day (EARLY / MORNING / AFTERNOON / LATE / SUNSET / NIGHT, default MORNING). The sun, sky, shadows and panel lights follow it, but the clock never runs.
- **VR settings:** poke the screen on your left wrist to open a SETTINGS board in front of you, then poke rows to cycle them. Desktop: ` / F2 as before.
- **New save** (`bushpilot-vr-blank-v1`): where the Cub is parked, fuel, time of day, and on foot or aboard. Old saves are ignored, never loaded.

**Removed (the code is deleted, not just switched off)**
- **Weather and wind:** no wind field, gusts, turbulence, ridge lift, rain, fog, storms or lightning, and no weather radio. Nothing feeds `ac.wind`, which stays [0, 0, 0]. The windsocks hang limp.
- Zombies, the depot horde, animals and wolves, hunting and dressing.
- Loot, items, the inventory, pack, belt and pockets. Knife, canteen, rifle, bow and arrows, hatchet, hammer, wrench, torch, compass, binoculars. Melee and force-pull. Crafting and the field guide (settings moved to the wrist).
- Hunger, thirst, stamina, health, sleep, spoilage and food.
- The story, the clues, the survivors, the radio, the tutorial notes and the forest wake-up opening.
- Fortifying (boards, nails, the gate, the generator), and the dusk deadline and day / night clock.
- Fuel scarcity (avgas / mogas drums and taps, siphoning, cans, mogas detonation). Cub upgrades (long-range tank, tundra tyres, cargo pod, LED light, COM radio). Cargo loading and straps, strongboxes, flares.
- `assets/items.glb` and `assets/animals/*.glb` are no longer loaded and have been deleted from the repo (the tag still has them).

**Numbers**
- `index.html`: 873,775 → 405,848 bytes (−54 %), 8,756 → 4,202 lines.
- Draw calls / triangles (desktop, swiftshader, default settings), v0.44 → v0.45: cockpit 132/318k → 91/277k, 600 m 109/302k → 85/264k, on foot 97/310k → 55/269k, in a town 219/313k → 131/266k.
- Deleting code that drew from the seeded random streams moves some later scenery (trees, rocks, some town props) a little compared with v0.44. The terrain, rivers and strips are unchanged.

**Tests:** `physics-test.mjs` md5 unchanged (`eee6637e…`), W&B ALL PASS, t42 / t43 / t44 (assertions about removed systems dropped), new t45 (15 checks: start by the Cub, removed systems gone, wind stays zero, no .glb loads, time-of-day setting, desktop walk, pump fill both ways, wrist settings, desktop cold start and takeoff), reload (fresh start, old save ignored, the plane and on-foot saves survive), and no console errors apart from the favicon 404.

## v0.44 – Cockpit hands, part 3: key, primer, valve, latches, cabin structure

- Mag key is a real ignition key (chrome bezel, brass bow) that you turn by rolling your wrist through OFF / R / L / BOTH, then on into a spring-loaded START. START cranks the engine while you hold it (the spring buzzes back at you), and when you let go it springs back to BOTH with a click. The START button and the Space key still work. The key's label shows START.
- Primer is locked in. Roll your wrist a quarter turn to unlock it (click and buzz), then stroke it: every full pull-out and push-in adds one shot, using the same cold-start maths as before. Push it home and twist it back to lock it. Tapping it still gives one shot, and so does the P key.
- Fuel selector: a tapered red pointer handle on a boss. It turns by wrist roll, with a firm detent click at OFF and ON and a bump at the end stop. The fuel system has a single feed (the main tank, plus the aux tank when the v0.32 long-range tank is fitted), so the positions stay OFF / ON. The label says ON - MAIN + AUX when the aux tank is fitted.
- Door and window latches: each of the four (right upper window, right lower door, left front and rear sliding windows) has a latch lever next to its handle. While shut they are latched: squeeze the handle and roll your wrist about 35° until it clacks free, then open it as before. Shut it and let go, and it latches again. Keys 1-4 and getting out work the latches for you. The four levers are one instanced mesh.
- Toggles (MASTER rocker, landing-light bat) snap over with a spring and a little overshoot, and the key, fuel valve and primer handle snap to their detents. Fingertip flicks and grip both work, as before.
- Hand poses: the START button gets a pointed index finger. Knobs, the key and switches keep the pinch, and the stick, throttle, flaps and window handles keep the fist.
- Cabin structure, one merged mesh: a grey-green 4130 tube frame (longerons, windscreen and door posts, rear window posts, sill tubes, diagonals, roof carry-through tubes, skylight frames), wood stringers in the rear cabin, a fabric headliner with bows over the rear seat, and a front-seat harness (shoulder straps, lap belt halves, buckle, anchors). New placards in the panel atlas: FASTEN SEAT BELTS / NO SMOKING, the door latch instructions, and the window latch instructions with BAGGAGE 50 LB MAX.
- The instrument panel wear speckles and chips are toned down (about 35% fewer, fainter), and the glass glint is a little subtler.
- Perf (v0.43 → v0.44): cockpit 130 → 132 draw calls / 317k → 318k tris (the cabin frame and the latch levers are one call each); alt600 107 → 109 / 302k; foot 96 → 97 / 310k; town 217 → 219 / 313k.
- Tests: physics md5 unchanged (eee6637e...), ALL W&B TESTS PASS, RELOAD PASS, t42 28/28, t43 4/4, new t44 22/22: key through every position into START and spring-back, primer lock / unlock / strokes / relock, valve twist with detent and stop, window and door latches, desktop keys working the latches, toggle snap overshoot, fingertip poke, START with a pointed finger, cabin mesh. No save-format change (the latch and primer-lock state is not saved; both reset to locked).

## v0.43 – Cockpit hands, part 2: 3D instrument panel

- Instruments look like real 3D gauges, not screens: every dial sits in a machined bezel with a flange, a recessed cup, a lip and four screws, under glass with a soft glint that slides as your head moves. Needles stand about 4 mm off the face, and a painted shadow under the rim adds depth.
- Painted instrument panel with worn paint, rivets, a glare pad and placards (PA-18 SUPER CUB, CARB HEAT IN RAIN!, TACH, FUEL, OIL), plus a compass correction card.
- New OIL gauge (pressure on top, temperature below) that follows the engine. The FLAPS/warning info window is now a smaller framed display.
- Panel lights: a new PANEL LT rheostat (OFF / DIM / BRT) in the switch strip. Twist it with your hand or press K in the plane. It only works with the MASTER on, and at night it gives the gauges a warm glow.
- Wet compass rebuilt: an amber-glass housing, and a card that lags and swings past the heading, tilts with pitch, roll and the ball, and shivers with the engine.
- The glove soft stop now stops on the front of the bezels.
- Perf: all gauge faces, the switch strip and placards now share one texture atlas mesh, and the bezels and glass are one mesh each. Cockpit 135 → 130 draw calls (v0.42 → v0.43), 311k → 317k tris; alt600 112 → 107 / 301k; foot 96 / 309k; town 221 → 217 / 312k.
- Tests: physics md5 unchanged (eee6637e...), ALL W&B TESTS PASS, t42 28/28, t43 4/4 (oil needles, K panel lights, master-gated tint, compass swing), RELOAD PASS. No save-format change.

## v0.42 – Cockpit hands, part 1: overhead flaps, trim crank, stick and throttle feel
- **Flap handle moved to the roof.** It hangs from a new overhead console on the windscreen top bow, above your head to the left, like an overhead Johnson bar. Reach up, grab the black T-grip with either hand, and pull it **down** through the notches 0 / 15 / 30 / 50°. Push it up to retract. Each notch has a clunk, a firm buzz and a notched quadrant plate the pawl drops into. The handle stays close to its notch while you hold it, and you feel a bump at both end stops. It drives `ctl.flap` exactly as before. Desktop `[` / `]` are unchanged and now play the clunk too. The old left-wall lever and its quadrant plate are gone.
- **Overhead elevator trim crank** beside the flap handle. Grab the knob and wind it: anticlockwise as you look at it = nose up. Three turns end to end, eight clicks a turn, and a white pointer slides along a slot next to it. Trim is a bias on the elevator (up to ±30 % of travel) that the stick doesn't show. It is applied around the physics step, so the flight model is untouched. Desktop: hold **PageDown** (nose up) / **PageUp** (nose down). It resets to neutral with the plane.
- **Stick:** the stick now pivots about its floor mount under your hand, so the grip stays under your glove. It has round-cornered travel limits (full aileron and full elevator together reach about 84 % of each) and a bump when you hit the stop. **Let go and it centres** (about 0.4 s). Settings has a new **STICK ON RELEASE: CENTRES / STAYS** row for the old behaviour. New model: rubber grip with finger ridges, cap, leather boot on the floor. Still one draw call.
- **Throttle:** a proper push-pull knob on a stem out of the wall slot, with a light tick every 10 % and a firm stop with a click at idle and full.
- **Gloves stop at the instrument panel.** A free hand can no longer sink through the panel, switch strip or card holder. The glove rests on the face, but the poke and grab maths still use your real hand, so pushes, flicks and START work as before. If your hand goes more than 18 cm in (a tracking glitch), it is let through.
- **Control labels:** a small tag by your hand names the control you are holding or have ringed, and its state: MASTER ON, MAGNETOS BOTH, FLAPS 30°, THROTTLE 45%, ELEVATOR TRIM NOSE UP 3, DOOR OPEN and so on. The tag is redrawn only when its text changes, and costs one draw call while it shows. Turn it off with Settings > **CONTROL LABELS**.
- **Settings** page now has 17 rows (9 per column).
- **Overhead console** (one mesh): plate, front lip, flap hanger with a notched quadrant, trim boss and indicator slot, dome light. Its placard (FLAPS – PULL DOWN 0 15 30 50 / TRIM NOSE DN / UP) is on the console's underside, so you can read it when you look up.
- Tests: new t42 cockpit test with 28 checks (simulated controllers): flap ring and grab with each hand, four notches down, retract, haptics count, trim one turn = +1/3 and back, trim bias on the elevator only, stick directions, corner limit, knob under the hand, centring and STAYS, throttle travel, ticks and stops, ring + grip on the master switch, label text, labels off, glove soft stop, desktop flap and trim keys. Save → real reload passes. Physics md5 unchanged; W&B tests pass.
- **Perf** (box test views, calls / tris): cockpit 132 / 310k → 135 / 311k; 600 m 109 / 294k → 112 / 295k; foot 96 / 309k (same); town 218 / 304k → 221 / 306k. The moving flap lever, trim crank and trim pointer are a draw call each; the stick (was 2 calls) and throttle are 1 each.

## v0.41.1 – Cleanup
- **Fix (since v0.36): reloading the page with a saved game crashed on start.** Loading a save tried to restore the weather before the weather system existed ("Cannot access 'WX' before initialization"), which stopped the game script. Now the saved weather is applied once the weather is built. Saves made since v0.36 load again.
- Depot fence: still solid; it was the test that was wrong. Since v0.38, other places (checkpoint fences, sheds, strongboxes) also add solid walls, so "exactly 5 solid runs" stopped being true. The fence's five runs are now listed on their own (`DEPOT_FENCE`), and the test walks into every run from both sides. The full t34 round trip (save, real reload, new game) is back in the regression suite, plus a separate reload check.
- Strongboxes: each is now one baked vertex-coloured mesh (one draw call), rebaked while the lid swings open. Town view back to 89 calls (v0.40: 88, v0.41: 99).

## v0.41 – Tools
- **Binoculars** (fire lookout, ranger station): in VR hold them up to your eyes for a 7x view inside a dark ring (the world around stays still, so it is comfortable); desktop **7** zooms. They name the place you are looking at, its distance, and how many dead are moving there. They clip to a new chest-strap home on the harness.
- **Flare gun + flares** (medevac crash, strongboxes): fire it up and a red flare hangs under a chute for ~30 s. Every walking zombie within 250 m heads for it, except ones already right on you. One shell at a time: an empty pull reloads from a box of FLARES (3 per box) in your kit. Desktop **8**.
- **Crowbar** (sawmill, a car on the east road) and **six steel strongboxes**, padlocked: in the Cutler and Hollis sheriff's offices, the ranger station, the mine, the motel office and the army checkpoint. Put the claw to the lock and pull the trigger: three heaves and the hasp tears out. Inside are ammo, medkits, flares, a water filter or lamp oil. Desktop **C** within reach. Opened boxes stay open in your save.
- **Handheld radio** (checkpoint, ranger station): the cabin set's broadcasts anywhere. Trigger or desktop **9**. It clips to the left chest strap.
- **Fishing rod** (campground, hunting cabin): telescopes out in your hand. Face open water and trigger to cast a float. When it bobs under ("A BITE!"), trigger again within ~2.5 s: usually a trout or grayling, i.e. raw meat at your feet. Walking off reels in. Desktop **0**.
- **Map pencil** (cabin workbench): trigger or desktop **H** marks a numbered grey X on your map where you stand. You get 12; the oldest is rubbed out.
- Field guide: a TOOLS YOU CAN FIND page (TOOLS tab) and entries for every new item; weights on the W&B card; flares and the pencil fit belt pouches.
- Save: strongbox state and pencil marks are saved. Older saves get the tools placed in the world on load.
- Fix: a saved item count (a box of flares, a single board) no longer overwrites the item's name in the save, which had made such items vanish on load.
- Perf: foot/cockpit/alt unchanged. Town view +11 draw calls (the Cutler sheriff's strongbox).

## v0.40 – Lived-in towns, roadside detail and a journal

Props and placement, not fidelity: the towns now look like people lived there and left in a hurry.

- **Towns (Cutler, Dry Fork, Hollis):** wooden power poles with crossarms and sagging wires down both sides of the main street; street lamps; a green town sign with the population at both ends; a ROAD CLOSED barricade of striped sawhorses at one end and a sandbag line with a plywood QUARANTINE board at the other.
- **Houses:** a mailbox at the gate, a shed out back (it is solid), and a washing line with clothes still on it.
- **Shops:** a dumpster with bin bags spilling out.
- **Spray paint on walls** ("HELP", "SAFE ZONE - EAST PASS", "WE'RE IN THE CHURCH", "K-12?? HALVORSEN LIED"...). It is one transparent decal per wall.
- **On the street:** paper and clothes, two bodies with blood stains, a wrecked car with both doors open, and a burned-out barrel.
- **Roads:** a power line on poles runs along the main east road and the north–south road (147 poles, one instanced draw call, with wires that sag between them). It leaves gaps through towns, places and the home strip, and over water.
- **Roadside:** farm mailboxes with family names at the end of each farm track; a green guide sign at the crossroads (HOLLIS 2.6 km / CUTLER 1.6 km / DRY FORK 2.0 km, and on the back HOME STRIP, CHURCH and SAFE ZONE: EAST PASS); seven cars abandoned on the roads, some in the ditch, with doors open and bags dropped beside them.
- **Journal (UI):** a new field-guide page before Settings lists every town and place (22) with a tick box. A place ticks itself off when you walk, drive or fly low (under 150 m) near it, and you see "NEW PLACE: PINE MOTEL (5 of 22 in your journal)". Visited places get a green tick on the map. The right page shows both story threads (Sarah, and the Halvorsen file) with what is done, plus the day count.
- **Save:** a new `vis` list. Older saves load with an empty journal.
- **Perf (desktop test views, calls / tris):** foot 105 / 312k, town 88 / 277k, cockpit 139 / 313k, alt 169 / 319k. That is up from 102 / 304k, 80 / 265k, 136 / 304k and 167 / 311k. The town view gets about 8 draw calls for signs and spray decals.
- **Physics:** the md5 is unchanged and the W&B test passes.

## v0.39 – Six new places

New points of interest. Each one has its own map label, loot spots and zombies, and trees are cleared off it. Each place is a single merged mesh, distance-culled like the towns, with painted signs.

- **River bridge** (church road, just SW of home): a steel-and-timber span with railings, piers and abutments and LOAD LIMIT signs. A pickup is stopped on the deck with its door open, and a sedan has gone through the rail. You can walk and drive on the deck; a groundY override puts the floor at deck height.
- **Clearwater sawmill** (east bank, ~1.2 km north of home):
  - an open mill shed with a carriage, a headrig with its blade and a log still on the carriage
  - a green chain, lumber on stickers, log decks and a teepee burner with sawdust piles
  - an office shack, a log truck and a log loader
- **Silver King mine** (west plateau, ~1050 m):
  - a timber headframe with its sheave, a hoist house with a stack and an ore bin with a chute
  - an adit portal in a rock face, track and ore carts (one tipped)
  - tailings, a powder magazine with a DANGER EXPLOSIVES sign, a bunkhouse and a truck
- **Pine Ridge ranger station** (west of the river, NW of home):
  - a brown and green Forest Service office with a porch and a boarded door, a garage and a green patrol pickup
  - a radio mast, a flagpole with a tattered flag, a water tank, an outhouse and a woodpile
  - a FIRE DANGER: EXTREME board whose back reads "EVACUATE TO CUTLER"
- **East Lake campground** (west shore): six campsites with tables, fire rings, tents (some down), sleeping bags and coolers, plus an RV with an awning, a pickup with a camper shell, a camp-host trailer, vault toilets, a bear bin, and a dock with an upturned canoe.
- **Pine Motel** (north road): eight rooms with a walkway canopy (two doors boarded) and an office. Also a pole sign reading NO VACANCY, a parking lot with striped bays and nosed-in cars, ice and soda machines, a tipped housekeeping cart, a dragged-out mattress and a green, half-empty pool.
- **Map:** labels were nudged so the bridge, motel and campground don't collide with STRIP and other labels.
- **Saves:** a v0.38 save gets loot at the new places. Loot whose item types are defined later in the file (nails, boards, bandages, filters) now spawns once the world is built, before a save is restored. Tree clearing for the v0.38 sites now also runs before the save loads.
- **Perf (headless, 1024×576, calls/tris):** foot 102/304k, town 80/265k, cockpit 136/304k, alt 167/311k (v0.38: 98/293k, 80/263k, 132/294k, 166/307k).
- Test t39 (56 checks) added to the regression run. Physics md5 is unchanged.

## v0.38 – The Halvorsen file (mystery)

- **Story:** a second thread runs beside Sarah's: why the valley died and why you didn't. It has five clues, and each one points to the next. The radio and the Cub's COM give the next lead every other call. Clues are marked in blue pencil on the map, with a "THE HALVORSEN FILE" list at the bottom right.
  1. **Medevac crash** (west of the river, NW of the hollow): a Huey down in snapped timber. The flight log on the litter names the patient: the Cub pilot (you), bitten, given two doses of K-12 by Dr M. Keene, and diverted at the checkpoint.
  2. **Army checkpoint** (Dry Fork road, ~2000,80): a jersey-barrier chicane, sandbags, MG mount, tents, a truck, a watch platform, a light tower and a queue of abandoned cars. The radio log covers the grain cars held, the spore dust, no aircraft out, and the line overrun.
  3. **Co-op grain elevator** (east of Dry Fork): silos, headhouse, an enterable scale-house office, a rail siding with hopper cars and spilled grain. A recall manifest for seed lot HB-7 is on the desk.
  4. **Halvorsen Ag-Bio Research Station 4** (up the valley past Hollis): a fenced compound with a guard booth, a walk-in lab (Building A), greenhouses of dead wheat, a decon tent, body bags, a burn pit and a radio mast. It has its own gravel strip with a windsock and avgas. Tape 1 is on the reception desk.
  5. **Cold room**: tape 2 is from Mara Keene. Something is waiting for you there. Captions play in order, then a "HALVORSEN FILE" reveal card appears. If you have the file, the Sarah ending card adds a line about the cure.
- New items: CLIPBOARD and TAPE (micro-cassette recorder). Captions prefixed TAPE: use the radio style.
- All four places have loot and zombies. Trees and forest instances are cleared from the sites and the strip.
- BASICS page: a new "Clues" block.
- **Saves:** a new `mys` field. Older saves start at clue 1 with the medevac lead already on the map. Places added since the save get their loot.
- **Perf (headless, 1024×576, calls/tris):** foot 98/293k, town 80/263k, cockpit 132/294k, alt 166/307k (was 96/287k, 80/260k, 130/288k, 162/296k). Each site is one merged mesh, distance-culled.
- Test t38 (33 checks) added to the regression run. Physics md5 is unchanged.

## v0.37 – New story opening and tutorial
- **You wake in a forest.** A new game starts in a camp in a thick pine grove about 460 m west of the cabin, across the river: a blue tarp lean-to, sleeping bag, cold fire ring, an empty pack and a stump with a tin can. You have a bow and six arrows, an empty canteen, a brass compass and a note from "M.": you were bitten, you didn't turn, head east to the cabin and the airstrip, the plane is there. (The mystery behind it comes in v0.38.)
- **The way east:** three stone cairns mark the route, and a windfall log crosses the river. About 330 more grove trees and 70 riverbank trees are added in the existing two tree draw calls; they use their own random stream, so the rest of the world is unchanged.
- **Diegetic tutorial:** 14 steps taught by pencilled notes on the caption strip, with a reminder every 70 s: read the note, move, use the compass, shoot the bow, fill the canteen, forage huckleberries (new food), deal with one lone zombie on the way, take the knife and the rifle from the cabin bench, craft, board up (hammer, nails and boards by the woodpile), sleep (allowed from 16:00 during this step), fuel the Cub (two cans by the hangar, she starts with 14 L), start the engine and fly. Steps latch in any order and each one has a skip condition, so you can't get stuck. When you finish, Sarah Webb calls on the radio and the v0.33 story carries on.
- **New compass:** a modelled brass compass whose needle settles north with damping and wobbles if you tilt it. Desktop key **6** shows it in view.
- **Caption strip:** messages longer than the wrist display (22 characters) now show in full on a small panel low in your view. Paper with a handwritten font for notes, radio-green with monospace for radio calls. It fades out with the message.
- **Saves:** tutorial progress is saved (optional `tut` field; the save format is still v34). Older saves count the tutorial as done. `?intro` forces the opening and `?nointro` skips it.
- Field guide BASICS page: new "Compass" note.
- Perf (headless, draw calls / tris): foot 96 / 287 k, town 80 / 260 k, cockpit 130 / 288 k, alt 162 / 296 k. That's +15 k tris from the grove (same draw calls) and +1 call for the camp mesh when it's in view. Physics md5 unchanged.

## v0.36 – Weather and wind
- **Five kinds of weather:** clear, overcast, rain, fog and thunderstorms. Each spell lasts about 4–9 real minutes, then blends into the next over about a minute. What comes next follows a weather chain tied to the clock: fog likes dawn, storms like afternoons, and day 1 stays gentle (no storms, no rain before 15:00). A fresh game starts on a fine morning with a light westerly.
- **Wind is real air for the Cub.** The wind field at the plane is fed to the flight model as the air's own velocity, so airspeed ≠ ground speed, headwinds shorten the take-off, and crosswinds make you crab and weathervane on the ground. The field has:
  - a prevailing direction and speed (mostly from the west), with a log height profile: slower near the ground, about 1.6× stronger aloft
  - gusts
  - ridge lift on the windward side of slopes, sink plus rotor turbulence in the lee
  - mechanical turbulence near the ground
  - storm turbulence and drifting downburst cells

  When the Cub is parked with the engine off and nobody aboard, she's tied down and the wind doesn't move her. Sit in her in a storm and she may shift.
- **Storms are dangerous:** severe turbulence, downbursts, ~800 m visibility, lightning every 6–20 s with thunder delayed by the distance (sound at 340 m/s). Flying above about 120 m AGL in a storm risks a **lightning strike**: it hurts you and kills the radio. On foot on high ground (above about 650 m), a bolt can land right beside you.
- **Visuals:**
  - the sky and fog go grey under cloud, with an overcast deck overhead
  - sun and sky light dim
  - clouds darken
  - rain streaks slant downwind; one draw call, none inside the cockpit or buildings
  - the ground darkens when wet and dries afterwards
  - visibility drops to ~1.5 km in rain and ~300 m in valley fog
  - lightning bolts and sky flashes
- **Windsocks** on all four strips are now proper striped socks that swing to the wind and fill out (straight out at 15 kt, limp when calm).
- **Sound:** rain hiss outdoors, drumming on the roof when you're in the cabin, cockpit or a building, gusty wind that rises with the wind speed, and rolling thunder.
- **Radio:** the cabin radio and the Cub's COM now read a **valley weather report** between the other chatter. It gives the current weather, the wind (e.g. "WIND 270 AT 12 GUSTING 19 KNOTS") and what is moving in next. Fire and smoke drift with the wind.
- **Settings:** new **Weather: DYNAMIC / ALWAYS CALM** row (calm = clear, no wind; good for testing or a relaxed flight). URL `?wx=clear|overcast|rain|fog|storm` pins a state for testing.
- **Saved:** weather, what's next, wind and wetness. Older saves load with the fine start. Exiting the plane, parking/saving and lake/zombie checks now use ground speed, because airspeed isn't zero at rest in a wind.
- Field guide BASICS page: new "Weather & wind" note.
- Perf (headless, defaults = clear, draw calls / tris): foot 96 / 272 k, town 80 / 245 k, cockpit 130 / 272 k, alt 161 / 280 k, unchanged from v0.35. A storm adds 3 calls (rain, cloud deck, bolt) and ~50 tris.
- Physics md5 unchanged (wind is fed in through the existing `a.wind` input, zero by default); wb test passes.

## v0.35 – Settings menu, real shadows, grass, belt swap, propeller fix
- **Settings menu** (field guide GUIDE page → SETTINGS ›, or desktop ` / F2). 14 options: shadows OFF/LOW/HIGH, render scale 70–140 %, foveation, draw distance, tree density, grass, clouds, haze, MSAA, refresh rate 72/90/120, haptics (moved here), comfort vignette, snap 30°/45°/smooth turning, and an FPS/ms/draw-call counter. Saved in this browser (`bp_gfx`); `?gfx=k:v,...` overrides for testing. **Defaults are the v0.34 look and cost**, so turn things up one at a time with the FPS counter on to see what the Quest can take.
- **Real sun shadows** (off by default). A shadow map follows you on foot, or the plane in flight, and snaps to texels so it doesn't shimmer. LOW is 1024 px over ±28 m; HIGH is a soft 2048 px over ±64 m. The Cub, cabin, trees, props and zombies cast shadows; terrain only receives them.
- **Grass** (off by default): instanced 5-blade tufts round you, tinted to the ground underneath. They only grow on fields, meadows and forest floor, not on the strip, wheat, dirt, rock, snow, water or floors. They rebuild in slices as you walk, so there's no frame hitch, and switch off above 40 m AGL.
- **Clouds HIGH** adds a second, drifting cloud layer.
- **Belt swap:** the **knife is now on your RIGHT hip** and the **canteen on your LEFT**. The ammo pouch sits just behind the knife.
- **Propeller fix:** it is now a proper twisted, two-blade wooden/metal prop with yellow tips. It stops at a random angle, and the grey disc only fades in once it's spinning (it used to show as a grey disc even when stopped).
- Perf (headless, defaults, draw calls / tris): foot 96 / 271 k, town 80 / 245 k, cockpit 130 / 272 k, alt 161 / 280 k. That's 2 fewer calls than v0.34 everywhere. With shadows+grass+clouds HIGH, the main pass adds +1 call and +15 k tris; the shadow pass is extra and costs about one more depth render of the nearby casters.
- Physics md5 unchanged; wb test passes.

## v0.34 – Solid fences and a full world save
- **Built fort pieces are solid on foot.** You can't walk through nailed fence panels, door boards, the smokehouse or generator-shed walls, or the gate when it's shut. Open the gate (E nearby, or the latch in VR) to go through. Ghost (unbuilt) pieces and the open gate stay passable. The **fuel depot's chain-link fence** is solid too; go in through the gap on its west side.
- **You never get trapped.** If you nail up a panel while standing in it, you get pushed out to whichever side you're nearer. Cabin walls stay passable, as before. Boarding the door from outside just keeps you outside. Zombie movement is unchanged. The check is a cheap circle-vs-board test that only runs near the fort and the depot.
- **The whole world saves** in this browser (localStorage). This replaces the v0.33 story-only save. Saved:
  - Pack, belt, pouch, quiver and rifle ammo (tube, spare, chambered, fouling)
  - Health, food, water, stamina, the day and the time
  - Where you stand (or that you're in the cockpit)
  - Where the Cub is parked and its fuel, including the aux tank and the mogas share
  - Every item: taken, dropped (with its position), on the bench, in the Cub's cargo zones or the pod. Fuel cans, canteens, food spoilage and smoke clocks are kept.
  - What's left in every drum, depot tank, car, truck and the wreck
  - Fort boards and their damage, the gate, the generator (fuel, on/off), the tarp, the rain barrel, the smoking rack
  - Story and upgrades
- **Looted spots stay looted.** Each item remembers which spot it came from, so the existing respawn rule (everything taken and you more than 500 m away for 4 minutes) works exactly as before across a reload.
- **When it saves:** every 60 s, and shortly after you sleep, land and stop, nail a board, or find a clue. It also saves when the tab or headset browser goes to the background. A save of about 300 items is about 25 KB.
- **Field guide, last page, "SAVED GAME":** shows the last save time and day, a **SAVE NOW** button, and a **NEW GAME** button. NEW GAME asks you to poke it a second time within 5 s, then wipes the save and restarts. The cover page has a "SAVE / NEW GAME" link to it. `?nosave` still plays without reading or writing a save.
- **Old saves:** a v0.33 save (story and upgrades) loads as before. Everything else starts fresh, and it saves in the new format (v34) from then on.
- **Not saved:** zombies and animals (they respawn as usual), carcasses, campfires, arrows stuck in things, a nail half-driven or a board in your hand, and a flight in progress. If you save mid-air, you load in the cockpit where the Cub was last parked, with the fuel you had.
- Perf unchanged (four views identical). Physics regression md5 and W&B tests unchanged.

## v0.33.1 – Hotfix: loading arrows in VR
- **Grabbing the bow string now nocks an arrow.** With the bow in one hand and arrows in the quiver, grab the string near the nock point with the other hand: one arrow comes out of the quiver onto the string (nock click + haptic, "ARROW NOCKED (n IN THE QUIVER)"). Keep holding and pull back to draw. Before this it only said "NO ARROW", although the controls promised it.
- **Arrow bundles go into the quiver in VR.** Gripping a bundle (by hand or force grab) puts its 6 arrows straight into the quiver with a message. Before, only the desktop pick-up did this. A bundle gripped in VR could end up in the pack and never become usable arrows. Bundles dropped into the pack go to the quiver too, and any old bundles already in the pack move over when you pick up the bow. If the quiver is full (24), you just hold the bundle.
- **The quiver shows on your back** as soon as you have the bow or any arrows.
- **Nocking a hand-held arrow is easier:** it nocks within 18 cm of the string (was 12 cm). If you let go of it within about 28 cm of the string, it nocks instead of going back to the quiver.
- **Picking up the bow says the count:** "BOW – n ARROWS IN THE QUIVER – GRAB THE STRING WITH YOUR OTHER HAND TO NOCK ONE".
- Arrow flight, draw and damage are unchanged. Physics regression md5 and W&B tests are unchanged.

## v0.33 – Find the family
- **A story to follow.** Sarah Webb and her kids Tom and Lily are out there somewhere. You find them through five clues:
  1. **The cabin radio** (it needs the generator running) plays broken calls through static. Hearing one puts a red ring on your paper map: first, the **lodge**.
  2. **A note at the lodge** sends you to the **fire lookout**.
  3. **A photo at the lookout** names **Jim Hale** at the **ranch**.
  4. **Jim Hale**, a survivor standing at the ranch, turns to face you and talks when you walk up to him. He sends you to the **Cutler radio tower**.
  5. **A note at the Cutler tower** says there's a **safe zone past the east pass**.
  6. **The crossing:** fly within about 450 m of the east pass saddle with **at least 150 L aboard**. The stock tanks hold 136 L, so you need the **long-range tank** from v0.32 and both tanks full. With too little fuel you get a warning instead.
- The ending is a card in front of you ("SAFE ZONE – you found Sarah, Tom and Lily"). After that the radio thanks you, and you can keep flying.
- **The radio:** it alternates story fragments with the usual chatter. About a fifth of the words are lost to `...KSSH...` static, but never the place name. The COM radio (v0.32) in the Cub picks up the same calls in the air.
- **The map:** each clue you've heard gets a red ellipse and a label on the paper map. A list in the corner ticks clues off as you find them.
- **Notes and the photo** are real items with handwriting on them. Pick them up (grip, or `G`/pack) to read them.
- **Saving:** story progress, fitted parts and found parts save in this browser (localStorage key `bushpilot-vr-save`) on every clue and every bolted-on part, and load on start. Add `?nosave` to the URL to play without saving.
- The story textures upload at load, so nothing hitches when you first see a note.
- Physics regression md5 and W&B tests are unchanged.
- **Rendering** (standard views): on foot 98 / 271,386, town 80 / 244,824 (+3 calls, +162 tris: the note and Jim near Cutler), cockpit 132 / 272,086, 600 m up 163 / 279,672.
- **Known limits:**
  - The ending is a card, not a flown leg, and no fuel is taken for the crossing.
  - Jim is a simple standing figure with no animation; his lines are text.
  - Loose items (other than parts and story clues) and the fort aren't saved.

## v0.32 – Cub upgrades from found parts
- **Five parts to find** (one of each in the world, they never respawn):
  - In the **Dry Fork hangar**: a **cargo pod**, **bigger tundra tyres** and an **LED landing light**, plus a **wrench** on the bench.
  - At the **plane wreck**: its **COM radio** and a **long-range tank**.
  - Another wrench rides in the old truck.
- **Fitting is hands-on.** Carry the part to the Cub while it's stopped and you're on foot. A green outline shows where it goes; bring the part there and it clicks on loose. Then bolt it on:
  - **Wrench:** put the socket on a yellow bolt head and turn your wrist. About 270° drives one bolt home, with ratchet clicks.
  - **Hammer:** drive the bolt heads in, 2–3 solid blows each.
  - **Desktop:** `E` by the Cub fits a part from your pack (or one lying by the plane). `V` with a wrench drives one bolt; with a hammer it takes two hits.
  - One part at a time. Parts can't be taken off yet.
- **What each part does** (every part goes through the weight-and-balance model):
  - **Long-range tank** (under the right wing, 22 lb): +60 L, so 196 L in total. Fill it at the wing caps as usual. The HUD shows `+AUX n L`. Drag +0.001.
  - **Big tundra tyres** (12 lb more): 6 cm more tyre on the same axle. They roll more easily and take less than half the bumps on rough ground, paddocks and meadows. Drag +0.002.
  - **Cargo pod** (under the belly, 30 lb): holds up to 100 lb at +30 in, outside the cabin.
    - VR: let go of an item at the pod door to stow it; grip there to take back the last one.
    - Desktop: `E` at the door loads everything except tools; with nothing to load, `E` unloads into the pack.
    - Drag +0.003.
  - **LED landing light** (left wing leading edge, 3 lb): the `L` beam is brighter, wider and reaches further (520 vs 220 intensity, 450 m vs 260 m).
  - **COM radio** (under the panel, 4 lb): in the air with the master on you hear static and the broken broadcasts through your headset.
- The W&B card gains a **FITTED PARTS** row and a **CARGO POD** row. Fitted parts are one merged mesh on the Cub (+1 draw call, ~750 triangles with all five, nothing when stock).
- The stock Cub (nothing fitted) is unchanged: same drag, gear, surfaces and fuel. The physics regression md5 and the W&B tests are the same.
- Note: the stock Cub already had 35" tundra tyres (v0.20) and a landing light, so these parts improve on them rather than adding them.
- **Rendering** (standard views, stock): on foot 98 / 271,386, town 77 / 244,662, cockpit 132 / 272,086, 600 m up 163 / 279,672. These are the same as v0.31.
- **Future work:** floats and skis. They need water and snow contact in the physics, so they aren't in this build.
- **Known limits:**
  - Parts are simple shapes.
  - You can't remove a part.
  - Upgrades weren't saved between sessions in this build (v0.33 adds saving).

## v0.31 – Fuel economy
- **Avgas is scarce now.** Loot cans are part-full (6–24 L) or empty, and a looted can only comes back 30% of the time. A reset (R / crash) no longer fills the tanks: you keep what you had, topped up to a quarter if nearly dry; the same after dying.
- **Where fuel comes from**:
  - **Drums** (blue = avgas, red = mogas) with a hand pump: two at the home strip (30 L and empty), one at the ridge strip (35 L), the lodge's three (60, 25, 0 L), four in the new hangar (80/50/20/0 L) and six at the fuel depot. Hold a can to the spout (3 L/s), or `E` on desktop.
  - **Hangar** on the east side of the Dry Fork strip (new POI, 3 zombies): open to the strip, drums, bench and shelves, a hose and two cans.
  - **Fuel depot** next to it (new POI, guarded by 10 zombies): fenced yard with a west gate, a 300 L avgas tank and a 500 L mogas tank on saddles with taps, a guard shack, sandbags, a floodlight and drums.
  - **Siphoning** with a new **hose** item (1.2 lb; at gas stations, the ranch, the barn, the truck, town gas stations, the hangar and the depot): the plane wreck still has 45 L of avgas in its right wing; the truck (35 L) and the parked town cars (6–30 L each) have **mogas**. In VR, hold the hose to the filler with one hand and the can in the other, lower than the tank: 1.5 s of sucking, then 0.6 L/s. On desktop, `E` with a hose and a can starts or stops it (stay within 3 m).
- **Pouring**: in VR you now tip the can over the wing filler; the flow builds from 40° to full at 90°, and you see the stream. Empty cans are kept (refill them) instead of vanishing.
- **Mogas**: the tanks track how much car fuel is in them (it burns off in proportion). Above ~20% mogas the engine can stumble at high power (cough, a moment of lost power), so mix it with avgas. The HUD, fuel gauge (`MOGAS n%`) and W&B card show the mix.
- **Countable fuel**: the W&B card lists mogas % and the spare litres in your cans, and every can weighs what's in it (0.72 kg/L). Trading with survivors is not in yet.
- The burn rate is unchanged and the physics regression md5 is the same.
- **Rendering**: all drums are one instanced mesh (+1 draw call, ~5k triangles); the stream and hose are drawn only while used.
  - Standard views: on foot 98 / 271,386, town 77 / 244,662, cockpit 132 / 272,086, 600 m up 163 / 279,672 (v0.30: 97 / 266,206, 75 / 239,278, 131 / 266,906, 162 / 274,492).
- Known limits: no trading yet; tanks and drums are simple shapes; you walk through the depot fence.

## v0.30 – Fortify the cabin
- **Build it up with your hands.** Carry a **hammer** plus **boards** and **nails** near the cabin and green ghosts show where the next piece goes (red = no boards left). Grip at a ghost to hold a board there; it snaps into place. Swing the hammer onto each nail head: harder swings drive a nail further (2–4 hits); a weak swing in VR can bend a nail, which pops out and gets replaced. Let go before it's nailed and the board drops (unused nails come back).
- **21 build spots, 182 pieces**:
  - North and east windows (new frames and dark glass, 2 boards each) and the door (3 boards).
  - A fenced yard (14 panels round the cabin) with a **gate** on the west side; grip the latch to swing it open or shut.
  - **Rain catcher** over the barrel: 2 rails plus a tarp (1 cloth, ties itself on). The barrel refills every 30 s instead of 90 s.
  - **Smokehouse** (3 walls and a roof): food in it (or in the bench stash once it's built) stops ageing.
  - **Generator shed** (2 walls and a roof). Carry a **generator** there and let go in the shed (48 lb, too big for the pack; on desktop G drags it in from up to 40 m once the shed is built). It burns 0.8 L of fuel a game hour (holds 12 L); pour a fuel can at its cap. Flip the switch for a yard light.
  - **Cabin radio** on the bench: needs the generator running. Static now, and the odd broken message (the story comes in v0.33).
  - **Bench vise** (shelf and apron): unlocks the field guide recipe **NAILS (x10)** = 1 wire (needs the vise).
- **Zombies vs. the fort**: a built fence panel slows a zombie to 30% while it climbs through and takes 4 hp/s. At night they go for the window and door boards (6 hp/s); you hear the bashing up to 120 m away. Damaged boards hang loose with nails sticking out: hammer them back in to repair. Sleeping with every window and the door boarded is safe (+10 health) and a fence soaks up more of the damage; an open gap may let something in. The wake-up message reports what broke.
- **Where to get things**: 6 hammers (gas station and ranch POIs, Cutler feed store, barn, …), 3 generators (gas stations), extra boards at the barn and the cabin woodpile. Nails come in boxes of 20, boards in bundles of 2. Weights in the W&B: nail 0.05 lb, board 3 lb, hammer 1.5 lb, generator 48 lb.
- **Desktop**: `G` at a ghost holds a board (G again lets it fall); `V` nails it or repairs a loose one (and is a hammer melee hit with no hatchet); `G` on the latch opens the gate; `E` at the radio or generator switches it (with a fuel can, E at the generator fills it).
- **Sounds**: nail hits (rising pitch as it goes in), bent nail, board bash, generator hum, radio static.
- **Rendering**: every built piece, nail and post is one instanced mesh (one draw call, ~2.2k triangles at full build); ghosts are a second instanced mesh drawn only while you carry a hammer near the cabin.
  - Standard views: on foot 97 / 266,206, town 75 / 239,278, cockpit 131 / 266,906, 600 m up 162 / 274,492 (v0.29: 94 / 263,974, 72 / 236,838, 128 / 264,674, 161 / 272,308). The extra calls are the fort mesh plus the new loot lying near each view.
- Known limits: you walk through fences and boards (zombies don't); pieces are boxes for now, ready to swap for bought models.

## v0.29 – Physical bow
- **A recurve bow you draw with your own hands.** Grip the bow in one hand. With the other, reach over your right shoulder to the quiver for an arrow, or just grab the string near the nock point (an arrow nocks itself from the quiver; an arrow in your hand nocks when you bring its nock within 12 cm of the string).
  - Pull back toward your face: the string bends to your fingers and the limbs flex. Up to 0.7 m of draw gives up to 60 m/s (speed grows with draw). Let go of grip to loose; the bow hand keeps the bow.
  - Letting go past a third of the draw with no arrow is a dry fire (snap, strong buzz).
  - No sight; the arrow sits on a shelf just above your bow hand.
- **Arrow flight**: real gravity drop, nose follows velocity. Arrows stick in zombies, animals, trees, the ground and buildings, and ride along with what they hit; grab one to pull it back out (it goes back in the quiver).
  - Breakage: rock 50%, wood 10%, ground 3% (scaled by speed). Rock also glances arrows off. Arrows that hit leaves are slowed and deflected.
- **Damage**:
  - Zombies: headshot over ~55% draw kills; torso, hips and limbs stagger and wear them down.
  - Deer and other animals: heart/lung (or head) hit over half draw kills like the rifle; a full-draw body hit counts as one rifle body hit; weaker hits do less. Wolves take 1–2 good hits.
- **Quiet**: no alert noise for zombies or animals, only a soft twang (and a thunk / flesh hit / snap at the other end).
- **Haptics** (subtle): the draw hand buzzes more as tension builds; the bow hand gets a thump on release.
- **Where to get it**: the bow is at the lodge (with 2 arrow bundles); arrow bundles (6 each) at the hunting cabin (2), the ranch and the lookout. The quiver holds 24.
  - Field guide recipe (Gun tab, field): **ARROWS (x3)** = 2 sticks + 1 cloth.
- **Carrying**: the bow rides on your back over your left shoulder (green slot box) or goes in the pack. The quiver is on your back on the right. Weights in the W&B: bow 2.6 lb, quiver 0.7 lb, arrows 0.06 lb each (a bundle is 0.36 lb).
- **Desktop**: `5` raises / lowers the bow. Hold the left button to draw (full in ~0.9 s), release to loose. `G` on an arrow picks it up.
- **Models** (own low-poly, one builder each so they can be swapped for Synty models later): bow 204 triangles (limbs bend in the vertex shader, one material with the items), string 1 call, arrow 80 triangles, quiver 248, arrow bundle 504.
  - All arrows (32 pooled; the oldest spent arrow is recycled) are **one instanced draw call**. With the bow out: at most 4 extra calls (bow, string, arrows, quiver) and ~3k triangles.
  - Standard views unchanged (no bow on screen): on foot 94 / 263,974, town 72 / 236,838, cockpit 128 / 264,674, 600 m up 161 / 272,308.
- Known limit: an arrow into a tree crown stops in the leaves, so a trunk behind a crown is rarely hit.

## v0.28 – Animals
- **Animated animals** from Quaternius' *Ultimate Animated Animals* (CC0, see CREDITS.md): deer, stags, foxes, wolves, cows, a bull, horses and donkeys. Each is one skinned mesh with idle, eating, walk, gallop, attack, death and hit-flinch clips. The mixer cross-fades between them (0.3 s; 0.15 s into attack/death), and walk/gallop playback speed follows the animal's ground speed.
- **Deer herds** keep their old behaviour; each herd now has a stag (3 hits, 4 meat).
- **Foxes** (6) live in the open country. They are quick and skittish and give 1 meat.
- **Wolves**: 3–4 packs of 2–4 at dens in the woods, 450–1700 m from the cabin.
  - By day they lie up near the den. At dusk and at night they roam and sense you at ~120 m with line of sight (by day ~28 m).
  - They fan out round you, close in at 7.5 m/s and bite (−7 health every 1.3 s per wolf, with haptics and "WOLF BITE").
  - A shot at night brings the pack; by day it scatters them. Hurting one sets the whole pack on you. With half the pack dead, the rest run. They give up past 220 m or once you're in the plane, and they run from a low pass.
  - A wolf gives a **WOLF PELT** (new item, 3 lb), no meat.
- **Farm stock**: 2–3 animals at three farms and the ranch (12 in all). They graze round a spot and never attack, and they run when hurt or shot at. Meat: cow/bull 6, horse 5, donkey 4.
- **Noise and sight**:
  - Sprinting (over 3 m/s) doubles the distance animals notice you at; crouching halves it.
  - A terrain check (every ~0.6 s) means a rise between you and a deer hides you, except within 12 m.
  - Gunshots (250 m) and the plane (90 m, low and fast) scare everything.
- **Hits**:
  - With a model, the hit spheres (head, heart/lungs, body ×2) follow the animated skeleton, so a grazing head or a falling body is where it looks. Far away, bind-pose spheres are used instead.
  - The knife (slash or stab, same speed rules as zombies, blade doesn't stick) and the hatchet now hurt animals, with blood and haptics.
- **Performance**:
  - Only the nearest 16 animals within 150 m get a model. They're re-picked every 0.2 s from per-species pools (SkeletonUtils clones that share geometry and the item material; no shadows). If a species' pool is full, the next-nearest animal of another species gets the model.
  - Models past 60 m animate every 3rd frame. Past 150 m deer go back to the old instanced box deer, and the others aren't drawn.
  - Cost:
    - 1 draw call and 1.8–3.7k triangles per animal on screen;
    - `updateAnimals` 0.11 → 0.16 ms/frame with 16 animated (desktop Chrome; skeleton updates 0.03 ms more);
    - standard views unchanged: on foot 94 / 263,974, town 72 / 236,838, cockpit 128 / 264,674, 600 m up 161 / 272,308.
  - Files: `assets/animals/*.glb`, 8 × 136–165 KB (1.2 MB), loaded in the background (~1.5 s).
  - If the files can't load, the box deer stay and there are simply no foxes, wolves or stock.
- Not used: Husky and Shiba Inu (dogs), Alpaca, Horse_White (a recolour). The rabbits stay the small instanced ones.

## v0.27 – Item models
- **Real models for the main items**, from Quaternius' *Survival Pack* (CC0, see CREDITS.md): knife, hatchet, fuel can, medkit, bandages, water jug, torch, the cabin's cooking pot, the cabin fire-pit logs and every campfire you build.
  - Each model is fitted to the item's existing size box, so pouches, the pack grid, the belt, cargo stacking, weights and behaviours are unchanged.
  - The knife keeps its tip where the stab test expects it (−0.237 m) with the handle centred in the fist. The hatchet keeps its length (0.43 m) and its edge point is inside the new head.
  - Size boxes grew only where the real model is taller: knife height 0.03 → 0.065 m (blade depth), hatchet height 0.13 → 0.27 m (box spans the head below the handle; the grip stays on the handle).
  - The torch's glow sits on the new lens, and the light still comes from the torch.
  - Cooked meat, the fire flames and the pot's cooking/boiling all work as before.
- **Town set dressing**: radios, compasses, batteries, cans and matchboxes on the ends of the shop counters in each town (16 props). They are decoration only, merged into one mesh per town and drawn only when you're within 55 m of that town.
- **One file, one material**: `assets/items.glb` (90 KB, 15 models, 5.9k triangles) with vertex colours baked from the packs' materials and quantized positions. Every model uses the shared item material, so:
  - the knife is 1 draw call instead of 3;
  - a campfire's logs + stone ring are 1 draw call instead of 8;
  - the cabin fire-pit logs are 1 draw call instead of 2.
- **Loads in the background** after start-up (relative URL, retried) and swaps the models in place. If the file or the loader can't be fetched, the old hand-made models just stay.
- Draw calls / triangles (v0.26 → v0.27): on foot 95 / 263,072 → 94 / 263,974; town (60 m out) 72 / 232,634 → 72 / 236,838; cockpit 129 / 263,772 → 128 / 264,674; 600 m up 162 / 271,406 → 161 / 272,308.
- Not used: Backpack (the player's pack is interactive and custom), Bear trap (the snare and spike traps fit the game better), Wood log (sticks and boards are bundles), Pan (no use yet), Canteen (the water bottle suits the water jug better), Flare gun, phone, tent, raft, shovel, trash can, propane tank and the guns.

## v0.26 – Better melee combat
- **Physics-driven knife.**
  - Damage and type now come from the knife tip's real velocity, not just contact.
  - **Slash**: the tip moves over 2.0 m/s. Damage = 0.7 × location × speed factor (speed/3, clamped 0.7–2). Locations: head 2.5×, torso 1×, hips 0.8×, legs 0.55×.
  - **Stab**: the tip moves over 1.6 m/s with its velocity within ~40° of the blade axis. Head or torso = kill; hips 0.7 and legs 0.4 of a zombie's HP.
  - Stabs **stick**: the blade is held in the body's frame and follows it while it falls. Pull the hand 16 cm from where it went in to free it, with a sound, a buzz and a little blood. Letting go also frees it. A live zombie with a blade in it stays held in place.
  - The desktop stab uses the same rules.
- **Stagger, knockback, knockdown.**
  - Strong hits (slash over 4 m/s, hatchet, butt, shove) set a stagger timer that stops the zombie walking or attacking, and push it back along the blow.
  - A knockdown topples it with the same falling-weight motion the dead use. It lies flat, then gets back up after about 3 s.
  - The hit spheres follow the body down, so you can finish it on the ground.
  - Dead and knocked-down zombies fling their arms up mid-fall and splay their legs (a cheap ragdoll look, no extra draw calls).
- **Hatchet / fire axe** (2.5 lb):
  - one per town (on the floor of the feed store or gas station) and at the first four points of interest;
  - a swing over 2.4 m/s hits for 1.4 × location × speed; a head chop kills and a body chop over 5 m/s knocks down;
  - it chops strip trees and all grove trunks: 3 chops on the same tree drop a STICKS bundle at its base, with wood-chip particles.
- **Rifle butt-stroke.** The stock end (rifle space 0, −0.05, +0.33) is a club over 2.4 m/s: knockback, stagger, and a head blow knocks down. Both hands buzz.
- **Shove.**
  - An empty hand moving over 1.8 m/s mostly forward, within 30 cm of a zombie's head, torso or hips.
  - It costs 20 stamina, staggers 0.9 s and pushes back about 0.4 m. A second shove on a staggered zombie knocks it down.
  - With under 20 stamina you get a weak shove.
- **Zombie grab.** A chasing zombie within arm's reach for 0.8 s grabs you:
  - walking drops to 15% and its damage is 1.5×;
  - the controllers pulse and the "GRABBED" message repeats;
  - a full shove, a stagger-level hit or any hit of 1+ damage breaks it, and you then get a 1.5 s grace before it can grab again.
- **Feedback.**
  - New sounds: stab, slash, chop, shove, unstick and swish (any held weapon over 3.5 m/s).
  - Per-hit haptics.
  - One 64-instance particle mesh for blood and wood chips, hidden when idle, so idle draw calls are unchanged.
- **Desktop.** Q = shove; V = butt-stroke with the rifle up, otherwise a hatchet chop if you carry one, otherwise the knife. V on a kill still dresses it.
- **Unchanged.** Physics md5 is the same; draw calls are the same as v0.25 (foot 95, cockpit 129, alt 162).

## v0.25 – Cargo loading + weight and balance
- **Load loot into the plane.**
  - Hold an item over the **rear seat**, the **rear floor** or the new **baggage bay** behind the rear seat, and let go. It sits where you put it, stacking on top of other cargo when there's room. If a zone is full, the item is refused and stays out.
  - The baggage bulkhead moved aft to make the bay, which has its own floor. The TCDS limit is 50 lb at +57.
  - Cargo stays with the plane when you fly, get out, or walk away.
  - Grab an item again to take it out.
  - Desktop, near the plane: `.` loads the heaviest pack item, `,` unloads the last one, `/` straps or unstraps.
- **Strap it down.** Grip the rear-seat **lap belt** (yellow ring) to buckle it over the seat load, and grip the **cargo net** to cover the baggage bay. Cargo that is strapped down can't be pulled out, so undo the strap first.
- **Loose cargo moves.**
  - Unsecured items react to the airframe's real acceleration.
  - They hold in gentle manoeuvres (static friction 0.55).
  - In hard braking, skids or a ground loop they slide (kinetic friction 0.4), and items on the rear seat slide off onto the floor.
  - A rough or hard landing (over about 2.3 g) makes them bounce and shift.
  - Negative g makes them float up.
  - Hits thud and buzz the controllers, and you get a "LOOSE CARGO SHIFTED" message.
  - As cargo shifts, the CG moves with it.
- **Real weights.** Every item has a realistic weight:
  - fuel can 9 lb empty + 6 lb/gal, so a full 40 L can is 72 lb;
  - ammo box 20; food crate 30; water jug 8.6; medkit 5; boards 6; spike trap 15; and so on.
  - The carried kit counts at the pilot station (+11): rifle 7 lb, rounds, pack contents, belt items, canteen water and materials.
  - Fuel burns off at 6 lb/gal (+24).
- **The physics uses the real mass, CG and inertia.**
  - Mass and CG are summed every frame from W&B moments, and pitch/yaw inertia uses the parallel axis.
  - The weight force acts at the CG, so the CG offset gives a pitching moment from the aero and gear forces.
  - Heavy = longer take-off roll, higher stall speed, lower climb rate.
  - Aft CG = light, twitchy pitch and reduced stability.
  - Forward CG = nose-heavy and hard to flare.
  - With a heavy tail load the tail wheel sits harder.
  - Over gross is allowed but punishing: the gear's sink limit shrinks with √(gross/mass), so a landing the legal load survives breaks the gear.
  - On foot the pilot's 170 lb is off the plane, so the tail visibly settles as you load it.
- **Live W&B card** on the right cabin wall aft of the panel (one draw call). It shows:
  - rows for empty, pilot + kit, fuel, rear seat, baggage and floor, with arms, flagging loose or over-limit rows in red;
  - total weight and CG;
  - the CG envelope chart with a live dot and an over-gross band;
  - status: WITHIN LIMITS / OVER GROSS / CG AFT / CG FORWARD.
  It redraws only when the numbers change.
- **Field guide page** "Loading the Cub" (BASICS tab, page 3): how to load and strap, what weight and CG do, plus the live numbers and chart.
- **Take-off reminder** when you go to full throttle on the ground over gross, out of CG limits, or with 10 lb or more of loose cargo.
- **Data (PA-18 "150", FAA TCDS 1A2 §III):**
  - Datum: wing leading edge.
  - Normal category CG range: +14.0 to +20.0 in at 1750 lb, and +10.5 to +20.0 in at 1300 lb or less (straight-line variation).
  - Utility category: 1500 lb, +12.3 to +19.0 (drawn as a dashed line).
  - Seats at +11 and +37; baggage 50 lb at +57; fuel 36 gal at +24.
  - Max gross 1750 lb.
  - Sources:
    - https://openairdocs.org/tcds/1A2
    - SuperCub.org owner data: stock empty weight about 1,010–1,025 lb, "bush ready" about 1,150 lb, empty CG about +11.
    - Piper W&B sheets use a datum 60 in ahead of the LE (Alaska Float Ratings W&B PDF); the TCDS LE datum is used here.
  - The game's empty plane is 1,047 lb at +11.0, so empty + 170 lb pilot + 36 gal = 1,433 lb = exactly the 650 kg the flight model was tuned at.
- **Physics md5 unchanged** (`eee6637e…`). Empty solo + full fuel gives exactly the old mass, CG (0) and inertia.
  - In game the carried kit (about 6 lb with the rifle and starting pack) is now counted, so the in-game mass is a few kg above 650 kg. The engine-start takeoff test shows a 2 rpm difference.
- **Tests:**
  - New `physics-wb-test.mjs` (node). Checks reference identity, envelope limits, takeoff roll, stall speed, climb, trim, gust stability, flare alpha, tail load, and an over-gross hard landing vs a legal one.
  - New in-game cargo test: 34/34 (placement, stacking, refusal when full, zone weights, release-to-load, belt and net, friction hold and slide, hop, float, airframe-driven shifting, pilot off on foot, unload by grab, desktop keys, fuel burn, over gross, card and book).
  - Regressions are unchanged. The field guide spread count is now 14.
  - Performance: +1 draw call (the card), +14 triangles.

## v0.24.1 – Natural hands, clear sights, grip on the ring
- **Natural hand pose.**
  - The thumb now rests alongside the index finger, over the controller face, slightly curled. It no longer sticks out sideways.
  - The thumb is posed with a small two-bone reach to a target per pose: rest, lifted, wrapped and pinch.
  - Relaxed fingers are softly curled and no longer splayed. Point, fist, grab and hold poses are retuned.
  - New pinch pose for small controls (switches, knobs, keys): the thumb pad meets the index tip.
- **Thumb out of the way when shooting.**
  - In both rifle poses (trigger hand on the wrist, support hand on the forend) the thumb wraps low and the fingers stay under the sights.
  - When your head is down on the stock, any glove part in a ~17° cone above the sight line in front of your eye is also kept clear.
  - Only the bones actually in the way are hidden (e.g. the trigger-hand cuff or a steeply pitched thumb), no longer the whole glove.
- **Grip acts on whatever the yellow ring shows.**
  - Each hand has its own ring. It picks the nearest control to your index fingertip or the pinch point just ahead of your hand (or, as before, a control right in your palm).
  - It has hysteresis, so it doesn't flicker between neighbouring switches.
  - Squeeze grip to use the ringed control:
    - toggles (master, landing light) flip at once;
    - START cranks while you hold grip;
    - mags key and fuel valve turn by twisting your wrist;
    - mixture, carb heat and primer move with your hand along their axis;
    - window handles and the checklist are dragged.
  - Pulled-out knobs are ringed where they actually are.
  - Fingertip poking still works.
  - A squeeze on a ringed switch never grabs the stick or throttle. The stick, throttle and flap lever take the ring (and the grip) only when your hand is actually on them.
- Physics md5 unchanged (`eee6637e…`). Tests: hands test t23 is 56/56 (new ring-grip, hysteresis, two-ring and stick-priority checks). The rest are unchanged. Draw calls and triangles are the same.

## v0.24 – Haptics everywhere
- **One haptics helper (HX)** for every controller buzz (`gamepad.hapticActuators[0].pulse`).
  - Per hand: a weaker pulse can't cut off a stronger one still playing on that hand.
  - Global strength: Off / 35% / 65% / 100%. Change it with the HAPTICS button on the field guide's GUIDE page (poke it), or `?hx=0..1` in the URL. It is saved.
  - Continuous effects (engine, buffet, cranking, rolling, skid) are added up per hand and sent as one short pulse about 30 times a second.
    - They are capped at 30% strength and pause while a one-shot plays, so nothing buzzes continuously at full strength.
  - All earlier calls now go through it: rifle, knife, force grab, hurt, cooking, flap detents and the v0.23 cockpit clicks.
- **Rifle:**
  - shot: full strength on the trigger hand, 45% on the support hand;
  - lever open/close clicks;
  - a round through the loading gate;
  - dry-fire click;
  - misfire: click then a dull thud.
- **Items:**
  - grab tick, plus a light let-go tap (once per squeeze);
  - soft click on the acting hand when something goes into a pouch, pocket, pack or sling;
  - force-grab pull and catch;
  - book page turns (the turning hand, plus a lighter tick in the book hand);
  - crafting done: "da-DUM" in both hands.
- **Cockpit** (hands on the stick or throttle):
  - engine hum scaled by rpm (3–10%);
  - rough running stutters: single mag, fuel starving, mixture cut;
  - a kick when the engine catches;
  - starter cranking rumble that pulses with the compression strokes;
  - stall buffet in the stick hand from about 3° before the break, growing into the stall;
  - touchdown thumps per wheel, scaled by sink rate (0.3 m/s ≈ 22%, 2.5 m/s ≈ 70%);
  - rolling rumble from the v0.20 ground surface and speed, plus jolts from strut travel;
  - brake-lock skid buzz;
  - flap detents and v0.23 switch/knob detents.
  - Hands not on a control feel the airframe jolts at half strength.
- **On foot:**
  - zombie hit in both hands;
  - knife hits;
  - jump landing scaled by fall speed;
  - low-health heartbeat (below 30 HP, a lub-dub that speeds up as health drops).
- Physics untouched (md5 unchanged). Desktop does no haptics work at all (perf identical).
- Tests: new t24 (35 checks), covering the rate limit, gain, the button, and every event above.

## v0.23 – Hands + VTOL VR-style cockpit
- **Gloves instead of grey boxes.** Low-poly glove hands (one instanced mesh: 17 boxes per hand, one draw call for both) follow the controllers.
  - Pose from the controller: grip curls the lower three fingers, trigger curls the index, grip without trigger = pointing index, thumb on the stick/buttons rests it, thumb off lifts it.
  - Quest hand tracking: if the browser gives hand joints, the gloves are built straight from them and the index tip pokes switches (visual + poke only; no pinch-grab).
  - Grabbed things lock the glove on: fist on the stick grip, throttle knob, flap handle, window/door handles; pinch on knobs; rifle hand at the wrist with the index on the trigger, support hand cradling the forend; book/map/items get a holding pose.
  - Iron sights are never covered: after posing, every glove bone is tested against the eye-to-bead sight line; the rifle hand drops its thumb, and a support glove that would still cross it is hidden. Test: 30 grip-angle/roll/trigger poses, 0 crossings. The old little gloves stay for desktop.
- **Cockpit by hand, no laser pointer.**
  - Master rocker: push the half that sticks out past flat with your fingertip. Landing-light toggle: flick the bat up or down through the middle. START: press and hold it in.
  - Fingertip = 8 mm sphere at the glove's index tip. Flips need contact, motion in the push direction, crossing the midpoint, and re-arm only after the finger leaves (plus a 0.25 s lockout), so jitter, sideways sweeps and pulling out don't flip anything.
  - Mags key and fuel valve: grab and twist your wrist (twist measured about the panel normal), the knob follows your hand and snaps to detents.
  - Mixture, carb heat, primer: grab and pull/push (3–4 cm travel). Primer gives one shot per full pull-and-push stroke.
  - Flap handle goes through 0-15-30-50; windows and door by their handles as before.
  - Yellow hover ring on the control your fingertip or hand is near. Every detent/flip gives a click and a short haptic pulse.
  - Stick and throttle are only grabbed when your hand is on them (16 / 14 cm), so you can reach and point with the grip held. Squeeze-and-release on a control without moving it still does the old one-step toggle. Desktop keys unchanged.
- Tests: new t23 (41 checks: poses, rocker/toggle flips + debounce + direction, START hold, twist detents, pull/push, primer strokes, tap fallback, stick/throttle proximity + lock, flap detents, handles, hover ring, hand-tracking joints, rifle sight line). Physics md5 unchanged; the engine, book and other regressions match v0.22; desktop perf identical (foot 95 / cockpit 128 / alt 161 calls).

## v0.22 – Small towns
- Three abandoned towns on flat ground, each on the dirt-road network and marked on the paper map and the cockpit map (red "zeds!" under the name):
  - **Cutler**, about 1.9 km south of the cabin (11 buildings);
  - **Dry Fork**, 2.8 km east (9 buildings);
  - **Hollis**, 2.6 km north (10 buildings).
- Buildings: general store, diner, sheriff's office, feed store with silos, church, schoolhouse, houses, shacks, a gas station and a water tower. Wrecked cars and broken fences are scattered along the main street.
- Most buildings can be entered (Cutler 8, Dry Fork 7, Hollis 8). Walk in through the door gap. Inside are wooden floors and simple interiors: shelves, counters, cots, pews and desks. Walls block you, zombies and loot.
- Better loot than the lone sites, mostly on shelves and counters indoors. You'll find ammo boxes, food crates, the new WATER JUG (+40 water, drink it at your mouth or press E) and LAMP OIL bottles. There are also fuel cans, bandages, medkits and cleaning kits, plus crafting materials (boards, nails, wire and cloth). The town loot is only drawn within 60 m.
- Zombies: 17–23 in each town by day, some waiting inside buildings. At night more shamble in, up to 8 extra per town, but never closer than 35 m to you. They thin out again after dawn. A zombie can't hit you through a wall. If you're inside, it walks round the building to the door to get at you.
- **Dry Fork strip**: a 300 m mown grass strip just east of Dry Fork (north–south, 2.7 m of slope over its length). It has edge markers and a windsock, and a dirt road runs into town. It counts as a strip surface for the tyres (best grip, smooth). Tested: full-power takeoff lifts off after about 70 m, and a 3-point landing rolls out about 50 m.
- The lantern's oil recipe now uses a LAMP OIL bottle first, falling back to fuel from a fuel can.
- Forests, bushes, rocks and fence lines are kept out of the towns and off the strip, and the towns sit clear of the lakes.
- Performance: each town is a single merged, vertex-coloured mesh (one draw call, about 3.6–4.2k tris), culled beyond 5 km. The strip is one ribbon plus one instanced marker draw.
  - At the cabin, versus v0.21.1: +2 draw calls and +14k tris on foot (95 / 263k), +2 in the cockpit (128 / 264k), and +4 at altitude (161 / 271k).
  - New scenes:
    - standing on Cutler's street: 71 calls / 233k;
    - in the cockpit at Dry Fork strip, looking at the town: 155 / 275k;
    - 610 m above, looking down at Cutler: 162 / 271k.
- Zombie update: 166 zombies in total (24 of them are town night spares). Hidden zombies are now hidden once and then skipped, instead of being re-hidden every frame. Zombies more than 500 m away still think once a second, so standing in Cutler at night about 26 zombies think per frame. At the cabin the AI does 126 zombie steps per second, against 1509 in v0.21.1.
- Physics unchanged (md5 above). Building floors only affect walking and zombies; the aircraft still uses the bare terrain.

## v0.21.1 – Field guide moves to the pack's right side pocket
- The field guide no longer rides in a chest pocket on the pack strap, where it sat in your view. It now lives in a side pocket on the RIGHT side of the backpack, mirroring the map's pocket on the left: same height and depth behind you, same canvas pocket with a leather rim, with the book standing upright and its top showing. Reach back past your right hip and grab it, the same way you reach back left for the map. Let go at the pocket to put it back.
- Grab priority is now "nearest wins" for belt and pack targets: the right-hip canteen, the ammo pouch and the guide pocket are compared by distance (scaled to each one's grab radius), and the rifle only comes off the sling if its forend is the closest thing to your hand. Tested from 15 hand positions around the canteen, ammo pouch, guide pocket and sling.
- It can't be seen in the normal forward view, with your head looking 45° or 60° down, or turned 30° either way while looking 45° down. On desktop the worn pack, so also the pocket, is never drawn.
- First-time hint: "Check the field guide in the right side pocket of your pack".
- Physics unchanged (md5 above). Perf: the closed book is no longer drawn on desktop (−1 draw call on foot vs v0.21).

## v0.21 – Field guide crafting
- Crafting now works through a physical survival field guide, a real book. It first sat in a chest pocket on the pack strap; since v0.21.1 it lives in the pack's right side pocket, with a second copy lying on the workbench.
- Grab it and it opens in your hand. Turn pages by pinching the page corner and swiping (the page follows your hand and flips), with the thumbstick of the book hand (flick left/right), or by poking the coloured tabs on the edge.
- Pages: how crafting works and the controls; Basics (water, food, health, night); Materials (each one sketched, with your live pouch count and where to find it); Survival, Tools, Food, Traps and Gun sections with one recipe per spread.
- Recipe pages: a pencil sketch of the item, what it does, a "You need" list with have/need counts (green = enough, red = short), where it's made (anywhere, or NEEDS WORKBENCH with the distance to it), and a big CRAFT button. Poke it with the free hand or pull the trigger of the book hand. Counts update live as you pick things up.
- At the workbench (within 2 m of it), a ghost of the open recipe floats over the bench. Grab it to craft the item straight into your hand. Field recipes go to your pack; bench recipes appear on the bench as before.
- First-time hint: the first time you pick up a material, or come near the bench, you get "Check the field guide in your pack – chest pocket (press B)". A floating "FIELD GUIDE – pick me up" label marks the bench copy until you first open it.
- You keep the field guide when you die. If you drop it, put it back in the chest pocket like any belt item.
- Desktop: on foot, B or K opens/closes the book, ←/→ turn pages, ↑/↓ jump between sections, Enter crafts, Esc closes, and 1–0 still quick-craft. B is still the brake in the plane.
- The old recipe board and watch panel still work, but the book replaces them as the way in.
- Performance: +1 draw call on foot (the closed book in the pocket), +3 while the book is open. The page texture (1024×720) is only redrawn on a page turn or a count change. Physics unchanged (md5 above).

## v0.20 – Gear and tyre physics
- Main gear: the split axle on bungee cords is now its own spring. It has a preload, a progressive (stiffening) bungee, a damper and a hard bump stop at 14 cm of travel. The axle is solved implicitly between bungee and tyre, so it is stable at the 1/120 s substep.
- Soft tundra tyres: a separate tyre spring and damper with a rim stop. At rest the bungee sags 4.7 cm and the tyre 4.0 cm; the tail spring sits at 5.5 cm.
- Tyre friction: lateral force from slip angle (saturating), rolling resistance and longitudinal slip, a friction circle, and a stiction spring near standstill. It no longer creeps on slopes or at idle.
- Surfaces: strip (best grip, smooth), meadow, paddock and rough ground differ in grip, rolling drag and bump size. The bumps are felt at taxi speed: eye vertical acceleration RMS is 0.23 m/s² on the strip and 0.79 on rough ground (v0.19 was 0).
- Brakes act through tyre friction. Too much brake locks the wheel and it skids. Brakes with rudder give differential braking.
- Steerable tail wheel: spring-coupled to the rudder, so it twists a little under side load. It breaks out to free castering when its tyre is near its grip limit (a brake-and-power pivot or a real ground loop), and re-locks when lined up again.
- Visual: the gear legs re-aim to the moving axle, the tyres squash flat at the bottom and bulge, the wheels spin, and the tail wheel steers and castors (one extra draw call).
- An optional wind vector (`a.wind`) is used by the tests for crosswind cases. There is no in-game wind yet.

| physics-test (node) | v0.19 | v0.20 |
|---|---|---|
| Takeoff roll, flaps 0 | 124 m, 10.0 s, 52.8 mph | 120 m, 9.8 s, 52.3 mph (first unstick 105 m) |
| Takeoff roll, flaps 15 | 96 m, 46.0 mph | 92 m, 45.4 mph |
| Cruise, full throttle | 106.0 mph | 106.0 mph |
| Hands-off, 55% power | 66.9 mph | 66.9 mph |
| Stall, clean | 42.3 mph (min 36.5) | same |
| Glide, clean | 71.8 mph, −744 fpm, L/D 8.5 | same |
| Stall, full flap | 33.4 mph (min 28.9) | same |
| Glide, full flap | 45.8 mph, −725 fpm, L/D 5.6 | same |
| Idle 5 s at rest | creeps 0.10 m | 0.00 m |
| Rest jitter | – | below 1e-8 m/s on all four surfaces |
| Full-rudder taxi turn | 10.9 m radius | 9.9 m (brake + rudder: pivots, ~1 m) |
| Brakes 1.0 from 15 m/s, stick back | – | 30 m, wheels lock 1.2 s |
| 3-point landing at 300 / 600 / 750 fpm | – | OK / OK (bungee 13 cm) / crash (hard landing) |
| Wheel landing at 200 / 500 fpm | – | 0 bounces / 1 bounce |
| Crosswind 10 kt 3-point, pilot steering | – | max 5° off heading |
| Crosswind 10 kt, hands off on the ground | – | ground loop with wing strike |

- Compromises: the bumps are physics-only (the ground mesh is not re-drawn). The first unstick is 15% shorter than v0.19's liftoff, but the sustained liftoff is within 3%. Full brakes with the stick neutral nose it over, as before. With no rudder at full power it swings left and ground-loops (it did in v0.19 too, more slowly).


## v0.19 – Cub fidelity: engine start and shutdown, opening windows, checklist, map holder
- The plane now starts cold and dark with the engine off, at first load and after a reset or crash. The start is a real procedure.
  - A labelled switch strip sits under the left half of the panel: MASTER, MAGS (OFF / R / L / BOTH), START, PRIMER, FUEL valve, MIXTURE (in = rich, out = cutoff) and CARB HEAT (in = cold, out = hot).
  - VR: reach a control and squeeze grip. Switches and knobs toggle, the mags key steps OFF > R > L > BOTH > OFF, each squeeze of the primer is one stroke, and START cranks for as long as you hold it.
  - Desktop: U fuel, O master, Y mixture, H carb heat, I mags, P primer, hold Space to crank.
  - Cranking turns the prop slowly with a starter whine and chuffing. When it catches, it fires, flares to about 1,100 rpm and settles at about 650–780 rpm, depending on how far the throttle is cracked.
  - In the tests, the checklist start (2 primes, throttle about 10%) catches after 0.9 s of cranking.
- How it fails:
  - It will not start with the fuel valve off, the mags off, the mixture at cutoff or the master off. The starter does nothing with the master off.
  - Over-priming floods it. Seven strokes would not start in 8 s of cranking. Full throttle while cranking clears it, and it caught after a further 7 s.
  - A cold engine with no prime is a hard start (8.4 s of cranking). A warm engine starts with 0–1 strokes (2.8 s with none, 0.9 s with one).
  - After about 6 s of failed cranking, a hint says why (for example "COLD: PRIME 2-3 STROKES" or "FLOODED: THROTTLE FULL + CRANK").
- How it stops:
  - The normal shutdown is mixture cutoff, which stops it in 1.5 s. Mags OFF stops it at once. With the fuel valve off it runs about 5 s on what is in the lines, then stops.
  - Master OFF does not stop it, since the magnetos run the engine.
  - Getting out with it running shuts it down.
  - Carb heat and a single mag show a small rpm drop on the tach.
- The tach, prop, engine sound and ambient ducking now follow the engine's displayed rpm.
- The panel display shows ENGINE OFF or CRANKING, and the desktop status line shows ENG RUN / CRANK / OFF.
- Laminated checklist card in a holder under the right half of the panel. Squeeze it to hold it up and read it; let go and it snaps back. Desktop: J shows and hides it.
- Opening windows:
  - Right upper door window: grab its handle and swing it out and up. Past about 70% it swings up and latches under the wing.
  - Right lower door half: folds down. Past halfway it drops fully open.
  - Left front and left rear windows slide aft on outer tracks. Grab the handle and drag; they stay where you leave them.
  - Desktop: 1 right window, 2 lower door, 3 left front, 4 left rear.
  - Wind noise rises with how far the windows are open, prop wash included.
  - Getting out still opens the door automatically.
- Map holder: a leather board with a pocket lip behind the existing wall clip.
  - It holds the same single map (shared, not a second copy). The map moves from your pack to the holder when you board, and back to the pack when you get out.
  - Pull it out, read it and let go in the cockpit, and it snaps back as before.
- Fix: in VR the landing-light switch can now be flipped while seated. The old touch check only ran on foot.
- Cost: cockpit draw calls 111 > 125, alt 142 > 156, on foot unchanged (92). About 500 more triangles. No per-frame texture uploads.
- The flight model is unchanged (same md5). Engine state only gates the existing engine-out input.

## v0.18.2 – cockpit parts mounted to the wall
- Fix: the small grey bar floating in the left window opening was the map clip. It was still in its v0.17 spot, 8 cm inside the new narrower cabin wall at sill height.
  - It now lies flat on the left wall below the windscreen-side sill, ahead of the throttle, 2 mm off the skin. The clipped map sheet lies flat on the wall under it.
  - Grabbing the map off the clip and letting go in the cockpit (it snaps back) work as before.
- The throttle quadrant slot now reaches the wall (it floated 2 cm in). The flap quadrant plate now sits 4 mm off the wall instead of 1.3 cm.
- A scan of every separate cockpit part found nothing else floating.
- Same draw calls and triangles. Flight model unchanged.

## v0.18.1 – side windows open from inside
- Fix: from the cockpit, the door windows, rear quarter windows and the side part of the windscreen were partly solid yellow, though they looked right from outside.
  - Cause: a top corner of the windscreen cut-out touched the cabin side outline. That broke how the window holes were cut into the side skin, so the inside face kept a panel across them.
  - The corner now sits 2.5 cm inside the outline, and every window opening matches its outside outline on both faces.
  - From the pilot eye, the door windows and the right door's upper pane are fully clear (81 of 81 sample points, was 46–48).
- Fix: flickering (z-fighting) along the window sills, worst on the left by the throttle.
  - The dark window frames shared faces with the side skin. They now run through the skin, stand a few mm proud on both sides and lip 4 mm into the opening, so they also look dark from inside.
  - The flap quadrant plate sat exactly on the left wall. It is now 1.3 cm off it.
  - The panel, glare shield, floor and bulkhead are 1 cm narrower so they no longer touch the walls.
- Open view from the pilot eye: ahead 41.5 → 49.2%, left 34.7 → 43.7%, left-down 25.3 → 40.0%, right 36.1 → 43.8%, right-down 27.0 → 40.1%, up 58.0 → 70.7%. All are now better than v0.17.1.
- Same draw calls (111 / 142 / 92), +4 triangles. Flight model unchanged.

## v0.18 – Cub rebuilt to real PA-18-150 dimensions
- New low-poly exterior modelled from a PA-18 three-view and published data:
  - span 10.73 m, length 6.88 m, height about 2.05 m, wing area 16.58 m² (Jane's/Wikipedia, NASM);
  - 1.6 m chord, 1.84° incidence, 0.75° dihedral (Piper rigging instructions, owner manual);
  - 1.88 m (74 in) prop (TCDS 1A2).
- Estimated from the three-view: cabin width about 0.70 m, cowl, fin, rudder and stab (about 2.9 m), strut attach points, window and door lines.
- Shape:
  - narrow slab-sided fuselage with the cabin top level with the wing, and a long rear fuselage that tapers to the tail post;
  - real cowl with cheeks, inlets, carb intake, exhaust and spinner;
  - V lift struts with jury struts; wings with rounded tip bows;
  - strut-braced stab, with an elevator cut out for the rudder; rounded fin and rudder;
  - tundra tyres on the existing gear points, and a tail spring and wheel on the physics tail point.
- Glazing: tinted windscreen, front door window, rear quarter window and skylight. The split door on the right (lower half and upper window) still opens.
- Paint: Cub yellow with the black lightning stripe, which breaks at the door.
- Display only: the exterior is drawn 4° nose-up and 0.14 m lower about the main axle. On the ground it sits at about 13° like the real one (the physics gear gives 9.3°), and the real-length tail reaches the physics tail wheel. The flight model is unchanged.
- Cockpit refit into the narrower cabin: panel, seats, stick, throttle, flap lever, map clip, landing light switch and the pilot eye point all moved together, pilot in the front seat.
  - The view is narrower than v0.17.1 because the real cowl, cabin width and skylight are smaller: open-view ahead 41.5% vs 47.3%, to the sides 25–36% vs 36–38%.
  - Opening the door still gives the full view down.
- Exterior is merged meshes: draw calls 111 / 142 / 92 (cockpit / altitude / on foot) vs 112 / 144 / 93. Triangles about the same (+10 to +130 of about 250k).

## v0.17.1 – Cub cabin windows reshaped
- Windows now match a real Super Cub: a raked windscreen, a front door window whose sloped front edge follows the windscreen post, a smaller rear quarter window, dark frames, a skylight under the wing, and dark blue-grey tinted glass instead of the pale full-height box.
- The level sill sits at about mid-fuselage (one `SILL` constant). The forward view over the cowl is unchanged. The side view starts higher than v0.17's near-floor-to-roof glass (open-view ~37% vs ~52% at the side windows); open the door for a full view down.
- Fix: creature instances now start hidden. Before, every zombie sat at the world origin (inside the parked Cub's cockpit) for the first second or so after load.
- Same draw calls or fewer (cockpit 112, was 114). Flight model unchanged.

## v0.17 – low-poly item models
- Every loose item is now a small flat-shaded model instead of a box: jerry can (X-pressed sides, triple handle, spout), .44-40 ammo box (lid, handle, latch, label), slatted food crate, medkit (handle + red crosses), raw / cooked / smoked meat (fat rim + bone), lantern (base, wire cage, glass chimney, cap, bail), torch, canteen (cover, rim, neck, cap), bandage roll, sticks, stones, cloth, wire coil, nails box, boards, charcoal, campfire kit, snare, spike trap, water filter, cleaning kit.
- Each model is one merged vertex-coloured mesh (1 draw call, shared material) that fits inside the old box size, so packing, holding, belts and throwing are unchanged. Cooking swaps the model too. All 23 models together: ~2.4k triangles.

## v0.16 – crafting + basic survival
- Materials: sticks, stones, cloth, wire, nails, boards, charcoal. They go into a stacking pouch when grabbed (no pack space). Found at home, in groves (sticks), by the river (stones) and as salvage at the POIs.
- Workbench on the cabin's south wall, with a recipe board. Field crafting from the watch anywhere (simple recipes only).
- Recipes: bandage, medkit (splint), campfire kit, snare, spike trap, water filter, smoking rack (once, at the fire pit), smoked meat, lamp oil, rifle cleaning kit.
- Campfires (up to 3, burn 15 min, leave charcoal; cook and boil like the fire pit). Snares catch game (raw meat) after 3–6 min. Spike traps kill zombies that walk onto them (3 uses).
- Food spoils: raw ~2 game days, cooked ~3, smoked ~10. Spoiled food turns grey-green and makes you sick.
- Stamina: sprinting and jumping drain it (white bar on the watch). Run dry = winded until it recovers; recovers slower when hungry, thirsty or sick.
- Lantern needs lamp oil (10 game hours per fill). The rifle fouls: after ~60 shots it can misfire until cleaned. A water filter makes river water safe as you fill.
- Cost: about +5 draw calls. Crafting materials are hidden beyond 60 m.

## v0.15 – forests + new places
- 55 deciduous groves (840 trees) and 2,400 more conifers with feathered forest edges, kept clear of strips, roads, farms and lakes.
- 7 new places, each with loot and zombies: fire lookout, gas station, plane wreck, hunting cabin by the NW lake, ranch with corrals, church, and a backcountry lodge with its own grass strip 2.4 km north of home. All shown on the paper map.
- All new buildings are one merged mesh (1 draw call). Loose loot is hidden beyond 400 m. 85 zombies in total.

## v0.14 – rivers + water survival
- A river and creeks across the valley, plus lakes. Thirst bar: empties in ~15 min, then you lose health.
- Canteen on the right hip: drink, fill at the river or lake (raw water may make you sick), boil at the fire pit pot. The rain barrel at the cabin gives clean water and refills slowly.

## v0.13 – day / night with a dusk deadline
- Day 06:00–19:00 lasts ~30 min real time; night lasts ~12 min. Sky, sun, stars and moon change with it.
- Watch on the left wrist (amber = sunset soon). Lantern at the cabin, torch on the belt, aircraft landing light and panel glow.
- After dark zombies are faster and bolder and respawn at random. Sleep through the night from the cabin door (costs food).

## v0.12 – quick fixes
- Natural gunshot without the odd echo. Subtle ambient wind and birds. Low-poly instanced clouds (1 draw call).

## v0.11 – Cub + rifle proportions from the reference photos
- Super Cub: 1° wing dihedral, short blunt cowling, shorter, boxier rear fuselage with the belly rising to the tail, tall swept fin, 3.2 m stabiliser low on the tail cone, flaps and ailerons following the dihedral, struts and jury struts re-aimed, ~35" × 17" tundra tyres.
- Rifle (lever-action, .44-40): round 20" barrel over a full-length magazine tube joined by a muzzle band, short deep forend with a barrel band, tall boxy receiver, big loop lever, straight-grip stock with a pronounced drop and a crescent buttplate. Sights and handling unchanged; gun tests matched.
