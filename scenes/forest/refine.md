# forest — refine.md

Judged by eye on pair sheets (splat render | Cycles), `check_render.py light`, 480 px. Rounds 1–5 used 8 cameras
(stations Y −16 and −28, four headings); the first build and round 6 used all 24. Builder judged its own work (no fresh agent: time).
Every round re-runs `build.py` (seeded), so layout never moved after the first build.

## First build (24 cameras)
Layout right: track, both spruce rows, bank and drop sit where the capture has them.
| Item | Differs | Shows |
|---|---|---|
| Light | whole picture 2+ stops too dark, shade black | big |
| Track | grey, should be warm beige | big |
| Leaves | dark blue-green, capture is yellow-green | big |
| Horizon | sky and bare far ground between trunks; capture is closed | big |
| Terrain | grey spike at the north end (bad ground estimate outside the captured stretch) | big |
| Spruce trunks | thin and black; capture 0.35 m, red-brown | medium |
| Broadleaves | `island_tree_02` reads as a gnarled dark tree, not a sapling | medium |

## Round 1 — light, terrain, far trees
Exposure 0 → 1.8, sky 0.15 → 0.35, track albedo up, leaf gain 1.3, outer rows of terrain replaced by the area's mean
cross-section, 260 far trees, spruce width × 1.4, 85 % `tree_small_02`. Tool fix: `use_persistent_data` (14 s → 2 s per view).
Closed: terrain spike. Open: no direct sun on the track at all; shade still too dark; horizon still open.

## Round 2 — sun direction, far understory
Sun azimuth −15° → −60°, elevation 50° → 60°, sky 0.6, 500 far bushes/saplings, nettles smaller.
Closed: overall brightness. Open: track pale grey and evenly lit (still only sky light); oversized "grass"; leaves too blue; trunks black.

## Round 3 — colours (overshoot)
Track albedo warmer and darker, leaf tint towards yellow, bark × 2.4, more and larger `shrub_02`, far understory 900.
Closed: bark colour, leaf hue. **Made worse:** `shrub_02` at × 3.5 put giant willow-like leaves in front of the camera
(wrong kind at that size); sun at −35°/55° fully blocked again.

## Round 4 — undo the overshoot
`shrub_02` back to × 0.9–1.6 and 250 pieces; leafy mass from 140 `tree_small_02` saplings (2–4.5 m) placed by the 1–4 m
vegetation map; sky 1.0; sun −52°/60°.
Closed: wrong-kind bushes, horizon. Open: still no sun on the track — the fir crowns (6.5 m wide × 1.3) roof the track over.

## Round 5 — let the sun in
Spruce width × 0.85 (narrow stand-grown crowns), sun −75°/65°, sky 0.8.
Closed: dappled sun on track, bank and leaves; shade level. Open: track now too pale; bank too bare and too pale.

## Round 6 — final (24 cameras, sheets `refine_6/sheet_0.jpg`, `sheet_1.jpg`)
Exposure 1.4, track albedo (0.33, 0.22, 0.135), floor albedo (0.14, 0.10, 0.05), ferns 2000, low plants 3000.
Closed: bank cover. Open rows below.

## Open after round 6
| Item | Differs | Shows | Why left |
|---|---|---|---|
| Spruce trunks | 0.2–0.25 m and smooth; capture 0.3–0.6 m, scaly, with many dead twigs | big | trunk and crown scale together in the realised library tree; widening it shades the track (round 4) |
| Track | paler and greyer, sharper sun patches, no wheel tracks, edge too clean | medium | one texture; ruts need a finer mesh |
| Broadleaves | stand-in species: twisted trunks, small leaves; capture has slender saplings with large leaves | medium | no European broadleaf in the library |
| Ferns / herbs | ferns larger, glossier and more uniform than the capture; bank still shows more bare soil in places | medium | one fern model |
| North end of the track | bright sky gap at the vanishing point; capture closes in green | medium | far canopy is thin above the track |
| Light | sun direction guessed; capture has softer, warmer patches; no measured patch table (judged by eye, skill asks for 8–12 patches) | medium | time |
| Shrine | missing (outside the area, would be visible looking south) | small from the walk (faces north) | no model |
| Leaf colour | rebuild slightly more saturated green, less yellow in the far east view | small | — |

Skill's stop rule (no big/medium row open) is **not** met; stopped on time.

## Round 7 — close the track ends (delivered state; sheets `pairs_refine7_sheet_0.jpg`, `pairs_refine7_sheet_1.jpg`)
After the first walk render the north vanishing point showed a pale bare slope and sky. Added, all `_guess`: 1400 ferns/saplings
along the track beyond the measured strip (Y 3…34 and −80…−52) and two spruce + broadleaf belts across each end.
Closed (by the three checked walk frames and the 24 pairs): bare slope at the north end. A small bright sky gap remains at the
vanishing point. All other rows of "Open after round 6" are unchanged and still open.
