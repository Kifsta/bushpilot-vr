# Common loon

*Gavia immer* · body type **waterfowl**

Adult breeding (summer) plumage.

## Size and proportions (canonical display specimen)

These numbers are frozen in `wildlife/species-spec.json`. The Blender model and the reference silhouette both use them.

- **Length (sheet):** 0.8 m
- **Wingspan (sheet):** 1.2 m
- **Wingbeat:** 3.0 Hz. Field descriptions of loon flight put the flap rate around 3 beats per second (sources vary from about 2.8 to 4). Not taken from a Pennycuick table. Flight is a low, direct line with shallow beats and feet trailing past the tail.
- **Mass (sheet):** 4.2 kg
- **Model triangles:** 976 close / 48 LOD
- **GLB:** `wildlife/glb/common_loon.glb` (127360 bytes)

### Part breakdown (metres)

- **bill:** 0.09 m
- **head:** 0.09 m
- **neck:** 0.14 m
- **body:** 0.44 m
- **tail:** 0.04 m
- **bodyDepth:** 0.15 m
- **bodyWidth:** 0.16 m
- **headWidth:** 0.08 m
- **billDepth:** 0.028 m
- **legSetback:** 0.85 m
- **humerus:** 0.18 m
- **ulna:** 0.2 m
- **hand:** 0.16 m

### Model vs sheet

- **lengthY:** target 0.8, model 0.7915 (rel. error -1.1%)
- **wingspanX:** target 1.2, model 1.1813 (rel. error -1.6%)

The moose height error on `heightZ_includesAntlers` is expected: the bounding-box height includes the antlers, which sit above the 2.00 m shoulder. Nose-to-rump is the length check for that species.

## Field marks

Colours used on the model (flat, sRGB): head `#0C1410`, bill `#1A1A1C`, bodyBlack `#121212`, bodyWhite `#F4F2EA`, necklace `#F4F2EA`, eyeIris `#C41E1E`, eyePupil `#2A0808`, foot `#1A1A1C`.

## Habitat

Quiet, deep northern lakes in summer; coasts, large rivers and open water in migration and winter. Nests within a few metres of the shore.

## Activity

Diurnal diver. Spends most of the day on the water; unwieldy on land because the legs sit far back. Iconic wail, yodel, tremolo and hoot.

## Animation cycles

swim, dive, flap, glide

## Sources

- USFWS species page, Gavia immer: length 66–91 cm, weight 2.5–6.1 kg, wingspan 104–131 cm; breeding plumage a black head and bill, black-and-white spotted back and a white breast.
- NPS Glacier National Park species note: red eyes, iridescent black head and neck, white necklace and chinstrap, black-and-white checkering on the back.
- NPS Isle Royale: about 30 in long, 8–12 lb, wingspan 'up to 60 in' (152 cm). The display wingspan follows the tighter USFWS / Cornell range (104–131 cm), mid-picked at 120 cm; the Isle Royale upper figure is noted as a discrepancy.

No copyrighted photographs were used to build the model or the silhouette. The silhouette in the lab and in the QA grid is constructed from the measurements above.
