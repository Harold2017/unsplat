# room_b: exploration

Run unattended on 2026-12-12 with the three-phase skill (Explore, First build, Refine). Points where the user would agree are written as **Decision** lines.

## Sources
- Capture: Wanderland scene `1czDnNQR-0GfffXaf6d8EmmpU2rqM0rnF` (matched to the local `data/wanderland/room_b` by the size of `3dgs.ply` and `scene.ply` in the public listing).
- Splat: `3dgs.ply`, 468,908 Gaussians (many are a far background shell).
- Scan mesh: `scene.ply`, 41,313 vertices, 68,153 faces, 670 m² of surface; it also covers the rooms seen through the openings.
- Photos: `fisheye.tar.gz` (2.4 GB), 9,758 posed fisheye photos (4,879 left + 4,879 right) with `transforms.json`. Photos are 1456 x 1456, half the 2912 stated in the lens values, so the lens values are scaled by 0.5 when rectifying.
- Not used: `lidar/*.las` (1 GB each).

## Frame (one frame for every position)
- The capture's own frame turned so Z is up: `rig = M @ world`, world is y-down, `M` = rotation about Z by -5.813 degrees after the y-down to z-up swap, then a shift of (1.70, 5.40, 1.10) m. In `common.py`.
- Origin at the room's south-west inner corner, X east, Y north, floor at Z = 0.
- Levelled on the scan's floor plane: slope 0.0002 in X and 0.0029 in Y (3 cm over the room), residual 5 cm; not corrected further.
- Wall direction from the scan's wall normals (histogram peak, median 5.81 degrees).
- Rig check: scan points projected into three far-apart photos (v003, v050, v097) sit on the counter edge, floor line and wall corners.

## Space
- **The room:** a staff pantry / break room, 6.5 x 7.8 m = **50.7 m²** (cap 300 m²), ceiling 3.78 m. Cameras stood between X 0.45-6.33 and Y 0.2-7.65, at 0.34-1.64 m height, so every wall was seen from inside only.
- **Around it (built simply):** south, a corridor behind glass doors; west, a lounge seen through two wall openings; north, a full-height glass wall onto a stair atrium with a window wall beyond and the city outside.
- **Decision:** rebuild the whole room plus the three neighbouring spaces as simple shells, about 150 m² in all. Reason: every view from robot height ends in one of them.
- **Decision:** photos picked by floor cell and heading: 1.5 m cells x 4 headings instead of the skill's 1 m x 8, giving 101 rectified views (26 cells). Reason: 600 views could not be looked at one by one in the time budget. 72 of the 101 were looked at on contact sheets; 18 close crops at full resolution were looked at for the refine rounds.

## Inventory
Measured = from the scan or by projecting photo pixels with the known camera; photo = seen only.

### Ground surfaces
| Item | What it is | Where / size | Colour | Photos | Sure |
|---|---|---|---|---|---|
| floor | pale maple strip floor, strips about 6-7 cm, boards run north-south, satin | whole room | #c6a996 (v000), #c2aea0 (v043) | v000, v043, v050 | high |
| threshold tiles | grey tile in the two west openings | X -0.85..0, Y 1.9..3.05 and 5.05..6.25 | #8d8e8c | v030, v048 | medium |
| corridor carpet | speckled grey carpet behind the glass doors | south of Y = 0 | #808079 | v003, v049 | medium |

### Walls, openings, glass
| Item | What it is | Where / size (measured) | Colour | Photos |
|---|---|---|---|---|
| south wall | light grey painted wall with a glass double door | Y = 0; door opening X 2.25..4.05, 2.45 m high | #939395 to #b2b2af | v011, v049 |
| east wall | plain light grey wall | X = 6.5 | same | v042, v062 |
| west wall | three thick taupe wall pieces (0.85 m deep) with two openings to the lounge | pieces Y 0..1.9, 3.05..5.05, 6.25..8.3; openings about 3.45 m high | #8c877f | v048, v052 |
| north glass wall | frameless full-height glass with a brushed steel band and a row of small frosted logos | Y = 7.8; band Z 1.92..2.30; logos at Z 1.5 | steel #9aa3aa | v055, v059 |
| ceiling | flat white, two thin slot diffusers | Z 3.78 | #e6e8ea | v004, v043 |
| baseboards | 10 cm, wall colour | all walls | | v069 |

