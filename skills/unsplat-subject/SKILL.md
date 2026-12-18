---
name: unsplat-subject
description: Rebuild a 3D Gaussian Splatting capture of one thing alone — a person, an object or a creature, with no room and no ground — as a single watertight mesh asset in Blender, with baked colour, per-part materials and one physics shape. Use when asked to turn a capture of one subject into a mesh. Companion to unsplat-place, which covers places (indoors and outdoors).
---

# Unsplat — single subject: rebuild a capture as one mesh asset

All paths in this file (`tools/`, `materials.json`, `scenes/`) are relative to the repository root.

## Goal
The subject of the capture, as close as it can be made: the same shape, size, colour and wear as in its reference views, as **one watertight mesh** with a material you can change per part and one simple physics shape. The surface is the one exception to the place rule "rebuilt from clean parts": a captured person or thing has no clean-parts substitute, so its surface is **reconstructed from the capture's own geometry** and its colour is **sampled from the capture**. It is judged against the capture's views, refined in rounds and exported as a mesh.

## When to use this procedure
One subject alone in the capture: no room, no floor, no surroundings — an empty or transparent background. If the capture has several things in it, or a place around the thing, it is a place capture: use `skills/unsplat-place/SKILL.md`. If the subject is generic (a chair, a lamp — identity does not matter), a library model is allowed; for a specific captured person, animal or object the surface is reconstructed.

## Input
A 3DGS file (PLY, SH degree 1 to 3), or its photos. A splat-only capture has no photos, no camera poses and no collision mesh: the reference pictures are rendered from the splat (Reference rig, below). The capture is used only to find out what is there, how big and what colour — never pasted onto the mesh.

## Tool
The user's open Blender, driven through the Blender connector (`blender` MCP tools). Check pictures come from one tool: `blender -b <blend> --python tools/check_render.py -- <outdir> <fast|light> [width] [camera names]` — it renders the rig cameras beside their background pictures and makes sheets of pairs. `fast` (even grey light) for shape and silhouette, `light` (path tracer) for colour and light. Look at sheets, not single pictures; open a pair only when a sheet shows a difference. Physics material names come from `materials.json`, never invented. Keep the connector's `user_prompt` field empty.

## Hierarchy
Work top-down; nothing lower starts until the level above is checked. There is no space and no zones in a subject capture.

1. **Frame and scale.** Support plane, up axis, origin, footprint and height.
2. **Envelope and proportions.** Height, widths, and where the landmarks are (shoulders, hem, sleeve ends, wrists; rim, foot, handle). Blocks are an envelope for proportion checks only — never the deliverable.
3. **The surface.** One watertight surface reconstructed from the capture (recipe below).
4. **Parts and materials.** The subject's zones (skin, hair, shirt, jeans, shoes, wristbands, sunglasses), each a material with a sampled colour and roughness. Carried items (glasses, bands, a hat) are parts of the one surface, not separate objects.
5. **Colour detail.** Per-vertex colour baked from the clean reference views; unseen areas filled.
6. **Light.** A guessed neutral studio rig (a viewing rig only).
7. **Physics.** One primitive for the whole subject.

## Frame and scale
A subject capture has no ground plane and nothing of known size in the frame.

- **Build in the capture's own frame**, turned so up is Z and metres (a proper rotation, det +1). Do not invent a new frame; then every measurement and camera lines up by itself.
- **Support plane is z = 0** (soles, base); up comes from the subject itself; the origin is on the support plane under the centre.
- **Scale from what kind of thing it is** — a standing adult ≈ 1.75 m, a mug ≈ 9 cm — and mark it `_guess`. State the measured extent in capture units and the factor.
- Footprint and height go in `explore.md` and on the scene (`scale_guess`, `frame`); there is no floor area and no 300 m² cap.
- **Record the two frames' relation** on the scene as `capture_to_world` and `world_to_capture` (4×4, row-major JSON) and state it in `explore.md` / `refine.md`: the rebuild frame is not the capture frame (the turn to up, the scale, the origin move), so an exported "up, metres" mesh does not sit on the raw splat until the inverse is applied.

