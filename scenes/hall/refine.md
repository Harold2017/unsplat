# hall - refine

Check pictures: `agentic_recon/tools/check_render.py` in `light` mode, Blender 4.5, GPU 0. Pair = photo | render.

## Round 1 (all 144 cameras, 139 s) - photos looked at again first through 12 close crops (`crops_r1.jpg`)
| # | size | difference | status |
|---|---|---|---|
| 1 | big | whole picture too bright and washed out (median render/photo 1.36); green pale, floor white | closed in round 3 (view transform Standard, lamps 80 -> 40 W, exposure -0.45; median 0.94) |
| 2 | big | west end ceiling is foil-wrapped in photos, white in render | closed round 2/4 (foil ceiling panel; dark boxes removed in round 4) |
| 3 | big | room behind the storefront bright cream; photos dark with warm light and wood floor | closed round 2 |
| 4 | medium | purple board too pale and flat | closed round 2 (dark purple, 12 lighter panels, generic) |
| 5 | medium | open lift cab black | closed round 2 (lamp inside) |
| 6 | medium | white door + extinguisher cabinet + steel corner guard on the north wall east of alcove 2 missing; extinguisher was on the wrong wall | closed round 2 |
| 7 | medium | alcove and branch mats too light | closed round 2 |
| 8 | medium | cafe door glass pale; photo warm and darker with tan decal | closed round 2 |
| 9 | small | wall phone, backpack, notices on freight doors, green sign missing | closed round 2 (plain stand-ins) |
| 10 | small | floor has no visible speckle | open - chips are in the material but too fine to show at 640 px; not checked close up |

## Round 2 (24 affected cameras, 23 s)
| # | size | difference | status |
|---|---|---|---|
| 11 | big | still 1.37x too bright, floor yellowish and clipped | closed round 3 |
| 12 | medium | foil duct boxes at the west end render as dark blocks | closed round 4 (boxes hidden, foil lighter and less mirror-like) |
| 13 | small | wall screens sky-blue, photos dark blue | closed round 3 |
| 14 | small | lettering overlaps the directory sign at x 23.3 | closed round 3 |

## Round 3 (all 144 cameras, 171 s)
| # | size | difference | status |
|---|---|---|---|
| 15 | medium | stainless walls and doors darker than photos | changed in round 4 (lighter, less metallic) - see result below |
| 16 | medium | ceiling: photos show ribbed slab, conduits, more pipes; render has plain beams and one pipe run | open - general look only, routing not traced |
| 17 | small | directory sign rows too white and large; real one has small text | open - generic by rule |
| 18 | small | floor reflections of the lamps are softer and wider than in photos | open |
| 19 | small | cafe decal is four plain rings, real one is a gear pattern | open - generic by rule |
| 20 | small | guard not built, desk clutter missing | open by rule (no people; small things) |

## Round 4 (final, all 144 cameras)
152 s. Brightness median 1.07, 69 % of patches inside 0.6-1.4 (p10 0.62, p90 1.66). Sheets are in `refine_4/`; only sheet 0 (west end) was looked at after this round, the other 11 sheets were last looked at in round 3 (4 of 12) and round 1 (all).
| # | size | difference | status |
|---|---|---|---|
| 15 | medium | stainless now the right brightness but reads as flat grey paint: no brushed sheen, no stretched lamp reflections | open |
| 21 | small | a dark beam shows under the foil ceiling at the west end that photos do not have | open |

Totals: 21 rows opened, 13 closed, 8 open (10, 15, 16, 17, 18, 19, 20, 21).

## Light check
Brightness of render / photo on a 3 x 3 patch grid of every pair (`ratio.py`): round 1 median 1.36 (53 % of patches inside 0.6-1.4), round 2 1.37, round 3 0.94 (60 % inside; p10 0.43, p90 1.49). The patches outside are mostly stainless steel (too dark, row 15), the store room behind glass and photo patches filled by a person or motion blur.
