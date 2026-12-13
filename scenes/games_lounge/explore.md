# games_lounge: exploration

Wanderland v2 scene `1ic4sTZ_ODCfKfSj5--Q-BwXbRL0geIC3` (781,484 Gaussians). Explored 2026-12-12, headless on the GPU server.

## Frame
Rig frame = capture frame turned so Z is up, floor at z = 0, walls along X and Y, metres.
`rig = Rz(+4.6 deg) * (x, z, -y)_capture + (0, 0, 1.11)`. +X = terrace doors (east side of the map), -X = TV wall, +Y = glass doors to the next room, -Y = windows.
Top-down map from the mesh: `renders/explore_map.png` (grid 1 m, colour = height of the top surface below 2 m).
Rig check: mesh laid over six rectified photos far apart (L1190, R7143, L11906, R3000, L9000, R12000): columns, door frames and table legs sit on the photo. Passed.

## Sources
- `fisheye.tar.gz`: 26,226 fisheye photos (two cameras, 1456 px, 10 per second), 26,195 with poses. **All were taken inside the room.**
- Looked at: 96 rectified views from a 24-position grid (4 directions each) + 48 item close-ups + 24 overview fisheyes = 168 views from about 160 photos. Chosen by pose (nearest photo to each grid point and direction; for items, the photo looking most directly at the item from 1.6-5 m). Not all 26,195 were looked at.
- `scene.ply` LiDAR mesh (223,464 faces): all positions, sizes, ceiling steps.
- `3dgs.ply`: used only for the comparison video.
- Photos are fisheye; every view used was rectified to a pinhole view first, so straight lines are straight.

## The place in 5 lines
A residents' games lounge on an upper floor of a tower, 14.5 x 10.2 m, 4.3 m high at the edge.
Three sides are glass between concrete columns: windows south and north, three double glass doors east onto a roof terrace; the west wall is dark with a video wall.
The ceiling is white and steps down in five rings toward a column in the middle, each step edge glowing warm.
Floor is polished grey concrete, with two large coloured rugs.
It is full of game furniture: 2 poker tables, ping-pong, 2 foosball, shuffleboard, arcade machines, a bar island, two leather sofas, about 20 potted plants.

## Chosen space
The whole room, x -6.55..7.95, y -4.0..6.15 plus window bays: **about 160 m2** (cap 300). Outside it, built simply: terrace floor, the next room behind the north glass doors, 3 m of corridor, city blocks.

## Inventory
Position = (x, y) of centre in the rig frame; sizes in metres; h = top height. Source: M = mesh, P = photos. Sure: 3 = measured, 2 = seen clearly, 1 = guess.

### Ground
| # | Item | Where / size | Look | Ref photos | Plan | Sure |
|---|---|---|---|---|---|---|
| G1 | Floor | whole room, level (M: one plane, +-1 cm) | polished concrete, mid grey ~(128,132,134), mirror-like reflections of windows | L708, R12063 | plane, concrete scan tinted, roughness ~0.15 | 3 |
| G2 | Rug 1 | x -5.6..-2.0, y 0.0..5.6, wavy outline | thick wool, flowing bands: red (170,60,45), mustard (215,165,60), blue (60,95,150), sage (165,185,160) | R2357, L2399 | flat shape + procedural bands in those colours (pattern not copied) | 2 |
| G3 | Terrazzo band | around rug 1 west and south edge, ~0.6 m wide | dark grey with white and grey chips 1-4 cm | R1414, L12093 | procedural chips | 2 |
| G4 | Rug 2 | x 2.6..6.3, y -0.3..3.9 | flat-weave, big blocks: navy (40,60,110), yellow (220,180,70), rust (190,90,50), beige (205,190,165), green (150,170,110) | L9927, R8593 | flat shape + procedural blocks | 2 |
| G5 | Door mats | 3, inside each east door, 1.8 x 1.2 | dark grey ribbed | L8431 | boxes 1 cm | 2 |

