# library - refine

Brightness ratio (render / photo, 3x3 patches per pair): round 1 median 1.30, 55 % inside 0.6-1.4 -> round 2 1.06, 59 % ->
round 4 1.05, 63 % -> round 4b 1.13, 61 % -> round 5 (final) 1.07, p10 0.61, p90 2.38, 60 %.

| # | round | difference | size | state |
|---|-------|-----------|------|-------|
| 1 | 1 | whole picture too bright and pale | large | closed r2 (exposure, sky, window light) |
| 2 | 1 | wall and shelf blue too pale | large | closed r2 |
| 3 | 1 | floor too pale | medium | closed r2; still a little more orange than the photo |
| 4 | 1 | books too orange, no labels | medium | closed r3 (14 cloth colours, generic labels) |
| 5 | 1 | middle clerestory window that does not exist | medium | closed r2 |
| 6 | 1 | rug grey bands too small, no cream teeth | medium | closed r3; lattice is approximate |
| 7 | 1 | window reveals blown white | small | closed r3 (lamps moved); render windows now greyer than the photo |
| 8 | 1 | side-table top too shiny | small | closed r3 |
| 9 | 1 | bolster stripes run along the length | small | closed r3 |
| 10 | 1 | table too pale | medium | open: darker since r4, still more orange and more striped than the grey-brown weathered top |
| 11 | 1 | chair frames too light, back grey | medium | closed r4b (dark leather back, thin dark frame); two seats tan as in the photo |
| 12 | 1 | armchair pale and boxy | medium | open: still boxy, visible seams at the wings, square buttons; real one is rounded |
| 13 | 1 | mural is streaks, not the engraved map | large in east views | open by rule (no capture picture); direction fixed r3 |
| 14 | 1 | corridor walls plain: perforated panels, doors, signs, handles missing | medium in corridor views | open |
| 15 | 1 | outside the windows: plain grey instead of city buildings | small | open (guess) |
| 16 | 1 | glass wall lettering and meeting room contents | small | open (guess) |
| 17 | 1 | exit signs missing | small | open |
| 18 | 1 | typewriter generic | small | open |
| 19 | 1 | ceiling slots longer than real | small | open |
| 20 | 3 | steel bin faceted, no brushed streaks | small | open |
| 21 | 3 | bench cushion end is one red block | small | r4b tried lengthwise stripes: wrong (photo stripes run across); reverted r5. End face stays one colour |
| 22 | 4 | wall colour variation barely visible | small | open (left subtle on purpose) |
| 23 | 4b | bench legs: photo has tapered legs, render has plain blocks | small | open |

Opened 23, closed 11, open 12.

Three worst objects (armchair, chair, bench): photo crops in `worst_objects_photo_crops.jpg` (bench crop a is black, a bad view
choice, so the bench has two photo sides); render close-ups in `refine_5/sheet_0.jpg` (armchair 1 side, bench 2 sides, chair 1
side) and, on the GPU server, `refine_4/sheet_0.jpg` (armchair 2 sides, chair 2 sides) and `refine_3/`.

Rounds: r1 54 views, r2 24, r3 24, r4 60, r4b 60, r5 60 (final; all five sheets looked at).
