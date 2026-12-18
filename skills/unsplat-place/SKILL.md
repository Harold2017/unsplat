---
name: unsplat-place
description: Rebuild a 3D Gaussian Splatting capture (or its photos) of a place — a room, a building interior or an outdoor area — as a realistic, controlled 3D scene in Blender, up to 300 m², with one simple physics shape per object. Use when asked to turn a 3DGS scene into a controllable or trainable environment. Not for a capture of a single thing alone (a person, an object, a creature with no room and no ground): that is unsplat-subject.
---

# Unsplat — place: rebuild a capture as a realistic, controlled scene

All paths in this file (`tools/`, `materials.json`, `assets/`, `scenes/`) are relative to the repository root. A capture of one thing alone, with no room and no ground, is not a place: use the companion skill `skills/unsplat-subject/SKILL.md`.

## Goal
A place a robot can be trained in. To the robot's camera it looks real, every object is separate with a material you can change, and each solid object has one simple physics shape. It is **the same place as the capture, as close as it can be made**: same layout and sizes, and each thing the same kind, shape, colour and wear as in its reference photos, so someone who knows the place recognises it. It is rebuilt from clean parts, not copied pixel by pixel.

## Input
A 3DGS file, or the photos it was made from. The capture, however poor, is used only to find out what is there, where, how big and what colour.

## Tool
The user's open Blender, driven through the Blender connector (`blender` MCP tools). The user watches every edit in the viewport. Start with `get_addon_status` and `get_scene_info`. See your work with `look` (camera, rendered) after every step. Library models and surfaces come from Poly Haven (CC0) through the connector or from `assets/`. Paid generators only if the user asks.

## Size cap
The floor area of the space is at most **300 m²**, in any shape (15 x 10, 20 x 15, 30 x 10). Before building, state the size, the area and which part of the capture it covers, and get the user's agreement. Never exceed the cap.

## Hierarchy
Decide top-down, one level at a time. Each level is a collection in the Blender file, and nothing at a lower level is started until the level above is agreed or checked.

1. **Space.** Outline and area, true up, robot camera height, sun direction. What lies around the area (buildings across the road, next door, far trees) is part of the place and is built too, more simply with distance, so no view ends in a void. A closing boundary is added only when the user asks for one, and is marked guessed.
2. **Zones.** The floor split into a few areas by surface (pavement, road, lawn, floor), drawn as flat coloured shapes first. This is the plan the user checks.
3. **Objects.** Everything standing in the space (wall, post, tree, bin, car), first as plain blocks of the right size in the right place, then replaced one by one by the real thing.
4. **Detail.** What makes it read as real: surface relief, grass, weeds, leaves, litter, stains. Visual only.
5. **Light.** A real sky and a sun from the measured direction.
6. **Physics.** One simple shape (box, cylinder, sphere) per solid object, in a `Physics` collection hidden from render, named after its object, with a material name from `materials.json` and fixed or movable. A lattice wall is one box; a tree is one trunk cylinder. Detail has no physics.

## Reference rig
Closeness comes from building against the real thing, not from memory of it. Before exploring, set this up in the Blender file, in a `0_Reference` collection that never renders:

- **Build in the capture's own frame** (turned so up is Z, metres). Do not invent a new frame; then every measurement, photo and camera lines up by itself. **Record the two frames' relation** on the scene (`capture_to_world` and `world_to_capture`, 4×4 row-major JSON) and state it in `explore.md` / `refine.md`: the rebuild frame is not the capture frame (the turn to up, the scale, any origin move), and a mesh exported "up, metres" will not sit on the raw splat until the inverse is applied.
- **The real shape as an underlay:** the collision mesh or scan, shown as wire. Walls, kerbs, trunks and buildings are traced over it, not eyeballed. If the capture has no collision mesh, the capture's own geometry is the underlay: the Gaussian centres (bulk subset) as wire points, and the rebuilt surface as wire once it exists.
- **The real cameras:** one Blender camera per chosen photo, at the photo's pose with the photo's lens (fisheye where the photo is fisheye), with the photo as the camera's background image. Looking through one shows the rebuild over the real photo. If the capture is the splat alone there are no cameras and no photos: **choose the poses yourself** (corners, wall views, a row of the room), render the splat through a pinhole renderer into the reference pictures (`reference/<name>.png`), and use those pictures and poses as the rig.
- **Check the rig** before trusting it: through three cameras far apart, the underlay must sit on the photo (wall top on wall top, kerb on kerb). If not, fix the frame first.
- **Check the reference pictures themselves.** When they are renders of the splat, two mistakes cost whole rounds: write them sRGB-encoded (linear radiance → sRGB display) before comparing them or sampling colours, and never sample colours from a close-up rendered with a truncated splat kernel (a close view needs a wider kernel; the smeared picture is good for shape only).