### Walls, columns, glass
| # | Item | Where / size | Look | Ref photos | Plan | Sure |
|---|---|---|---|---|---|---|
| W1 | West wall | x = -6.65, y -1.4..6.4 | charcoal paint ~(58,60,64); speaker grilles, switches | R1776, L1669 | box, plaster scan tinted | 3 |
| W2 | Video wall | niche y 0.2..4.0, screen ~3.5 x 2.0, bottom 1.3 | 2x2 screens showing sport TV, black frame | R2116 | emissive panel with a generic 4-quadrant picture (content not copied) | 2 |
| W3 | Corridor opening | x = -6.65, y -3.0..-1.4, ceiling 4.1 | terrazzo floor, white walls, dark door | R554, L1385 | 3 m stub, end closed (guess) | 2 |
| W4 | South side | glass at y = -4.45, bays x -6.6..-4.3, -2.3..0.05, 0.9..3.2, 5.3..7.45; dark panels between at y = -3.97; column x 0.15..0.85 out to y = -3.2 | dark frames ~(45,47,50), sill 0.45, transom 2.9, grey roller blinds down to ~3.0 | L1246, R857 | frames + glass + blinds built to measure | 3 |
| W5 | North side | door bays x -5.65..-4.4 and -2.1..-0.7 (glass at y 6.97); concrete wall between (y 6.42); column x -0.7..0.8 (y 6.12); window bays x 0.8..3.15, 5.25..7.45 (glass y 7.0); column x 3.9..4.55 | aluminium-framed glass doors to a co-working room; concrete board-marked | R2818, L12183, R10799 | same | 3 |
| W6 | East side | double glass doors y 3.7..5.95, 0.6..2.9, -3.6..-1.5 at x = 7.95; column y 2.95..3.6; dark wall y -1.4..0.5 | dark bronze door frames, transom at 2.4, door closers | L8892, R12860 | same | 3 |
| W7 | Centre column | x -0.5..0.8, y 2.95..3.55, full height | light concrete ~(176,172,164), form lines, tie holes | R5601, R12205 | box, concrete scan | 3 |
| W8 | Ceiling | 6 levels: 4.33 at the walls, then 4.17, 3.97, 3.82, 3.65, 3.45 in nested rectangles (x -5.55..6.75 / y -3.0..5.85; -4.3..5.5 / -1.7..5.6; -3.1..4.25 / -0.35..5.25; -2.35..3.45 / 0.45..5.05; -1.5..2.8 / 0.6..4.9) | white, each step edge glows warm (cove LED); black slot diffusers | L10806, R6228 | stacked slabs, emissive risers | 3 |

### Furniture and games
| # | Item | Where / size | Look | Ref photos | Plan | Sure |
|---|---|---|---|---|---|---|
| F1 | Poker table N | (-3.9, 4.4), d 1.5, h 0.76 | black, dark felt, ring of cup holders, pedestal | R3678 | built to measure | 3 |
| F2 | Poker table S | (-3.7, 1.4), same | same | L2399, R3695 | built | 3 |
| F3 | Poker chairs | 5 per table | black leather tub armchairs, splayed wooden legs | L2399 | Poly Haven `modern_arm_chair_01` (black leather, wood frame: squarer than the real ones) | 2 |
| F4 | Ping-pong table | (-3.6, -2.3), 2.74 x 1.525, h 0.76 | black top, white lines, oak trestle legs, net | L446 | built | 3 |
| F5 | Bar island | x -0.6..0.8, y -0.2..3.0, h 0.90, south end round | terrazzo top, navy mosaic base ~(45,60,85), cabinet doors east side, sink + tall tap | R10221, R792 | built | 3 |
| F6 | Bar stools | 5 on the west side | backless steel stools, dark blue-grey | L708 | built (simple steel shape) | 2 |
| F7 | Toy shelf | x 1.9..2.45, y -0.15..3.3, h 0.9 | birch plywood, 3 tiers, oval cut-outs in the uprights; old toys, bowling pins on top | L9993, R11642 | shelf built; toys left out | 2 |
| F8 | Sofa N | x 3.05..5.4, y 2.9..3.55, seat 0.42, back 0.80 | cognac leather ~(150,88,52), tufted seat, bolsters, walnut box frame | L10150 | built: wooden case + soft-edged leather blocks | 2 |
| F9 | Sofa S | x 3.2..5.65, y 0.05..0.8 | same, faces north | L9927, R7855 | built | 2 |
| F10 | Coffee table | x 3.7..5.3, y 1.4..2.15, h 0.42 | walnut frame, top of 8 patterned ceramic tiles (white with brown rosettes) | L9927 | built; tile pattern procedural | 2 |
| F11 | Side tables | (2.75,2.8) (2.75,0.75) (5.85,3.25) (5.85,0.75), d 0.5, h 0.48 | round oak top on turned base; green hexagonal stools nearby | L10150 | built | 2 |
| F12 | Shuffleboard | x 2.65..6.4, y 4.3..5.0, h 0.80 | black cabinet, maple playfield, two black drum legs | L8023, L12973 | built | 3 |
| F13 | Foosball (classic) | x 1.6..2.65, y -2.5..-1.0, h 0.88 | dark wood cabinet, green field, chrome rods | R11699 | built | 3 |
| F14 | Foosball (long, 8-a-side) | x 3.3..6.05, y -2.25..-1.1, h 0.88 | black cabinet, timber A-frame legs | L6135, L8458 | built | 3 |
| F15 | Arcade cabinet | (7.35, -0.3), 0.75 x 0.9, h 1.8 | upright "Marvel vs Capcom", comic art sides | L8431 | built; art replaced by generic colour panels | 2 |
| F16 | Cocktail arcade tables | 3 at x -6.0, y 0.25 / 2.45 / 4.4, 0.75 x 0.9..1.3, h 0.72 | black, glass top, blue under-glow; low round stools | R1414 | built | 2 |
| F17 | High-top tables | (2.35,6.5) (6.35,6.5) h 1.05; (4.5,-3.55) 1.15 x 0.7, h 1.12 | white 5 cm tiles, black grout, arch shape; 2 black steel stools each | L11436, R7066 | built | 3 |
| F18 | Bins | (-0.85,3.95), (7.1,4.3), (7.2,0.9) | brushed steel drums, h 0.8 | R4818 | built | 2 |