## Reference rig
Set this up in the Blender file, in a `0_Reference` collection that never renders:

- **Poses chosen, pictures rendered from the splat.** There are no real cameras: choose an orbit — 8 yaw views (front, front-right, right, back-right, back, back-left, left, front-left) at about chest height plus 4 close-ups (head, torso, legs, face), same lens and distance — render the splat through a pinhole renderer (alpha-blended 2-D Gaussians, per-view visibility) into `reference/<name>.png`, and make one Blender camera per pose with that picture as its background image. Use the same poses for the check pictures.
- **Underlay:** the capture's Gaussian centres (bulk subset) as wire points, and the rebuilt surface as wire once it exists.
- **Check the rig** before trusting it: the rebuilt silhouette must sit on the splat silhouette in every yaw view — shoulder line, hem, ankles, cuffs.
- **Check the reference pictures themselves** before trusting the pairs. Two mistakes cost whole rounds on the reference run: splat renders written as linear radiance instead of sRGB display (the whole render then reads far too bright and flat), and close-ups rendered with a truncated splat kernel (smeared — good for shape only, never for sampling colours). Write the pictures sRGB-encoded and widen the kernel for close views.

## Explore first
Nothing is built until the subject has been explored and written down in `scenes/<name>/explore.md`, which the user reads before the build starts. A rebuild can only be as close as this file is complete.

1. **Sources.** What the capture comes with: the splat (Gaussians, float fields, SH degree, file size), photos or poses if any, a collision mesh if any. Say plainly what is absent.
2. **The subject in a few lines.** What it is really, its pose, its look, the capture's sharpness (what detail survives, what is blurred or merged), and whether any light source or shadow is visible.
3. **Chosen subject and frame.** Footprint and height; capture axes; the rotation to Z-up; the scale and its justification; the level statement (no ground plane exists — the support plane defines z = 0).
4. **Top-down map** from the splat or the mesh, with a grid and the subject's colour, as the position reference.
5. **Rig check result**, stated.
6. **Inventory**, in this fixed order, and say the absent categories were looked for:
   - **Subject** — identity, pose, silhouette, envelope, landmark heights, how each was measured;
   - **Parts** — the zones of the subject and what each looks like (colour, folds or relief, gloss);
   - **Carried items** — what sits on the subject, and whether it is part of the surface or a separate thing;
   - **Absent** — ground, walls, surroundings, sky: write "none present" for each.
   For each part: the two or three reference views that show it best, and its colour as a linear RGB number sampled from the capture (a table).
7. **Measurements** from the splat and the mesh: height, widths, landmark heights, extents, and what the planned final mesh is expected to be (vertices, triangles, bounds, area, volume).
8. **Plan each part** — how its surface and colour will be made, and what is a guess.
9. **Coverage and guesses.** Which sides were seen (every yaw), which creases no view saw (armpits, inner thighs, under the hem, scalp) and will be filled; what is `_guess` (scale, light rig, small part extents); what the capture's resolution cannot resolve.

## How to work
Three phases: **Explore**, **First build**, **Refine**.

- **Explore** finds out what the subject is and writes it down (`explore.md`).
- **First build** produces the reconstructed surface, its vertex colours, the part materials and the physics primitive — the whole object at once, not blocks.
- **Refine** is a loop: look at the reference again, look at the rebuild, fix what differs. It takes most of the time; a run that stops after the first build is not finished.

When run unattended, every point where the user would agree is written into `explore.md` as a decision with its reason, and the run continues.

## Reconstruct, don't rebuild
Boxes and primitives are never the deliverable; a person, animal or plant is never made of boxes and spheres. The surface is reconstructed from the Gaussians, which are soft noisy blobs rather than a point cloud.

Recipe (worked on a 1.75 m standing figure):

