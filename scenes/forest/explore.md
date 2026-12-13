# forest — explore.md (unattended run, 2026-12-12)

Capture: "Forest Path – Zwierzyń – Poland" by jimi15 (SuperSplat, CC BY-NC). 3DGS only, no photos, no poses.

## Frame (stated once, used everywhere)
Capture's own frame turned so up is Z, metres: (X, Y, Z) = (raw x, raw z, −raw y). The path runs along Y;
"N" in view names means +Y, "E" means +X. Scale is the capture's own (not checked against a known-size object:
none exists in the area; path width 2.4 m and trunk diameters 0.3–0.6 m are plausible).

## Sources
- Splat: `source/` holds only a SOG LOD layout (57 chunks, 5 LODs, 16 M at LOD 0). Not decoded again: the already
  decoded `measure/lod0.npz` (16 M Gaussians, base colour only, no view-dependent colour) was used for rendering and measuring.
- No photos, no poses, no collision mesh. Reference pictures = gsplat renders from my own cameras.
- Read from the old run: frame convention and the old path centre line (cross-check only). Not used: old .blend, old tree list
  (trunks were detected again; the main row agrees within 0.2 m).

## Area (decision)
X −4.5 … 7.5, Y −34 … −9: **12 × 25 m = 300 m²**, the stretch where the capture is sharpest and where the roadside shrine
(Y ≈ −40 … −44, west side) is outside. Reason: no library model for the shrine; walking north keeps it out of view.
Surroundings built simply out to about 35 m; four invisible limit walls (guessed boundary, user did not ask where).

## Views looked at
28 exploration views (7 stations × 4 headings, 6 m apart) + 24 check cameras (6 stations × 4 headings, 4 m apart, 1.3 m high,
75°) + 3 top maps (ground colour, height, vegetation by height band). All looked at.
Everything is seen from the path only: the back of the bank, the far side of every trunk and everything beyond ~10 m are guesses.

## What the place is
A dry sandy forest track on a hillside in a mixed spruce forest, early summer, sun through the canopy.
West of the track an earth bank rises steeply; east of it the ground drops gently, with a planted row of mature spruces
2.3 m from the track centre and a second row 3.3 m further.

## Inventory
| # | Item | What it is | Where / size (how measured) | Colour sRGB (sun / shade) | Plan | Sure? |
|---|---|---|---|---|---|---|
| 1 | Track | packed sandy soil, two faint wheel tracks, needles and twigs | centre X 0.5…1.0, width ≈2.4 m (views; vegetation map gives only 0.4–1.4 because branches overhang), falls 0.6 m from Y −34 to −9 (height map) | 208,184,157 / 67,53,38 | terrain from height map, `forrest_sand_01` tinted | high |
| 2 | West bank | bare brown earth + needle litter, 35–45° slope, 3–5 m rise by X −5 | height map (lowest dense layer per 0.25 m cell); beyond X −6 not seen | 138,125,91 / 26,25,12 | terrain, `forest_floor` + `brown_mud_leaves_01` | medium |
| 3 | East floor | litter under herbs, drops ~1.5 m by X 6.5 | height map | 153,147,112 / 22,21,10 | same material | medium |
| 4 | Spruce row 1 | mature Norway spruce, bare red-brown trunks with dead twigs to ~8 m, crown above | X ≈ 3.0–3.4 at Y −26.6, −22.8, −19.3, −15.8, −12.2 (+ −8.4, −5.1 outside); Ø 0.29–0.35 m; top ≈ 19–22 m (trunk detector: vertical occupancy 1.2–3.6 m) | bark 58,46,36 | `fir_tree_01` (geometry nodes, realised), 2 variants | high (position), medium (kind) |
| 5 | Spruce row 2 + bank trees | same, partly hidden by leaves | X ≈ 6.4–7.1 (Y −30.5 … −11.4); bank X −2.3 … −5.2 | bark 56,58,32 | same | medium |
| 6 | Young broadleaves | hazel / beech / hornbeam-like saplings 2–6 m, leaves to the ground, overhang the track from the west | 50 leafy columns found by the detector; vegetation map 1–4 m | leaves 160,172,100 / 31,40,8 | `tree_small_02` (+ few `island_tree_02`) — stand-ins, no European broadleaf in the library | low (kind) |
| 7 | Ferns | bracken-like, 0.6–1 m, dense on the bank Y −24…−40 and east verge at Y −32 | views; map 0.2–1 m | 170,176,106 | `fern_02` × 1.4–2.5 | medium |
| 8 | Herb layer | mixed low leafy plants, nettle-like stems, grass strip along the east edge Y −26…−38 | views | as 6 | `shrub_03/04`, `weed_plant_02`, `nettle_plant`, `grass_medium_01`, `shrub_02` | low (kinds) |
| 9 | Litter | twigs and small branches | views (few visible) | – | `dry_branches_medium_01` | low |
| 10 | Shrine | small roadside shrine, white columns, roof | Y −40…−44, X ≈ −2.5, outside the area | – | **left out, no model** | – |
| 11 | Sky / sun | clear summer day; no sky visible at eye level | sun direction could not be measured (see below) | – | Nishita sky + sun lamp | low |

## Decisions (where the user would have been asked)
1. Area as above (shrine excluded).
2. Splat = decoded 16 M copy in `measure/lod0.npz` instead of decoding the SOG again.
3. Path width 2.4 m from the views, not from the map.
4. Sun: shadow bands on the top map run roughly E–W, which only says "from the east or south-east". Final value
   (azimuth −75° from +X, elevation 65°) was chosen in refine so that sun reaches the track as in the capture: a guess.
5. Broadleaf kinds are stand-ins (item 6). Spruce = Poly Haven fir.
6. Limit walls on the area rectangle, marked `_guess`.
7. Terrain is its own collider (mesh), not a box: a box cannot represent a 40° bank.
8. No separate wire underlay in the file: the terrain is the measured height map itself; measured trunk positions are
   kept as `ref_trunk_*` markers in `0_Reference`.

## Not seen / guessed
Ground beyond X < −6 and X > 10 (slope capped / continued), everything beyond Y < −40 and Y > −4 (mean cross-section of the
area continued along the path's slope), all far trees and far understory (`*_guess`), crown shapes above ~8 m (splat is mush there).