### Plants (about 20)
| # | Item | Where | Look | Plan | Sure |
|---|---|---|---|---|---|
| P1 | Fiddle-leaf fig | (2.1, 3.7), 3 m tall | thin trunk, big leaves, black drum pot | Poly Haven `potted_plant_02` scaled (wrong species) | 2 |
| P2 | Monstera, rubber plants, dracaena, palms | corners, window bays, beside columns and doors | white ribbed pots, black tall cylinders, terracotta on stands, grey bowl | the 3 Poly Haven potted plants, scaled, in built pots (species differ) | 2 |

### Wall things and small things
| # | Item | Where | Plan | Sure |
|---|---|---|---|---|
| D1 | Wall-mounted old foosball field | north concrete wall, x -3.7..-2.6, z 1.2..1.9 | simple framed green panel with rods | 2 |
| D2 | Wooden wheel | centre column west face | ring + spokes | 2 |
| D3 | Framed yellow circle print | centre column south face and north column | framed panel, procedural rings | 2 |
| D4 | Exit signs, switches, speaker grilles, thermostat | walls | small boxes; exit signs glow red | 2 |
| D5 | Toys, bowling pins, board games, paddles rack, vending globe | shelf, SW column | **left out** | - |

## Light
Daylight through glass on three sides, sun low in the east-south-east (one sun patch inside the SE door in L8431; direction estimated, not measured). Warm cove glow on every ceiling step. Video wall and blue arcade under-glow are small emitters. Photos are auto-exposed and blue in shade.

## Not visible / guessed
- Outside the glass: terrace seen only through doors; city blocks placed by eye.
- The room behind the north doors and the corridor beyond 3 m.
- Under tables, behind the bar (east side seen), tops of high things.

## Surprises
- Photos on disk are 1456 px, intrinsics are for 2912 px: scale them by half.
- LiDAR goes through glass, so the mesh shows no windows; glass lines come from the sills and frames.
- The "ceiling" steps down toward the middle, not up.
- Point-sampling colours from photos gave noise (reflections on the polished floor, things in the way); colours above were read by eye from well-lit rectified views.

## Checkpoints
(decisions taken alone because nobody was watching)
- Size: whole room, ~160 m2, agreed by default (fits the cap). Picture: `renders/explore_map.png`.
- explore.md: written before any building.
- Block-out (levels 1-3, plain colours): positions and sizes accepted after checking the top view against the height map and six reference cameras; no object moved more than 10 cm afterwards. Pictures: `renders/checkpoint_blockout_top.jpg`, `renders/checkpoint_blockout_pairs.jpg`.
- Sample look: no separate 3 x 3 m sample was made; the lounge corner (sofa S, coffee table, rug 2) in the first full pass served as the sample. Decision: keep the built-to-measure furniture with scanned wood, leather and concrete; three correction rounds followed (light and exposure; colours of concrete, rugs, terrazzo; ceiling fill). Picture: `renders/checkpoint_sample_look.jpg`.
- Light: windows and sky + sun as main light, ceiling coves as emitting strips, TV as an emitting surface; white ceiling carries a weak fill glow (0.12) because the lowered panels came out grey without it.
- Whole scene at robot height (0.5 m): accepted as v1 with the differences listed below. Pictures: `renders/robot_*.jpg`.

