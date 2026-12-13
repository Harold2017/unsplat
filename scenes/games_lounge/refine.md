# Games lounge: refine log (v1 -> v2)

Start: `games_lounge_v1.blend` (567 objects, 106 physics shapes), layout treated as finished.
Result: `games_lounge_v2.blend`. Scripts on the GPU server in `tmp/unsplat_games_lounge/`: `rcommon.py`, `r1.py`, `r2.py`, `r3.py`, `r3b.py`, `r4.py`
(applied in that order), `mosaic.py`, `trace1.py`, `trace2.py`, `lt.py`, `rr.sh`. Renders of every round in `refine/round_<n>/`.
Cameras: the 48 reference cameras of the first run (`spec_ref.json`, 640x480, the size of the rectified photos) and 8 robot-height views
(960x720). Rounds were rendered at 48-64 samples with denoise, on CPU, about 4.5 minutes a round.

## 1. Reference, looked at again before any render

Sources: the rectified photos (tour sheets and the 48 named photos at full size) and a straight-down floor mosaic made from the photos
(`mosaic.py`: median of up to 21 photo samples per floor cell). The mosaic was used for looking, measuring and tracing only.

- **Light, whole room.** Daylight from three glazed sides carries the room; it is cool and the interior is dim. Windows are blown out,
  grey roller blinds half down. Walls charcoal, columns pale cast concrete. Warm cove bands on a grey-blue stepped ceiling are visible
  but do not light the room. v1 had this the wrong way round.
- **Floor.** Dark polished concrete, close to a mirror: window shapes and furniture legs reflect clearly. A band of dark terrazzo with
  pale chips runs in a U around the poker rug.
- **Poker corner.** One large stadium-shaped rug (straight north end, half-round south end), set inside the terrazzo U. Flowing wavy
  bands: pale cream-sage outer field, blue, maroon, rust, mustard, with thin dark outlines. Two round black poker tables, navy felt,
  raised padded rim with chip slots. Chairs: black leather tub chairs, low curved back, four splayed light-wood legs.
- **West wall.** 2x2 video wall in a dark frame. Three cocktail arcade tables, black, printed green/yellow top under glass, blue glow at
  the floor. Low stools with round oak tops on black drums. White and black wall plates.
- **Sofa corner.** Rug with a navy ground and a patchwork of chamfered rectangles (tan, beige, mustard, blue, sage, rust, cream).
  Brown leather sofas in warm wooden cases, bolster cushions. Coffee table: wood frame, top of square tiles with brown ring motifs on
  cream. Hexagonal stools with sage tops, round side tables on waisted bases, a bowl with wooden balls.
- **Toy shelf (between sofa and bar).** Birch ply, three boards, uprights with two round cut-outs each. On top: six white bowling pins
  with red stripes, a tall red skittle, a small wooden box, toys; game boxes stacked in the bays.
- **Bar.** Dark blue cabinet, curved tiled end, speckled dark stone top, sink with tall tap. Top mostly empty.
- **Foosball / arcade side.** Long many-rod foosball table on wooden trestle legs, classic black foosball table, upright arcade cabinet
  (black, art on the sides, red/yellow marquee, tilted screen, control deck), tall black planter beside it, white-tile high tables with
  black stools at the windows.
- **Shuffleboard / window side.** Long black shuffleboard on two drum legs, wood playfield. Plants along the sill.
- **North side.** Glass doors to the next room, concrete columns, wall-hung old foosball field (grey frame, green field, white lines,
  salmon ends, rods with players, red knobs), ping-pong table (black top, white lines, wooden legs).
- **Column.** Square target picture (yellow, rings), wooden wheel with teal hub.
- **Ceiling.** Stepped grey-blue soffit, wide warm cove bands, black slot diffusers.
- **Plants.** Fiddle-leaf figs (tall, thin trunk, big dark leaves), monsteras, rubber plant, small pots; white ribbed, black and
  terracotta pots.

## 2. Rounds

Size: big = wrong at a glance from across the room; medium = wrong when looking at the object; small = wrong in a close crop.

### Round 1 - light and large surfaces (`r1.py`)

| # | Item | Photo | Difference in v1 | Size | Fix | After |
|---|---|---|---|---|---|---|
| 1 | Room light | all | too bright, pale, warm; coves light the room | big | six trial renders (`lt.py`, `out_lt/`): sky 10, sun 80, cove 6, ceiling fill 0, exposure 1.7, AgX Medium High Contrast | closed |
| 2 | Floor | all | pale matt grey | big | dark polished concrete, roughness 0.06, cool tint | closed |
| 3 | Terrazzo band | mosaic, poker_S | a rectangle in the wrong place, chips as blobs | big | U-shaped border x -5.25..-1.05, south half-circle r 2.10; chips smaller and fewer | closed |
| 4 | Poker rug | mosaic, poker_S_L2399 | blob outline, wrong place, pattern only similar | big | stadium x -4.65..-1.65, r 1.50; 38 band shapes traced from the mosaic (see note) | closed after round 3 colour fix |
| 5 | Sofa rug | mosaic, sofa_S | wrong extent, pattern only similar | big | 2.42..6.12 x 0.05..3.58, navy ground, 17 chamfered cells read by hand | closed; cells under sofas and table are guesses |
| 6 | Coffee table top | sofa_S_L9927 | tile pitch too coarse | medium | pitch 0.21 m | motif colour fixed in round 3 |

Note on tracing. Poker rug: the mosaic was clustered into colour classes, hidden areas (under chairs and tables) filled from the
nearest class, and the class outlines turned into flat filled shapes with five hand-chosen wool colours. No photo pixel is on the
geometry. The outlines were made by a program, not drawn by hand. Under furniture the bands are a guess.

