# library - explore

## Source
- Public Wanderland dataset (Hugging Face `ai4ce/wanderland`, no token), folder `data/v2/01_showcase/15F89G-9nCgOziggbLKAGHLDepNyh2UHI`.
- on the GPU server under `<workspace>/`:
  - 3DGS: `data/wanderland/_hf/data/v2/01_showcase/15F89G-9nCgOziggbLKAGHLDepNyh2UHI/3dgs.ply` (189 MB)
  - collision mesh: `.../scene.ply` (39,529 vertices, 751 m2 of surface)
  - photos: `.../fisheye/` (7,938 posed frames, left + right, 1456 x 1456), poses `transforms.json`, lens `info/calibration.json`
  - download 4.4 GB on disk including the extracted photos (2.2 GB archive).
- Why this one: the manifest has no descriptions, so I listed the 42 showcase scenes by mesh size (indoor = under ~10 m tall),
  looked at the first photos of 9 candidates, and took the only one that is a new kind of place (a library reading room) and small.
- Work folder: `tmp/unsplat_library/`.

## What the place is
A library reading room on a high floor: blue walls, floor-to-ceiling blue bookshelves on the north and south walls, a long dark
wooden table with 8 chairs on a yellow / grey flat-woven rug, a long pendant strip lamp, two window niches in the west wall with
striped window seats, two yellow wing armchairs with footstools and round side tables, a bench with a low bookshelf on its back,
a glass wall to a meeting room (south-east), a wall with an engraved city-map mural (east), a white corridor to the east and a
passage to the north.

## Frame
X east, Y north, Z up, floor at Z = 0, metres. `common.py` holds the transform from dataset coordinates (axis swap, +1.724 deg
about Z, levelling from the floor normal, offset 3.2 / 3.1 / 0.986). Floor residual after levelling 0.015 m. Ceiling 3.75 m.

## Area decision (taken without asking)
Built: the reading room, x 0.45-9.0, y 0.0-6.5 (about 8.5 x 6.5 = 55 m2), closed on all sides. Around it, only as far as the
room's openings show: the east corridor (y 0.85-3.0 out to x 16.5), the north passage (x 7.45-8.95 out to y 10) and the meeting
room behind the glass. The corridor end, the passage end and the meeting room contents are guesses.

## Measurements (from the collision mesh, metres)
- west wall x 0.3-0.45; niches y 0.15-2.2 and 4.4-5.9, z 0.45-2.55, glass at x -0.55; clerestory windows z 2.85-3.5 above each
- pier x 0.45-1.5, y 2.95-3.75
- north shelf x 2.1-7.6, front y 5.97, 8 columns x 7 rows, base cupboards 0.78 high, top 3.3
- south shelf x 2.0-5.9, front y 0.28, 6 columns
- glass wall y -0.1, x 5.9-9.0; east walls x 9.0 (y < 0.85) and x 8.95 (y > 3.0); mural y 3.15-7.3
- table top x 3.07-4.05, y 1.72-4.58, z 0.75
- bench unit x 6.55-7.45, y 1.65-4.6, 1.15 high (seat west, bookshelf east)
- rug x 2.42-5.35, y 1.5-5.2 (from a photo floor mosaic used for looking only)
- armchairs at (1.25, 0.95) and (1.55, 5.55); bin at (6.25, 0.35)

## Inventory
Fixed: floor, ceiling, walls, pier, 2 window niches with seats, 2 shelf walls with books, glass wall, mural wall, bench unit,
pendant lamp, 18 downlights, ceiling slots, baseboards, wainscot frames, wall plates.
Movable: table, 8 chairs, 2 armchairs, 2 footstools, 2 side tables, bin, typewriter, trays and magazines on the bench, bolsters.

## Coverage
108 reference views chosen from the 7,938 photos (one per 1.5 m cell and direction). 45 of them were looked at before building,
the rest only as pairs during refining. No top or side picture of the 3DGS was made: the splat renderer is not installed in any
environment on the GPU server (`envs/3dgs` does not exist).

## Guesses and stand-ins
- Corridor end, passage end, meeting room furniture, the city outside the windows (plain sky and grey blocks).
- Mural: a generic streak pattern, not the engraved map (no capture picture on any surface).
- Typewriter: generic shape. Book titles: generic labels.
- Window and clerestory "daylight" area lamps stand in for sky light through the glass.
- Physics material keys used: concrete, wood, steel, glass. Nearest-key choices: plasterboard walls and ceiling -> concrete;
  rug, cushions, upholstered armchairs and footstools, leather chair seats, books -> wood.