## Result (v1), item by item
[x] = built and checked through its reference cameras (`renders/pairs_*.jpg`: photo left, rebuild right). What still differs is written after each.

- [x] G1 Floor: right tone and gloss; real floor has saw-cut joints and cloudier polish, not modelled.
- [x] G2 Rug 1: outline and colour family right; the real band pattern is long concentric waves, mine is a generic noise-band pattern; pile is a bump only.
- [x] G3 Terrazzo band: procedural chips, coarser and more regular than the real one.
- [x] G4 Rug 2: block pattern is generic (random cells with navy outline), not the real layout of blocks.
- [x] G5 Door mats: plain dark boxes, no ribs.
- [x] W1 West wall: plain charcoal; real one has panel joints, switches, more grilles.
- [x] W2 Video wall: size and place right; picture is an abstract four-colour field, not TV content (cannot be copied).
- [x] W3 Corridor: 3 m stub with a closed end (guess); real corridor is long, white, with doors and a plant group at its mouth.
- [x] W4 South glass: bays, mullions, sills right within ~5 cm; real blinds hang at different heights per bay, mine all end at 3.0 m.
- [x] W5 North side: glass bays and concrete right; room behind the doors is a guess (table, light strips).
- [x] W6 East doors: right size; door closers, push bars and thresholds missing; terrace furniture is generic boxes.
- [x] W7 Columns: scanned concrete, form-tie holes and pour lines not placed where the real ones are.
- [x] W8 Ceiling: six levels and warm coves right; lowered panels still read slightly greyer than the photos; slot diffusers are thin black strips only at six places; no sprinklers, detectors, downlights.
- [x] F1, F2 Poker tables: right size; no padded rail, chip trays simplified to steel discs.
- [x] F3 Poker chairs: WRONG TYPE. Real: black leather tub chairs on splayed legs. Placed: Poly Haven `modern_arm_chair_01` (open wooden arm frame, black cushions). No closer model in the allowed library.
- [x] F4 Ping-pong: right; net posts missing.
- [x] F5 Bar island: right shape; no fridge doors, sockets, soap; tap simplified.
- [x] F6 Bar stools: simple four-leg steel stools; real ones are pressed-steel (Tolix type).
- [x] F7 Toy shelf: plain cubbies; the oval cut-outs and everything on the shelf are missing.
- [x] F8, F9 Sofas: wooden case + leather blocks; no tufting, no creases, cushions too boxy, legs simplified.
- [x] F10 Coffee table: tile rosette is a generic ring pattern.
- [x] F11 Side tables and hex stools: right.
- [x] F12 Shuffleboard: right; no scoring lines, pucks, abacus.
- [x] F13 Foosball classic: boxy; men are blocks.
- [x] F14 Foosball long: right layout; men are blocks, legs simplified.
- [x] F15 Arcade cabinet: box silhouette with a sloped screen, generic colour-cell art (real art is a licensed game, not copied); no joysticks.
- [x] F16 Cocktail arcades: black boxes with dark glass top and blue glow; no screens or controls.
- [x] F17 High-top tables: right; stools are simple.
- [x] F18 Bins: two of three placed (third could not be confirmed in the photos).
- [x] P1 Fig: Poly Haven `potted_plant_01` scaled to 2.6 m; it is a different species (lobed leaves, bushier) and scaling makes the leaves too big.
- [x] P2 Other plants (19): only three Poly Haven plant models exist, so every plant is one of three; real ones are monstera, rubber plant, dracaena, palms. Pots are built cylinders in the right colours; no ribbed or footed pots.
- [x] D1 Wall foosball art: green panel with rods; real is an old weathered table.
- [x] D2 Wheel: plain oak ring and spokes; real is darker with an iron rim.
- [x] D3 Ring prints: generic rings.
- [x] D4 Exit signs, grilles: boxes; switches and thermostat missing.
- [ ] D5 Toys, bowling pins, board games, paddle rack, vending globe: left out.

Physics: 106 simple shapes in `6_Physics` (boxes and cylinders, one per object), `material` from materials.json; leather and ceramic are not in the table, those objects carry `material_missing`.

Seen in the comparison video (`renders/compare_3dgs_vs_rebuilt.mp4`, same path at 1.3 m): the rebuild is brighter and warmer overall than the capture (floor lighter, dark walls browner, windows less blown out); the plant beside the shuffleboard (5.6, 5.7) is bushier than the real one and fills the view where the path passes it; the city outside is generic blocks.
