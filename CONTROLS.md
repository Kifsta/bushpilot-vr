# Bush Pilot VR – controls (v0.53, bush delivery + bush sites + hunting)

v0.45 is just the Super Cub, the valley and the paper map. There is no wind, weather, survival, combat, loot or story. The full game (v0.44) is tag `v0.44-full` and branch `full-game`.

A new game starts **on foot beside the Cub** at the cabin strip. Climb in (Y / F), start her off the checklist (the clipboard's last page, CHECK) and fly.

v0.50 turns it into a **bush delivery** game: take a job off a strip's job board, carry the cargo to the Cub, strap it down, fly it out and set it down on the destination's yellow pad to get paid. See **Delivery jobs** below.

## Clipboard tabs, the RFM and the compass (v1.31.36 / v1.31.39)
- **Compass (v1.31.36):** the watch's resting face is a compass. The card turns under a fixed amber mark at the top (N orange, then E S W, a tick every 10°), the three-digit heading is in the middle and the time is small beneath. It shows the Cub's nose heading in the plane and the way you face on foot. The awake card (time, cash, status) now sits above the dial, so the compass stays in view.
- **Clipboard tabs (v1.31.39):** two rows. Top row: OBJECTIVES, JOBS, LOG (story games), CHECK, RFM, NOTE (story games). Second row: W&B, CUB, PERF. Every tab is a tap target: touch it with a fingertip of the free hand, or point the free hand's orange dot at it and pull the trigger. The old way still works: the trigger of the hand holding the clipboard (or `,` and `.` on desktop) turns to the next page, and on the RFM tab it turns the manual's pages first. Default tab is JOBS.
  - **OBJECTIVES** shows the current objective (the tutorial's line when it sets one, else the story goal page, else FREE FLIGHT). **NOTE** is an empty slot for now: the bank's letter lives on the cabin desk.
  - A tab can pulse amber when something wants you to open it (the tutorial sets that).
  - **Held / stowed clipboard (v1.31.49):** its home is 7 cm further up your left thigh (toward the hip, along the paper), easier to reach. v1.31.52: moved back down so the board's top edge sits at your left knee. The yellow grab ring and its CLIPBOARD tag now sit at the paper's bottom-left corner (grab radius 13 cm round that corner), not the middle. The in-hand Pose Lab hold is unchanged.
- **RFM tab (v1.31.39):** the Cub's quick flight manual. The first page is the chapter list; tap a chapter to jump to it. Chapters: 1 CONTROLS, 2 START, 3 TAKE-OFF, 4 CLIMB + CRUISE, 5 APPROACH, 6 LANDING, 7 EMERGENCIES. Each has a line drawing, a short numbered list, and PREV / INDEX / NEXT buttons. **The thumbsticks are YAW (rudder):** either thumbstick left / right (the one pushed further wins) swings the nose and steers the tail wheel; they never pitch or roll. Pitch and roll are your hand on the stick (grip), power is your hand on the throttle knob, brakes are the trigger of the free hand, flaps and trim are on the roof.
- **Pointer on the world's poke menus (v1.31.39):** the job boards, the shop catalogs' pages, the hangar catalog's service and parts pages, the red emergency signs, Walt's story board and the held clipboard also take the UI pointer: aim the free hand's fingertip at one and the orange dot + target ring appear, the hand points, and the trigger presses with the same latch and press lock as the watch menu. Poking with a fingertip still works exactly as before. (The shop counter's loose items are still fingertip only.)

- **Pete's job-board call (v1.31.79):** after the torch and knife from Dad's box are holstered, the cabin radio rings. Pick up the mic (grip / E) — Pete points you at the job board and the bank letter. Then walk to the hangar board and pick a job.
- **Dad's box (v1.31.77):** it waits on Irma's table before you arrive. VR: grip it with your hand, carry it, let go over the Cub's rear seat (or the cabin bench / truck) to load it; elsewhere it drops and can be grabbed again. Desktop: E.
- **Fox trail (v1.31.76):** walk through each glow on the trail to the rocks to move it on; the fox runs off after the shot.
- **Fox's wood (v1.31.75):** the spruce wood east of Dry Fork is always there, in every game.
- **Crouch toggle (v1.31.74):** VR on foot, click the right stick to crouch / stand (unless the rifle is in your right hand: then the click adjusts its grip angle).
- **Dry Fork landing (v1.31.73):** the tutorial brings you in from the south, heading north: fly round to the glowing gate south of the strip.
- **Tutorial circuit (v1.31.72):** on downwind, look at (VR: point at) the ringed flap lever; Pete then explains the airspeed indicator's arcs and the red Vne line.
- **Tutorial RFM (v1.31.71):** before the park brake comes off in the tutorial, show the clipboard's RFM tab at TAKE-OFF for 2 s (N, then , and . on desktop).
- **Cabin radio (v1.31.70):** when it rings in the tutorial, pick up its hand mic (grip, VR) or press E (desktop): Pete answers at once.
- **COM radio power (v1.31.69):** the toggle left of the radio display: UP = ON (green lamp), DOWN = OFF. Grip it (pinch) or poke it in VR; Shift+C on desktop.
- **Foveation (v1.31.68):** MENU, Graphics, Foveation now takes effect on Quest (classic XR layer). Add `?xrlayers` to the URL to use the WebXR layers path instead.
- **Cockpit guard (v1.31.67):** if a cockpit knob ever stops being drawn, it is put back and the cause is written to the console and the boot log (bp_bootlog, guard).
- **Tutorial shutdown (v1.31.66):** after you stop at Dry Fork, the hover ring walks you through the SHUTDOWN card: park brake SET (`\`), throttle idle, mixture CUT-OFF (Y), mags OFF (I), master OFF (O), fuel valve OFF (U). The panel line shows the VOLTS as you go.
- **Engine / shutdown (v1.31.65):** getting out leaves the engine running and sets the park brake. To stop her, sit in the seat: throttle idle, mixture out (Y), mags off (I), master off (O, or the battery drains: watch the VOLTS), fuel off (U). MENU, Audio: Engine volume, OFF to 200 %.
- **Tutorial flight (v1.31.64):** after take-off, fly one circuit of Home at 300 ft on the east side. Follow the glows: crosswind, downwind, base, then a touch-and-go on the Home strip. Then turn east for Dry Fork. Pete talks you round and down.
- **COM radio power (v1.31.63):** the fitted COM radio's left knob turns it on and off (VR: poke it; desktop: Shift+C). The radio needs the master on as well. Tutorial engine start: follow the orange ring to each control. After the engine starts: radio on, a radio check to Pete (key the mic: VR trigger on the hand mic, desktop hold '), then the park brake off (\\) last.
- **Tutorial chapter E cowl (v1.31.62):** point at the dented cowl until the circle closes (yellow to red), then pick up the hangar book and press FIX (VR: poke or point + trigger; desktop: E, then 3).
- **Tutorial chapter D / radio (v1.31.61):** finish the Field Guide by closing it and putting it on your right hip (VR: let go at the hip; desktop L). The cabin radio is the hand mic set on the desk. The Cub's COM radio is on the hangar bench.
- **Tutorial chapter K (v1.31.60):** spot the eagle with the binoculars (VR: raise them; desktop V) and the fox by pointing. Follow the trail through the spruce to the rocks, then put a shot in the dirt beside the fox to scare it off (not at it).
- **Tutorial panels (v1.31.59):** the goal / hint panel sits at the top of your view and moves with your head. Confirm OK with the UI pointer + trigger (VR), or Enter / a click (desktop). Irma's replies: the orange pointer dot + trigger.
- **Rain cloud (v1.31.58):** the cockpit stays fully drawn when you fly in or beside cloud in rain (no controls to learn).
- **Tutorial chapter G (v1.31.57):** take the cabin radio from the bookcase, carry it to the Cub and bolt it in (the existing parts flow).
- **Tutorial chapter E (v1.31.56):** the walkaround finds a damaged cowl; fix it with the hangar catalog's REPAIR row (free in the tutorial).
- **Tutorial chapter M (v1.31.55):** Dad's box waits on Irma's table; carry it to the Cub's back seat (or the truck), then strap it in with the rear seat belt (VR: grab the buckle; desktop `/`), fly home and carry it to the cabin bench.
- **Tutorial chapter I (v1.31.54):** after take-off a glow marks circuit height ahead; nearing Dry Fork Pete calls reduce speed, flaps down (desktop `]`), line up with the runway, with glows for the centreline gate, the runway end and the touchdown spot.
- **Tutorial chapter K (v1.31.53):** the eagle and the fox are spotted by pointing only (binoculars don't log them during the tutorial); a glow marks the sneak spot and, with the rifle out, the fox's shoulder; B on the rifle hand loads one round and works the lever.

## Field Guide book (v1.31.49 quality pass)
The Field Guide rides in its holder on your right hip (v1.31.52; grip it there to take it out; VR: trigger turns pages, or tap a tab; desktop: L opens it, `,` `.` turn). Since v1.31.49 it is a whole-game manual: 12 chapter tabs on the page edges, 24 guide pages, then the 22-species field log. Every page has a line drawing in the RFM's ink-and-Cub-yellow style and a short task-first text, checked against the code.
- **Contents (page 1):** every row is a tap target: touch it with a fingertip, or point at it and pull the trigger (the UI pointer). The tabs on the page edges jump to a chapter the same way.
- **Chapters / pages:** HANDS 2-4 (your hands on foot with BOTH thumbsticks: left walks, right turns; point and poke; comfort), FLY 5-7 (thumbstick = yaw, either stick; take-off, approach and landing), CHECK 8 (start / shutdown), FUEL 9-10 (weight and balance; the red drums and refuelling), JOBS 11-13 (job board, loading and strapping the Cub, special cargo), TRUCK 14 (Walt's pickup: left stick steer, right stick / trigger gas and brake), MONEY 15-16 (the note, shops and catalogs), SPOT 17-18 (point to spot; binoculars), HUNT 19-20 (rifle; deer and the knife), FISH 21-22 (rod and cast; tackle and catch), SURVIVE 23-24 (food, water, rest; pack, flare, weather), WILD 25-46 (the species).
- **The thumbsticks are the rudder in the Cub (YAW)**, drawn on a controller diagram on the FLY pages with the Cub top view and rudder arcs; on foot the left stick walks and the right stick turns; in the truck the left stick steers.
- The flying detail stays in the clipboard's RFM tab; the Field Guide summarises it and points there.
- Nothing new is saved: the saved page number (`pg`) is the same key; an old saved spread just clamps to the new, longer book.

## Weather (v0.75)
- **v0.79 rain fronts:** two lines of rain shafts, each under a dark cloud base, drift slowly across the map with the clouds (from the west-northwest, 5–9 m/s). From a distance you see grey curtains of rain hanging under them. Fly or stand under one and it rains: streaks, rain sound, a greyer sky and visibility down to about 4 km. Fly out of it and it clears. Above the cloud base (about 760 m) it's dry. There is still no wind: the rain moves, the air doesn't push the Cub. The clipboard METAR shows VCSH when a front is within about 9 km of home and -SHRA when one is over it. The fronts are saved, are off with Weather OFF, and don't show with a forced `?wx=` (use `?front=x,z` to put a shaft somewhere).
- The weather changes slowly by itself: **clear** (most of the time), **haze**, **light overcast**, **low cloud + mist** in the valleys, **light rain**, and at dawn (EARLY time of day) the odd **fog bank**. A change takes 4-6 minutes and a state lasts 8-25 minutes.
- It only changes what you see and hear: how far you see (strips are harder to pick out, but you always see 2 km+), the sky and light, a lower cloud deck, mist patches lying in valleys (never on a strip), rain streaks round you and a rain hiss. **No wind, and the flight model is untouched.**
- v1.14.0: **overcast nights are very dark.** The cloud cover hides the stars and the moon, cuts the moonlight and the sky light, and the sky goes near black. **Thunderstorms**, with lightning flashes and thunder that arrives later the further off the strike is, can now build out of any weather (not only overcast or rain), day or night.
- The weather is saved with the game. Turn the effects off in Settings > GRAPHICS > **Weather**.

## The strips (v0.76)
- The bush strips look like bush strips: patchy mown grass or dirt, worn wandering wheel ruts and bare spots, ragged edges with tall grass, rocks and stumps on the rough side (driftwood on the river bars and shores), white half-buried tyres down the edges, orange cones at the corners, a pair of oil drums at one end, and a limp windsock where a site had none. The home strip stays tidier: short grass, a few rocks, cones.
- It is all decoration beside the strip, never on it or on the approach, and you can't hit it: the ground you roll on is exactly what it was. The mowing bands and tyre tracks that help you judge height on short final are still there.

## Flying
| | VR (Quest) | Desktop |
|---|---|---|
| Stick (pitch / roll) | Put either hand on the stick and squeeze (v0.61: left or right; the other hand can't take it while one holds it) (the glove locks on it), move your hand: the stick pivots under it, to round-cornered stops (a bump at the stop). Let go and it stays where you left it (v0.49.1; Settings: STICK ON RELEASE = CENTRES makes it spring back to centre) | W / S pitch, A / D roll (click to mouse-look) |
| Rudder | Left stick left / right (v0.61: or the right stick, if you push it further, for flying with the stick in your left hand) | Q / E |
| Throttle | Either hand on the throttle knob (left wall, on the quadrant bar aft of the map holder), squeeze, push / pull (a very light tick every 10 %, just over the engine rumble (v1.11.2); firm stop at idle and full) | Shift / Ctrl (or = / -) |
| Flaps (0-15-30-50) | v0.42: the handle is on the cabin ROOF, above your head to the left. Reach up, grab the black T-grip (either hand) and pull it DOWN through the notches; push it up to retract (clunk + buzz per notch) | [ and ] |
| Elevator trim | v0.42: the crank on the roof console, right of the flap handle. Grab its knob and wind it: anticlockwise (as you look at it) = nose up, clockwise = nose down, 3 turns end to end, 8 clicks a turn. The white pointer beside it shows where it is | PageDown nose up, PageUp nose down (hold) |
| Brakes | Left trigger (v0.61: the right trigger when your left hand is on the stick) | B |
| Get out (stopped, idle) | Y | F |
| Landing light | Grip the toggle under the panel (the yellow ring on it) to flick it up / down | L |
| Amphib wheels up / down (v0.90, floats only) | Grip the blue-knobbed toggle right of the landing light | ; |
| Reset / recentre | v1.11.6: MENU > RESUME > RESTART FLIGHT (press twice) = back to the home strip, cold and dark (keeps your fuel and cash; below 5 gal it tops up to 5 gal, paid at the home drum price); B no longer restarts. A / X = recentre | R twice within 4 s, Home recentre |

## Sound (v0.83)
- The engine has a prop thrum, sounds duller with the windows shut, pops when you chop the throttle at high rpm and ticks as it cools after shutdown. Under a rain front the rain drums on the fabric (louder at speed, duller with the windows shut). Cargo sounds like what it is (wood, metal, sacks, card, cases) and what it weighs, and the straps make a buckle sound. In the three towns you hear a murmur and people at work. The volumes are under MENU > AUDIO, as before.

## Pose Lab holds (v0.87.1, v0.87.2)

Nine holds now come from Neil's Pose Lab codes, each mirrored for the other hand. What you do with each is unchanged; only how the glove sits on it changes.
- **Rifle round:** pinched in the curled fingers, the tip ahead. Load through the gate as before.
- **Rifle forend:** the support hand sits 33 cm down the bore (about 6 cm further toward the muzzle than v0.87), still on the wood.
- **Binoculars (v1.18.0: bought at the Dry Fork hardware, $45; v1.22.0: off the rack with a price tag, paid at the bell):** same place as before (eyepieces on the thumb side), new fingers. Raise them to your eyes for the view as before.
- **Map (v1.16.2):** one hand holds a lower corner; the free part of the sheet sags and flops a little (it flattens when you put it back). With both hands the sheet sits between them and is stretched flatter.
- **Checklist (v1.31.31):** the laminated card that hung under the right of the panel, next to the hand mic, is gone. The same checklist is the clipboard's **CHECK** tab (v1.31.39: tabs are named, not numbered; see the clipboard section below); the clipboard's hold is unchanged.
- **Logbooks, the photo, Gordon's letter (v1.16.3):** they flex gently in your hand. Bring one within 13 cm of where it lives and a yellow ghost shows; let go and it snaps home.
- **Hand mic:** in your fist, the cord on it. It doesn't transmit anything yet.
- **Park brake:** Neil's fist on the T-handle, with the thumb on the bar (v0.88.3). It stays on it through the whole pull.
- **Fuel nozzle:** in your hand where the lab puts it; the hose stays on and the trigger refuels at a wing cap.
- **Clipboard (v0.87.2):** pinched at its lower outer corner in Neil's hold. To read it, raise the controller about 80–90° and the page faces you. The trigger turns the pages as before.
- **Map in both hands (v0.87.2, flex in v1.16.2):** the sheet sits between your two pinches, level and facing you, and is stretched flatter than a one-hand hold.

## Hand mic (v0.82)
- A push-to-talk handset hangs on a clip under the right end of the panel, on a coiled cord to the radio (v1.13.0: the cord plugs into a jack on a small bracket under the dash, not in mid-air). Grab it with either hand (grip) and the cord stretches after it. Let go and it snaps back onto the clip. The cord swings with the Cub in turns, bumps and turbulence. It doesn't transmit anything yet.

## Engine start / shutdown (v0.19: the plane starts cold and dark)
| | VR (Quest) | Desktop |
|---|---|---|
| Fuel valve ON / OFF | Grab the red pointer handle (switch strip under the left of the panel) and roll your wrist a quarter turn. It clicks into each detent and bumps at the stop. ON feeds both wing tanks | U |
| Master ON / OFF | Grip the red rocker to flip it (v0.84: no fingertip push) | O |
| Mixture RICH (in) / CUTOFF (out) | Grab the red knob and pull it out / push it in | Y |
| Carb heat COLD (in) / HOT (out) | Grab the black knob and pull it out / push it in. v1.11.8: use HOT to clear carb ice (see below), then push it back in | H |
| Voltmeter + battery (v1.11.8) | The small VOLTS gauge between the tach and the oil gauge reads the bus with the master ON: about 12.5 V on the battery, 14.2 V once the alternator charges (above about 1000 rpm). A low battery cranks slowly; below about 7.8 V while cranking the starter only clicks. Parked by the hangar or a fuel pump with the engine off, ground power charges it. Master OFF when you leave the Cub | same (O = master) |
| OAT gauge (v1.11.8) | The outside-air thermometer on the panel, in °C (it takes about 12 s to settle) | same |
| Primer | v0.44: it is locked in. Grab the chrome T-handle and twist it a quarter turn to unlock it, then pull it all the way out and push it back in (one shot per stroke). Push it home and twist it back to lock it. v0.46.1: the twist has to be deliberate (past about 30° and held for a moment), and while you're pumping it ignores how your wrist rolls. It only locks again once it's fully home and you twist it back the way it came | P (one stroke) |
| Mags OFF > R > L > BOTH > START | Grab the key and twist clockwise / back (click + buzz per position). v0.44: keep twisting past BOTH, against the spring, to START, and the engine cranks while you hold it. Let go and it springs back to BOTH | I (Space to crank) |
| Starter | Squeeze and hold the grip on the red START button (the glove points its index finger at it), or turn the key to START | Hold Space |
| Checklist (v1.31.31) | The clipboard's CHECK tab: take the clipboard off your left thigh, trigger to page on (it wraps round) | J holds the clipboard up on CHECK, J again puts it away |

Start: fuel ON, master ON, mixture RICH, carb heat COLD, prime 2–3 strokes (cold) or 0–1 (warm), throttle cracked (~10%), mags BOTH, hold the starter until it runs (~700 rpm).
Flooded? Throttle full and crank, then pull the throttle back when it fires.

**Papers stay put (v1.11.9):** let go of the kneeboard or the map anywhere in or near the cockpit and it stays there (it rides with the Cub). A small yellow ring marks its home spot; hold it within 13 cm and a yellow ghost of the paper shows its exact stowed pose; let go and it snaps there (v1.16.1). Let go well outside the cockpit: the old behaviour (the kneeboard home, the map clipped in / dropped). **Heavy cargo (v1.11.9):** heavy pieces come up off the ground slowly and lag your hand more; the controller thumps on pickup (Item weight OFF in GRAPHICS: the old feel).

**Carb ice (v1.11.8):** in cool, damp air (about −4 to 18 °C on the OAT, in rain, mist or cloud) ice can build in the carburettor, fastest at low power. The rpm drops, the engine runs rough and pops, and the wrist says ENGINE RUNNING ROUGH ... CARB ICE? Pull carb heat to HOT (knob out / H): the ice clears in about 22 s. Push it back in (COLD) for full power. The landing light and the panel lights need the master ON and a live battery (v1.11.8).
Shutdown: throttle idle, mixture CUTOFF (it stops), mags OFF, master OFF, fuel OFF.

v0.23 hands (VTOL VR style, no laser): your hands are gloves. Squeeze with the trigger off = point the index finger; trigger curls it; thumb off the buttons lifts the thumb. A yellow ring shows what your hand will work. Squeezing a control and letting go without moving it still does the old one-step toggle. Quest hand tracking (no controllers) shows tracked gloves and pokes switches with your index tip.

v0.49 flying gloves: the hands are now low-poly pilot gloves (fabric back, leather palm and fingertips, a short gauntlet with a velcro strap tab). They grab, point, poke and relax exactly as before. Change the colour with Settings > **Gloves**.

**v0.84 grip only (Neil):** cockpit controls no longer work by touch. A fingertip pushing the MASTER rocker, flicking the landing light or pressing START (and poking the COM radio) does nothing now. Put your hand on a control so the yellow ring shows, then squeeze **grip** (either hand) to work it: switches, knobs, the mag key, primer, fuel valve, mixture, carb heat, panel light, START (hold), landing light, parking brake, flaps, trim, stick, throttle, windows and door, the clipboard, the hand mic and the COM radio. Your hands still stop at the panel.

v0.24.1 grip on the ring: point your fingertip at a switch or knob, and a yellow ring appears on it (one ring per hand). Squeeze grip to use it. Toggles flip, START cranks while you hold grip, the mags key and fuel valve turn when you twist your wrist, and push-pull knobs follow your hand in and out. Window handles and the checklist drag. Poking with the fingertip still works. The stick, throttle and flap lever only take the grip when your hand is on them.

v0.44 cockpit: toggles (MASTER, landing light) snap over with a click, whether you flick them with a fingertip or squeeze them. The cabin has its steel tube frame, stringers, a headliner, a front-seat harness and placards. They are only scenery.

v0.43 cockpit: PANEL LT knob (switch strip, far right) - twist it, or press K in the plane, to step OFF / DIM / BRIGHT (v1.13.0: a smooth dimmer, see Lights). It needs the MASTER on. The OIL gauge (right of the tach) shows oil pressure on top and temperature below. The wet compass on the windscreen swings and settles after turns like a real one.

v0.42 cockpit: your glove stops on the instrument panel instead of going through it (the switches still feel your real finger). A small label by your hand names the control your hand is on or ringed and its state (MASTER ON, FLAPS 30°, THROTTLE 45%, TRIM NOSE UP 3...); turn it off with Settings > CONTROL LABELS. The flap handle and trim crank work with either hand.

v0.46 grabbing: you don't need to line your hand up exactly. Squeeze on any control and the glove takes hold of it by its shape within a tenth of a second: it wraps the stick, throttle, flap T-grip, primer T and window handles, and pinches the key, valve and knobs. It stays on the control as it turns, pulls or swings, and opens back into your own hand when you let go. Hold the grip the way you'd hold the real one: the angle you reach at is the angle you hold it at.

v0.24 haptics: you feel the engine (rpm, rough running, cranking), stall buffet, touchdowns, bumps and skids through the stick and throttle, plus clicks for every switch, detent and grab. Set the strength in Settings (Off / 35% / 65% / 100%), or add `?hx=0.5` to the URL.

## On the ground (v0.20: gear and tyre physics)
- The tail wheel steers with the rudder (about 17° each way, so a full-rudder taxi turn is about 10 m across). Hold the stick back when taxiing so the tail stays planted.
- Brakes work through the tyres. Brakes alone slow both wheels. Brakes with rudder brake only that side's wheel. Add a burst of power (about half) for a tight pivot: the tail wheel unlocks and castors, then re-locks when you straighten out.
- Full brakes with the stick forward (or neutral) at speed will tip it onto its nose. Keep the stick back.
- Use right rudder on the takeoff roll. With no rudder it swings left and can ground-loop, as a real Cub does.
- Grip: the strip is best. Grass and rough ground roll slower and are bumpier (felt through the seat at taxi speed).
- **Reading the strip on approach (v0.63):** every strip lies exactly on the ground, so what you see is what the wheels will meet.
  - The home strip and the Ridge, Dry Fork and Lodge strips are mown, with lighter and darker bands every ~8 m across them.
    - On short final the bands rush toward you faster the lower you are, and their spacing tells you your height.
    - Two worn tyre tracks run down the middle, darker in the touchdown zones.
    - White threshold bars mark each end, with aiming blocks about a sixth of the way in and small white edge marks every ~19 m.
  - Halvorsen's graded gravel strip has the same markings in a dirt version.
  - Mown bush strips have the bands and tracks without paint.

## Windows and door (v0.19)
| | VR | Desktop |
|---|---|---|
| Right upper window (latches under the wing) | Grab its handle, roll your wrist to turn the latch, then swing it out and up | 1 |
| Right lower door half (folds down) | Grab its handle, roll your wrist to turn the latch, then push it out | 2 |
| Left front / rear window (slide aft) | Grab the handle, roll your wrist to turn the latch, then drag | 3 / 4 |
| Right passenger door (v0.77.13 cargo door; v1.11.14 beside the rear seat; folds down) | In the seat: reach back to its handle, roll your wrist to turn the latch, then push it out (past halfway it drops onto its stop). On foot: squeeze once at its handle, or at the window above it, to open or shut the door and the window together; both shut by themselves when you sit in | 5 (in the seat, door + window) |

v0.44 latches: every window and the door are latched while shut. Squeeze the handle and roll your wrist about 35° until the latch clacks free, then move it. Shut it and let go, and the latch drops back in. The desktop keys work the latch for you.

## Field log (v1.31.0 spotting, v1.31.1 in the Field Guide, wildlife branch)
| | VR | Desktop |
|---|---|---|
| Spot an animal | **Point** at it (make the pointing gesture - squeeze the grip with your index finger OFF the trigger and not resting on it; on tracked hands, index finger out and the other three curled, thumb either way) from up to 45 m, or centre it in the binoculars (up to 200 m, no gesture). v1.31.17: there is no beam. v1.31.22: the aim is your EYE through your FINGERTIP: hold your pointing hand up and put the tip of your finger over the animal, so your eye, your fingertip and the animal line up (where the controller or finger is pointing no longer matters, only where the fingertip sits against your eye; the fingertip must be in front of your face and at least 12 cm from it). When that line comes within 20 degrees of an animal you have not logged, a yellow circle appears round it (it is sized on screen, so you can read it at any distance); the nearer your aim, the smaller it gets. Once the animal is centred behind your fingertip the circle keeps closing in and the animal is spotted after about one second (`SPOT_S`), with a chime and one wrist message (the first one says which Field Guide page it went on). Lose the aim and the hold eases off. Holding something, a fist or an open hand never spots. It must be in front of you with a clear line (terrain and the hangar block it); an already-logged animal standing in the way blocks the aim. You do not need the book in hand | Not available (VR-only) |
| Menu panel (v1.31.28) | Aim the orange target ring at a button (from near or far) and pull the trigger (or pinch). The wrist pill is only MENU: it is hidden while the panel is open; the panel has its own CLOSE. The round handle under the panel: grab it (trigger / pinch) and move to take the panel off the wrist, reach out / draw back to push / pull it, double-select it (or COMFORT > PANEL button) to put it back on the wrist. Nothing is saved | Trigger / pinch |
| Calibrate the pointing aim (v1.31.28) | CONTROLS > POINTING AIM: nudge sideways / up (cm) or CALIBRATE AIM: point at the orange marker as you point at animals and hold still (1.2 s). The line starts at your dominant eye. Stored in the existing settings (bp_gfx) | Pointing gesture |
| Read the log | The Field Guide's chapter 12, WILDLIFE (pages 25-46, two to a spread, after SURVIVE; v1.31.49 the book is 24 guide pages + the species; 22 species since v1.31.26). Open and turn the book exactly as before (trigger turns on, the other hand's trigger at a page turns either way, after the last spread it closes). The contents page lists chapter 12 and how many you have spotted | L opens the guide, , and . turn it (read-only; no new keys) |
| What a page shows | Name, scientific name, a fact, the animal turning on a pedestal standing out of the page, SPOTTED / UNSEEN, where / when / how it was first spotted. An unseen species is a dark silhouette with "?" and no name. A species you spot while the book is open fills in at once | the same |
| How big they are (v1.31.10) | The 20 lawn animals (and, since v1.31.26, the osprey 0.58 m and golden eagle 0.85 m bill to tail, perched) stand at real sizes (swan about 1.3 m with the neck up, Canada goose 0.65 m, mallard 0.4 m, sandhill crane 1.1 m, fox 0.46 m at the shoulder, wolf 0.85 m, caribou 1.2 m). The Field Guide pedestals show every species at the same size (about 5 cm), so compare the animals on the lawn, not on the pages | – |
| Where the raptors live (v1.31.26) | Not on the lawn. The **osprey** perches on a tall post on the east bank of the river, about 160 m west of the hangar (x -170, z -9), and every 20 s or so takes off, circles over the water and lands again; the **golden eagle** perches on a post on the open rise about 360 m south of the hangar (x -55, z 351), and soars a wide circle round it (nearest the hangar about 190 m). Walking up within about 14 m (osprey) or 18 m (eagle) makes either take off. Spot them the same way as the others (point from 45 m, or the binoculars up to 200 m) | – |
| Saved | In the existing game save (one optional field for the log, and the guide's own saved spread now runs to 15), so no new save key and no story restart. A new game starts a fresh log | - |

## Story (v0.99)
| | VR | Desktop |
|---|---|---|
| Read the bank's letter | v1.31.39: no longer on the clipboard; it lies on the desk in Dad's cabin. The clipboard's NOTE tab is a free slot (empty until something pins a note there) | Hold the clipboard up (N), tap / flip to NOTE |
| Pay on Walt's board (hangar back wall) | Poke PAY $500 / $1,000 / $5,000 with a fingertip | Stand near the board: 1 / 2 / 3 |
| Walt's logbook, the photo (his desk) | Grip to pick up, trigger turns the page, let go puts it back | Look at it + E; , / . turn pages; E puts it down |
| New story / new free play | Settings > SAVE / LOAD: NEW STORY or NEW FREE PLAY, poke twice | same, click twice |
| Town trust (v1.00) | Walk up to a strip's board: its keeper greets you; fuel there is 5 / 10 / 15 % off at KNOWS YOU / TRUSTED / REGULAR | same |
| Music (v1.00) | Settings > AUDIO > Music: OFF-100 %. v1.13.0: four tracks in the same style (HOME VALLEY, HIGH COUNTRY, LONG SHADOWS, RIVER BEND) take turns in shuffled order, changing every few minutes at the end of a chord | same |
| Free a snagged lure (v1.00.1) | Jerk the rod up sharply | Click (LMB) |
| Search for Dad (hangar corkboard, v1.01 / title v1.31.41) | Hangar back wall over his bench: titled SEARCH FOR DAD, the clues pinned up, red string, n / 10 | same |
| Journal (v1.01) | Clipboard LOG tab (v1.16.0: "+ N earlier entries" when long) | Hold the clipboard up (N), tap LOG or . to page to it |
| The glint on the north ice (v1.01) | From the Cub by day, a winking flash on the snow ~6 km north-west of Home (bearing 320°): fly within ~230 m, below ~380 m AGL, with the sun up and a clear view of the snow. Night does not reveal it | same |
| Answer a radio call / call Home (v1.02, v1.16.1) | Take the hand mic off its clip, squeeze that hand's trigger. A missed call can be called back the same way; the caller also rings again after about a minute, or on your next landing | Hold ' (quote) |
| Walt's map fills in (v1.03, story) | Fly or walk: the paper map inks in round you (wider the higher you fly); named places + lakes found low overhead pay; 25 / 50 / 75 % mapped pays | same |
| Signature vistas (v1.04) | Fly to them: Oxbow Falls (W), Sentinel Fjord (W coast), Needle Eye Arch (SE, fly through the gap), the North Icefall (SE, above the icefield strip), the Hidden Lake (far SW); the northern lights on clear nights, looking north. Each is a discovery: journal, map, +$150 | same |
| Act 2: the north ice (v1.05, story) | After the cowling + 6 clues: Pete calls - fit the wheel-skis (he puts in half: $1,300 in the hangar catalog), fly the search cache from the Home pad to Walt's ski shelf (orange wands + dye, ~½ km N of the cowling), land northbound uphill, set every piece down inside the wands. Engine off on the shelf the skis freeze in | same |
| Pour the cache fuel (v1.05) | Park the Cub by the cache tent, engine off, stand at the cans (it pours by itself, ~10 gal) | same |
| Find the Norseman (v1.06, story) | Once the cache is pitched: walk ~200 m up the ridge's west flank from the shelf following the red scraps, or fly over and stop the Cub within ~70 m. Within ~30 m on foot it's found (music swell, map note) | same |
| Read Gordon's logbook / letter (v1.06) | On the mail sack by the Norseman's door: VR grip it, trigger turns the page; desktop look at it, E, then , and . to turn pages | same |
| Voss at Walt's board / epilogue (v1.06) | With the letter read, walk up to Walt's board in the hangar: Voss's six lines, note 1147 written off (or $12,000 interest back). The board becomes the MACRAE AIR SERVICE epilogue; free flight carries on | same |
| Walking into rocks / cabins (v1.06.1) | On foot, the landmark crags, rock towers and cabin walls stop you (knee, waist and head height). If you're ever stuck inside one, just walk out | same |
| Valley clouds over the hills (v1.06.1-2) | Nothing to press: valley cumulus lift clear of high ground (no more white wall at the Hidden Lake look-out) | same |
| Time of day look (v1.07) | Settings > TIME OF DAY / day length as before: golden hour, sunset, blue hour and moonlight now have their own colours; the valleys hold the haze, the peaks stand clear | same |
| Terrain look (v1.07.1) | Nothing to set: ragged snowline, banded rock and scree, varied forest stands, meadow patches and wet lake shores are part of every Ground style's VALLEY colours | same |
| Trees and grass sway (v1.07.2) | Nothing to press: the trees, sprite forest and grass move gently in a rolling breeze (visual only, no gameplay wind) | same |
| Water sparkle, sun glow, night sky (v1.07.3) | Nothing to press: sun glitter on lakes and rivers, a soft sun glow and low-sun rays when you look toward it, a moon with maria and a halo, twinkling stars. Glow and rays switch off when auto-quality drops to its lower levels | same |
| Rifle scope (v1.11.16) | Buy it at the Dry Fork hardware counter: grab the one on the cradle (it fits to your rifle). Put your eye 5-13 cm behind the eyepiece for the 4x view | L at the counter buys and fits it; right mouse aims through it |
| Field dressing (v1.11.16) | With a knife on you: stroke a downed deer (no job: 4 cuts) or a landed fish laid on the grass (3 strokes: fillets); eat at the mouth or sell at Cutler | L with a fish landed fillets it |
| Tackle box (v1.11.15) | Hold + trigger opens it; free hand squeeze in a tray takes a lure, touch it to the rod tip / line to tie on (or dip the lure into a tray); squeeze a spool / bobber / split shot to rig it; let go to set it down open, squeeze the rim to pick it up; let go in the pack opening to pack it | \ shows the open box; \ again ties on the next lure you own |
| Field guide (v1.11.15) | Hold + trigger opens it; trigger again = next spread (closes after the last); other hand's trigger on the right / left page = forward / back. A copy sits on the cabin table | L opens / puts it away (or takes the cabin copy within 2.5 m); , / . turn pages |
| Field guide chapter tabs (v1.31.2) | With the book open, v1.31.16: your free hand points by itself (index out, others curled) while the book is open; aim at a coloured tab on the page edge (1-6 left edge, 7-12 right edge; the lit tab is where you are) or a chapter line on the contents page, v1.31.18: the orange dot sits on your fingertip (drawn on top of the hand); either pull the trigger (tracked hands: pinch) to turn straight to that chapter, or just tap the tab / contents line with your fingertip (push it in; 0.3 s lock so it presses once); a chapter line on the contents page does the same | (VR only) |
| Polaroid camera (v1.11.13) | $35 on the shelves at Irma's, in Hank's Dry Fork store (outfitting): grip it to look, trigger to buy. Hold it, trigger = take a picture (flash at night); take the print from the front slot with your other hand; it develops in about 7 s. Let go of a print near the cabin's corkboard to pin it; squeeze a pinned print to take it down. 24 pictures kept, saved | P near it buys it; P takes a picture (print into your pack); P at the corkboard pins your newest print |
| Home cabin (v1.11.13) | Walk in through the open door on the east side (facing the road). The stove lights the room at night; the survival cot is inside by the bunk | same |
| Papers going home (v1.16.1) | Hold the clipboard or the map within 13 cm of its home spot: a yellow transparent ghost shows the exact stowed pose (only while letting go would snap it there). Let go and it snaps onto the ghost | same |
| What to do next (v1.16.0) | Clipboard OBJECTIVES tab (was GOAL): the current step, bearing / distance / height to it, a hint if you're stuck, the steps done. Also "NEXT:" on Walt's chalkboard and a blue GOAL pin on the paper map. A short wrist message shows when the step changes | Hold the clipboard up (N), tap OBJECTIVES or . to page to it |
| Story hints (v1.16.0) | Settings > COMFORT > Story hints: ON / OFF (default ON): the wrist message on a new step and the stuck nudge. The GOAL page stays | same |
| Sound: RECORDED / CLASSIC (v1.11.12) | Settings > AUDIO > Sound: RECORDED plays the recorded CC0 sound pack (engine, wind, rain, river, birds, footsteps, switches, cargo, rifle ...); CLASSIC plays the original synthesized sounds. Switches live, saved. Credits: sfx/CREDITS.md. `?nosfx` turns the pack off | – |
| Ambient life (v1.08) | Settings > COMFORT > Ambient life FULL / LOW / OFF: birds, waterfowl, fish jumps, chimney and campfire smoke, insects, fireflies, leaves, mist. Auto quality thins it. Trees sway harder in overcast, rain and fronts | same |
| PC ULTRA (v1.09) | PC over Quest Link / Air Link only: Settings > GRAPHICS > PC ULTRA (4th button, shown only on a desktop GPU). Any other preset leaves it. Reload once for MSAA if you had it off | same |
| Safe start (v1.09.1) | Add `?safe` to the URL: BALANCED, saved graphics settings ignored. A PC ULTRA start that never finished is skipped on the next load. 'Preparing graphics' bar at load / on PC ULTRA. Opened from a file (file://): a red banner, use the live site or a local server | same |
| Rod grip + reel (v1.10) | VR: grip at the rod tube takes the rod into a full fist on the cork. The other hand squeezes grip on the reel's crank knob and circles to reel in. Desktop: RMB reels as before. Both holds are in the Pose Lab (FISHING) | RMB reels |
| Boot log (v1.10.1) | Start-up stages print to the console as `[boot 1234ms] stage (+56ms)` and show top-left (hides 12 s after BOOT COMPLETE; `?boot` keeps it). A start that hung is named on the next one. Entering VR logs the session request/grant, sessionstart and the first 300 XR frames (time + gap). `?safe` also skips vistas, ambient life, music and shadows | same |
| PC VR features (v1.10.2) | On PC (Link) Enter VR asks only for `local-floor hand-tracking`; `?xrf=a,b` overrides (e.g. `?xrf=local-floor`, `?xrf=` none). Quest browser unchanged | same |
| PC VR layer (v1.10.5) | On PC (Link) the game draws through the classic XRWebGLLayer (the layers API never got frames on Link); `?xrlayers` restores the layers path. Quest browser unchanged | same |
| Rod hold + crank (v1.10.7) | VR: the rod hand uses Neil's Pose Lab hold (rodL, mirrored for the right). The crank is on the side away from the rod hand (rod left = crank right), with its knob facing out. The other hand grips the knob and circles to reel in | same |
| Casting (v1.10.8) | VR: trigger opens the bail and holds the line; flick the rod forward and let go during or just after the flick (the peak of the flick counts; v1.11.2: a little early, or up to about 0.9 s late, still casts, and a back-cast never counts). Reel a lure in under the tip and it lifts out and reels up to the tip. Desktop unchanged | same |
| Tackle shop price tags + buying (v1.22.0, grip v1.23.0) | Walk up to a shop counter or rod rack: each item has a card with its name and price (green when owned). In VR, grab an item and it sits in a Pose Lab hand grip (it stays in your hand through the motion); poke it to put it on the counter, then the bell to pay. Desktop: look + **E** still stages it, unchanged |
| Z-fighting fix (v1.10.10) | Nothing to press: far ice, cloud joins, roads and tree bases no longer flicker; binoculars hide inside 10 cm of the eyes |
| Local roads (v1.10.11) | Gravel roads to the sawmill, lodge, ranger station, Halvorsen station + East Lake; dirt 2-tracks to farms, cabins, camps and the mines; dashed / dotted on the paper map. Mountain, glacier and story sites stay fly-in |
| Body (v1.10.12) | Your own arms, torso and legs follow the headset and gloves (IK). Settings > CONTROLS > **Body**: HANDS ONLY / ARMS / FULL (default FULL). Your head is not drawn for you; near your eyes the collar and shoulders fade out. Mirror / third person show it all | same |
| Backpack (v1.11.0) | On foot: reach over your shoulder and squeeze grip: the pack comes into that hand (rifle slung: pack over the LEFT shoulder, rifle the right). Let go by your shoulder = back on; elsewhere it drops (grab its handle). Held in front or on the ground it is open: the other hand takes things out; let go inside to put them back. 14 L; HEAVY over 30 lb; counts in the W&B. Canteen / jerky to your mouth = drink / eat | **I** sets the pack down open in front of you / puts it back on (within 2.5 m) |
| Rig + belt slots (v1.11.1; v1.31.52) | On foot: grip at a chest-rig pocket (left: Dad's torch; right: the knife), the canteen pouch (left back of the belt) or the Field Guide's hip holder (right hip; let go of the guide anywhere and it goes back there) takes what is in it; let a thing go at an empty slot that takes it and it snaps in. Pouch (front right) and binocular holster (left hip) unchanged | - |
| Held-item tag (v1.11.2) | VR: when you pick something up, its name shows on a small card above that hand for a moment | – |
| Pack: walk off (v1.11.2) | Leave the pack on the ground and walk about 3.5 m away: it goes back on your back by itself. Take it off your back by reaching right to its top edge behind your shoulder. It opens at the back (clamshell): reach in through the side that faces you | I sets it down / puts it back on |
| Right-side doors (v1.11.14, Neil) | The pilot door (the seats) as before v1.11.11: open on foot, shut in the seat. Behind the B-pillar: the **passenger door** beside the rear seat (lower half down, window up) and the **baggage door** behind it (one pillar between them, nothing across either opening; it swings out on its aft hinge). On foot, squeeze once at a door's handle (passenger: also its window's lower edge) to open or shut it; sitting in shuts both | 5 (passenger door, in the seat) |
| Load cargo (v1.11.3) | Through any opening while it's open: the pilot door, the passenger door or (v1.11.14) the baggage door; a shut door and the pillars block it. The Cub is solid: a held item that pushes through the side is stopped, and let go there it drops outside | – |
| Lean in (v1.11.14) | With a door open, lean your head in through it (up to about 27 cm past the skin) to look inside or reach for cargo. Your body stays outside; a shut door or a pillar keeps your head out | – |
| Grab ray (v1.11.19) | On foot: hold B (empty right hand) for a 3 m beam; when its tip lights green, squeeze grip and the thing comes to your hand. A short B tap does what it did (rifle hand: the lever) | - |
| Crouch (v1.11.19) | Right stick down: crouch as far as you push it (linear); up = hop | C = full crouch |
| Buttons B / Y (v1.11.19 audit) | Right B - cockpit: restart hint (restart is in the wrist menu); on foot: rifle lever on the rifle hand, else tap = hint, hold = grab ray. Left Y - cockpit: climb out; on foot: rifle lever on the rifle hand (left-handed), else climb in. A / X: recentre, or load the round in that hand | - |
| Haptics (v1.11.19) | Ticks when a hand reaches something it can take, on grabs, let-gos and when you are hurt; Settings > Haptics sets the strength (and says NO MOTOR FOUND if the controllers have none) | - |
| Haptics test (v1.14.0) | Settings > Controls: **HAPTICS TEST** buzzes each hand on each vibration API in turn (XR PULSE, RUMBLE, VA PULSE, LIVE SOURCE), one a second, and announces each one. The panel then shows what each call returned. **API** picks what every buzz uses: ALL (the default: every API the controller has), XR PULSE or RUMBLE | - |
| Pack fit (v1.14.0) | Items you pack by hand may overlap each other by up to about 1.5 cm. While you hold an item over the open pack where it would fit, it takes on a very subtle green tint | - |
| Pack placing (v1.14.1) | The pack is 40% bigger. Let an item go inside and it stays exactly where and how you hold it (within the 1.5 cm allowance). If it doesn't fit there it stays in your hand: NO ROOM THERE. Items in your hand stay rigid on their holds (v1.14.2) | - |
| Pack grid (v1.31.89) | The inside of the pack is a grid of 3.3 cm cubes: 10 wide, 15 tall, 4 deep (600). Each item takes a block of whole cubes from its size (a can of beans 3x3x3, the tarp 8x3x3, jerky 3x5x1) and can be turned a quarter turn or laid on its side. Let an item go inside the open pack: it snaps to the nearest free cubes within a cube or two of your hand (else NO ROOM THERE, it stays in your hand). **With the pack on your back, let an item go over your shoulder:** it goes into the first free cubes (lowest first, turned to fit). No room: a buzz, NO ROOM IN THE PACK, and it stays in your hand. Opening the pack shows everything where it sits; take items out as before. The % FULL is the cubes in use | Same (desktop puts use the first free cubes) |
| Pack swing (v1.14.2) | Carry the pack by its top handle: it swings from the handle as you move (damped) and settles back onto its hold | - |
| Filleting (v1.14.2) | A filleted fish is gone at once (in your hand, laid on the grass, or desktop L), whether the rod is in your hand or stowed | - |
| Pose Lab fish (v1.14.2) | Pose Lab: FISHING > FISH (LANDED), both hands. A saved code (POSE_LAB.fishL / fishR) is how the game holds a landed fish in that hand | - |
| Left-shoulder stow (v1.14.1) | Let the rod go behind or over your left shoulder: into the pack's side slot. The rifle there: strapped to the pack's side (no pack on: slung) | - |
| Haptics test verdict (v1.14.1) | Settings > CONTROLS > HAPTICS TEST: under the results, your browser and a verdict. NO WEBXR HAPTICS IN THIS (PC) BROWSER = Chrome/Edge on a PC (Link / Air Link) give pages no vibration: play in the Quest Browser | - |
| Swag camp (v1.12.0) | VR: grip the swag strapped under the worn pack; trigger rolls it out in front of you (flat, dry ground). A hand on it + trigger = sleep when tired: REST back, through to dawn, then it saves (SAVED AT YOUR CAMP). Grip it to roll it up; let it go at the pack's bottom to strap it on | Shift+I: unroll / sleep (tired) / roll up |
| Pack: left shoulder (v1.12.0) | Reach back over your LEFT shoulder (a wide zone behind and above it) and grip: the pack comes off. With the rifle slung the right side stays the rifle's | - |
| Lean in / Cub rifle (v1.12.0) | Through an open door you can lean about 20 cm further in, and the rifle in the Cub's floor holder takes a hand up to about 25 cm off it | - |
| Things come to rest (v1.12.0) | Dropped or thrown things land on tables, stumps, counters and the Cub (floor, wings, cargo bay), not just the ground; lost ones (under the ground, out of the world) come back to your feet | same |
| Title screen (v1.12.0) | Before play (flat screen only - the headset never sees it): CONTINUE, NEW STORY, SETTINGS, ENTER VR over slow shots of the Cub. ?notitle skips it | Enter = continue |
| Map light (v1.11.18, moved v1.13.0) | In the cockpit: the small lamp is up by the flap handle, its warm cone aimed down at your lap (the map, kneeboard and papers). Grip its knob and twist to dim it; a quick squeeze switches it off / back on. Needs the master switch. v1.14.0: the yellow ring shows on its knob when your hand is in reach | Shift+K: OFF / 25 / 50 / 100 % |
| Night reading (v1.11.18) | At night signs, boards and papers are only readable in light: shine your torch on them, stand by a lantern at home, or use the map light / panel lights in the cockpit | (same) |
| Pack: free placement (v1.11.17) | With the pack open, let an item go inside: it stays where and how you put it (tilted over 45 deg it lies on its side). No room there: it stays in your hand with a buzz - move it or take it out. Opening the pack shows how full the bag really is | U / E pack as before (auto-packed) |
| Pack side slots (v1.11.17) | Right side: the rod, telescoped - grip it to take it, let it go to stow it. Left side: let the rifle go by the strap to strap it upright, grip it there to take it (the shoulder sling still works) | T slings the rifle as before |
| Eat / drink / smoke (v1.11.5) | Raise the canteen, jerky, beans, chocolate or cigarettes to your mouth (v1.13.0: anywhere round your mouth and chin, up to about 20 cm in front of it and out to the cheeks; not your chest or collar). Each has its own sound: gulps, a torn bite and chewing, a wrapper, a spoon in the tin. Dip the canteen under water to refill it | U eats or drinks from the pack or belt |
| Use an item (v1.11.5) | Trigger: first aid kit, flashlight on / off, rest under the tarp, signal flare (after a crash) | O toggles the flashlight |
| Sleep / buy supplies (v1.11.5) | Grip the cot blanket by the home cabin to sleep. Grip an item on the supply crate with a free hand to buy it | K by the cot sleeps; K by the crate buys beans |
| Survival gauges (v1.11.5) | Turn the watch toward you and look at it for 3 s (the ring fills): FOOD / WATER / REST / HEALTH under MENU | – |
| After a minor crash (v1.11.6) | Grip the flare gun on the glare shield and pull the trigger: help comes. Or climb out with Y to walk around or wait (a flare from your pack works too), and climb back in with Y | G fires the flare (in the seat or within 6 m of the Cub), F climbs out / in |
| Restart the flight (v1.11.6) | MENU > RESUME > RESTART FLIGHT, press it twice (B no longer restarts) | R twice within 4 s |

## On foot
| | VR | Desktop |
|---|---|---|
| Walk / run | Left stick, click it to run | WASD (or arrows), Shift to run |
| Turn | Right stick left / right (snap 30°, or snap 45° / smooth in Settings) | Mouse (click to capture it) |
| Crouch / hop | Right stick down (v1.11.19: as far as you push it) / up | Hold C / Space |
| Climb in (within 3 m of the Cub's door) | Y | F |
| Recentre / reset | X or A recentre; restart: wrist MENU > RESUME > RESTART FLIGHT (v1.11.19: hold B is the grab ray) | Home / R |

Town walls and the fences at the depot, checkpoint and lab are solid. You walk round them, not through them.

## Delivery jobs (v0.50)
Four strips have a **job board** (a wooden notice board on two posts; v1.21.0: a cork board with each job pinned up on a paper notice, its coloured tape down the left, a dashed tear-off stub to poke) and a **yellow pad** with a black X beside it: HOME STRIP (v1.31.31: beside the hangar, on the strip's west shoulder, the board facing the strip and the cargo pad 8 m up the shoulder; it was about 20 m to the right of where the Cub parks, by the cabin), RIDGE STRIP, LODGE (north side) and DRY FORK (east side, south of the hangar).

v1.14.0: each offer shows the destination's direction from the board's strip (cardinal plus true bearing, e.g. NE 050°) and its elevation in feet (the altimeter's datum, home = 0 ft), where known. A bush site you haven't found yet shows the bearing to its search area and no elevation. Airdrops show the bearing and the elevation of their X.

| | VR (Quest) | Desktop (on foot) |
|---|---|---|
| Take a job | Walk up to the board and poke the **ACCEPT** stub on a job's notice with your fingertip (a red TAKEN stamp goes on it) | Stand by the board, press **1 / 2 / 3** |
| Cancel a job | Poke **CANCEL**. This only works while all of its cargo is still on that strip's pad | Press its number again |
| Pick up cargo | Put your hand on a box, sack or crate and squeeze grip (either hand) | **E** picks up the nearest piece in front of you |
| Load | v0.77.1: the **cartridge pouch** is on your belt, front right: about 12 cm right of your head, 62 cm below your eyes and 15 cm forward. It follows which way you face, not where you look. With the rifle in one hand, squeeze grip with the other hand there (within about **10 cm** of it since v0.91.2; it was 24 cm) and a round appears in that hand (a pick sound and a tick). Bring it within about **10 cm** of the loading gate on the right side of the receiver, any way round: it clicks in with a bump. While a round is near the rifle the wrist says A/X TO LOAD, and pressing **A** (or **X** on the left hand) on the round hand within 25 cm loads it. A full tube says MAGAZINE FULL and you keep the round. Keep squeezing at the gate and the next one comes from the pouch | **Z** (one round per press) |
| Strap it down | Squeeze the rear seat **belt buckle** or the **cargo net** anchor in the baggage bay (they are the strap anchors) | **/** does both, and works from the seat too |
| Unload | Undo the strap, then grab the piece and take it out | **E** by the Cub takes out the last unstrapped piece |
| Load the truck (v1.31.42) | Carry a package to the cab (passenger seat / footwell) or the tray; a ghost shows the zone only while you are carrying one. Let go over it, or climb in and it stows in the cab | **E** by the truck loads it (same as the Cub). **E** by a piece already in the truck takes it out |
| Deliver | Set every piece of the job down on the destination's yellow pad | **E** away from the Cub sets the piece down in front of you |

- **The board** lists three jobs, each with what it is, where it goes and how far, the total weight and what the pieces are, the pay, and a deadline if it has one (deadline jobs pay 40 % more). **v1.26.0:** every board always keeps at least one ordinary cargo offer (a light or heavy delivery) so hunting jobs, airdrops and special cargo cannot fill every slot. In the story, while you are winning a town over, some board in the valley always has ordinary cargo bound for it. **v1.27.0:** boards also post six new job types (story after the relevant strips are unlocked, and in free play): **medevac** — load the patient at a remote strip, fly smooth to Dry Fork within the time limit (hard landings and high g cut the pay, or fail the job); **aerial survey / photo** — fly the marked legs on your map at the posted altitude band, points log automatically; **supply drop** — load the bundle, fly low and slow over the camp, and **pull the red drop handle by the right cabin door** in VR (no new desktop key) to release it, paid by distance; **SAR spotting** — search the marked box, look at the party (binoculars help if you own them) then land back at the posting strip to report; **tourist charter** — load your passenger, fly the scenic loop smoothly (bank and g limits) and land back for a tip; **fuel run** — haul heavy drums to a remote cache; the weight changes the take-off and climb. New jobs do not need a visible person at the home board or hangar. The ordinary-cargo reserve still holds. **v1.28.0:** those jobs also have sound cues (the drop handle, a patient breathing on the rear seat, a passenger when the ride gets rough). A job you have taken turns green and shows where its cargo is (ON THE PAD, IN THE CUB, n/3 DELIVERED) and the time left. You can run **3 jobs** at once. Each job's pieces carry a coloured tag that matches the bar beside it on the board.
- **Deadlines** are in game minutes, and a game minute is one real minute. Deliver late and you get half pay.
- **Payment** comes once every piece of the job is on the destination pad. The customer takes the cargo away, the money goes in your **wallet**, and the board puts up a new job.
- **The wallet** is the gold top line of the screen on your left wrist (the desktop HUD shows the same line). It shows the cash and your most urgent job: where it goes and the minutes left. You start with $150.
- **Weight and balance:** every piece has a real weight and sits at its station. The rear seat is +37 in, the floor about +25, and the baggage bay +57 (50 lb limit). That is what the flight model gets, as mass, CG and inertia. The laminated W&B card on the right wall lists the rear seat, baggage and floor loads (LOOSE in red until strapped) and plots the dot. Full fuel plus you leaves about 317 lb before max gross (1750 lb). Push the throttle up on the ground while over gross, out of CG limits, over 50 lb in the baggage bay (the card says BAGGAGE OVERLOAD, v0.52.1), or with 10 lb or more of loose cargo, and you get one reminder.
- **Loose cargo moves.** Unstrapped pieces slide under hard braking, full power, skids and rough ground. They hop on a hard landing, and a piece can slide off the rear seat onto the floor. You hear and feel the thump, and the CG moves with them. Strapped pieces stay put.
- **Stacking (v0.74).** You can stack cargo up to the cabin roof: about 82 cm on the rear seat, 78 cm in the baggage bay and 45 cm on the floor. Nothing stops you overloading the Cub. Go over max gross or put the CG aft of its limit if you choose; the flight model flies the real mass and CG, and the warnings (the loading line, the W&B card, the throttle reminder) stay. A strapped stack doesn't move, however tall. A loose one slides as usual (and off the rear seat onto the floor), never through the roof.
- **Stacking by hand (v0.77.9).** Let go of a piece over another one and it lands squarely on its top. Within 8 cm of the piece below, it squares up with it. Let go with only an edge over a piece and it slides off and sits beside it, if there's room. Let go anywhere inside the cabin and it goes to the nearest load zone. If that spot is full, it goes to the next zone with room, never through the floor. Loose pieces bump into each other and never slide through one another. A stack stays put through normal taxiing and turns.
- **Carrying a stack (v0.88.1, VR).** While one hand carries a piece, grab another with your free hand and it goes on top of the carried one, square and centred. Your free hand is empty again, so keep going: a third piece goes on top of the second, and so on. Overloading is allowed. The wrist line shows the count and the total weight, with **HEAVY** over 35 lb, **OVERLOADED: SLOW GOING** over 80 lb, and **TALL STACK** over 1.1 m; you walk at 0.8x / 0.5x. Grab the top piece with your free hand to take it off. Let go of the carrying hand over the Cub and every piece loads, stacking in the bay (on the rear seat or in the baggage). Let go on the ground and they land as a pile. Lift the bottom piece of a pile and the ones on it drop. Two-hand pieces (outboard, generator, deer) don't stack in your hands. On desktop, E still carries one piece at a time.
- **Special cargo (v0.51).** About a third of the jobs are special. They pay more, have no deadline, and their condition sets the pay. The board shows the note, and the gold wrist line lists special jobs first with their meter.
  - **FRAGILE** (glassware, radio set, eggs: boxes with a red band, +30 %): jolts damage it, from hard touchdowns, bumps and sudden yanks. A firm-but-normal landing is fine; arrive at 3 m/s and you'll dent it about 20 %. Loose pieces knocking about, dropping a box and crashing all damage it too. You hear a crunch. Pay × (1 − damage). Strap it, land gently, set it down; don't drop it.
  - **PERISHABLE** (fresh fish and ice cream in coolers, medicine in med kits, +25 %): a FRESH clock starts when you take the job (the board shows the minutes). It runs half as fast while you're flying more than 150 m above the ground. Pay drops with freshness, and spoiled pays 20 %.
  - **LIVE ANIMALS** (a dog crate, two crates of chickens, +35 %): you can see them inside. Rough flying (bumps, hard manoeuvres, skids) and knocks upset them, and they bark or cluck. Smooth flying calms them slowly. Pay × (1 − 0.6 × upset); the wrist shows CALM n%.
- The belt and net are only drawn (and grabbable) when there is cargo under them.
- **Shipping labels (v0.51.1):** every piece has a label on its front (the dog crate on its back) and a smaller one on top. It shows TO and the destination in big letters, the job colour, the weight, and an icon for special cargo: a red glass for fragile, a blue snowflake for perishable, a paw for animals.
- **Weight and balance in flight:** every piece really changes the Cub: mass, CG and inertia, every frame. With about 150 lb aboard the takeoff run is about 25 % longer and the climb about 14 % weaker. Near max gross (317 lb of cargo) the run is about half again as long, the climb about a quarter weaker, and the stall 4–5 mph higher. A load aft (rear seat, baggage) needs more nose-down trim and makes the pitch livelier. Light jobs (20–80 lb) only make a small difference.

- **Light and heavy jobs (v0.52).** Each job is LIGHT (20–80 lb parcel runs) or HEAVY (about 150–400 lb of freight: cement bags, feed sacks, nail kegs, fuel cans, an outboard motor, a generator). The class shows as a badge on the board, at the start of the kneeboard's pieces line (`HEAVY 241 LB - ...`) and in the top-right corner of every label. Each board usually has at least one heavy job. Heavy pays more (about $40 + $0.45/lb + $30/km), and you'll feel it: with 241 lb aboard the home-strip takeoff roll goes from about 130 m to 178 m and the climb from about 940 to 640 fpm.
  - **Pieces** weigh about 35–60 lb each, so you can carry them one at a time. The outboard and the generator are **two-hand** pieces. In VR, grab it with one hand and then the other; it lifts only when both hands hold it, and sits between them. On desktop, **E** puts it **ON THE HAND TRUCK**. You walk slower while carrying anything over 35 lb, and slower again over 80 lb.
  - **Payload warning:** if a job is heavier than what you can still load at your current fuel, the board shows `OVER PAYLOAD AT n GAL: MAX x LB` in red. Fly with less fuel or split the trip. The W&B card shows `PAYLOAD LEFT x LB`, or `OVER MAX GROSS 1750 BY x LB` in red.

## Bush sites (v0.52)
Fourteen **unprepared landing spots** off the airfields (eight since v0.52, six tricky ones added in v0.77), each with a customer camp, a small job board and a yellow pad. Nothing is graded except the two short strips. Land on what's there.

| Site | Type | Customer | Length | Notes |
|---|---|---|---|---|
| CREEK BAR | river sandbar | prospector camp | 190 m | gravel by the creek |
| FISH CAMP BAR | river sandbar | fish camp | 210 m | |
| NW LAKE SHORE | lake shore | trapper cabin | 200 m | beach along the north-west lake |
| EAST LAKE SHORE | lake shore | boathouse | 200 m | |
| GOAT BENCH | mountain ridge bench | Lost Lode mine | 170 m | **one-way**: land uphill, take off downhill |
| ELK MEADOW | meadow | elk camp | 220 m | **one-way**, wheel tracks in the grass |
| RANGER STRIP | short strip | ranger station | 160 m | graded, windsock |
| RANCH STRIP | short strip | ranch | 180 m | graded, windsock |
| EAGLE SHOULDER (v0.77) | mountain shoulder, 740 m up | climbers hut | 200 m | **one-way**, 10 % uphill, no go-around once committed. Pays x1.8 |
| OXBOW BAR (v0.77) | river-bend gravel bar | raft guides | 180 m | water close alongside. Pays x1.4 |
| KNIFE SADDLE (v0.77) | narrow saddle on a crest | radio relay | 170 m | **one-way**, only 12 m wide, the ground falls away both sides. Pays x1.8 |
| TALL TIMBER (v0.77) | forest clearing | timber cruisers | 250 m | mown, but a wall of 18-27 m spruce stands 90-150 m off both ends: come in steep (about 15 deg over the tops), no dragging in low. **The spruce are solid**: hit one and you crash. Pays x1.6 |
| DOGLEG FLAT (v0.77) | dogleg strip | homestead | 120 + 110 m | mown, two legs with a 26 deg kink. Steer round at the knee; heavy you need both legs. Pays x1.6 |
| HIGH COL (v0.77) | alpine strip, 1057 m (the highest) | survey camp | 140 m | **one-way**, rough and sloped, up in the snow. Pays x1.8 |
| DEADMAN BOX (v0.80) | box canyon | canyon geologists | 220 m | **one-way**: land uphill into a 160 m headwall, no go-around past short final. Hook: CORE SAMPLES. Pays x1.8 |
| HANGING VALLEY (v0.80) | hanging valley, 380 m up | goat counters | 220 m | **one-way**, 4 % uphill into a headwall: one way in, one way out. Hook: COLLARS + BATTERIES. Pays x1.8 |
| BLIND HOGBACK (v0.80) | hump-backed strip | beekeeper | 200 m | a 4 m hump mid-strip: from the threshold you can't see the far end until you're over the top. Hook: HIVES + HONEY. Pays x1.6 |
| TABLE MESA (v0.80) | mesa top, 394 m | fire lookout | 170 m | the SW end is the lip of a 28 m escarpment: cross it low and slow, an undershoot hits the face. Hook: LOOKOUT RATIONS. Pays x1.8 |
| MOOSEHIDE HILL (v1.17.0) | hillside strip, rough grass | Dr Kane's moose study | 130 m | **one-way**: 5 % uphill, land east (090), take off downhill west. The hill rises past the top end: no go-around on short final. Opens with Dr Kane's job chain (below); not on the map or the random boards before that. Floats: wheels down |

- **Finding them.** A site isn't on your map until you've found it. Fly over within about 400 m (and below 250 m above it), or walk up to it. You'll get `FOUND <site> - <type> ~<length> M - <customer> - ON YOUR MAP NOW`. Found sites stay found in your save.
- **Jobs to sites.** About half the jobs from the airfields go to bush sites, and sites send some of their jobs to other sites. Bush jobs pay 20 % more, and the tricky v0.77 sites pay 40-80 % more (x1.2 + 0.2 per difficulty step). If you haven't found the place yet, the board says `(FIND IT)` and the map draws a dashed **?** search circle (320 m radius) with the site somewhere inside it, and the kneeboard says `SEARCH ...` with the distance and heading to that circle. Once found, the board and kneeboard show the type and length (`LAKE SHORE 200M`).
- **Briefing (v0.77).** The tricky sites add a one-line briefing to the FOUND message, such as `TWO LEGS WITH A 26 DEG KINK`.
- **Job hooks (v0.80).** The plain parcel runs to the four v0.80 sites are that customer's own work: core samples for the geologists, collars and batteries for the goat counters, hives for the beekeeper, rations for the lookout (the title and the pieces on the board).
- **Air density** is constant in this flight model, so the high col is hard because it's short, rough and sloped, not because of density altitude.
- **On the map:** found sites are drawn and labelled with the customer, the type and the length, plus `1-way` on the bench and the meadow. For those two, the FOUND message also gives the uphill landing heading (`ONE-WAY: LAND UPHILL HDG nnn`).

### Dr Kane's moose study (v1.17.0, a side job chain)

Once you have flown **3 jobs** (story or free play), the **Dry Fork board** posts a teal **DR KANE 1/5** job. Taking it puts **MOOSEHIDE HILL** on your map (about 2.2 km SSE of Dry Fork). It's five jobs in a row, each one posted on the next board when the last is delivered:

1. Dry Fork → Moosehide: her camp gear. 2. Home → Moosehide: trail cameras (fragile). 3. Dry Fork → Moosehide: mineral lick blocks (heavy). 4. Moosehide → Dry Fork: samples for the clinic fridge (perishable, 25 min). 5. Lodge → Moosehide: telemetry mast + generator (heavy).

- Her jobs pay about 1.6× a normal run with no deadline. The last one adds a **$600** thank-you and rep with Dr Kane, and the mast goes up at her camp.
- After each delivery she (or Nurse Okafor) says what's next, and the journal gets a line. Dr Kane stands by her board on Moosehide Hill.
- **GOAL page (clipboard page 7):** a green **SIDE JOB** box shows the next step with bearing and distance. In free play the GOAL page shows FREE FLIGHT with the box. **Map:** a teal ringed pin, `dr kane n/5`, marks the board to take the job from or the pad to deliver to.
- It's optional. It never blocks or changes the main story. There is no gameplay wind: the windsock hangs limp.
- They're short: an empty Cub lifts off in 55–110 m, and at max gross in 130–195 m. Landing rolls run 50–130 m. Watch your weight going into the bench and the meadow, and use the slope.

## Hunting (v0.53): lever rifle, deer, binoculars

**v0.85: the new rifle model on the v0.44 rifle (Neil).** The rifle looks like the Synty-style carbine again, but everything you do with it is v0.84.4's: the same hold, sight line, eye relief, lever, loading gate, recoil and numbers. The model's sights line up on the v0.44 sight line, its lever swings on the v0.44 pivot with the loop where your hand works it, the gate and trigger sit where v0.44 had them, the hammer stays under the sights, and the bolt slides back out of the receiver as you work the lever. Your trigger hand now closes round the stock wrist.

**v0.84.4: the v0.44-full rifle is back (Neil).** The rifle model and the way it sits in your hands are the zombie version's again. Where the rows below describe the v0.77 hold, this wins:
- **Grip:** squeeze on the stock's wrist. The rifle is your controller turned by the **grip angle** (default -40°, muzzle down from the controller's forward). To change it, hold the **right stick in** and push it up or down while the rifle is in your right hand: 5° steps, kept between sessions. The rifle's origin is at your controller, so it moves 1:1 with your hand.
- **Support hand:** grip within about 30 cm of the forend. The bore runs from your grip hand to your forend hand, tilted 6° so the forend sits on that hand.
- **Lever:** v1.12.0: **B / Y** on the rifle hand only. Grabbing the lever loop and the down-flick no longer work it.
- **Forend only:** let go of the wrist while the forend is held, and the rifle stays exactly where it was in that hand. Grab the wrist again to shoot.
- **Shouldering (cheek weld):** bring the grip hand about 20 cm in front of your eye and 6 cm below it. Since v0.91.3 the stock only starts to pull in within about **8 cm** of that point (fully inside 2.5 cm; it was 14 / 4 cm). The stock pulls in, and your eye sits on the sight line over the forend hand: the buckhorn notch and the brass bead are level, 3 cm over the bore. The sights are zeroed at 50 m. Recoil pivots under the grip, or in your shoulder when shouldered.
- **Unchanged:** firing, the 7 + 1 rounds, loading from the belt pouch (v1.12.0: with A / X, see Load), the ballistics, the Dry Fork ammo counter, deer, the cabin rack, the Cub's floor holder and the back slot.
Some jobs on the boards are **hunting jobs**: a lodge, the elk camp, the ranch or the Dry Fork butcher wants one deer. The board says `1 DEER (~100-150 LB) - HUNT AREA ON THE MAP`, and the paper map circles the herd's forest in orange with a hoof. Hunting jobs pay well.

| | VR (Quest) | Desktop |
|---|---|---|
| Take the rifle | It hangs on the **cabin wall rack** (outside the cabin, by the door) and, once you've flown with it, in the **Cub's rack** on the right cabin wall. Squeeze grip on the stock's wrist. It flies into your hand (0.12 s). v0.77.1 / v0.77.5: the hand that takes the stock first gets **one fixed grip** however you reached for it: an upright trigger hand with the wrist along the stock, thumb on the far side of the wrist, index high in the guard, middle finger in the lever loop, ring and little fingers on the loop's back corner. The glove stays exactly where your controller is, and the rifle hangs off it by that grip (muzzle a little down and inward of the controller's forward). Hold the controller as you would a pistol grip; left-handed is the mirror image | **T** by a rack (T again: back on the rack, or slung on your back away from one) |
| Support hand | Squeeze grip with your other hand anywhere within about 15 cm of the rifle: it always takes the **one fixed forend grip** (a palm-up cradle under the forend). Bring the stock to your cheek: it settles into a virtual shoulder. Let go of the stock and the forend hand **stays on the forend** and holds the rifle there (v0.77.6). It can't fire or work the lever until a hand grabs the stock again. Held in one hand, the muzzle lags a little behind fast swings | (automatic) |
| Aim | Look down the rear notch over the bead | Hold **RMB** (aim down the sights) |
| Fire | Trigger, rifle hand only. The rifle's trigger follows your finger (v0.67) | **LMB** |
| Work the lever | Press **B** on the rifle hand (**Y** if it's your left) without letting go: it ejects the case, cocks the hammer and chambers the next round (v1.12.0: the flick no longer does) | **X** |
| Load | Squeeze on the **cartridge pouch** at your belt (front right, within about 10 cm since v0.91.2) for a round, bring it within about **25 cm** of the loading gate on the receiver's right side and press **A** (**X** if the round is in your left hand): it slides in (v1.12.0: touching the round to the gate no longer loads it). A full tube says MAGAZINE FULL and you keep the round. Keep squeezing at the gate and the next one comes from the pouch | **Z** (one round per press) |
| Ammo at home (v0.79.2) | None for sale: the carton on the stump by the cabin is empty. You start a new game with 20 rounds in the pouch (plus a full tube); after that, buy at Dry Fork | – |
| Buy ammo in Dry Fork (v0.70) | The **HARDWARE** rack in the Dry Fork strip hangar: a box of 20 .44-40 for $35 from your wallet, next to the rifle and binoculars, with a paper price tag. Grab or poke the carton (desktop: look at it and press **E**) to put it on the counter, then ring the brass bell to pay. The box lands on the counter; grab it and the 20 rounds go into your belt pouch (60 max). Up to 3 bought boxes wait on the counter, and they are saved. Ringing the empty bell still buys a box, as before | **E** at the rack stages a box, **E** on the bell pays. **Z** at the counter: takes a waiting box, else buys one |
| Sling / put down | Let go over your shoulder, muzzle up, to sling it. Let go at a rack to rack it. Let go anywhere else and it lies on the ground | T |
| Take it off your back (v0.71) | Reach behind or over either shoulder with either hand and squeeze grip. The zone runs from 30 cm above your eyes to 45 cm below, up to 42 cm to either side and 55 cm back; anywhere within 16 cm of the slung rifle works too. A short tick in the controller tells you you're in reach | T |
| Binoculars | They sit in a **holster on your left hip** (v0.77.10; reach down by your left side with either hand), and in the Cub they sit in a holder by your right knee. Grab them (one hand or two) and raise them to your eyes: the 7× view comes up with the eyepieces about 12 cm in front of your eyes and stays up out to 15 cm | **V** (toggle) |
| Field dress | Squeeze grip on a downed deer and hold for 3 s | Hold **E** by it for 3 s |

- **The rifle** is a Winchester 1892-style carbine (the full game's mechanics on the new model): 7 in the tube plus one chambered, 20 rounds in the pouch at the start. Hammer down means no shot until you work the lever. An empty chamber just clicks. The bullet flies at 400 m/s with drag and gravity, zeroed at 50 m (a little high inside that, dropping more and more past 100 m). It hits the ground, trees, the cabin, or a deer.
- **Deer** (v1.15.0: the proper Quaternius models, baked animation) graze in six forest herds (HOLLOW TIMBER, PINE FLATS, SPRUCE PARK, CEDAR GLADE, EAST WOODS and ELK MEADOW), about 20 deer and stags in all. They see you from about 35 m when you walk upright in the open, and less when you crouch (C) or keep still. A gunshot within about 320 m, or a low plane, sends the herd off running. A shot to the head or chest (just behind the shoulder) drops a deer. A body shot wounds it and it runs. Herds you scattered come back after a while.
- **Field dressing** only works when you have taken a hunting job ("NOBODY HAS ORDERED VENISON" otherwise). It turns the deer into a **VENISON CARCASS** of 100–150 lb (deer 100–125, stags 125–150) lying on the ground. It takes **two hands** (desktop: E with the hand truck), counts on the W&B, and is **perishable**: its freshness clock only starts once it is dressed. Set it on the customer's pad to get paid. You can cancel a hunting job until you have dressed a deer for it.
- **Binoculars (v0.77.10):** the 7× view is steady. It comes from where your head is this frame and is redrawn every frame. Your hands only nudge it slowly, up to 3°, so hand shake doesn't show. Let go and they go back in the hip holster.
- **Binoculars (v0.84.7):** in the headset the 7× view shows up properly now. Before, the headset stopped getting new frames while it was up, so the world froze or juddered.
- **Binoculars (v0.84.6):** no more flicker raising them. The 7× view comes up when the eyepieces are within 12 cm of your eyes and drops when you take them past 16 cm, and either change has to hold for about 0.12 s, so a wobble or a tracking glitch at the edge doesn't blink it. The view stays locked to your head; the slow nudge now follows where the binoculars themselves point, not the controller.
- **Binoculars (v0.84):** each hand holds them in one fixed pose, with the **eyepieces on the thumb side of your fist** (where your thumb and index finger meet). Raise that end to your eye like a telescope, with your forearm coming up from below, and the pair comes up the right way round, looking where your hand points. With two hands, each hand holds its own barrel in the same way. The 7x view still comes up when the eyepieces are within 12 cm of your eyes. (v0.77.6's "they always face your eyes, whatever the controller does" is gone.)
- **Binoculars (v0.65):** grab them with one hand, or put your other hand on the other barrel to hold them with both. Each hand wraps its barrel: the fingers curl until they touch it. With both hands the pair sits between your palms; let go with one and the other keeps them.
- **Binoculars** also show the distance to a deer or herd in the middle of the view, and a bush site you spot through them (within 1.5 km) goes on the map.
- Climbing into the Cub puts a rifle you carry (or one lying beside the Cub) in its floor holder (v0.77.12: it lies lengthwise on the cabin floor right of the front seat, muzzle forward, under a latch strap; reach in from the door and grab any part of it, and the latch flips open; let go over the holder to latch it back in), and the binoculars in their holder. They go back in the hip holster when you get out.


## Wildlife and camp dressing (v1.15.0 / v1.15.1)

- **Ambient animals:** elk (larger stags, not a hunting target), wolves, foxes and rabbits graze or wander in the woods and along the lakes. Birds wheel over the valley. Walk up, fire a shot, or buzz them in the Cub and they flee. They come back after a while.
- **Wolves at a swag camp:** roll the swag out at night (not in town or at the cabin) and a pair of wolves will keep a fair distance, circle and howl. Walk in closer than about 16 m, fire, or fly over them and they bolt. They do not attack. Daylight or packing the swag sends them off.
- **Camps:** the home cabin yard, the hunting cabin, Walt's ski shelf (off the landing, inside the wands), the airdrop sites and the bush strips now have a tent, a fire, sitting logs, crates and tools. The MIXED / 2D-ONLY tree setting is unchanged; the new trees and cover stay off the runways and add no new collision.

## Airdrops (v0.54)
Some board offers are **airdrop jobs** (blue AIRDROP badge): people at a place with no strip need supplies. The **STRANDED HIKER** on BALDY RIDGE, the **SURVEY PARTY** on EAST SPUR, the **FIRE CREW** on BURNT HILL, the **TRAPPER** in DEEP WOODS and the **CANOE PARTY** on the LOWER RIVER. The board says `AIRDROP TO THE ... AT ... (NO STRIP) n KM - n BUNDLES n LB`. The map shows an orange X with a smoke puff, and the kneeboard gives `DROP n KM  HDG nnn`. Accepting puts 2–4 streamer **bundles** (15–35 lb each) on the pad; load them like any cargo.

| | VR (Quest) | Desktop |
|---|---|---|
| Open the door | Both right halves: the upper window up under the wing, then the lower door down (see Windows and door) | **1** then **2** |
| Push a bundle out | Reach back, squeeze grip on a bundle, put your hand out through the open door and let go. It leaves with your hand's speed plus the plane's | **G** (the bundle nearest the door) |

- At the site, **orange smoke** goes up from a pot beside the X while your drop is on; you can see it from about 6 km, and inside 1.5 km you get a reminder. Come in low and slow into view of the X, and let go a little before it: the bundle carries your speed forward. Around 30 m above the ground at 28 m/s, that is about 50–60 m short.
- **Scoring:** within 10 m of the X is full marks. The share falls to 35 % at 150 m. A bundle more than 250 m off, or one in the water, is lost (worth nothing). Condition comes from the impact speed: a streamer bundle falls at up to about 24 m/s, and one that goes through trees is slowed but knocked about. A smashed bundle is worth half.
- The job pays when the last bundle is down: the job's pay × the average over all its bundles of (accuracy × condition). It's half pay if late. You can't cancel once a bundle is out.
- With the door shut (or only half open) G says to open it; in VR a bundle you let go inside the cabin settles back in.

## Fishing (v0.97)

Buy a rod, reel, line and lures at a tackle shop. The **Cutler** store has the full counter and a rod rack; **Dry Fork** has a small bench. Each item has a paper price tag. In VR, grab an item and it sits in a Pose Lab hand grip (it stays in your hand through the motion); poke it to put it on the counter, then poke the bell to pay (grab a staged item to put it back). On desktop, look at an item and press **E**, then **E** on the bell (unchanged). The rod rides behind your right hip, the net behind your left hip, and the creel on your pack.

| | VR (Quest) | Desktop |
|---|---|---|
| Take / put away the rod | Grip behind your right hip (the rod slot on your pack) / let go of the rod at that slot. v1.14.0: let go anywhere else and it drops and lies there; grip its blank to pick it up. Walk about 8 m away, or leave it out of sight more than 2.5 m away for 4 s, and it goes back on your pack by itself | **Q** (**T** puts it away for the rifle) |
| Cast | Hold the trigger (bail open, line pinned), flick the rod forward and let go of the trigger around one o'clock. Distance comes from tip speed and lure weight | Hold **LMB** to charge (0.8 s), release |
| Reel | Grip the reel knob with your other hand and crank it in circles (0.78 m per turn) | Hold **RMB** (1.6 turns/s; **Shift** 2.6) |
| Drag | Settings > CONTROLS > Fishing: drag | **−** / **=** |
| Set the hook | Lift the rod sharply when the bobber dips or the tip twitches (haptic tap) | **LMB** |
| Net / land | Grip the net behind your left hip and scoop the fish once it's tired and close. v1.14.0: the net is optional. Wind any fish right up to the rod tip (down to 0.5 m of line) and grab it with your free hand, any size | **E** when it says ready |
| Pull it in (v1.14.0) | Pulling the rod back past the drag no longer pays out line while the fish isn't running: the line holds its length and the fish (or a snagged hook) comes toward you. Then reel in the slack. A snagged hook dragged about 0.6 m along the bottom works loose. A fish running away still takes drag | Walk back / lift (**LMB**) |
| Drop a utility item (v1.14.0) | Let go of the rod, the landing net, the binoculars, the rifle or a pack tool (knife, flashlight, canteen, first aid, rope, tarp, camera, tackle box, field guide, flare, scope) away from its holder: it falls and lies where it lands. Let go at the holder: it goes straight in, as before. Walk about 8 m away, or leave it out of sight for 4 s, and it goes back to its holder by itself (pack tools go to their belt / chest slot or into the pack) | - |
| Swap hands (v1.14.0) | Grip an item you hold with your other, empty hand: it moves across to that hand on that hand's grip, and the first hand can let go. This works for pack items (a flashlight stays on), the rod (on its blank, not the reel), the net and a landed fish. Each hand must have held the item for 0.3 s first. The binoculars and the rifle keep their two-hand holds | - |
| Keep | Take it from the net and put it in the creel on your pack | **E** |
| Release | Lift it out, then dip it back in the water | **Q** |
| Eat | Hold it to your mouth for 1.2 s | **H** (also eats a kept fish) |
| Sell | Grip the hanging scales at a shop counter | Look at the scales, **E** |

- **Rigging** (Settings > CONTROLS > Fishing rows):
  - Tied on: spoon, spinner, soft plastic, dry fly, bait.
  - Line: 4 / 8 / 14 lb.
  - Drag: 1–10.
  - Bobber and sinker: on or off.
  - A bare fly barely casts; put a bobber on it.
- **Species and where to find them:**
  - **Rainbow trout:** lakes, rivers, creeks; shallow. Spinners and flies.
  - **Lake trout:** deep lake water, far from shore. Spoons.
  - **Arctic grayling:** creeks and rivers. Flies.
  - **Northern pike:** lake shallows. Spoons, spinners and plastics; use 14 lb line or it bites through.
  - **River salmon:** rivers, best at the Fish Camp Bar run.
- **Time and spots:** dawn and dusk bite best. The docks and the salmon run bite better.
- **The fight:**
  - Keep the rod up and let the drag work. Reel when the fish rests.
  - Too much tension for more than a quarter second breaks the line. Slack lets the hook pull out.
- **The sink (v1.11.10):** after the cast, close the bail (first turn of the crank) and let a spoon, spinner, plastic or bait sink: it swings down on its line in toward under the rod tip, and the line runs from the tip down into the water to it. Count it down to the depth you want, then reel. With the bail left open it still angles in and takes a little line.
- **Hooked fish (v1.11.10):** the hook sits in the fish's jaw. It runs nose-first, turns its head toward you as it tires, and comes in head-first when played out.
- **Keeping fish:** they stay fresh 8 game hours in the creel (6 kg) or 36 in the cooler (30 kg). When you fly, the creel goes into the cooler. Cutler pays full price at the scales; Dry Fork pays 80 %.
- **Lodge orders:** the FISH WANTED sign beside the LODGE board. Bring the fish within 6 m of the sign.
- **Hunger** drops 5 per game hour. Eat fish to restore it (+40 per kg). Below 10 % you walk slower.
- **Where to stand:**
  - The shore.
  - The docks on East Lake and NW Lake.
  - The **float deck:** step out of a floatplane on deep water onto the right float. Walk it bow to stern and fish off it. **Y / F** climbs back in.

## Reputation (v0.56)
Every customer remembers you: the town or crew at each strip, each bush camp's customer and each airdrop party. Each has a rep from 0 to 100, and everyone starts at **30 (NEW)**.

| Rep | Tier | Stars | What it does |
|---|---|---|---|
| 0–14 | UNHAPPY | ☆☆☆☆☆ / ★☆☆☆☆ | (nothing more, they just remember) |
| 15–34 | NEW | ★★☆☆☆ | normal pay |
| 35–54 | KNOWS YOU | ★★☆☆☆ / ★★★☆☆ | normal pay; Dry Fork at 55 opens Halvorsen |
| 55–74 | TRUSTED | ★★★☆☆ / ★★★★☆ | their jobs pay more: +1 % per 2 rep over 50 |
| 75–100 | REGULAR | ★★★★☆ / ★★★★★ | up to +25 % pay, and they **ask for you by name** |

- **What changes it** (the delivery message shows the change, e.g. `THE RIDGE CREW +5 REP, NOW KNOWS YOU`):
  - On time **+5**, with more than 40 % of the deadline to spare **+7**; late **−8**.
  - Special cargo and venison: condition counts, from +9 for perfect to −4 for broken or spoiled.
  - Heavy freight +1, and a request job +2.
  - Airdrops: +10 for bundles on the X in good shape, 0 for an average drop, −15 if all are lost; −8 more if late.
  - Cancelling a job: −2.
- **Requests:** regular customers (75+) turn about 40 % of their freight jobs into **REQUEST** jobs (gold badge, e.g. `"ASK FOR NEIL" - MAE AT THE FEED STORE`). A light request carries up to twice the load (at most 320 lb) and pays **+35 %** on top. Hunts and airdrops are never requests. Add `?pilot=NAME` to the URL to be asked for by another name.
- **Halvorsen station:** the Halvorsen Ag-Bio Station 4 board, across the gravel strip from the fenced compound in the NE, starts **closed** ("NO CIVILIAN CONTRACTS"), with a bar showing your Dry Fork rep. Reach **55 with DRY FORK FEED + SUPPLY** and they vouch for you: the board opens, shows on your map, and its jobs (and jobs to it) pay **+30 %**.
- **Where you see it:** each job board's footer shows that town's rep, stars, tier and pay bonus, and each offer shows its customer's stars. The kneeboard shows the stars (and REQUEST) next to each job's heading. The wrist and HUD show `REP <TOWN> <n> <TIER>` for the board you stand at, or in the seat for your next job's customer.
- Rep and the Halvorsen unlock are saved with your jobs. A new game (`?plane`) starts everyone at 30 again. R (reset the Cub) doesn't touch it.

## Fuel
- Two wing tanks hold 36 gal (136 L). Burn scales with power: full throttle empties them in about 25 minutes. Below 3 % the engine sputters, and at empty it quits. The fuel gauge and the W&B card show what's aboard.
- **Refuel at a red drum.** Since v0.55 there are four, and you pay for fuel as it flows. Prices: **HOME $6.40**/gal (left of the Cub's parking spot), **RIDGE STRIP $7.30**, **LODGE $8.90** and **DRY FORK $5.80** (the town depot, the cheapest). The drums away from home sit by the job board, and the paper map prints each price under the strip's JOBS square. Taxi to within 15 m of a drum, stop, and shut the engine down. Then:
  - VR (v0.73): get out and take the **nozzle** off the red drum (squeeze grip on it). It's on a 9 m hose that sags and lies on the ground. Carry it to a wing-root filler cap (the silver caps on top of the wing, either side of the cabin). Put the nozzle in and **squeeze the trigger** to pump, at about 3 L/s, paid as it flows. Let go of the trigger to stop. Let go of the grip and the nozzle stays in the cap; take it again to carry on. Pull it out and you get the receipt. Past 9 m it slips out of your hand. Drop it anywhere and pick it up off the ground, or let go by the drum to hang it back up. **v1.31.43:** the hose is 12 m. Past its length it goes taut and stays in your hand, and it only slips out 1.5 m past the end. Take the nozzle by its grip or inlet. Let go within 70 cm of the drum hook to hang it up. Dropped anywhere else, it lies flat and reels back onto the hook after 8 s.
  - VR (v0.77.7): the nozzle is a pistol grip (body, spout, red trigger lever, guard). Your hand holds it by the grip, fixed in your fist, with the spout pointing where your fingers point and a little down. The lever squeezes with the trigger. The hose drapes over the wing's leading edge and top and never passes through the wing. v1.13.0: it also lies against, over and round the fuselage, struts, gear legs, tyres, tail wheel and tail feathers instead of passing through them.
  - Can't reach the cap? (v0.72) Climb the Cub: walk into the dark **step plate** on the main-gear leg (44 cm up), then on to the **tyre top** (80 cm up). You step up on your own, eased over a moment. From the tyre, the cap is at chest height. Walk off and you drop back down. A hop (right stick up / Space) is a little higher next to the Cub (55 cm instead of 40).
  - Desktop: stand by a filler cap and press G. G again (or walking away) stops it.
- A reset (R, or the wrist menu's RESTART FLIGHT) keeps the fuel you have (and your cash). With under 5 gal aboard (main + aux) it tops up to 5 gal at the home drum price ($6.40/gal, at most $32), on the hangar account if you're broke (v0.79.2).
- When you stop, you get a receipt: gallons and cost. Away from home it is **cash only**, so the pump stops when you run out of money. The **home drum always gives you 12 gal on account**, even when you are broke past the hangar's credit limit. That is enough to reach any job and back, so you can never be stuck.

## Running costs (v0.55): oil, tach hours, wear, damage, the home hangar
The Cub keeps a log: tach hours, oil, tyre and brake wear, and gear and engine damage. Tach time runs 20× real time, so 3 minutes with the engine running is 1 hour.

| | VR (Quest) | Desktop |
|---|---|---|
| Buy oil, tyres, repairs, the 100-hour | v1.20.0: the **hangar catalog** on its stand inside the hangar (front right, under PARTS + SERVICE). Grip it to pick it up and read it in your hand; poke a price on the **left page** (SERVICE) with your other hand. Or poke it where it lies. A strip's fuel board works as before | Look at the left page and press **1-4**, or **E** to hold it up, then **1-4** (**,** / **.** turn the page, **E** puts it back) |
| The catalog (v1.20.0) | Let go of it over its stand and it goes back. Anywhere else it drops and waits (it goes back by itself once you're 40 m away, get in the Cub or the truck, or load a save) | Walk more than 6 m off while holding it up and it goes back on its stand |

- **The catalog's service page** (v1.20.0: it was the hangar board out front) shows avgas, tach hours, when the 100-hour is due, landings, oil, tyres, brakes and damage. Its four buttons are:
  1. Top up oil ($9/qt).
  2. New tyres and brake pads, priced by wear ($240 for tyres, $180 for pads, when fully worn).
  3. Repair gear and engine damage ($1,200 × gear damage + $2,600 × engine damage).
  4. 100-hour service with an oil change ($420). It resets the clock and takes a little engine wear off.
- At the hangar you can run an **account up to $600** (shown in red), and job pay clears it. Oil at home is never refused while it is below 4 qt. The Cub has to be parked nearby with the engine off.
- **Strip fuel boards** (Ridge, Lodge, Dry Fork) show the fuel price and sell oil ($10–12/qt), cash only. Repairs and service are done only at home.
- **Oil:** the sump holds 6 qt and the engine uses about 1 qt every 12 hours (more when the 100-hour is overdue).
  - Below 4 qt the oil pressure gauge drops and the temperature rises.
  - Below 3 qt the engine starts to wear. Below 2 qt you lose about a quarter of your power.
  - At about 0.3 qt it **seizes**: engine out. R recovers you to home, and a repair fixes it.
- **100-hour service:** a warning at 95 h. Past 110 h the engine runs rough (92 % power) and slowly wears.
- **Tyres** wear as you roll, skid under hard braking, and wear more on firm landings. Below 10 % braking is weaker. **Brakes** wear with use, and below 20 % they lose bite.
- **Hard landings:** above about 400 fpm at touchdown the gear bends (28 % at 590 fpm), and a bent gear pulls you to one side on the ground. Over about 790 fpm is still a crash.
- **A crash** costs salvage and a ferry home ($250 + $80/km from home) and damages the gear and engine. It can take you into debt.
- **The HUD and wrist** show a maintenance line only when something needs attention: OIL LOW, 100-HR DUE / OVERDUE, GEAR DMG, ENG DMG, TYRES WORN, BRAKES WORN, ENGINE SEIZED.
- Damage and wear only change what your controls do: a power cap on the throttle, weaker brakes, a rudder pull on the ground, or engine out when seized. A healthy Cub flies exactly as before.

## Plane upgrades (v0.57)
Parts are sold on the **right page (PARTS)** of the hangar catalog (v1.20.0: it was the parts board out front). They are cash only, and the tank, tyres and pod also need rep: Lodge 55, Ridge Crew 35 and Dry Fork 55.

| | VR (Quest) | Desktop |
|---|---|---|
| Buy / fit / remove | Poke the row on the catalog's right page | Look at the right page and press **1-7** (or **E** to hold it up, **.** for the parts page, then **1-7**) |
| Carry a part | Grip it on the hangar bench or floor | **E** by the part |
| Put it on | Hold it at the green outline on the Cub; it clicks on | **E** at the Cub |
| Tighten the bolts | Grip a bolt head and twist your wrist (270° each, ratchet clicks) | **E** once per bolt |
| Load / unload the cargo pod | By hand at the pod under the belly | **E** standing on the left side of the Cub by the pod |

- Fit and remove parts only at the home hangar: on foot, with the Cub stopped nearby and the engine off. Empty the pod before you take it off. Removed parts go back on the hangar floor, and fuel left in the aux tank is credited.
- **Long-range tank:** after the mains are full, the drum fills 16 gal of aux. With the master on, it feeds the mains in flight. The HUD shows `+x.x AUX`.
- **Tundra tyres 39":** roll easier on rough ground and take a firmer landing before the gear bends. They add a little drag.
- **Cargo pod:** holds 100 lb of light pieces that can't slide. It adds drag.
- **LED landing light:** brighter, wider and longer than stock. It uses the same landing-light switch.
- **COM radio:** customers call with offers (requests first), and being late costs half the rep.
- **Gear kits (v0.90), rows 6-7:** the **amphibious floats** ($7,800) and the **wheel-skis** ($2,600). Buy one, then press **FIT** and the hangar crew swaps it on while you wait. The Cub has to be home and stopped, the engine off, you on foot and the cargo out. Press **WHEELS** to go back to stock. You can fit only one kit at a time; the other one you own waits in the hangar. The kit, the kits you own and the amphibs' wheel position are saved.
- **Amphibious floats:** +250 lb and about 13 mph slower in cruise. The wheels retract into the floats:
  - **Wheels down** for land, **wheels up** for water. Switch with **;** (desktop), or in VR grip the blue-knobbed toggle right of the landing-light switch. It shows only with the floats on.
  - Landing on water with the wheels down flips the Cub. Wheels up on land, it sits on its keels and can't take off.
  - On the water it floats about 20 cm deep, and the water rudders steer with the pedals. At full power, flaps 15, stick back over the hump, ease forward onto the step, and it lifts off at about 52 mph after about 220 m. The East Lake is 420 m across and the NW Lake 340 m. The main river is 17 m wide.
  - You can't step out into deep water. Taxi in until the floats are on the sand (beach it) and wade ashore.
  - Three float sites come up as jobs once you own the floats: **East Lake Cove** (Fishing Lodge), **NW Lake West** (Canoe Outfitter) and **Caribou Reach** on the river (River Guides).
- **Wheel-skis:** +55 lb and about 4 mph slower. The tyres poke through the skis: on hard ground you roll on the wheels as usual, and on snow you slide on the skis, with lower friction and no brakes, so plan the roll-out. Two ski strips come up as jobs once you own the skis: **North Icefield** (Glacier Survey, flat, 1040 m) and **West Glacier** (Heli-Ski Hut, 5% slope: land uphill).
- **Water and snow effects (v0.94):** on the floats you get spray off the bows, a bow wake that spreads into a V, and a hiss of water that rises with speed. A water touchdown gives a splash and a ripple ring. On the skis you get snow puffs, ski tracks that stay for about 2.5 minutes, a hiss while sliding, and a soft whump on touchdown. These are looks and sound only.
- **Float jobs (v0.94):** the float sites ask for lodge boat motors and groceries on ice, paddles and canoe repair kits, and river guides' coolers and raft spares. Lake hops between two float sites carry fresh fish on ice or guests' gear.
- Every part's weight shows on the W&B card. With nothing fitted, the Cub flies exactly as stock.

## Dry Fork store shelves and Irma's post office (v1.31.88)
Hank's Dry Fork store is laid out on shelves now. Two rows of shelving make an aisle from the strip door to the back wall: **FOOD** (beans, chocolate bars, jerky) and **OUTFITTING** (Polaroid camera, first aid kit, signal flare, flashlight, cigarettes + lighter, tarp) on the left, **HUNTING** (Winchester, binoculars, .44-40 rounds) and **FISHING** (rod, reel, line, lures, bobbers, creel) on the right. Each item has a paper tag on the shelf lip with its name and price (OWNED / in the pouch / not yet when that applies). Hank's counter, the bell and the catalog binder are where they were. The tackle bench at the end of his counter is where catalog orders are laid out.

| | VR | Desktop |
|---|---|---|
| Look at an item | Grip it. It sits in your hand in a proper grip, and a card floats over it with the name, price, a short description and your wallet | Look at it + **E**. It is held in front of you with the same card |
| Buy it | Pull the **trigger** while you hold it. Pack items (food, camera, first aid etc.) stay in your hand; the rifle goes on your back, binoculars on your hip, rounds into the pouch, tackle into your kit | **B** |
| Put it back | Let go. It goes back to its place on the shelf | **E** again |
| Order from the catalog | Poke the catalog binder on the counter as before (every shelf item is in it), then the bell | Same, **E** |

Irma has moved to the other side of the store. She is the Dry Fork **postmaster** at the post office counter on the back wall (pigeonholes, mail sacks, parcels, a postal scale, a POST OFFICE sign). She is there all the time now. In the tutorial her table with Dad's box and the pack stands beside the post office counter.

## Shops and shopkeepers (v1.20.0)
Every shop in the three towns is furnished inside (stocked shelves, counters, tills, stoves, tables, lamps, pictures) and the general store, diner, gas station and feed store each have a keeper behind the counter: Cutler MAGGIE / LOU / EARL / DOT, Dry Fork IRMA / SAL / WES / OTTO, Hollis RUTH / BENNY / CLEM. HANK runs the hardware counter in the Dry Fork strip hangar (the rifle, binoculars, ammo and tackle) and GUS works in your own hangar. They turn to face you, wave and say hello as you walk in, and thank you when you buy something there (Gus: anything from the catalog). Houses, the sheriff's office, the church and the school are furnished too. Nothing to press: walk in.

## Townsfolk and emergencies (v0.58)
A customer stands at every job board. Walk up to them for a hello: their rep tier and where their story is. Deliveries move their story on (a NOTE after the delivery, and radio lines with the COM radio). Emergency call-outs come every 6–10 min; one runs at a time.

| | VR (Quest) | Desktop |
|---|---|---|
| Take a call-out | Poke the red EMERGENCY sign (Home, Ridge, Lodge, Dry Fork boards) | **4** at the sign |
| Take it by radio (COM radio fitted, master on) | Grip the radio's face (yellow ring) | **C** in the Cub |
| Hand your emergency to the state helicopter (−6 rep) | Poke the red sign again | **4** at the sign |
| Help a casualty to the Cub | Walk up to them (they lean on you and follow), then walk to the Cub's door | Same |
| Belt the patient in | Squeeze the rear seat **belt buckle** | **/** |
| Spot a search party | Binoculars | **V** |
| Drop supplies | Push a bundle out the door | **G** |

- **Where they are (v1.13.0):** call-outs come from all over the map now. A medevac is either at an airstrip or at a meadow out in the bush: 160 m of flat, dry, landable ground with clear approaches, marked by four orange panels at its corners and a windsock (named like MEADOW NE OF RIDGE STRIP). A search party is hikers on dry, flat ground or a canoe party on a river or lake bank, 2-12 km from Home. Pay grows with the distance (a meadow pays a little more). Story calls stay where they were, and saved call-outs load as before.
- The patient (v1.13.0) sits in the rear seat as a person (belt across their lap, blanket over their knees); a casualty waiting at the site sits up on the stretcher.
- **Medevac:** the patient boards only with the Cub stopped, the engine off and the rear seat clear. Their weight is on the W&B card. Their condition drops with time, faster with rough flying or no belt. Shut down within 90 m of the Dry Fork pad and Nurse Okafor takes over. Pay follows their condition.
- **Search-and-rescue:** the map and kneeboard show a 450 m search circle. Fly within 150 m below 260 m AGL, or use the binoculars, to spot the party (a red X on the map). Then drop a supply bundle within 60 m of them (not in the water) for 60 % of the pay. Or land nearby and walk up: one climbs aboard, and you fly them to the clinic for the full pay.

## Messages, wrist and kneeboard (v0.59.1)
- **Wrist (VR):** a long message wraps and pages, two lines at a time, every ~2.6 s. It stays up long enough to read to the end. The message comes before the maintenance and rep lines.
- **Kneeboard:** with three jobs plus an emergency call, all four fit. The emergency is listed first. REQUEST and the customer's stars are on each job's due line.

## Paper map
- It lives in the holder on the left cockpit wall. In VR, squeeze grip on it to take it, and grab the far edge with your other hand to open it out. Let go in the cockpit and it clips back into the holder.
- On foot you can carry it. Let go near the holder to clip it back, or anywhere else to drop it (pick it up off the ground with grip).
- Desktop: M holds it up in front of you, anywhere. M again puts it away.
- **Hold (v0.77.3):** your left hand always pinches the map's lower-left corner and your right hand its lower-right, with the thumb on the front in the cream border. With both hands it spans between them, so your hands never cover the map.
- **Turning it (v0.77.8):** held in one hand, the map turns exactly with your hand, like real paper pinched at the corner. Tilt or twist your wrist to angle it. It no longer turns itself to face you. In two hands it stays level between them, facing you.
- v0.51.1: the strips with a job board are gold squares marked JOBS. Each job you have taken draws a dashed line in its tag colour to its destination, which is ringed and labelled with the job's number and title.

## Kneeboard (v0.51.1)
- A clipboard on your left thigh lists your active jobs. For each one it shows the colour tag, the title and pay, FROM > TO, the distance and heading from the Cub to the destination pad, the pieces and weight, and the deadline or the special-cargo meter. It also shows where the cargo is: on the pad, in the Cub (STRAPPED or n LOOSE in red), or n/m delivered. It updates as you go.
- VR: squeeze grip on it to lift it up to your eyes; let go and it goes back on your thigh. v0.77.3: you hold it pinched by its lower-left corner (left hand) or lower-right corner (right hand), thumb on the front margin, so the page is clear of your hand. Desktop (in the plane): N holds it up, and N again puts it back.
  - v0.77.8: the clipboard turns exactly with the hand that holds it (pinched at the corner), so twist your wrist to angle it toward you. It doesn't turn by itself any more.
  - **v0.84 (Neil's photo):** you hold it at its lower edge near the outer corner (left hand lower-left, right hand lower-right), the edge in your hand like a handle: thumb on the front face, fingers round the back, forearm coming up from below. Held level in front of you, the page faces your eyes (tipped back toward you); raise your hand about 45° and the board stands upright facing you, clip at the top.
- **Pages (v0.64):** a tab bar along the top shows four pages: **1 JOBS** (the manifest above), **2 W&B**, **3 CUB** and **4 PERF**. v1.31.31: **CHECK** (the Cub's engine start / shutdown checklist) is the last page after them (after GOAL in a story game).
  - VR: pull the trigger of the hand holding the clipboard for the next page (it wraps round). That trigger doesn't work the brakes while you hold the clipboard; the other hand's trigger still does.
  - Desktop: with the clipboard held up (N), **.** goes to the next page and **,** to the previous one.
  - **W&B:** each station's weight and arm, the total against the 1750 lb gross, the CG and its limits, payload left, and the envelope graph with your current point, plus WITHIN LIMITS / OVER GROSS / CG FWD / CG AFT.
  - **CUB:** tach hours, landings, hours to the 100-hour, then bars for oil, tyres, brakes, gear damage and engine damage, the engine power cap and braking left.
  - **PERF:** weight, fuel on board, endurance in minutes of flying at 65% and full power (and at the current power with the engine running), and the V-speeds for this weight: stall flaps up and flaps 50, Vx, Vy, approach (1.3 Vs0), short field (1.25 Vs0) and Va. They are the book PA-18-150 speeds scaled by the square root of weight / 1750.
  - The bottom of PERF (v0.75) shows a METAR-style weather line, e.g. `HOME AUTO 00000KT 3000 -RA BKN012 OVC020`, and the trend (`BECMG LIGHT OVERCAST IN ~12 MIN`). There is never any wind (00000KT).

## Lights and time of day
- Landing light: grip the toggle under the panel (VR) or press L.
- Panel lights: the PANEL LT knob on the switch strip, far right. It needs the MASTER on. v1.13.0: it is a smooth dimmer. Twist it from OFF (a click) up to full: a light tick every 10 %, a stop at each end. A quick squeeze switches it off / back to where it was. K steps OFF / 25 / 50 / 75 / 100 %.
- Time of day is fixed, so there is no clock and no dusk to beat. Pick it in Settings → **Time of day** (EARLY / MORNING / AFTERNOON / LATE / SUNSET / NIGHT). A saved game keeps its time.

- **Day and night (v0.96):** the clock runs. **Settings > Day length** is 24 / 48 (default) / 96 real minutes for a whole day and night, or FIXED. **Time of day** sets the clock. The time is on your wrist, after the speed.

## Menu (v0.68.1)
- **Open it:** in VR, turn your watch wrist to your face (the dial wakes) and keep looking at it for 3 seconds (a thin ring fills round the dial; v1.31.7), then point at the little MENU pill under the card that comes up and pull the trigger (v1.31.16); the menu opens as a compact panel hovering over your wrist (v1.31.3). On desktop, press **Esc** (or **F2**); letting go of mouse-look with Esc opens it too. Close it with CLOSE, RESUME, MENU again, or Esc.
- **Pointing (v1.31.16):** point and pull the trigger. Whenever the menu is open (and the MENU pill is showing) your hand makes the pointing gesture by itself (index out, the other fingers curled); v1.31.18: an orange dot with a dark rim sits exactly on the tip of your pointing finger, drawn on top of the hand and the panel (it turns pale and smaller while the trigger is down), and a small ring marks the control your trigger would press. Select either way: pull the trigger (controller: the trigger of the pointing hand; tracked hands: pinch thumb to index) or tap with the fingertip (push it into the panel, the MENU pill or a tab; only a pointing hand taps, so a palm, a fist or the other fingers can't misfire, and one 0.3 s lock per hand means it presses once). The open panel always turns to face your face, whichever way the wrist is turned. The rifle doesn't fire while the menu is open. On desktop, click.
- Tabs along the top (the menu remembers the last one, `bp_menutab`). On the wrist panel each tab can have several pages: use PREV / NEXT at the bottom. Poking GAME again closes it:
  - **RESUME:** one big button back to the game.
  - **SAVE / LOAD:** SAVE NOW (the autosave), LOAD LAST SAVE, and 3 slots. Each slot shows its date and time, the nearest strip and your cash, with SAVE HERE and LOAD. The autosave line shows the same. NEW GAME wipes the autosave and starts again. NEW GAME, LOAD, and SAVE HERE over a used slot all ask you to poke again within 4 s to confirm. Loading restarts the page, so in VR press ENTER VR again.
  - **GRAPHICS:** every graphics row, plus the PERFORMANCE / BALANCED / QUALITY presets and the PERF strip.
  - **COMFORT:** comfort vignette, turning (snap 30° / 45° / smooth), stick on release, control labels, and RECENTRE + SET HEIGHT.
  - **CONTROLS:** dominant hand (RIGHT / LEFT: the watch and its MENU go on the other wrist, and your dominant hand points), haptics, and a quick button reference.
  - **AUDIO:** master, engine (engine, starter, prop wash, tyres), cockpit wind (v1.12.0), footsteps (v1.12.0), ambient, effects (clicks, shots, horn, shop bell, job cues) and music volumes. v1.12.0: sounds are positional (HRTF on a PC / PCVR, equal-power on a standalone headset) and each cockpit control has its own sound. **v1.28.0 sound pass:** the stall warning is a gated beep; tyres thump on touchdown (softer off the mown strip); the shop counter bell dings when you strike it; the supply-drop handle, a medevac patient and a charter passenger have rear-seat / cabin cues. CLASSIC is synthesized WebAudio; RECORDED uses the local CC0 pack (no downloads). A gentle high-shelf keeps the mix easier in a headset. No new sliders (the existing ones still apply); no gameplay wind; no new desktop keys.
- Settings are saved in this browser (`bp_gfx`). The slots are `bushpilot-save-slot1..3`.
- ` (backquote) still opens the old desktop settings list.

## Settings
- **VR (v1.31.3, the wrist watch):** your left wrist wears a watch (case, strap, glass face). At rest it is a dim round dial with the in-game time. Turn the inside of the wrist to your face, as if checking a watch worn face-in: the dial glows briefly, and if you keep looking at it for **3 seconds** (a thin ring fills round the dial; a look away shorter than 0.3 s is forgiven, a longer one starts it over) a card grows out of it with the time, your cash, `HDG / ALT / KT` and the messages; a small **MENU** pill sits under it (point at it and pull the trigger). The MENU panel (tabs above, 22 x 26 cm) hovers over the wrist. Point at a row and pull the trigger to step it to the next value, PREV / NEXT turn its pages, and CLOSE (or the amber pill again) to close it. Look away for 4 s and a menu left open closes itself. A message (GAME SAVED, a job update) shows at once as a small toast above the dial, without the 3 s. If no watch is on a wrist, the old 0.8 x 0.5 m board opens in front of you instead.
  - The rules below (v0.77.x) still describe when the watch wakes and sleeps; the screen layout they mention is now the card.
  - v0.77.4: the watch is on the **inside** of your wrist (palm side). Turn your palm up toward your face to see it: it shows when it faces you within about 45° and is within 0.6 m of the headset, and hides past about 57° or 65 cm. The back of the wrist, the stick and the throttle never bring it up.
  - v0.77.15: the wrist screen is turned 90°. On the left wrist it's turned clockwise as you look at it, and on the right wrist (left-handed setting) it's the mirror image. It now reads across the wrist with its top toward your fingers, so raise your forearm (fingers up, palm toward you) to read it upright. The MENU button is still just below it, toward your elbow.
  - It stays until you turn more than about 68° away or move past 0.75 m, so it doesn't flicker at the edge.
  - Pointing at the message screen itself does nothing, and a trigger already held when the pointer lands on a button doesn't press it (it presses on the pull).
- **Desktop:** **Esc** or **F2** opens the MENU board (v0.68.1), ` (backquote) opens the old settings list, **F3** toggles the FPS counter.
- Saved in this browser (`bp_gfx`). URL override for testing: `?gfx=shadows:2,grass:1`. **v0.86:** `?ground=a`…`e` picks a Ground style for a quick look (a = VALLEY, b = OUTBACK, c = TROPICAL, d = FACETED, e = GOLDEN). **v0.87:** `?gtex=1`…`5` picks a Ground texture (1 = MEADOW, 2 = RED GRAVEL, 3 = LUSH, 4 = PAINTERLY, 5 = DRY GRASS).

| Setting | Options | Notes |
|---|---|---|
| Shadows | OFF / LOW / HIGH | sun shadow map that follows you (v1.21.0: LOW 2048 px ±32 m, the default; HIGH 2048 px soft ±64 m) |
| Ground style (v0.86) | VALLEY / OUTBACK / TROPICAL / FACETED / GOLDEN | the colours of the land (just under Terrain shading). VALLEY is the original look and the default. Every style costs the same: only the ground's colours, its grain pattern and the dirt-road colour change. A switch fades in tile by tile over about a third of a second |
| Ground texture (v0.87) | GRAIN / MEADOW / RED GRAVEL / LUSH / PAINTERLY / DRY GRASS | real surface detail on the ground, about 3 m a tile (PAINTERLY 4 m). Each set draws one texture per surface: on green ground grass or leaves, on warm ground soil, gravel or straw, on grey ground rock. GRAIN is the original look and the default. Shows with Terrain shading FAST+GRAIN or FULL (FAST has no ground texture). The tile is drawn in the background, then swapped in, within a few frames. It pairs well with a Ground style: MEADOW with VALLEY, RED GRAVEL with OUTBACK, LUSH with TROPICAL, PAINTERLY with FACETED, DRY GRASS with GOLDEN |
| Render scale | 70–140 % | VR framebuffer scale. v1.31.32: lowering it applies live inside VR; raising it applies next time you enter VR |
| Foveation | OFF / LOW / MEDIUM / HIGH | Quest fixed foveation |
| Draw distance | NEAR / MEDIUM / NORMAL / FAR | chunks, rocks, trees and haze |
| Tree density (v0.88: was "Trees"; v0.78: was "Forest") | OFF / SPARSE / MEDIUM / FULL | how many trees |
| Trees (v0.88: was v0.78 "Forest" NORMAL / DENSE) | 3D ONLY / MIXED / 2D ONLY | **MIXED** is the default as of v1.25.0 (3D trees near you plus flat 2D billboards past about 270–500 m, thinning from about 2 km so the 2.6 km cut is a fade, not a pop). **3D ONLY** is the old default / old NORMAL. **2D ONLY**: every tree is 2D and about 1.5x denser, for fewer draw calls (23 vs 31) and about the same triangles. v0.88: close 2D trees fade smoothly by distance and no longer pop when you walk, turn or fly low. v0.92.1: their edges no longer shimmer (clean mips; with Anti-aliasing MSAA they use alpha to coverage). v1.15.1: MIXED / 2D ONLY still work with the new 3D pines (those swap to a cheap low-poly stand-in past about 110 m). A saved copy of the old default (3D ONLY + NORMAL 2D density) moves to MIXED + NORMAL once; anything you had changed is kept. |
| 2D density (v1.15.1) | NORMAL / DENSE / VERY DENSE / MAX | how thick the 2D forest is when Trees is MIXED or 2D ONLY. **NORMAL** stays the default (the v0.78/v1.15.0 count, ~50k) so PCVR submit stays within v1.23.1 + 0.5 ms; DENSE is about 2×, VERY DENSE about 3.5×, MAX about 6×, still four instanced billboard draws. Saved as `fdens` (a v1.15.0 graphics save without the key loads as NORMAL). |
| Grass | OFF / LOW / HIGH | instanced tufts around you |
| Clouds | OFF / NORMAL / HIGH | HIGH adds a second drifting layer |
| Haze | LIGHT / NORMAL / THICK | fog distance |
| Weather (v0.75) | OFF / ON | haze, cloud deck, valley mist, light rain + its sound. OFF = always the clear-sky look |
| Anti-aliasing | OFF / MSAA | applies after a reload |
| Refresh rate | AUTO / 72 / 90 / 120 | Quest 3 |
| Haptics | OFF … 100 % | controller buzz |
| Item weight (v0.92, CONTROLS tab) | ON / OFF | VR: what you carry has weight. Cargo, drop bundles, hangar parts and the rifle trail your controller a little when you swing them (heavier = more: about 1.4 cm for an 8 lb parcel and 3.6 cm for a 55 lb bag in a quick 30 cm swing, never more than 6 cm / 15°) and sag by their weight (7 mm for the rifle, 2.4 cm for a 50 lb sack). Your glove stays on the item. A two-hand piece takes half its weight in each hand; the rifle in two hands trails less, and **none when shouldered**, so the cheek weld and sight line are exact. Rounds, binoculars, maps, the mic and cockpit controls weigh nothing. It is only drawn that way: every grab, aim, load and drop still works from where your controller is. Default ON; OFF is the old feel |
| Comfort vignette | OFF / LIGHT / STRONG | darkens the edges while you move or turn on foot |
| Turning | SNAP 30° / SNAP 45° / SMOOTH | right stick, on foot |
| Water (v0.98) | SIMPLE / FULL | FULL: stony river beds seen through the water, finer ripples, a foam lap along the lake shores (v1.21.0). PERFORMANCE uses SIMPLE |
| Colour (v1.21.0) | FLAT / FILM | FILM (default): sun-lit highlights roll off softly instead of clipping to white, colours a little richer. Worked out per pixel in every material, no extra pass, so it costs nothing in VR. FLAT is the old look |
| FPS counter | OFF / ON | fps, ms, CPU ms, draw calls and triangles, lower left of your view (v0.98: on the COMFORT tab) |
| Time of day | EARLY … NIGHT | fixed sun position (default MORNING) |
| Stick on release | STAYS / CENTRES | VR: what the stick does when you let go. Default STAYS (v0.49.1): it holds where you left it, and grabbing it again carries on from there |
| Control labels | OFF / ON | VR: the name and state of the control by your hand |
| Gloves | SAGE / BLACK / TAN | v0.49 flying-glove colours: sage Nomex back with tan leather palm (default), all black, or tan with brown leather |
| Body (v1.10.12) | HANDS ONLY / ARMS / FULL | your own IK body under the gloves (default FULL). ARMS: the arms only (no torso or legs). Auto quality drops its shadow at step 4 and goes to ARMS at step 5 |

- **Cub + building light (v0.95)**, GRAPHICS tab, last row: PER-VERTEX (cheaper) or PER-PIXEL (the default from v1.21.0). It goes per-pixel by itself with Shadows on, the landing light or torch on, or the panel glow lit (that one is the Cub only). Use it to A/B the GPU cost in the headset.

## Saving
- Autosaves every 30 s, when you land and stop, and when you close the tab or take the headset off. It saves where the Cub is parked, the fuel, the time of day, and whether you were aboard or on foot (and where).
- v0.50 also saves the wallet, the game clock, every board's jobs, every piece of cargo (on the ground where it lies, or in the Cub on its seat or in the bay) and the straps. It saves soon after you take, load or set down anything, and straight away when you get paid. A v0.45–v0.49 save still loads, with a fresh $150 wallet and new boards. v0.51 also saves the special cargo state (damage, freshness, how upset the animals are). v0.53 (save v53) also saves where the rifle is, its magazine, chamber and pouch, and your hunting jobs. v0.56 also saves every customer's rep and the Halvorsen unlock (an older save loads with everyone at 30).
- v0.45 uses a new save key (`bushpilot-vr-blank-v1`), so older saves are left alone and never loaded.
- `?nosave` plays without saving. `?plane` starts a new game in the seat instead of beside the Cub.

## Frame rate (v0.48)
- Poke the wrist MENU pill to open **Settings** (GRAPHICS tab, last page). The pill and the card only show while you turn the wrist to your face (v0.68, v1.31.3); the dim dial and the survival gauges are always there. A live **PERF** strip sits above it, updated twice a second:
  - line 1: fps, frame ms (and the worst frame), CPU ms, draw calls and triangles; green means on budget, red means over;
  - line 2: the foveation the XR layer reports (`FFR 1.00`, or `UNSUPPORTED`), the layer type and its framebuffer size, the refresh rate (and what the headset offers), MSAA and the render scale;
  - line 3: what Auto quality is doing (step, view %, forest % / distance %, shadow rate), how many scenery instances are drawn, and whether the ground is vertex-lit.
- **PERFORMANCE**, **BALANCED** and **QUALITY** (v0.68.1: full scale, full terrain, low shadows, grass, far draw distance) buttons are at the bottom of the GRAPHICS tab. BALANCED is the default (v0.93): 100 % render scale, foveation HIGH, 90 Hz, everything else NORMAL, Auto resolution ON. **v1.21.0 (PCVR):** BALANCED now has Shadows LOW, Terrain shading FULL, per-pixel Cub + building light and Colour FILM (it was no shadows, FAST+GRAIN, per-vertex). A saved copy of the old BALANCED moves to the new one once; anything you had changed is kept. The GRAPHICS tab has two columns of 11 rows. PERFORMANCE is the cheapest: 80 % (v0.93; all presets are 90 Hz, QUALITY is 120 %), FAST ground, sparse forest, near draw distance, no clouds. A render scale change takes effect the next time you enter VR.
- To find what costs the most, change one row at a time and watch line 1. **Terrain shading** (FAST / FAST+GRAIN / FULL), **Tree density** (OFF / SPARSE / MEDIUM / FULL), **Trees** (3D ONLY / MIXED / 2D ONLY, v0.88), **2D density** (NORMAL–MAX, v1.15.1), **Clouds**, **Haze**, **Draw distance** and **Anti-aliasing** (needs a reload) are the big ones.
- **Auto quality** (v0.93, was Auto resolution; default ON): if frames run over budget for more than a second, it steps down, giving up detail before sharpness. Steps 1–2 thin the forest (80 % / 60 %) and bring its detail distance in (85 % / 70 %), force foveation HIGH, and at step 2 refresh the shadow map every 2nd frame. Only then does it shrink the eye viewport (90 %, 80 %, 70 %; shadows every 3rd frame from 80 %). After about 10 s on budget it steps back up, and it waits longer if it keeps bouncing. Line 3 shows `(not supported here)` if the headset ignores the viewport scale; the forest and shadow steps still apply.
- The landing light makes the ground per-pixel lit again, because it needs that to light the ground. **v0.85.1:** with Shadows LOW / HIGH only the ground tiles and scenery cells the shadow box touches are per-pixel lit and take shadows; the rest of the ground stays on the cheaper vertex-lit look, which renders the same colours, so there is no seam. **v0.89:** the 3D trees, rocks and town buildings/props cast shadows only near you too (inside the shadow box), so the shadow pass draws a fraction of what it did and the picture is unchanged.
- **v0.81:** lighter frames on Quest with nothing to set and no visible change: single-pass strip ribbons and rain shafts, a fuel hose that sleeps on its hook, vertex-lit DENSE forest sprites drawn after the scenery, far less per-frame garbage (on foot it's down from about 440 KB to 180 KB a frame), static scenery that doesn't rebuild its matrices, canvas textures uploaded before the eye pass, and no stencil buffer.
- `?nobatch` turns off v0.47's static mesh batching and `?tile=N` turns on v0.47's tiled forest (both for comparing). F3 toggles the desktop FPS counter, Esc / F2 opens the MENU board and ` the old settings list; both have the presets.

## Strips (v0.78.1)
- The strip surfaces are softer in colour (less saturated, a little darker) and their edges fade into the ground instead of ending in a hard line. You can still pick every strip out from about 2 km. The home strip keeps its white threshold bars and aiming blocks.

## Propeller (v0.77.14)
- Stopped or cranking you see the two solid blades. From about 300 rpm a see-through disc fades in. Above 650 rpm only the disc is drawn: a faint grey sweep with two soft streaks, and a faint yellow arc where the painted tips run. You can see through it in VR and on desktop.

## Parking brake (v0.77.11)
- v0.84: it sits on a small black bracket plate hung from the switch strip's lower edge (it used to float in mid-air), and it gets the yellow ring like every other control.
- A black T-handle under the left of the panel. VR (v0.84.5): grip the T-bar with either hand. Your glove closes round it and the handle slides with your hand along its shaft, up to 5 cm out of its sleeve. Past 80 % it clicks in to the set detent; push it back under 20 % and it releases. Let go part-way and it springs to the nearest detent of the state it's in. The yellow ring follows the handle as you pull it out (v0.85). Desktop: **\\** toggles it in the seat.
- v1.14.0: its yellow ring and grab zone reach 6.5 cm (was 5 cm), with a slightly bigger ring.
- A red lamp beside it and PARK BRAKE on the status line show it's set. It's off by default and isn't saved.
- It holds both main wheels only with weight on them. In the air it does nothing. A full rudder pedal still frees that side a little (the toe brakes are differential).


## v1.18.0 changes to how you play

| Do this | Where / how |
|---|---|
| Buy the rifle ($180) or binoculars ($45) (v1.22.0, grip v1.23.0) | Dry Fork hardware: on a free-standing rack on the customer side of the counter, with paper price tags (a box of ammo sits on the same rack). VR: grab an item and it sits in a Pose Lab hand grip (it stays in your hand through the motion); poke it to put it on the counter, then poke the bell to pay. Desktop: look at it and press **E**, then **E** on the bell (unchanged). The rifle is then slung on your back (T), the binoculars on your belt (V) |
| Reload | Bring a round to the gate and it loads (empty action: it chambers). A / X near the gate still loads too |
| Wrist watch (v1.31.3) | Time, money, heading / altitude / speed, messages, MENU, survival gauges. Everything else (jobs, fuel, engine, clock, warnings) is on the clipboard's JOBS page |
| Bushes | Settings > Graphics: Tree density and 2D density now thin and thicken the 2D bushes too |
| Home cabin | The door faces the strip (west); the rack, crate, camera stand and yard moved with it |


## v1.19.0 / v1.20.1 Walt's pickup truck

| Do this | VR | Desktop |
|---|---|---|
| Get in / out | Y within about 2.5 m of the cab (it opens the door); stop first to get out | F |
| Open / shut a door | Grab its handle (outside on foot, inside in the seat) and swing it; a tap without moving it still toggles. It latches when it comes back to shut | O (the driver's door) |
| Ignition | Grab the key (on), twist and hold to crank; grab it again to switch off. Starts in P or N only | K (on + crank; again = off) |
| Gear lever P R N D | Grab the knob on the right of the column and pull it down / push it up | X down (toward D), Z up (toward P) |
| Steer | Grab the wheel rim, one or both hands (hand-over-hand works); left stick if no hand is on it | A / D |
| Gas / brake | Right trigger / left trigger | W / S (Space brakes too) |
| Headlights | Grab the knob left of the wheel: a tap toggles, a pull turns them on, a push turns them off | L |
| Wipers | Grab the switch in the middle of the dash: a tap toggles, a flick down turns them on, a flick up turns them off | J |
| Horn | Grab the wheel hub, or B | H |
| Recenter | X / A | Home |

- Yellow hover rings and a label tag (the same style as the Cub) show which control a squeeze will take, in VR, when you are in the truck or beside it.
- A new story starts in the truck out on the ridge at dawn: the first GOAL is to drive the gravel ridge lane down to Walt's gate and park on the marked pad in the car park at the cabin (v1.31.31: on the south side of the home road just before the cabin, white logs, a stop log, the sign; it was beside the hangar). The lane is dashed on the paper map. Old saves (from before v1.20.1) have the truck already parked on that pad, nose in, engine off, in P. A save made in v1.20.1 keeps it where you left it.
- Getting out shifts it into P. Engine and lights are saved with it.
- **v1.31.42 packages:** job parcels and Dad's box can sit in the cab or the tray, the same carry-and-place flow as the Cub. Ghosts show those zones only while you are carrying a package. The letter on the seat and the truck's sounds are unchanged.


## Tutorial (new story only) - v1.31.34
Soft objective line low in the view; MENU > GAME > TUTORIAL has SHOW OBJECTIVE, SKIP THIS PART, SKIP TUTORIAL, REPLAY. Steps after the fox: walk to Irma (reward: flashlight, $120) > accept IRMA'S PARCEL on the Dry Fork board (desktop 1-3) > load it on the rear seat, strap (desktop /) > fly to Table Mesa, land on the yellow pad > master on, key the mic (VR: hand mic trigger; desktop: hold ') when the radio lamp blinks > fly home > look round the hangar (clipboard CHECK and NOTE pages, the catalog, the fuel drums, the job board) > read Walt's note on his desk.

## Tutorial round 3 - v1.31.51
Each chapter opens with a GOAL panel: VR point the orange dot at OK and pull the trigger (or hold 0.6 s); desktop Enter. The goal stays on the clipboard's OBJECTIVES tab above what to do now. Order: Pete's letter > drive to the cabin > the cabin (photo, logbook, cork board, bank letter) > pick up the ringing radio (grab / point + trigger / desktop E) > Dad's Field Guide on the bookshelf (grab / desktop E or L), open it, turn two pages > walk round the Cub > fuel > fit the radio > climb in, clipboard CHECK, start > fly to Dry Fork > Irma's pack > the fox > report back to Irma > Dad's box to the cabin bench, open it > pick a job on the home board > take off: Pete's last call ends the tutorial.

## Tutorial rework - v1.31.37
New story: Pete's letter on the truck seat > drive and park at the cabin > go into Dad's cabin: pick up the photo, read the logbook to its last page, read the bank's letter, look at (or point at) the cork board > wait by the radio on the bookcase: Pete talks (subtitles over the radio) > walk round the Cub. A soft glow marks each next thing, with a short label at it; the objective line also goes to the clipboard's OBJECTIVES tab. MENU > GAME > TUTORIAL > REPLAY starts this flow.
v1.31.40, after Pete's call: walk round the Cub and point at (desktop: look at) each glowing part > fuel: nozzle off the red drum into the wing cap where the ghost nozzle sits, squeeze (desktop: stand at the cap, G) > pick up the hangar catalog: the radio is fitted free > climb in: the clipboard opens on CHECK, follow the glow; the RFM tab is pointed out for take-off and landing > at Dry Fork point at Irma (desktop: look, E), answer by pointing at a reply (desktop 1-3), grab the pack on her table > her favour as before > Dad's box on the back seat: fly home, take it (point / grab / E), carry it into the cabin to the ghost on the bench, pull the red tab (point / grab / E), take the torch and the knife.

**v1.31.46:** in the walkaround, the yellow spotting circle closes round the Cub part you point at (desktop: look at) until it is checked.

**v1.31.45:**
- A long guidance line waits for **OK**: VR, point at it and pull the trigger, or hold the point; desktop, **Enter**.
- A faint glow at the edge of your view points toward an objective you are not facing.

**v1.31.44:**
- At Dry Fork, **wave** at Irma to talk (VR: a hand at shoulder height, swept side to side). Pick replies with the pointer, or hold the point on a reply. Desktop: E, then 1–3.
- Her favour and, later, her thanks with Dad's box come in her talk card.
- After the fox: open your **clipboard on its LOG tab** for 2 s. Then take the **Field Guide book** out of your pack, open it (VR: trigger; desktop: L) and turn two pages (VR: trigger or a chapter tab; desktop: , and .). Then go back to Irma.

v1.31.41: the cabin photo, the logbook and Pete's lines name Dad's Cessna 185 Skywagon (the Cub at home is yours). The hangar corkboard is titled SEARCH FOR DAD. After the walk-round and refuel, Pete's radio is on the hangar bench: carry it to the Cub (a ghost on the mount) and bolt it in, still free. Irma's talk-card lines are spoken, the card staying as the subtitle.

v1.31.42: no auto-opening rear door. You can take Dad's box off the Cub, put it in the truck's cab or tray (ghosts while you carry it), drive to the cabin, and carry it in to the bench.

## Shop catalog - v1.31.35
A red binder stands on the counter at Dry Fork hardware and at Cutler's store. VR: poke a row to put the item on the counter, poke it again to put it back, poke PAY (or ring the bell). Desktop: look at a page, 1-6 a row, 7 previous page, 8 next page, 9 pay. The old way (take the item off the shelf, bell) still works.
