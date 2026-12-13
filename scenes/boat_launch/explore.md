# boat_launch - Explore

Run: unattended, 2026-12-12, GPU server, Blender 4.5.17, path tracer on GPU 0. Work folder `tmp/unsplat_outdoor_boat_launch/`.

## Scene choice
- Dataset: public Wanderland v2 showcase (`ai4ce/wanderland`, `data/v2/01_showcase/`, 42 scenes, no token).
- Chosen: `1VLZf6c5WwV8XLVjPFPzsBGAyvIv3AVYR`. Download 2.65 GB (photos 2.52 GB, splat 126 MB, mesh, poses).
- Why: the scene ids are opaque, so the choice was made by measurement. For seven candidates only the mesh and the poses
  were fetched, and the share of camera-path samples with a surface overhead was counted:
  16KevVaMXK 17/27, 1GCe8PcANC 21/21, 1OaiYBGGYy 17/17, 1TMhJb_m2g 14/19, **1VLZf6c5Ww 0/24**, 1slKjdh4C5 15/19, 1wPRXcXNdF 17/26.
  Only this one is certainly under open sky. It has posed photos (7,084), a splat and a mesh, and is under 6 GB.
- Wrong first pick: `19HSNoP-iiuv5E5-ARKuCM4PXC-MiBe82` (tall mesh, small download) was an indoor T-shaped corridor
  (18/18 samples with a surface overhead). Its download was stopped; the small files, the splat (104 MB) and a partial
  `fisheye.tar.gz` are still on disk under `_hf/` (nothing deleted).

## What the place is
A public riverside boat launch on a clear summer day, sun high (measured from the photos: azimuth -165 deg, elevation 62 deg in
the build frame). A pale weathered asphalt lot slopes gently (about 1.5 %) to a concrete ramp that runs into the river. Two
floating docks with timber piles flank the ramp. West of the ramp is a kerbed gravel shore with three chipped yellow bollards;
east is a riprap bank with a band of tall weeds and shrubs; south is a kerbed grass island with a black lamp post. Far around:
river, wooded hills, a tree line with a car park and houses.

## Frame and scale
- Build frame: z up, dataset frame rotated (A = [[1,0,0],[0,0,1],[0,-1,0]]), yaw -7 deg, lifted 0.85 m so the lot at the ramp head is z = 0.
  Metric (lidar rig); camera 1.28-1.33 m above ground (checked at 8 path samples).
- Camera path 274 m, covers 40 x 24 m. Photos are 1456 px fisheye pairs (left/right); poses state 2912 px, so lens values are halved.
- Water level -0.33 m (where the scan's ground stops on ramp and shore). Ramp slope about 2 % above water, steeper below (guessed).

## Part rebuilt
Capture is far over 300 m2. Detailed part: x 17.5-35.5, y 1-17.5 (about 297 m2): ramp head, landward ends of both docks,
gravel-shore corner with bollards, sign post. The rest of the lot, the banks, the river, trees and hills are built simpler as
surroundings so no view ends in nothing.

## Evidence used
- Mesh: 1.5 M surface samples -> ground height map (0.25 m cells), list of tall thin things (posts, piles) with positions and tops.
- Splat: top-down picture of the ramp area with a 1 m grid (`ortho_plan_area.jpg`) for kerb lines, dock outlines, zone borders.
- Photos: 102 views picked by 4 m floor cell x 4 headings, rectified to 100 deg pinhole (`rect/`, `views.json`), 6 contact sheets.
  Looked at: 12 first-look views + contact sheets 2 and 3 (40 views) before building; all 102 as pairs after each full round.
- Rig check: the first build was rendered through all 102 cameras; ramp, docks, piles, sign post, kerbs and lamp posts land on
  their photo positions (see `block_sheet.jpg`).

## Inventory (fixed order: space, zones, objects, detail, light)
| item | where (x, y) | size | colour sampled | source |
|---|---|---|---|---|
| asphalt lot | everywhere south of y 3.4 | slopes 0.5 -> -0.2 m | #c3c1bd in sun | mesh heights + photos |
| concrete ramp | x 21.2-31.2, y 3.4 -> river | 10 m wide | #d1cac0 dry, #9b9995 wet | splat top view |
| gravel shore west | x < 19.8, y 2-13 | | #a79e97 | splat top view |
| riprap bank east | x > 33 | rocks 0.3-0.9 m | pale beige grey | photos |
| grass island south | y < -9.2, x < 23 | | green, dry patches | photos |
| river water | north, east, inlet west | level -0.33 | #98aab1 near (sky reflection) | mesh edge |
| kerbs | gravel shore edge; grass island edge | 0.2 x 0.16 m | concrete grey | splat top view |
| dock west / east | x 19.15-20.95 / 31.35-33.15, y 12.6 -> 42 | 1.8 m wide, tops +0.22 / +0.12 | grey weathered deck, black fender | mesh + photos |
| gangways | landward dock ends | 1.8 x 2.3 m | concrete | photos |
| piles | (18.6, 19.0) top 3.26; (33.6, 19.6) top 3.21 | 0.32 m dia | grey-brown timber, white caps | mesh |
| sign post | (34.2, 14.9) top 3.97 | timber post, yellow top, white + yellow plates (generic) | | mesh + photos |
| yellow dock posts | (31.4, 12.8), (31.4, 14.1) | 0.95 m | yellow | mesh |
| bollards x3, lying plank, pipe stub | around (14.3, 4.3) | 0.85 m | chipped yellow #958965 | mesh + photos |
| lamp posts | (11.5, -10.0); (44.2, 1.2); a third further south-east (guess) | 4.3-4.6 m | black | mesh + photos |
| weeds / shrubs east | x 41-46, y -18 -> 34 | up to 2 m | #748954 | mesh + photos |
| tree lines south / west, wooded bank north-west | 45-90 m away | 8-12 m | green | photos only (guess) |
| far hills | 1.5-3 km ring | about 100 m | hazy green | photos only (guess) |
| sky | clear blue, no cloud | | #6ea0db high, #75a8e6 low | photos |

## Left out on purpose
People (the operator's arm and hair are in some photos), parked cars, the red sculpture, houses, birds, a bench by the east lamp.
No real CC0 model exists in the library for the cars; they are listed, not faked.

## Decisions made alone (unattended)
- Scene picked by the overhead test, not by looking at every scene.
- Clear-sky model built in Blender (no cloud in the photos) plus a sun lamp at the measured direction, instead of a library sky picture.
- Trees and shrubs are library models of unidentified species, named `_standin`; far tree lines, the north-west bank and hills are `_guess`.
- Sign plates are plain generic plates (`_generic`), no text.