1. **Multi-scale Gaussian density.** Transform the Gaussian centres into the world frame. Each Gaussian contributes its footprint area (mean scale²) at its centre, convolved with a kernel of its own size — size bins about 1.5 mm to 30 mm, kernel 1 to 14 voxels — on a fine voxel grid (≈ 2.5 mm for a figure). Sum the bins. A single-scale point density leaves gaps under the capture's large flat Gaussians.
2. **Enclosed solid.** Threshold the summed field at ≈ 0.14 × median occupied density, then close and hole-fill into one solid covering the whole subject — no hollows.
3. **Smoothed SDF.** Signed distance of that solid, Gaussian-smoothed (σ ≈ 2 voxels ≈ 5 mm), zero level set by marching cubes: one single-layer surface.
4. **Clean-up.** Taubin smoothing (3 to 5 iterations), decimate to about 150 k triangles, faces oriented outward. Result: watertight genus-0 (Euler 2), no inner sheets.
5. Then colour (below), then materials by zone, then physics.

Dead ends — do not repeat them:

- **Poisson reconstruction from Gaussian centres** (raw or MLS-denoised): centres carry ~7 mm noise, the surface comes out lumpy.
- **Density isosurface without the solid fill:** a hollow sock with an inner wall. The inner sheet is never seen, its diffusion-filled colour shows as dark blotches on the outside, and it self-shadows. When "colour blotches" appear on a clean bake, suspect this geometry, not the colour.
- **Outer-skin selection** (faces visible from the cameras) **+ Poisson:** craters wherever large Gaussians left density gaps.
- **TSDF fusion of splat depth renders:** a sponge — alpha-composited depth is too noisy across views.
- **More smoothing on a cratered mesh:** the craters stay and the face melts. Change the field, not the smoothing.

A refine round may have to change the method, not only a parameter — on the reference run, five of seven rounds did.

## Colour
- **Bake per-vertex colour from the clean wide views only**, never from truncated-kernel close-ups: facing-weighted, ray-cast visibility against the mesh, bilinear sample, sRGB → linear, into a colour attribute (`Col`).
- **Unseen vertices** (a few percent: armpits, inner thighs, under the hem, scalp) are filled by **diffusion over the mesh**, then lightly smoothed.
- **Parts smaller than the bake resolution** (sunglasses, wristbands) use their **flat sampled colour** instead — baked vertex colour smears at that size.
- **Materials by zone**: one Principled material per part, base colour from `Col`, roughness from what is seen (skin and hair ≈ 0.55, cloth 0.85–0.9, shoes 0.65, shiny plastic 0.15).
- **One colour carrier: the vertex-colour attribute.** Every part, including a flat-coloured one, has its colour in `Col` and the materials read `Col` — never a part whose colour is only in the material's `baseColorFactor` with `COLOR_0` = white: viewers that read vertex colours alone show those parts white. For a flat-coloured part, write the flat colour on a **corner-domain** attribute for the loops of its own faces (crisp part border, the rest keep the baked per-vertex colour), and expect `baseColorFactor = (1, 1, 1, 1)` for all parts after export.
- **The baked colour is the subject's variation.** Do not add generated procedural variation or a scanned surface on top of it.
- **Export form:** vertex colours (`COLOR_0`) on the dense mesh; UVs and baked textures only if the mesh needs them.

## Light
A subject capture has no lamp, sun or shadow — the illumination is baked into the splat's colours. Use a neutral studio rig (a low grey-blue world ambient plus one key light from above-front), marked `_guess` and named as a guess in the file: it is a viewing rig, the asset is used in the consumer's scene. Raise exposure rather than faking brightness in the materials.

## Refine
Each round goes back to the reference and judges by eye; everything is recorded in `scenes/<name>/refine.md`. The mechanic is the same as for places: render beside photo with `tools/check_render.py`, list the differences one row each (item, view, what differs, big/medium/small), fix, re-render, close the row only when the new pair shows it closed.

