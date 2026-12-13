# stationlot (Fable run): explore

Second rebuild of Wanderland scene `1I2hMt2zvkn3PW8-A2QqQPG5kpmon4E74` (commuter-rail car park, sunny noon). Run unattended; every
point where the user would agree is a decision below. Work folder `R/tmp/fable_stationlot/`. Blender 4.5.17 headless, Cycles on GPU 0.

## What was reused from the earlier run (`R/tmp/opus_stationlot/`, read only, copied)
- Frame: Blender frame = A @ capture, A = [[1,0,0],[0,0,1],[0,-1,0]], metres, Z up. Lot frame: u along the aisle, v across it
  (+v toward the north row), origin Blender (30, -8), +u at -20 deg from +X.
- Space: u -10..+10 by v -11.5..+3.5 = 20 x 15 m = 300 m² (the cap): aisle, south car row, lawn strip. Robot camera 1.3 m.
- Terrain height map (`ground_uv.npy`, already clamped to 0.1 m above the 5.5 m median), stall slot layout and `occupancy.json`,
  the 38 rectified reference photos and their rig cameras (`ref/`, `ref_cams.json`), lamp positions, sun direction (elevation 68 deg),
  sky/sun/asphalt settings, fence, footbridge, station walls and roof, and the **same 144 walk poses** (`walk_poses.json`, 80 deg).
- Its inventory (below, unchanged) was re-read against `refsheet_0.jpg` and the 3DGS walk frames; not re-measured.

## What the photos show that the earlier build missed (re-read of refsheet_0 and the walk frames)
- Lawn-strip trees: young trees with a thin grey trunk and a **dense, rounded, light yellow-green crown** of fine drooping leaf
  sprays, crowns nearly touching along the strip. Sunlit crown about (130,170,85), shaded (70,95,50).
- Behind the north car row and at both aisle ends: a **solid wall of taller trees** (no sky gap at the horizon). At the +u end a
  red-brown **brick building** closes the aisle; a very large tree stands right of the aisle beyond the fence (u about +35).
- Cars are ordinary glossy cars seen at 3-10 m: sedans, many SUVs, three red pickups, one yellow sports car. South row is parked
  nose-in (rears and plates face the aisle) except the red Toyota pickup, which is backed in; the north row noses toward the lawn.

