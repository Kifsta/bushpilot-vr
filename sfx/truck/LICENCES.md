# Truck sounds (sfx/truck/)

All files in this folder are **CC0 1.0** (public domain dedication). No attribution is required; the authors are credited anyway, same as `sfx/CREDITS.md`.

Freesound often requires a login for the original WAV/FLAC. These clips were recut from the official 128 kb/s HQ MP3 previews (`cdn.freesound.org/previews/…-hq.mp3`), then trimmed, made mono, loudness-normalised to about −18 dBFS RMS with a −1 dBFS peak limit, loop-crossfaded where needed (about 30 ms), and encoded as Ogg Opus (48 kHz mono, 48 kb/s). Every file was checked as audio (magic bytes + ffprobe) and never executed.

CLASSIC (Settings > AUDIO), `?nosfx` and `?safe` keep the existing procedural truck synth. A missing or failed sample falls back to that layer only.

Handbrake and indicator files are included for a later hook. The game has no handbrake control (Park is gear 0) and the turn-signal stalk is visual only, so they are not wired.

| file | role | source | author | page | notes |
|---|---|---|---|---|---|
| `start.ogg` | starter one-shot (1.40 s grind into catch) | 2019_08_31 pickup sequence, 6.48–7.88 s of the recording (preview `pv_start_gerent`) | Gerent | https://freesound.org/people/Gerent/sounds/558393/ | Same take as the idle loop. The game crank is 0.8 s; leftover is faded out when the engine catches. |
| `idle.ogg` | pitched idle / running loop | same recording, 20.52–22.80 s, 30 ms loop crossfade | Gerent | same | Firing peak ~82 Hz (≈1226 RPM if treated as a V8). `playbackRate` is `clamp(rpm / 1226, 0.75, 1.55)`. |
| `key.ogg` | ignition key turn | Car Keys Ignition, 7.30–8.05 s | leonelmail | https://freesound.org/people/leonelmail/sounds/330636/ | Replaces the generic click on key on / off. |
| `door_open.ogg` | door open | Peugeot Bipper door, 0.05–0.65 s | Nox_Sound | https://freesound.org/people/Nox_Sound/sounds/558146/ | Utility-van door, closer to a pickup than the wooden hangar door. |
| `door_close.ogg` | door close / slam | same file, 3.65–4.25 s | Nox_Sound | same | Played when a door finishes closing (the old `clunk` hook). |
| `horn.ogg` | horn stab | pickup horn, 6.45–6.95 s | kyles | https://freesound.org/people/kyles/sounds/450820/ | Short honk on press. |
| `horn_loop.ogg` | horn hold loop | same honk, 6.63–7.35 s sustain, 30 ms crossfade | kyles | same | Fades in if the horn stays down past ~0.28 s. |
| `gravel.ogg` | dirt / gravel tyre loop | gravel road, 0.33–6.89 s, 30 ms crossfade | seth-m | https://freesound.org/people/seth-m/sounds/341069/ | Layered when `surf !== 0` (strip or dirt). The synth rumble still covers sealed road. |
| `handbrake_on.ogg` / `handbrake_off.ogg` | unwired | Handbrake Engage, Disengage | microman502 | https://freesound.org/people/microman502/sounds/818295/ | No handbrake hook in the game. |
| `indicator_on.ogg` / `indicator_loop.ogg` / `indicator_off.ogg` | unwired | Indicator On, Blink, Off | microman502 | https://freesound.org/people/microman502/sounds/818296/ | The stalk is visual only. |

Full CC0 1.0 legal text: `sfx/LICENSES`.
