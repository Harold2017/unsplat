# hall - explore

## Sources
- Scan (GPU server): `data/wanderland/hall/` - `3dgs.ply` (98,868,957 bytes), `scene.ply` collision mesh (4,429,700 bytes, 64,809 vertices, 1,211 m2 of surface), `capture_path.json` (1,024 points).
- Photos: public Wanderland dataset folder `data/v2/01_showcase/1Xfna84l9REYvFeI8SZ1CTOlfQKN9ojH7`, matched by the two file sizes above. Downloaded without a token to `data/wanderland/_hf/`: `transforms.json`, `info/calibration.json`, `fisheye.tar.gz` (7,742 files, 7,708 posed: 3,854 left + 3,854 right).
- Photo size check: files are 1456 x 1456, lens values are stated for 2912 - half size, lens values scaled by 0.5 before rectifying.
- 144 rectified reference views (37 cells of 2.5 m x 4 headings, 960 x 720, 100 deg) in `tmp/unsplat_hall/rect/`; top and side pictures of the splat in `ortho_*.jpg`.

## What the place is
Ground-floor service and elevator corridor of a university building: white walls with a grey rubber baseboard, polished cream speckled floor, exposed white ceiling with red sprinkler pipes and LED strips, a bright green panelled south wall holding stainless lift and freight doors, two alcoves on the north side (glass double door of a cafe, glass storefront), a branch going north at the west end with a guard desk.

## Frame
Origin at the south-west corner of the corridor, X east along the corridor, Y north, floor Z = 0. Scan turned -26.644 deg about Z and levelled (floor slope before: 0.6 % and 0.8 %; after: <= 0.04 %, floor height spread 0.026 m).

## Space and area decision
Scan covers about 60 x 39 m of mesh; walked path stays in x 0.6-31.2, y -0.5-7.3. Built part: corridor x 0-31.5 x y 0-4.3 (135 m2) + two north alcoves (22 m2) + west branch (12 m2) = about 170 m2, under the 300 m2 limit, so nothing walked was left out. The corridor east of x 31.5 (to x 41), the room behind the storefront and the far end of the branch are simple surroundings marked `_guess`.

## Measurements (metres, from wall and height profiles of the collision mesh)
- South wall y = 0, recesses: freight W x 1.1-3.6 depth 0.95; freight A 7.7-9.8 depth 0.9 head 2.3; freight B 12.0-14.1 depth 1.0 head 2.15; lift A 16.2-17.4 depth 0.7; lift B 19.4-20.6 depth 0.7; lift C 22.1-23.0 (open cab, depth not measured); door E 28.2-29.0 depth 0.5. Wall steps north to y 1.6 at x 29.5.
- North wall y = 4.3; alcove 1 x 10.5-15.7 back y 6.4; alcove 2 x 21.3-26.4 back y 6.5-7.1.
- West: wall x 1.1, double door recess x 0-1.1, y 1.1-3.2; branch x 0.4/1.1-4.3, y 4.3-11.5.
- Heights: ceiling 3.9; soffits 3.4 (middle, east), 2.8 (west part, branch).

## Inventory (fixed order: space, zones, objects, detail, light)
| item | where | size | how measured | photos | colour | confidence |
|---|---|---|---|---|---|---|
| floor, polished speckled tile | all | 170 m2 | mesh | v092 | #c9c6c0 | high |
| white walls + grey baseboard 0.1 m | north, west, branch | h 3.9 | mesh | v092, v136 | #d9dcda / #5a6468 | high |
| green panel wall, joints about 1.1 m, steel base strip | south wall x 3.6-29.5; east part y 1.6 | h 3.3 | mesh + photos | v098, v118 | #2fa226 | high (top height medium) |
| stainless freight wall and doors | x 1.1-3.6, 7.7-9.8, 12.0-14.1 | see above | mesh | v011, v038 | #b9bbbd | high |
| lift doors with steel frames; one open cab | x 16.2-23.0 | head 2.2 | mesh + photos | v098, v118 | steel | medium (cab depth guess) |
| white double door, pulls, air curtain | west end | 2.1 x 2.3 | mesh + photo | v037 | #cfd2d1 | medium |
| cafe glass double door, frosted gear decal (generic), framed posters (generic) | alcove 1 back wall x 12.5-13.8 | h 2.35 | photo | v068 | grey aluminium | medium |
| glass storefront with open door leaf | alcove 2 back | 5.1 x 3.0 | mesh + photo | v121 | grey aluminium | medium |
| brown runner mat, skewed | x 1.3-12.1 | 2 m wide | splat top view | v043 | #4b3e38 | high |
| brown mat at freight B; dark mats in alcoves and branch | - | - | splat top view | v067, v013 | #2b2b2d | medium |
| 8 stanchions with belts | along the runner, alcove 1 front | h 0.97 | photos + top view | v043, v067 | black | medium (positions +-0.3) |
| 3 orange delineator posts | west end | h 1.1 | photos | v011, v037 | #e2532b | medium |
| 7 bins (blue recycling, grey) | branch, alcove 1, alcove 2 | 0.28 x 0.5 x 0.76 | photos | v119, v068 | #1f55c0 / #a3a8aa | medium |
| guard desk with blue top, chair, monitor | branch x 3.0-4.3, y 9.2-10.5 | h 1.08 | mesh tops + photo | v013 | white / blue | medium |
| red fire panel cabinet, AED box, extinguisher cabinet | branch east wall; north wall x 28.3 | - | photos | v013, v128 | red / white | low-medium |
| purple board (generic), cafe sign (generic), directory (generic), skyline poster (generic) | north wall x 17.3-20.9; alcove 1 west wall; south wall x 23.7-24.3; west wall | - | photos | v100, v068, v118, v037 | #3a2a7a | medium |
| 2 wall screens (generic picture) | green wall x 18.4, 21.35, z 2.55-3.25 | 1.2 x 0.7 | photos | v118 | blue | medium |
| vertical white lettering (plain font stand-in) | green wall beside lifts | 0.2 m letters | photos | v098 | white | medium |
| ceiling: beams across every 2.45 m, white duct along north side, red sprinkler main + branches, foil-wrapped ceiling at west end | - | - | photos, heights from mesh | v067 crop | white / #c23a3a / silver | low-medium (pipe routing invented in the same style) |
| light: LED strips 1.2 m across the corridor, two per bay, 2.45 m apart; warm light in cafe and store | z 3.3 | - | photos | v067, v092 | 4000 K white | medium |
| small things: wall phone, backpack, notices, alarm boxes, call plates, hazard strips | - | - | photos | several | - | low |

## Decisions taken without asking
- People are not built (a guard and a walker appear in photos).
- All signs, screens, posters, notices and the cafe name are plain stand-ins named `_generic`; the wall lettering uses the default Blender font.
- No library models were needed; everything is built to measure. No capture picture is used on any surface.
- Room behind the storefront, cafe interior, corridor east of x 31.5 and the branch end are guesses.

## Coverage
- 144 reference views exist. Looked at before building: 54 (six contact sheets) plus the splat top view and two elevations. In refine round 1 all 144 pairs were looked at.
- Never seen in any photo: inside the freight lifts and closed lift cabs, the rooms behind every door, the top side of ducts, the corridor beyond x 41.
- Rig check: scan points drawn over photo v072 land on the glass door and walls; block-out pairs through 12 cameras in 4 directions line up (walls, recesses, mats within about 0.2 m).
