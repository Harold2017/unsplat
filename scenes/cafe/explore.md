# cafe - explore (Unsplat run of 2026-12-12, Blender 4.5, unattended)

## What this capture is
`data/wanderland/cafe/` is byte-identical to public dataset folder `1ic4sTZ_ODCfKfSj5--Q-BwXbRL0geIC3`
(`cmp` on `scene.ply`: same; `3dgs.ply` 184,431,701 B). That is the capture already rebuilt as "games lounge" (v1, v2).
It is not a cafe: it is a residents' games lounge on an upper floor with a roof terrace. This run is a third rebuild
of that place, from an empty file, under the name `cafe`.

## Sources used
- Collision mesh `scene.ply` (140,687 vertices, 1,800 m2 of surface) - all sizes.
- Photos: 26,195 posed fisheye frames, already extracted at `tmp/unsplat_games_lounge/fisheye/` (no new download needed).
  128 rectified views made (34 cells of 2.5 m x 4 headings, 960x720, 100 deg). About 56 of the 128 were looked at before building
  (sheets 00, 03, 06, 07, 09, 12, 14), plus plan views at four heights, south and north elevations, wall map.
- Splat: straight-down render of the floor only, to trace the two rug patterns (shapes and chosen colours, no pixels kept).

## Frame
z up, floor z = 0 (mesh floor median -1.104 -> offset 1.11), turned 4.53 deg about Z so walls follow X/Y, origin = capture origin.
Floor slope 0.06 %/m in x and 0.48 %/m in y (2.9 cm over the room) was not levelled.

## Area
One room, x -6.6...8.05, y -4.4...7.25 = 14.65 x 11.65 m, about 170 m2 (under the 300 m2 cap), plus a corridor stub at the SW corner
and a guessed room behind the north glass doors. Closed on all sides; terrace and far buildings are simple guesses (`_guess`).

## Measurements
Ceiling 4.33 m with an inverted stepped pyramid of 7 nested rectangles down to 3.05 m, a light cove at each step.
Window bays floor to ceiling, transom at 2.3 m, roller shades above about 2.95 m.
Tops: bar 0.91, ping-pong 0.72, poker tables 0.78, long foosball 0.78, shuffleboard 0.78, sofa seat 0.43, coffee tables 0.43,
console shelf 0.78, west arcade tables 0.72, tiled high tables 1.07.

## Inventory (identity from photos, size from mesh)
| Zone | Objects |
|---|---|
| West wall | charcoal wall, 2x2 video wall, 3 cocktail arcade tables with wooden stools, notices, exit sign |
| South-west | ping-pong table (black top, wood legs), paddle rack and ball dispenser on the column |
| Centre-west | stadium-shaped wavy multicolour rug with terrazzo band, 2 round poker tables, 8 black shell chairs |
| Centre | bar island (navy base, terrazzo top, round end), metal stools, faucet, square concrete column with target-board art, bins |
| East | 2 tan leather sofas, 2 tile-inlaid coffee tables, round side tables, hexagonal ottomans, patchwork rug, console shelf with game boxes and bowling pins |
| North-east | small foosball, long 8-player foosball, shuffleboard, 2 white-tiled high tables with metal stools, upright arcade cabinet |
| Walls | vintage foosball art, wagon wheel, board-formed concrete columns, dark window frames |
| Everywhere | about 20 potted plants, polished dark concrete floor, terrazzo in the corridor |

## Decisions taken without asking
- Kept the name `cafe` for files although the place is the games lounge.
- Whole room rebuilt (one closed space); terrace and next room are guesses.
- Plants: library pachira / potted plant / anthurium stand in for fiddle-leaf fig and monstera (no such library asset).
- TV pictures, arcade art, game boxes: generic generated patterns (no capture pictures, no brands).
- Physics: one box set per object, 100 shapes. Keys used: concrete, glass, steel, stone, wood.
  Nearest-key substitutions: sofas, chairs, ottomans, arcade cabinets, game tables -> wood; pots, bar, tiled tables -> stone.
  (No leather, plastic, ceramic or fabric key exists.)