## Decisions (unattended)
| item | decision | reason |
|---|---|---|
| lawn-strip and surrounding trees | **Built to measure from library parts**: trunk and limbs as tapered tubes with the Poly Haven `jacaranda_tree` bark, crown of 330 instanced `jacaranda_tree_leaves_a..e_LOD1` leaf sprays inside an ellipsoid, pointing outward. 3 variants (seeds 11-13), about 30 k polygons each, instanced 231 times. | All 7 candidate library trees were rendered side by side (`renders/tree_thumbs.jpg`: jacaranda_tree, island_tree_01/02/03, searsia_burchellii, searsia_lucida, tree_small_02; the last four fetched or checked fresh). Every one is sparse and gnarled; none has a dense round crown. The built tree uses only real scanned foliage and bark, no spheres or boxes. Marked as built, not a species match (the fine compound leaf is closer to honey locust than to the capture's trees). |
| leaf colour | Hue/Saturation node after the leaf colour texture (found also inside node groups): hue 0.5, saturation 0.8, value 2.4, value varied +-13 % per tree by object random. | photo samples; value 1.7 rendered too dark, 2.6 with hue 0.47 too yellow. |
| tree count and sizes | strip: 19 trees at the earlier mesh positions, 4.4-5.3 m; north belt 40 trees 6.5-8.5 m at v 10-12.5 and 32 trees 10-14 m at v 16-22; south: 8 placed trees (incl. the 13.5 m one at u 35), 12 at u 16..62 behind the fence (v -20..-24.5), 34 at v -34..-41; aisle ends: two staggered belts each side at 62-80 m; +u belt left open over the aisle and closed by the brick building at u 128 (first tried at u 96: twice the apparent size in the walk frames). All outside the 300 m² are `_guess`. | closes the horizon with real geometry instead of a painted band. |
| cars | Real car models. **Sedan/coupe: the Blender Foundation `BMW27` demo car** (BMW 1M, by Mike Pan, **CC0**, https://download.blender.org/demo/test/BMW27_2.blend.zip), flattened to one mesh (291 k polygons, subdivision capped at 2), shared by every slot, paint colour from the object colour. **SUV/crossover: derived from the same CC0 mesh** (body above the sill stretched 1.25x in height, wheels 1.12x, 4 % wider, 5 % longer): a derived shape, not a scanned SUV. **Pickup and far SUVs: Quaternius "Pickup Truck" and "SUV"** (CC0 1.0, https://poly.pizza/m/qn4grQgHm8 and https://poly.pizza/m/xsMtZhBkxL, files from static.poly.pizza), low-poly; used only beyond u = +-14 because they read as toys up close. Inside the area the three pickup slots hold a large red crossover named `_standin_crossover` (wrong kind, listed). | Poly Haven has no car except `covered_car` (model list queried through its API). Kenney's car kit page gave no direct file link. No account or key was used anywhere. |
| car orientation | south row rear to the aisle, pickups backed in; north row nose to the lawn. | photos `u+00_v-05_mv`, `u+04_v-01_pv`. |
| brick building (+u end), station windows/trim/porch | simple boxes with generated colour variation, `_guess`. | seen in the walk frames; sizes from apparent size at 80 deg (about 15 m wide at about 105 m). |
| lawn | scanned `aerial_grass_rock`, tint (150,155,96), brightness 1.4 (patch ratio 0.89-1.01 against the photos). No tufts. | the earlier lawn rendered 0.67-0.79 of the photo here. |
| physics | one box per car (movable, `steel`), one trunk cylinder per tree (`bark`), lamps and fence `steel`, buildings `brick`, ground boxes `asphalt`/`grass`, four invisible limit walls `concrete` (`_guess`). Names from `materials.json` (copied from `unsplat_hall`). | skill, level 6. |
| packing | library textures packed into the .blend; the 38 capture photos (rig camera backgrounds) are **not** packed and stay as external files in `ref/`. | hard rule. The earlier run's `file.pack_all()` packed them. |
| new assets | fetched into the work folder (`assets/`), not into the shared `agentic_recon/assets/`. | keep shared folders untouched. |
| judge | the builder judged its own pairs (no fresh agent). | time budget. |

## Not verified / guessed
- Tree species, sizes of everything beyond 25 m, the brick building, what lies behind the south fence (tracks, train: left out).
- Car makes: every sedan is the same BMW coupe; colours inside the area follow the photos, order outside is a palette.
- Sun azimuth along u (carried over as a guess).

---
# Reused from the earlier run (opus_stationlot/explore.md, unchanged; its car, tree and far-tree plan rows are replaced by the table above)

# stationlot: explore

## Scene and why
- Dataset `ai4ce/wanderland` (Hugging Face, public, no token), scene `data/v2/01_showcase/1I2hMt2zvkn3PW8-A2QqQPG5kpmon4E74`,
  downloaded to `R/data/wanderland/_hf/data/v2/01_showcase/1I2hMt2z.../` (3dgs.ply, scene.ply, transforms.json, info/, reports/, fisheye.tar.gz + extracted fisheye/, 3.4 GB).
- Screening: 16 unseen showcase scenes (the smaller ones), `scene.ply` + `transforms.json` only; a ray straight up from 200 camera
  positions per scene. Overhead-hit rate: this scene 0.00 (fully open), `1TMhJb...` 0.10, `1slKjd...` 0.20, the other 13 at 0.45 to 1.00
  (indoor). Then 8 splat views and 38 photos confirmed it: an open commuter-rail station parking lot on a sunny day, river side.
  `1R2Le3D4...` already sat in `_hf` (fisheye only, not in the known list); it was avoided in case another run is using it.
- Name: `stationlot`. Place: a commuter-rail station car park (the pedestrian bridge carries "PEEK..." lettering;
  likely Peekskill, NY, on the Hudson). Photos are from about 2026-06-03, around 12:20 local time.

## Frame (decision)
- Files are Y-down (`reports/coordinate_transform_y_up.json`: raw Z-up `[x,y,z] -> [x,-z,y]`). Blender frame = raw Z-up = file `(x, z, -y)`;
  metres. transforms.json poses are camera-to-world with OpenGL axes (checked: gsplat renders at 3 poses match the photos).
- **Lot frame for every position below:** u = metres along the aisle, v = metres across it (+v toward the north car row and river);
  u = R(x,y) with origin Blender (30, -8), axis +u at -20 deg from +X. Top-down map: `rotmap.png` (mesh heights, camera path green).
- **Photos are stored at 1456 px, half of the 2912 px the lens values are given for**; intrinsics were scaled by 0.5 (first rectification
  without this showed only the fisheye rim, which caught it).
- Level check: the ground fitted from the mesh falls 0.2 m over 11 m toward +v (a 2 % drainage slope, visible as the aisle tilting
  toward the lawn); the stall lines and car roofs read level in the rectified photos, so the frame is treated as level and the slope as real.

## Space (decision, unattended)
- Area: u -10..+10 by v -11.5..+3.5 = 20 x 15 m = **300 m²** (the cap). It covers the middle of the main aisle, the south car row
  (nose-in stalls) and the lawn strip with its trees and lamps. The camera path runs along this aisle (v -3..-7), so it is the
  best-seen part. Outside it, built simply: the north car row (v 3.5..7.5), the aisle continuing both ways, the south fence, the station
  building, the pedestrian bridge, tree lines. Limit walls close the 300 m² for physics.
- Robot camera height 1.3 m. Capture camera height 1.2 to 1.6 m above ground.
- Sun: high, from the -v side (the operator's own shadow lies ahead of the camera when it faces +v; car fronts in the south row,
  facing +v, are in sun). Elevation about 68 deg (June, 41 N, near noon). The azimuth along u is a guess (about 15 deg toward -u).

## Sources
- splat (`3dgs.ply`, 650 k Gaussians, SH degree 3); LiDAR mesh (`scene.ply`, 75 k faces, TSDF 8 cm voxels: closes cars into lumps,
  good for ground, rows and trunk positions); 7926 fisheye photos (two side-looking fisheyes, ~190 deg); poses for every photo.
- Photos picked by pose: 4 m cells x 4 headings (+u, -u, +v, -v) inside the area, the nearest-heading photo per cell, re-pointed
  to a level 90 deg pinhole at 640x480: **38 views, all 38 looked at** (`ref/`, sheets `refsheet_0..2.jpg`). Plus 3 raw fisheye
  photos and 8 splat views across the whole lot.

## Inventory (fixed order)
Positions in the lot frame; "mesh" = scene.ply, "photo" = rectified refs; colours are sRGB 0-255 medians from the refs, in sun.

### Ground surfaces
1. **Asphalt aisle and stalls**: worn, pale grey asphalt, fine-grained, network of hairline cracks, a few dark sealed crack lines
   and darker patches; v -11.5..0 over the whole u range. Height from mesh: z -0.05 (v -11) to -0.25 (v 0). Colour sun
   (200,195,191) aisle, (184,182,175) stalls; shade under cars much darker. Refs: u+00_v-01_pu, u-04_v-05_mu, u+00_v-05_mv. Sure.
2. **Stall lines**: white paint, worn, 0.1 m wide, perpendicular to the aisle in the south row, v -7.3..-12, spacing about 2.7 m
   (photo count against car widths), (230,228,222) where fresh. Refs: u+00_v-05_mv, u+08_v-01_mv. Fairly sure of spacing (photo).
3. **Lawn strip**: mowed grass with clover and some brown, worn patches near the asphalt edge, v 0..3.2, about 0.1 m above the asphalt
   (mesh), no kerb (photo: grass meets asphalt with a soft edge). Colour sun (151,159,107), shade (116,131,83). Refs: u+04_v-01_pv,
   u-04_v-01_pv, u-08_v-01_pv. Sure.
4. North of the lawn: asphalt of the north row (v 3.2..8, mesh z -0.36..-0.5), then more lawn and trees toward the river. Medium.

### Walls, fences, gates
5. **South fence**: dark green welded-mesh / rail fence about 1.2 m high behind the south row at v about -13 (photo mv views, mesh
   rise at v -13..-14). Seen from the aisle side only. Medium.

### Buildings
6. **Station building**: low one-storey building with beige/cream walls and a brown hip roof with deep eaves, about 15 m long,
   centred near u 0..+5, v -20 (photo mv views; mesh rise at v -14..-16 is its forecourt wall). Outside the area: built simply. Medium on size.
7. **Pedestrian bridge and tower**: dark green steel truss footbridge across the tracks with a stair/lift tower, at u about -35..-45
   (photo mu views). Far: built simply. Guess on exact size.

### Trees and plants
8. **Lawn-strip trees**: young deciduous street trees (ornamental cherry or similar), single grey trunk ~0.12 m, branching at 1.8 m,
   rounded open crown 3.5-4 m wide, light yellow-green leaves (97,112,79 in mixed sun/shade), 4.3-5.2 m tall (mesh top).
   Trunks at v about 1.5; positions from mesh clusters 0.5-1.4 m high: u about -12.5, -7.5, -0.5, +6.4, +13.4 inside or near the area,
   spacing ~6.5-7 m (photo agrees: a regular row). Refs: u-04_v-01_pv, u+08_v-01_pv, u-08_v-01_pv. Sure of positions to 0.5 m.
9. **Far tree lines**: dense mixed deciduous trees north (river side) and south-east, 8-12 m. Built simply as library trees far away.

### Vehicles
10. **South row cars**: nose-in, facing +v; in the area at u about -7.1, -4.7, -2.2, +1.1, +3.8, +6.6, +9.1 (mesh clusters), fronts at
    v -7.3. Kinds from photos (u+00_v-05_mv, u+04_v-01_mv, u-04_v-05_mv): red Toyota Tundra pickup, black BMW sedan, grey Chrysler sedan,
    silver Subaru SUV, red Subaru Forester, dark Mercedes SUV, grey Jeep Grand Cherokee, grey Honda sedan.
11. **North row cars**: nose-in toward the lawn, fronts at v 3.2, at u about -13.1, -10.1, -7.4, -4.9, -2.1, +0.75, +3.1, +6.25, +9..;
    kinds: red pickup (Ram), yellow Porsche, silver/grey SUVs and sedans, white BMW sedan.

### Street furniture and small things
12. **Lamp posts**: black cast-iron acorn lanterns on a curved bracket (shepherd's crook) on a fluted post, about 4 m; in the lawn
    strip between trees, at about u -10.3, +3.3 (mesh thin clusters, photo u+04_v-01_pv, u-04_v-05_pu). Medium on count.
13. Far: US flag on a pole (+u end), a yellow diamond road sign, "No parking" sign (outside the area). Left out.

### Sky and light
14. Clear deep blue sky, top (110,160,229), paler at the horizon (128,180,248). Strong noon sun, short shadows under trees and cars.

## Coverage
- Looked at every one of the 38 refs again against the list: added the yellow sign and flag (left out, far). Faces never seen: the
  rear of the south-row cars (behind them the fence), the far side of the fence and building.
- Guessed: sun azimuth along u; building and bridge sizes; what lies beyond 25 m.

## Plan per item (decision, unattended)
| item | how |
|---|---|
| asphalt, lines, lawn | terrain from the mesh height map, split by v into asphalt and lawn objects; Poly Haven `asphalt_02`; lines as flat painted strips; lawn with a scanned ground + scattered `grass_medium_01` tufts |
| trees | library `tree_small_02` (try `island_tree_02`, `jacaranda_tree` too) scaled to 4.8 m |
| lamp posts | library `street_lamp_01` (generic lamp, not the acorn kind: listed as a difference) |
| cars | **no car model in the library (Poly Haven has none)**; skill says never boxes. Decision: Poly Haven `covered_car` (a car under a cover) as a marked stand-in `car_*_standin`, cover tinted to the car's main colour. Listed as the biggest difference. |
| fence | `modular_chainlink_fence` is the wrong kind; built to measure as posts + rails + mesh panel (thin), dark green |
| station building, bridge | built simply to measure (walls, hip roof; deck truss + tower), marked `_guess` |
| far trees | library trees, scaled, far |
| sky | Nishita sky + sun, Standard view transform |

## Decisions taken during the build (unattended)
- Grass tufts (`grass_medium_01`) dropped: the library file is a row of tufts that instanced as dark blobs; the mowed lawn is the scanned
  surface only. Lawn detail (clover, brown wear) is therefore missing.
- Far trees use the same `tree_small_02` mesh as the street trees, because `island_tree_02` (0.9 M polygons, 11 textures) and the per-copy
  modifiers ran the shared GPU out of memory. The tree mesh is decimated to 0.6 M polygons; Cycles texture limit 1024 px.
- Physics: cars `steel` (no `car` key; nearest), trees `bark`, lamps and fence `steel`, building `brick`, ground `asphalt`/`grass`,
  limit walls `concrete` (marked `_guess`). Cars are movable, the rest fixed. Far trees also got a trunk cylinder.
- Car slots (after the round-3 video check showed a full south row where the capture has empty stalls): slot centres from the mesh
  car clusters (south row 1.1 + 2.7k, north row 0.75 + 2.75k, metres along u), stall lines between them; a slot holds a car where the
  mesh has points 0.5-1.4 m up in its footprint (`occupancy.json`, threshold 200 samples). South slots at u 14..31 are left empty
  although the mesh shows cars there: the photos (u+08_v-01_pu, u+08_v-05_pu) and the splat show empty stalls, so those cars
  left during the capture. Result: 19 south, 11 north stand-ins. Colours inside the area from the photos, outside from a palette (guess).
- Terrain: lowest mesh z per 0.5 m cell, holes filled from the nearest cell, median 5x5, then clamped to at most 0.1 m above its
  5.5 m median (the raw map had spikes up to 7.4 m where no ground return existed: hedges, under trees), and a 3x3 mean.
- Robot/video camera: 1.3 m above the mesh ground, 80 deg horizontal field of view, along the aisle at v -4.2 from u -9 to +9.