- **Light and exposure first** (every other judgement depends on it): compare matching patches (shirt, jeans, skin, hair, shoes) between pair halves and bring the render to 0.6–1.4 of the photo. Then the surface's **shape**, then **colour**, then parts and small detail.
- **Look for what the pairs show**: wrong silhouette in any yaw; a surface that is hollow or cratered; colour smeared, dark-spotted or wrongly encoded; a part missing, wrong in extent or the wrong colour; a part whose gloss is wrong.
- **The capture's resolution floor is legitimate.** A subject capture has a sharpness limit (about 3 mm per pixel in its best view, ~7 mm noise in the Gaussian centres, and the smoothing the surface needed). A row caused by it (mitten fingers, soft curls, no lens shape) stays open, marked `kept`, with the limit stated — but only after the method has been changed once to see whether it can be fixed.
- **Every round closes rows or the run stops:** at least three rounds; stop when no big or medium row is open, or a round closes fewer than three rows. Open rows go in the report.
- Record in `refine.md` also the rows that were **discarded attempts** and why — the dead ends above are cheap to repeat otherwise.

## Physics
One primitive for the whole subject, sized to its envelope: for a standing figure a cylinder (radius = largest horizontal distance from the origin's axis, height = the figure's height). A `Physics`/`6_Physics` collection hidden from render, the shape named after the object, `material` from `materials.json` by what the thing is made of (a human body ≈ 985 kg/m³ → the `plastic` preset), and `fixed`. Parts and detail have no physics of their own.

## Deliverable and report
- **`scenes/<name>/mesh/<name>.glb`** — one mesh, vertex colours (`COLOR_0`), one material per part, no cameras, no lights, in the **world frame** (Z up, metres, support plane z = 0; written as glTF Y-up). On the reference run: `mesh/person_dan_barash.glb`, 150 k triangles, 7 materials.
- **`scenes/<name>/mesh/<name>_capture.glb`** — the same mesh and colours baked back into the **capture frame** (`world_to_capture` applied, exported with `export_yup=False`), so it overlays the raw `scene.ply` directly. Quote the check in `refine.md` (nearest-Gaussian distance) and state which file is which frame.
- **`scenes/<name>/<name>.blend`** — the mesh object, `0_Reference` (orbit cameras with the splat pictures as backgrounds, the splat-point underlay), the `6_Physics` shape, and the scene properties (`capture`, `frame`, `scale_guess`, `capture_to_world`, `world_to_capture`).
- **`explore.md`**, **`refine.md`**, `reference/` (the 12 splat views), `renders/` (round folders, `final/`, and a hero render).
- **The report** says: what was measured from the splat, what came from a library (if anything), what was guessed (`_guess`), the capture's resolution floor, and what still looks wrong.

## Done when
- One watertight surface (genus 0, no inner sheets) whose silhouette sits on the splat silhouette in all 8 yaw pairs and whose height matches the measurement.
- Parts and carried items are material zones of that one surface; colours sampled from the capture; the baked colour is the only variation.
- At least three refine rounds are recorded in `refine.md`; no big or medium row is open except the capture's resolution floor, which is stated.
- One physics shape with a `materials.json` material; detail has none.
- The `.glb` mesh asset is exported (world-frame `mesh/<name>.glb` and capture-frame `mesh/<name>_capture.glb`) and the `.blend`, `explore.md`, `refine.md` and final pairs are in `scenes/<name>/`; the capture → world matrices are recorded on the scene and in `refine.md`.

## Reference run: `dan_barash_splat`
`scenes/dan_barash_splat/` is the worked example this file was written from — a synthetic splat of one standing person, 399,229 Gaussians, SH degree 1, capture 0.61 units tall → scale 2.8717 m/unit by the 1.75 m adult height guess → 1.752 m. Outcome: 75,002 vertices / 150,000 triangles, watertight genus-0, 1.94 m², 0.099 m³; 7 materials (skin, hair, t-shirt, jeans, shoes, wristband, sunglasses); 1,723 unseen vertices (2.3 %) diffusion-filled; physics cylinder r 0.27 m × 1.752 m, `plastic`, fixed; 7 refine rounds; `mesh/person_dan_barash.glb` (world frame, glTF Y-up) and `mesh/person_dan_barash_capture.glb` (capture frame, overlays the raw PLY: nearest-Gaussian median 3.0 mm in capture units ≈ 8.7 mm). Its `explore.md` and `refine.md` carry the full numbers and the discarded attempts.