### Round 2 - things of the wrong kind (`r2.py`)

| # | Item | Photo | Difference | Size | Fix | After |
|---|---|---|---|---|---|---|
| 7 | Poker chairs (10) | poker_S_L2399, poker_N_R3678 | wrong kind of chair | big | built: black leather tub shell, seat, four splayed oak legs; one mesh, 10 instances, same names and places | closed (back a little higher and fuller than the photo: small, open) |
| 8 | Plants | fig_R4952, ceiling_L10806, hightop_N1 | wrong species, too light | big | built fiddle-leaf figs (5) and monsteras (5); other library plants darkened | partly: kind and colour right, leaves are simple flat shapes (medium, open) |
| 9 | Arcade cabinet | arcade_L8431 | box | big | profiled side panels, marquee, tilted screen, control deck, coin door | closed; side art is a generic mosaic print, not the real art (by rule) |
| 10 | Cocktail arcade tops | cocktail_arcade_R1414 | plain black | medium | generic green/yellow/orange print and small dark screen | closed (print brighter than the photo: small, open) |

### Round 3 - small objects and remaining tones (`r3.py`, `r3b.py`)

| # | Item | Photo | Difference | Size | Fix | After |
|---|---|---|---|---|---|---|
| 11 | Poker rug outer band | poker_S_L2399 | read grey, photo is pale cream-sage | medium | lighter; first try too white, set to (176,181,154) | closed |
| 12 | Toy shelf | toy_shelf_L10204, R11642, fig_R4952 | solid box, nothing on it | big | three boards, seven uprights with two round cut-outs each; 6 bowling pins, red skittle, wooden box, generic game boxes in the bays | closed for the shelf; toys (truck, figures) not built (small, open) |
| 13 | Side table bowl | coffee_table_R8593 | missing | small | wooden bowl with four balls | closed |
| 14 | Wall foosball | wall_foos_L5122, door_N_L3074 | plain green panel | medium | salmon ends, centre line and circle, goal boxes, players on rods | closed from room distance; players are blocks (small, open) |
| 15 | Wheel | column_c_R5601 | no hub | small | teal hub | closed; rim still paler than the dark iron-bound rim in the photo (small, open) |
| 16 | Sofa cases, coffee table frame | sofa_N_L10150 | grey oak | medium | warmer walnut and birch tints | closed |
| 17 | Coffee table motif | sofa_S_L9927 | rings too pale | medium | brown rings on cream | partly: rings only, the photo has a flower in each ring (small, open) |
| 18 | Columns | column_c, wall_foos | too dark and blue | medium | concrete lighter | closed |
| 19 | Video wall | tv_wall_R2116 | too bright and pastel | medium | emission lower, colours deeper | closed; content is a generic stand-in by rule |
| 20 | Classic foosball | foos_small_R11699 | brown cabinet | medium | black | closed |
| 21 | Coves | ceiling_R6228 | weaker than the photo | small | emission 6 -> 8 | closed |

### Round 4 - last details (`r4.py`)

| # | Item | Photo | Difference | Size | Fix | After |
|---|---|---|---|---|---|---|
| 22 | Poker table rim | poker_N_R3678 | flat chrome ring | small | raised black rail, grey chip slots at each seat | rail closed; the slots do not show in the renders (small, open) |
| 23 | Arcade marquee | arcade_L8431 | plain red | small | yellow and blue stripes (generic) | closed |
| 24 | West wall plates | cocktail_arcade_R12295 | bare wall | small | seven white/black plates, places guessed (`_guess`) | closed as a kind; places are guesses |

## 3. Still open

- Plant leaves are flat built shapes; a library model of fiddle-leaf fig or monstera was not found on Poly Haven (medium).
- Corridor and next room past the north doors: the photos show plants, a long table and ceiling lights there; the rebuild has bare
  stand-in rooms (`_guess`). Outside the room, left as is (medium in the two corridor views only).
- Outside the windows: generic building blocks instead of the real street (by design; nothing from the capture is pasted).
- Small things not built: toys on the shelf top, bar-top items, posters by the corridor door, exit signs' text, players as figures.
- Arcade art, cocktail tops, video wall, target picture: generic stand-ins (`_generic`) by rule.
- Sofa rug cells hidden under the sofas and the coffee table, and poker rug bands under chairs and tables, are guesses.
- Red skittle and wooden box on the shelf top stand at guessed places: bar_island_L8585 shows the skittle where the render has the box,
  and foos_small_R10561 shows the skittle where the photo has none.
- Poker rug outer band is still a little whiter than the photo's cream-sage in poker_S_L2399.
- Tub chair back slightly taller than in the photo; wheel rim paler; coffee tile has rings without the flower.

## 4. Counts and physics

| | v1 | v2 |
|---|---|---|
| Objects | 567 | 611 |
| Physics shapes | 106 | 106 |

Replaced objects kept their names, places and footprints (chairs, plants, arcade cabinet, toy shelf, rugs), so the existing shapes
still fit. Everything added in rounds 3 and 4 that stands on furniture (pins, skittle, boxes, bowl, balls, wall plates) is in
`4_Detail` without physics: visual only. Textures are packed; the save prints an empty list of unpacked images.

## 5. Not verified

- Physics shapes were not re-measured against the new meshes; the count and names are unchanged and the new chairs, plants, cabinet
  and shelf were built inside the old footprints, but no overlap test was run. The poker rail (radius 0.765 m) was not compared with
  the table's shape.
- No brightness number was computed against the photos; light was judged by eye on the pairs.
- Round renders are 48-64 samples at 640x480; no high-sample final render was made.
- The blend was not opened in Isaac or exported to USD.

Time: about 40 minutes (14:48 to 15:25 server clock), four rounds.
