# Bald eagle references

All photographs below are **public domain** U.S. federal works (USFWS, BLM, NPS/NARA, NASA/KSC) as recorded on Wikimedia Commons. They may be committed. Medium-resolution copies (max 2000 px) live in `photos/`. Full-resolution working copies and rejected previews live outside the repo at `/workspace/bp-wild-notes/refs/eagle/`.

No CC-BY / CC-BY-SA photographs were committed. Outlines in `outlines/` are construction drawings derived from these photos plus the canonical display measurements in `wildlife/species-spec.json` (length 0.90 m, wingspan 2.20 m; USFWS / Federal Register 75 FR 8601 citing Buehler 2000: length 71–96 cm, wingspan 168–244 cm).

## Photographs (public domain)

| File | View used for | Commons file | Author / source | Licence |
|---|---|---|---|---|
| `photos/perch_threequarter_fws.jpg` | Perched 3/4, head and hooked bill | [Bald eagle FWS.jpg](https://commons.wikimedia.org/wiki/File:Bald_eagle_FWS.jpg) | U.S. Fish and Wildlife Service | Public domain |
| `photos/perch_side_sky.jpg` | Perched side/3/4, folded-wing silhouette | [Bald eagle (53625560324).jpg](https://commons.wikimedia.org/wiki/File:Bald_eagle_(53625560324).jpg) | USFWS | Public domain |
| `photos/perch_front.jpg` | Perched front, bill and feet | [Bald eagle (5585350604).jpg](https://commons.wikimedia.org/wiki/File:Bald_eagle_(5585350604).jpg) | USFWS | Public domain |
| `photos/perch_on_post.jpg` | Perched 3/4 on a snag | [Bald Eagle On Post (12367953005).jpg](https://commons.wikimedia.org/wiki/File:Bald_Eagle_On_Post_(12367953005).jpg) | USFWS | Public domain |
| `photos/soar_spread.jpg` | Wings-spread underside / planform, fingered primaries | [Bald Eagle in Flight (da350620-041e-44f3-afc4-d71f3b586e4f).jpg](https://commons.wikimedia.org/wiki/File:Bald_Eagle_in_Flight_(da350620-041e-44f3-afc4-d71f3b586e4f).jpg) | Robbie Hannawacker (public domain on Commons) | Public domain |
| `photos/flight_threequarter.jpg` | Soaring 3/4, body and tail | [Bald Eagle in Flight (42500728024).jpg](https://commons.wikimedia.org/wiki/File:Bald_Eagle_in_Flight_(42500728024).jpg) | USFWS / Flickr | Public domain |
| `photos/flight_underside_tail.jpg` | Tail fan, hooked bill, primaries | [Bald Eagle Flying (14895923436).jpg](https://commons.wikimedia.org/wiki/File:Bald_Eagle_Flying_(14895923436).jpg) | Bureau of Land Management | Public domain |
| `photos/flight_ksc.jpg` | Soaring 3/4 underside | [Haliaeetus leucocephalus in flight over KSC.jpg](https://commons.wikimedia.org/wiki/File:Haliaeetus_leucocephalus_in_flight_over_KSC.jpg) | NASA / Kennedy Space Center | Public domain |

## Construction outlines

`outlines/outlines.json` and the matching PNG silhouettes are **ortho construction drawings** in metres, not raw photo traces:

- `top_soar` — symmetric soaring planform, span 2.20 m, length 0.90 m. Wing planform and primary slots interpreted from `soar_spread.jpg` (the photo is slightly banked and foreshortened; left/right were averaged and the axis was straightened).
- `side_perch` — true sagittal perched profile, feet on z = 0, fitted to the body, hood, hook and folded wing of `perch_side_sky.jpg` and `perch_threequarter_fws.jpg`.
- `side_soar` — true sagittal soaring profile (wings edge-on). Used to fit the skin spine. This is not the same as a left-to-right flight photo.
- `front_perch` — perched front, from `perch_front.jpg`.

IoU in the QA grid is measured against `top_soar` and `side_perch`.
