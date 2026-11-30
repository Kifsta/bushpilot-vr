# Moose

*Alces alces gigas* · body type **cervid**

Mature Alaska bull, typical not record. Palmate antlers in hard horn (velvet already shed).

## Size and proportions (canonical display specimen)

These numbers are frozen in `wildlife/species-spec.json`. The Blender model and the reference silhouette both use them.

- **Length (sheet):** 2.74 m
- **Shoulder height (sheet):** 2.0 m
- **Nose-to-rump (sheet):** 2.74 m
- **Antler spread (sheet):** 1.65 m
- **Gait cycles:** walk 1.0 Hz, trot 1.6 Hz, run 2.2 Hz
- **Mass (sheet):** 600 kg
- **Model triangles:** 1280 close / 84 LOD
- **GLB:** `wildlife/glb/moose.glb` (160260 bytes)

### Part breakdown (metres)

- **head:** 0.7 m
- **neck:** 0.35 m
- **body:** 1.69 m
- **chestDepth:** 0.9 m
- **bellyClearance:** 1.1 m
- **bodyWidth:** 0.7 m
- **ear:** 0.25 m
- **bell:** 0.28 m
- **antlerPalmHeight:** 0.8 m
- **snout:** 0.42 m

### Model vs sheet

- **heightZ_includesAntlers:** target 2.0, model 2.6523 (rel. error +32.6%)
- **noseToRumpY:** target 2.74, model 2.6964 (rel. error -1.6%)

The moose height error on `heightZ_includesAntlers` is expected: the bounding-box height includes the antlers, which sit above the 2.00 m shoulder. Nose-to-rump is the length check for that species.

## Field marks

Colours used on the model (flat, sRGB): body `#3A2416`, hump `#2E1C10`, leg `#8A7358`, ear `#4A3020`, snout `#2A2018`, bell `#4A3020`, antler `#8B6B3D`, hoof `#1C1410`, eyeIris `#3A2A18`, eyePupil `#0A0806`.

## Habitat

Boreal forest and wetlands. In summer, open vegetated areas along streams and lakes (willows, sedges, pondweed). In winter, forest cover and browse, including tree cambium.

## Activity

Feeds day and dusk. Rut in September and early October; calves born May–June. Often solitary, or a cow with calf or twins. Browses rather than grazes grass, but will dunk the head to take pondweed.

## Animation cycles

stand, walk, trot, run, graze, alert

## Sources

- NPS Kenai Fjords, Alces alces gigas: the Alaska moose is the largest subspecies. An adult male stands six to seven feet tall at the shoulder, is nine feet long from head to rump, and can weigh as much as 1,600 lb (females up to 1,300 lb). Long legs, a huge muscular hump just beyond the head, big ears, and no tail. A dewlap (bell) hangs from the snout/throat and is used to release scent during the rut. Antlers can reach up to seven feet across and about 70 lb; grown April–autumn, shed November–January.
- Display specimen: shoulder height 2.00 m (mid 6–7 ft), nose-to-rump 2.74 m (9 ft, reading 'head to rump' as including the head), antler spread 1.65 m (a typical mature bull, well under the 7 ft record), mass 600 kg (a mid-large bull, not the 1,600 lb cap).

No copyrighted photographs were used to build the model or the silhouette. The silhouette in the lab and in the QA grid is constructed from the measurements above.