### Fixed and loose objects
| Item | What it is | Where / size (measured) | Colour / wear | Photos | Plan |
|---|---|---|---|---|---|
| counter island | long island with waterfall ends, polished dark grey stone top, charcoal panel on the room side, greige handle-less drawers and a steel dishwasher on the wall side | X 4.5..5.45, Y 1.2..6.65, top 0.90 m | top #535655, face #36322c | v000, v050, v067, v068, v071 | built to measure |
| sink + tap | undermount steel sink, black gooseneck tap on its east side | sink 0.4 x 0.7 at Y 4.95 | | v054, v071 | built |
| table S, table N | counter-height tables, thin white top on a charcoal frame with square corner legs | 1.45 x 1.44 m, top 0.90 m; centres (2.17, 3.05) and (2.17, 5.75) | top #d8dadb | v005, v031, v056 | built |
| 16 stools | moulded bent-plywood counter stools, slotted seat and slotted "bone" back on a centre spine, four flat legs with a low square footrest; half white, half blue-grey | 8 per table, seat 0.62 m, back top 0.98 m | #d7dada / #586974 | v041, v056, v001 | **no library match** (Poly Haven has no such stool): built to measure |
| arched cabinet | navy-black metal display cabinet, arched double doors of wire grid, five shelves of white ceramics | X 0.30..0.68, Y 0.24..1.36, 2.05 m high | #15191d | v022, v048 | frame built; ceramics from library (vases, bowls, jug) painted white |
| wall art | large black-and-white photo print in a thin black frame | east wall, Y 2.30..5.64, Z 1.0..2.65 | #313539 | v046, v050, v066 | generic stand-in (no capture picture pasted) |
| TV | black screen recessed in the middle west wall piece | niche Y 3.3..4.9, Z 1.2..2.17 | | v030, v034 | generic stand-in |
| trash can | brushed steel bin with a black band and open dome top | (5.95, 0.26), 0.38 m wide, 0.70 m high | | v069 | built |
| glass doors | two glass leaves in a steel frame, steel tube pulls and push bars | south wall | | v049 | built |
| touch panel, switch, thermostat | small white wall devices | south wall, Z 1.2-1.5 | | v023, v045 | built, screen generic |
| outlets | black plates at 0.45 m | walls and counter face | | v042, v050 | built |
| exit signs | white signs with red letters above the door and the two west openings | | | v048, v053 | generic |

### Plants
| Item | What it is | Where | Plan |
|---|---|---|---|
| palm, NE corner | lady palm (Rhapis), about 2 m, in a grey tapered pot | (5.95, 7.25) | no lady palm in the library; pachira (money tree) used as the closest habit, marked as a stand-in |
| dracaena | thin canes with arching strap leaves, grey pot | (3.60, 7.40), 1.5 m | built to measure |
| snake plant | upright sword leaves, grey pot | (3.05, 7.45), 1.1 m | built to measure |
| ZZ plant | arching stems of paired glossy leaflets, ribbed terracotta pot | (0.45, 7.35), 0.9 m | pot built; fern fronds as the closest library foliage, stand-in |

### Light
- 16 pendant lamps in a 4 x 4 grid (X 1.35, 2.65, 3.95, 5.25; Y 1.65, 3.2, 4.75, 6.25): shallow blue-grey domes about 0.86 m wide with one bare bulb, hung about 0.8 m below the ceiling. Two (X 2.65, Y 3.2 and 4.75) are a darker slate dome with a small bulb.
- 15 small square recessed downlights (X 0.75, 3.3, 6.1; Y 0.9, 2.4, 3.9, 5.4, 6.9).
- Daylight through the north glass from the atrium (bright, blue cast in the photos), white globe pendants hanging in the atrium.
- No sun reaches the room.

### Beyond the room (simple, mostly guessed)
- Atrium: lower floor about 3.5 m down, white walls, far window wall at Y = 11.45 (window positions measured from v037), a stair with glass balustrade, about 14 white globe lamps, city buildings outside.
- Lounge west: darker ceiling, navy banquette and sofa, blue tables, orange pendant cluster, striped wall.
- Corridor south: pink-beige wall, speckled carpet.

## Faces never seen
- The lounge, corridor and atrium were only seen through the openings and glass; their far walls, furniture layout and the stair are guesses (names end in `_guess`).
- The top of the cabinet, the back of the TV wall and the underside of tables were not checked.

## Left out (listed, not built)
Fire-alarm strobes, the small ceiling smoke detectors, sprinkler heads, the cabinet's small castors detail, drawer contents, the sticks/branches on the cabinet's lower shelf, and the logo lettering on the glass (replaced by plain frosted rectangles).