## Explore first
Nothing is built until the place has been explored and written down. The result is `scenes/<name>/explore.md`, which the user reads before the build starts. A rebuild can only be as close as this file is complete.

0. **Reference rig** (above), so every item can be located and measured in the scene.
1. **Gather every source.** List what the capture comes with: source photos (for Wanderland: `fisheye.tar.gz` or `images.tar.gz` in the scene's folder of the public dataset), the splat, camera poses, a collision mesh or scan, a point cloud. Get the photos; they are sharp where the splat is blurred.
2. **Pick the photos by pose, not by sampling.** Select every photo taken inside or looking into the chosen area, and look at every one of them. Record how many there were and how many were looked at.
3. **Inventory, in a fixed order** so nothing is skipped: ground surfaces; walls, fences and gates; buildings; trees and plants; vehicles; street furniture and small things; sky and light. For each item write:
   - what it really is (a wrought-iron gate, a maple, a red coupe), not what shape it is;
   - where it is and how big, and how that was measured;
   - its shape details (curved, leaning, stepped) and materials, colours and wear (stains, cracks, moss);
   - the two or three photos that show it best: these are its reference, and their rig cameras are where it will be judged from;
   - its colours as numbers, sampled from the photos in sunlight and in shade;
   - how sure you are.
4. **Measure** scale, layout and shapes from the collision mesh or scan when there is one, otherwise from the splat, with scale from something of known size.
5. **Check coverage.** Go through the photos once more against the inventory: anything visible that is not listed gets added. List the parts of the area no photo shows; those will be guesses.
   What a good exploration always settles (each one was got wrong once):
   - **Shape comes from the mesh, identity from the photos.** A fisheye photo bends straight lines: a straight wall looked curved. A mesh closes thin things: two iron gates read as solid wall. Use each source for what it is good at, and say which one each fact came from.
   - **Level the frame first.** Fit the ground plane and check it against something known to be level (brick courses, a kerb) before reading any height.
   - **Heights of built things by counting** (brick courses, steps, storeys); the mesh reads about 0.1 m high.
   - **One frame for every position,** stated at the top (here: metres along the wall, metres in from it), with a top-down map drawn from the mesh.
   - **Where the cameras stood.** If every photo was taken from one strip, everything is seen from one side only; list the faces never seen.
   - **Ask of each thing: what is it really, and what does it join onto?** A "corner" was a wall end with a fence; a "street tree" was a garden tree leaning out.
6. **Plan each item.** Beside each item write how it will be made: library model (name it), built to measure, or no source found. Items with no source are raised with the user before the build, not replaced silently by a stand-in.

## How to work
Three phases, in this order: **Explore**, **First build**, **Refine**.

- **Explore** finds out what is there and writes it down.
- **First build** is about layout only: the right things, of the right size, in the right place, under roughly the right light. It is fast and it is not meant to look finished.
- **Refine** is a loop: look at the reference again, look at the rebuild, fix what differs. This is where the scene becomes the same place, and it takes most of the time. A run that stops after the first build is not finished.

When run unattended, every point where the user would agree is written into `explore.md` as a decision with its reason, and the run continues.

1. **Explore** (above). The user reads `explore.md`.
2. **Define the space.** Outline, area (within the cap), what surrounds each side. The user agrees.
3. **First build.** Levels 1 to 3 as plain shapes over the underlay, each named after its inventory item, in a main colour taken from the photos, plus the sky and main lamps. Check it through at least eight rig cameras covering four directions: every block must sit on its object in the photo. The user checks layout and sizes here. After this the layout is fixed; later rounds change how things look, not where they are.
4. **Refine** (section below), round after round.
5. **Physics**, then save the `.blend` in `scenes/<name>/`.
6. **Report** what was measured, what came from a library, what was guessed, and what still looks wrong.
7. **Export for the simulator** when asked: `tools/export_usd_scene.py` writes one USD with a prim per object, the physics shapes and the sky; `tools/isaac_live.py` shows it in Isaac Sim. Relief and light through leaves are lost in the export, so say so. For editing physics afterwards: `tools/export_edit_scene.py` writes `scenes/<name>/edit/` (grey mesh + physics shapes), `python3 app/serve.py` opens the physics editor on it, and its Export button runs `tools/usd_set_physics.py`, which writes friction, bounciness and density into the USD as physics materials, applies any tint, roughness or metallic change to the object's own materials, and packs a `.usdz`. **When a mesh is exported as an asset** (`scenes/<name>/mesh/<name>.glb`, world frame, glTF Y-up), also write the capture-frame copy `mesh/<name>_capture.glb` — same geometry, baked with `world_to_capture`, exported with `export_yup=False` — so the mesh can be overlaid on the raw splat and checked; say in `refine.md` which file is which frame and quote the check (nearest Gaussian distance).

## Refine
Each round goes back to the reference and judges by eye. Everything is recorded in `scenes/<name>/refine.md`.

1. **Inspect the reference again.** For the part being refined (a zone, or one item), open its photos afresh: the whole view, then close crops at full resolution. Write down what is seen as if for the first time: what the thing is, its outline and parts, the pattern and where each colour sits, how shiny it is, how the light falls on it, what stands on or beside it. Do this before looking at the rebuild or at the old notes, so the description comes from the photo and not from what was already built.
2. **Look at the rebuild** through the same cameras, render beside photo, in `renders/refine_<round>/`, made with `tools/check_render.py` (see Speed).
3. **List the differences**, one row each: the item, the photo, what differs (missing, wrong kind, wrong shape, wrong pattern, wrong colour, wrong gloss, wrong light, looks fake), and how much it shows from robot height (big, medium, small). The judge is what a person would notice in the pair, not a number.
4. **Fix**, in this order: light and exposure first (every other judgement depends on it), then large surfaces (floor, rugs, walls, ceiling), then things of the wrong kind, then small objects and wear. The first round turns each block of the first build into the real thing: a library model if one is the right kind (try at least three through the reference camera), otherwise built to measure from the photos.
5. **Check each fix** by rendering its cameras again and looking at the photo again. A row is closed only when the new pair shows it closed; otherwise it stays, with the reason.
6. **Repeat.** Every zone gets at least three rounds (rendering again after an overshoot is the same round). Stop when no big or medium row is open, or a round closes fewer than three rows. Open rows go in the report.

The comparison in steps 1 to 3 is best done by a fresh agent that is given only the photos and the renders, not the build history: the builder tends to pass its own work.

What a refine round always looks for (each one was got wrong once):
- **Overall light.** A dark room rendered pale, or a polished floor rendered matte, makes everything else look wrong. Before anything else, compare 8 to 12 matching patches (floor, walls, ceiling, table tops) between photo and render and bring each to between 0.6 and 1.4 of the photo. Compare the colour cast as well as the brightness: a photo set that is cooler or warmer than the render is fixed in the lamps and the sky, not by darkening the scene.
- **Patterns are drawn, not suggested.** A rug, a tiled top or a wall print is traced as flat shapes from a straight-down view (outline, bands, patches, in their real places and sampled colours). The outlines may be traced by hand or by a program; either way only shapes and chosen colours go into the scene, never photo pixels. A noise pattern that only resembles it is a difference.
- **The right kind of thing.** A chair, plant or cabinet of another kind is a difference even if it sits in the right place. Each round, crop the three objects that look most wrong from at least three sides, and check that a crop is not black before relying on it.
- **Small objects.** Everything standing on a table, shelf or counter in the photos is built or listed as left out, with the count. They are visual only, with no physics shape.
- **Screens and printed art** are generic stand-ins of the right size, brightness and main colours, named `_generic`.
- **In the simulator too.** After export, the same pairs are made with the simulator's picture, because that is what the robot sees. A pattern, lamp or glass lost in the export is a difference like any other.

## Speed
A round should take a few minutes, most of it looking and fixing, not waiting for pictures.
- **One Blender version per scene.** On the servers use Blender 4.5: its path tracer runs on the GPU there (1 to 2 s per check picture; on the GPU server set `CUDA_VISIBLE_DEVICES=0`). Blender 5.3 only renders on the CPU there (minutes). The two versions draw the same file differently, so never judge one scene with both.
- **Check pictures come from one tool:** `blender -b scene.blend --python tools/check_render.py -- <outdir> <fast|light> [width] [camera names]`. It renders the rig cameras, puts each beside its background photo and makes sheets of 12 pairs. `fast` is even grey light, under a second per view: use it for layout, shape, pattern and missing objects. `light` is the path tracer: use it for brightness, gloss and colour under light.
- **Render only what changed.** In the first and the last round, at most about 60 cameras spread over the whole place; in between, only the cameras of the items being fixed. Look at every sheet of the last round.
- **Look at sheets, not single pictures,** and open a single pair only when a sheet shows a difference.

## Indoors
- Light comes through the glass and from the lamps seen in the photos; build both. No invisible fill light unless it is listed as a guess.
- Build the ceiling (steps, coves, strips) and what is seen through doors and glass (next room, corridor, outside), simply.
- A LiDAR mesh has holes at glass and closes thin things; take windows and doors from the photos.
- Fisheye photos are rectified to a normal lens before use; check the photo size against the stated lens values first.
- With thousands of photos, pick about 100 views by floor cell and heading (1.5 m cells, 4 headings) plus two close-ups per inventory item, and say how many were looked at. Drop views that show nothing but a blank wall or door at arm's length.

## Outdoors
- **Ground is terrain, not a flat floor:** take it from the scan's height map and split it by surface kind (asphalt, concrete, gravel, grass, water), each its own object.
- **Light:** a sun at the direction read from shadows in the photos plus a sky model, with the standard display (the film-like display turns the sky grey and the ground too dark). Start from sunlit ground matching the photo, then the sky.
- **Closed space:** surroundings (tree lines, banks, hills, water) are built simply so no view ends in nothing, and invisible limit walls close the area for physics.
- **Views:** pick by 4 m cells and 4 headings. Crops from three sides are often impossible when the path passes an object on one side; use the sides that exist and say so.
- **Heavy plants:** keep the scene loaded between check views; hide the collections that hold library sources, or they render at the origin.
- **Missing models** (dense woods, cars, houses) are left out or stood in and listed, never faked from boxes.

## Making it look real
- **Objects:** a library model if a library has it; otherwise built to measured size with a scanned surface. Never a tree, plant, car or person made of boxes and spheres. If no real model exists, say so and leave it out, use a marked stand-in, or ask.
- **Surfaces:** scanned materials at real-world scale. Map them by object coordinates with box projection and scale `1 / texture size in metres`, with scale applied on the object, so bricks and pavers come out life-size and the right way up.
- **Relief:** surfaces seen up close (a wall, a kerb) get real displacement on a dense face, about 1 to 2 cm, not the library default of 10 cm. Far surfaces need only the normal map.
- **Plants:** scatter library tufts as instances sharing one mesh, by script with a fixed seed, with random turn and size. Thin leaves need light passing through them (mix in a translucent shader) and usually a brighter colour, or they render almost black.
- **No bare surfaces:** real ground has weeds in joints, leaves, stains, a stray branch. Add them where the capture shows them.
- **No flat colour:** nothing real is one even colour. Every surface larger than a hand gets generated variation that fits its material, with a fixed seed: speckle in a stone floor, brushed streaks in steel, grain in wood, weave in cloth, slight tone shifts between panels or tiles, and a little wear where it happens (scuffs near the floor, dust in corners, fingerprints on glass and steel). Vary the shine as well as the colour. Take the kind and strength from a close crop of the photo; keep it subtle, so that it only shows up close. Wear the photo does not show stays out. Not on screens, lamps or clear glass. Start weak: colour shifts of a few percent and shine shifts of about 0.1; if the pattern can be seen from across the room it is too strong. Use coordinates that follow the surface (UV on cylinders and turned parts), not object coordinates, or stripes and grain run the wrong way.
- **Large areas:** break up the repeat of a tiled surface (second texture at another scale, patches, stains) and keep memory down with instances and 1k to 2k textures; 4k only for close-ups.
- **Light:** sky picture plus sun at the measured angle; raise exposure rather than faking brightness in the materials.

## Rules that always hold
- Never paste the capture's pictures onto rebuilt shapes. Photos are for looking at, measuring and sampling colours; as camera backgrounds they are an overlay, not part of the scene.
- Material numbers come from `materials.json`, never invented.
- Mark every guess (name ends in `_guess`).
- Anything repeated is generated by a short script.
- Leave the connector's `user_prompt` field empty.

## Done when
- From robot height, anywhere in the space and in every direction, the picture reads as a real place, and beside the photo from the same camera it is recognisably the same place. Nothing is a placeholder shape and no view ends in a void.
- Layout and sizes match the underlay, and every inventory item is ticked, with its remaining differences written down.
- At least three refine rounds are recorded in `refine.md`, with no big or medium difference left open without a reason.
- Every solid object has exactly one physics shape with a named material; detail has none.
- The space is within 300 m².
