# stationlot (Fable run): refine

Judged by eye, render beside rectified photo through the earlier run's 38 rig cameras (`check_render.py light`, 480 px, Blender 4.5
Cycles GPU), plus brightness patches (`scripts/patches.py`, render/photo). Size L/M/S = how much it shows from 1.3 m.
Judged by the builder itself, not by a fresh agent: treat "closed" with that in mind. Layout was taken over from the earlier run
(its rounds 0-4) and not re-checked beyond these pairs and three video frames.

## Before round 1: candidates through the same light
- Trees: 7 library trees side by side (`renders/tree_thumbs.jpg`): all sparse and gnarled -> crown built from library leaf sprays.
- Cars: BMW27 demo car, Quaternius SUV and pickup side by side (`renders/car_thumbs.jpg`): BMW reads as a real car; the two
  low-poly models read as toys at 5 m.

## Round 1 (9 cameras: u+00_v-01 x4, u+04_v-01_pv, u+04_v-05_mv, u+08_v-05_pu, u-04_v-01_pv, u-08_v-05_mu) `renders/refine_1`
Reference re-read: pale warm-grey asphalt; yellow-green mowed lawn; young trees with dense, light yellow-green crowns nearly touching;
solid green behind the north row; glossy cars with dark glass, mostly silver/grey SUVs and sedans, red pickups, one yellow sports car.
Patches: asphalt 0.95-1.04, sky 1.04-1.08, lawn 0.67-0.79 (too dark).

| # | item | photo | difference | size | status |
|---|---|---|---|---|---|
| 1.1 | leaves | u+04_v-01_pv, u-04_v-01_pv | crowns dark olive (about half the photo's brightness) | L | closed r2/r3: value 1.7 -> 2.4, hue 0.5 |
| 1.2 | strip trees | u+00_v-01_pu | too big and heavy (6 m, 440 sprays): hide the cars and the sky | M | closed r2: 4.4-5.3 m, 330 sprays; still denser than the photo (open, S: asked for dense) |
| 1.3 | lawn | u+00_v-01_pv | too dark and too green (0.67-0.79) | M | closed r2: 0.89-1.01 |
| 1.4 | SUVs | u+04_v-05_mv | low-poly SUV: faceted, grey slab at the back, reads as a toy | L | closed r3: crossover derived from the BMW mesh; low-poly only beyond u +-14 |
| 1.5 | horizon | all | no pale band left: belts close every direction | - | closed (was 3.3 of the earlier run) |

## Round 2 (same 9 cameras) `renders/refine_2`
Patches: lawn 0.89-1.01, asphalt and sky unchanged.

| # | item | photo | difference | size | status |
|---|---|---|---|---|---|
| 2.1 | leaf hue | u+04_v-01_pv | too yellow (hue 0.47, value 2.6) | M | closed r3/r4: hue 0.5, value 2.4 |
| 2.2 | SUVs | u+04_v-05_mv | as 1.4 | L | closed r3 |

## Round 3 (9 cameras `renders/refine_3a`, then all 38 `renders/refine_3`)
| # | item | photo | difference | size | status |
|---|---|---|---|---|---|
| 3.1 | crossover paint | u+04_v-05_mv | derived car kept the demo file's orange paint (mesh copied before the paint slot was replaced) | L | closed r3 (second render) |
| 3.2 | pickups | u-04_v-05_mv, u+04_v-01_pv | low-poly pickup: grey box with a red band, toy-like at 3 m | L | r4: inside the area a large red crossover stands in (`_standin_crossover`); **wrong kind, open** |
| 3.3 | footbridge | u-08_v-05_mu | flat dark slab; photo: steel truss with a glazed band and a tower with a pointed roof, nearer and larger | M | open (not touched in this run) |
| 3.4 | station building | u+04_v-05_mv | windows, trim and porch added; still smaller and plainer than the photo, no platform canopy, no train | M | open |

## Round 4 (video check, then all 38 cameras: `renders/refine_4/sheet_0..3.jpg`; sheets 0 and 1 looked at, 2 and 3 only in round 3)
Patches: asphalt 0.92-1.06, sky 1.04-1.08, lawn 0.89-1.01. Two patches fall outside 0.6-1.4 by where the box sits, not by light:
`u+00_v-01_pu lawn_left` 0.54 (the box covers cars and tree shade in the photo, tree shadow in the render) and `u+00_v-01_pv sky_top` 0.72 (a crown covers the sky box in the render).

| # | item | photo | difference | size | status |
|---|---|---|---|---|---|
| 4.1 | trees right of the aisle (+u) | video 0.5 s, 11.5 s | belt stood on the fence line and hid the fence | M | closed r4: moved to v -20..-24.5 |
| 4.2 | brick building | video 0.5 s | twice the photo's apparent size | S | closed r4: moved from u 96 to u 128 |
| 4.3 | cars, kind | every -v / +v view | every sedan is the same BMW coupe, every SUV its stretched derivative; no make matches | L | open (two CC0 real-looking shapes only) |
| 4.4 | cars, detail | u+00_v-05_mv | plates are black rectangles, no roof rails, wheels all one design | S | open |
| 4.5 | strip trees | u+04_v-01_pv | crown denser and more even than the photo's airy crown; fine feathery leaf instead of broad leaf; trunk straighter | M | open (built tree, no matching library tree) |
| 4.6 | lamp | u+04_v-01_pv | lantern on a straight post vs acorn lantern on a curved bracket | S | open |
| 4.7 | lawn | u+00_v-01_pv | even texture: no clover, no worn brown edge; soft dark line where lawn meets asphalt | S | open |
| 4.8 | asphalt | u+00_v-05_mv | cracks and sealed patches fainter than the photo | S | open |
| 4.9 | small things | u+04_v-01_pv | flag, yellow road sign, no-parking sign, far cars and houses missing | S | open (left out) |

Stop: four rounds; round 4 closed two rows. Open big rows: 3.2 pickups (no real-looking CC0 pickup found in the time) and 4.3 car
makes. Open medium rows: 3.3 footbridge, 3.4 station building, 4.5 tree kind.
