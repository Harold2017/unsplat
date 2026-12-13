# boat_launch - Refine log

Check tool: `agentic_recon/tools/check_render.py`, `light` mode, Blender 4.5.17, GPU 0. Pairs are photo | render through the same rig camera.
Rounds 1, 3 and 4 (last): all 102 cameras. Round 2: the 24 cameras affected. Round 4's first pass (12 affected cameras) is in `refine_4_affected/`. Sheets in `refine_<n>/`.

## Layout check (first build)
All 102 cameras, plain blocks (`block_check/`, sheet 5 kept as `block_sheet.jpg`). Ramp, both docks, piles, sign post, kerbs and lamp
posts sit on their photo positions. Layout corrections taken into round 1: no raised kerb on the ramp's east edge (photo shows a flat
joint), north-west bank lower and further away, a mound in the gravel that is scan noise flattened. After that the layout was fixed.

## Difference rows
| # | round found | size | difference (photo -> rebuild) | fix | state |
|---|---|---|---|---|---|
| 1 | 1 | big | ground 0.4x as bright as the photo (asphalt 0.41, concrete 0.38) | sun 5.5 -> 12, sky light x2 | closed r2 (0.90 / 0.83) |
| 2 | 1 | big | sky grey-white at the horizon, photo deep even blue | standard display instead of AgX, clear-sky model mixed with flat blue for the camera | closed r2 (1.14 high, 1.29 low) |
| 3 | 1 | big | library tree sources rendered at the origin (a tree standing on the lot) | library collection hidden from render | closed r1 |
| 4 | 1 | big | tree lines: sparse dark trees with bare trunks; photo dense bright foliage | green canopy masses behind the library trees, more trees | open - masses read as bushes, not trees (no dense broadleaf model in the library) |
| 5 | 1 | big | far hills pale flat green (mint in r2-r3 after the sun was raised) | darker tone r4 | part - colour closer, still smooth ridges with no trees or houses |
| 6 | 1 | big | water 0.19x (dark); milky turquoise in r3 (0.84) | reflections see the bright sky; darker body colour r4 | part - 0.54 in r4, hue right, darker than the photo |
| 7 | 1 | medium | asphalt cracks: long dark net; photo few fine cracks | wider cells, paler lines | part - still more regular than the photo |
| 8 | 1 | medium | ramp wet pattern: mottled all over; photo one dark wet band near the water on the west half, dry centre | wetness follows distance to water, larger patches | part - band shape differs |
| 9 | 1 | medium | east bank plants: dry brown twigs; photo lush yellow-green weeds | green weed clumps under the shrubs | part - clumps are built stand-ins |
| 10 | 1 | medium | bollards too close to the camera and too thick (v040) | positions re-read from v040, radius 0.09, 4 posts, plank and pipe stub moved | closed r2 |
| 11 | 1 | medium | gravel too dark, then 1.69x too bright in r2 | tint set between | part - 1.26 in r3/r4, inside 0.6-1.4 |
| 12 | 1 | medium | gravel mound that is not in the photos (v013, v040, v058) | flattened in the gravel surface r3 | closed r3 |
| 13 | 2 | medium | sign post: big yellow cap, plates face sideways; photo plain timber top, plates face the lot | cap removed, plates turned and lowered | closed r3 (plates are generic, no text) |
| 14 | 2 | medium | canopy / weed masses are smooth domes | rough displaced surface, darker | part - faceted lumps, still not foliage |
| 15 | 2 | small | dock deck darker than photo (0.85) | lighter plank tint | closed r3 (1.00) |
| 16 | 2 | small | grass island even lawn green; photo patchy, dry | duller tint | part - no bare patches |
| 17 | 1 | small | kerb of the gravel shore thicker than in the photo | - | open (not changed, time) |
| 18 | 1 | medium | parked cars, houses, red sculpture, bench missing | left out on purpose (no free real model in the library) | open by decision |
| 19 | 1 | small | chipped paint on bollards: blotches larger than the photo's chips | finer pattern | closed r2 |
| 20 | 2 | small | dark wet patches on the lot (v056, v049) missing where the photo has them | pattern is random, not placed | open |
| 21 | 3 | medium | piles: white caps and black hoops, too thick; photo plain slim timber poles, a second pole further out on the west dock | caps and hoops removed, 0.8x radius, far pole added (position guessed) | closed r4 |
| 22 | 3 | small | bollards: four, upright; photo three, leaning, hollow steel pipe with rust | three, leaning, more chips | part - still solid and clean-edged |
| 23 | 3 | medium | docks: plain slab with black band; photo plank deck on black float tubs, hinged gangway, cleats | - | open (time) |
| 24 | 4 | small | grey slab left of the bollards in v040 that the photo does not show (asphalt beyond the kerb reads as a raised plate) | - | open, not investigated |

Rows: 24 opened, 9 closed, 9 part, 6 open (4 for time or missing models, 1 by decision, 1 not investigated).

## Light check (round 4, render / photo, linear brightness on matching patches)
asphalt near 0.90, asphalt far 0.98, concrete ramp dry 0.93, ramp wet 0.87, water 0.54, gravel 1.26, sky high 1.14, sky low 1.18, dock top 1.00.
Water is the one patch outside 0.6-1.4. The patches named veg east, trees south and hills were placed badly (they sample asphalt/sky in the photo) and are not evidence.

## Close crops (three worst objects)
`crops.jpg`: bollards from 3 sides (v024, v040, v011); sign post from 2 (v085, v099); west dock pile from 2 (v068, v039).
No rig camera within 22 m sees the sign post or the pile from a third bearing more than 50 deg away from the other two. All crops checked not black (means 76-165).

## Most visible remaining differences
1. Trees and banks: lumpy green masses plus sparse library trees; the photos show dense broadleaf woods and lush weeds.
2. Ramp: blotchy stained concrete with wetness as a gradient; the photos show clean pale concrete with one sharp dark wet band on the west half.
3. Surroundings: no cars, houses, sculpture or bench; hills are smooth ridges.
4. Asphalt: crack net too regular and too visible; the photo's dark wet patches and repair patches are not at their places.
5. Docks and bollards: plain slabs / clean cylinders instead of plank decks on floats and rusty leaning pipes.
