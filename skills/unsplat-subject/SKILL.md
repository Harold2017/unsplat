---
name: unsplat-subject
description: Reconstruct one isolated person, object, or creature from a 3D Gaussian Splat or reconstructed capture as a watertight, vertex-coloured Blender mesh with part materials and one simple physics shape. Use when geometry or calibrated capture data exists; use photos-to-blender-scene for photo-only evidence and unsplat-place for places.
---

# Unsplat — reconstruct one subject

Repository paths such as `tools/`, `materials.json`, and `scenes/` are relative to the repository root, the directory containing `materials.json`. Paths beginning with `references/` are relative to this skill folder.

## Outcome and scope

Reconstruct the captured subject as closely as possible: the same shape, size, colour, and wear as its reference views, delivered as one watertight mesh, one material per subject part, and one simple physics shape.

Use this skill when the capture contains one person, animal, object, or creature with no room and no ground. The 300 m² place cap does not apply because there is no floor area. A generic subject whose identity does not matter may use a suitable library model. A specific captured subject is reconstructed from the capture's own geometry, and its colour is sampled from the capture. If the capture includes a room, ground, or surroundings, use the companion [unsplat-place skill](../unsplat-place/SKILL.md). If ordinary photographs are the only geometric evidence, use [photos-to-blender-scene](../photos-to-blender-scene/SKILL.md).

## Inputs and tools

- Input is a 3DGS PLY at SH degree 1 to 3 or another reconstructed capture that supplies usable geometry or calibrated camera data. Source photos may accompany the capture. A splat-only capture has no real cameras or photos; render reference views from the splat as described below. Photo-only requests belong to [photos-to-blender-scene](../photos-to-blender-scene/SKILL.md).
- Work in the user's open Blender through the Blender connector. Keep the connector's `user_prompt` field empty.
- Use `tools/check_render.py` for paired checks.
- Physics preset names and their physical values come from `materials.json`. Do not invent or replace them.

## Collaboration checkpoints

When the user can respond, present `explore.md` before reconstruction and pause at any decision marked for agreement. When running unattended, record the assumption, reason, and chosen value in `explore.md` and continue.

## Workflow

### 1. Explore

Do not build the delivered surface until the capture has been inspected and recorded in `scenes/<name>/explore.md`.

1. **Create the reference rig.** Put the rig in a `0_Reference` collection that never renders. Read [reference-rig.md](references/reference-rig.md) before creating the twelve-view rig (eight yaw views and four close-ups) or checking a splat-only render.
2. **Establish the frame and scale.** Use a proper rotation with determinant +1, Z up, and metres. Put the support plane at Z = 0 and the origin beneath the subject's centre. Estimate scale from the kind of subject, such as about 1.75 m for a standing adult or 9 cm for a mug, and mark it `_guess`. Record the measured extent in capture units and the scale factor.
3. **Record the frame relationship.** Store `capture_to_world` and `world_to_capture` as row-major 4 by 4 JSON matrices on the scene and state them in `explore.md` and `refine.md`. The rebuilt frame and raw capture frame differ after rotation, scaling, and origin movement.
4. **Describe the capture.** Record the available source files, what is absent, the subject and pose, visible detail and blur, visible light or shadow, axis directions, silhouette, landmarks, and two or three best reference views per part.
5. **Inventory the subject.** List its parts and carried items, such as skin, hair, clothing, footwear, glasses, and bands. Give each part sampled linear RGB values, visible surface qualities, and reference views. Carried items remain zones of the one surface.
6. **Record coverage and uncertainty.** State which sides were seen and which areas need filling, such as armpits, inner thighs, hems, and scalp. List scale, lighting, and unresolved small features as guesses. Record the expected bounds, vertex and triangle targets, surface area, and volume.
7. **Plan each part.** State how its surface and colour will be made and what remains uncertain.

### 2. Reconstruct the surface

Read [surface-reconstruction.md](references/surface-reconstruction.md) before the first build and whenever a result is cratered, hollow, or blotched. Start from multi-scale Gaussian density, form one closed solid, extract one smoothed surface, and then clean it. Do not use a blockout or assembled primitives as the deliverable.

Keep the subject as one watertight surface. Treat clothing, hair, carried items, and other visible components as material zones of that surface. Target genus 0 with no inner sheets and orient faces outward.

### 3. Bake colour and assign materials

Read the colour-bake section of [reference-rig.md](references/reference-rig.md). Bake the capture's colour into `Col` from clean wide views, fill unseen vertices by diffusion over the mesh, and use corner-domain flat colours for parts smaller than the bake resolution.

Create one Principled material per part. Base colour reads `Col`. Take roughness from the observed surface; lighting belongs in a neutral viewing rig rather than in the material colours. Do not add generated colour variation over the capture-derived bake.

Use a guessed neutral studio rig: low grey-blue ambient light plus one key from above and front. Mark it `_guess` and keep it as a viewing rig; the consumer supplies the final scene lighting.

### 4. Add physics

Create one envelope-fitting primitive for the whole subject in a hidden `6_Physics` collection. Size and shape it to the measured subject; for a standing figure, use a cylinder. Name it after the subject, assign a `materials.json` preset appropriate to the material, and mark it `fixed`. Parts and surface detail have no separate physics shapes.

### 5. Refine

Record every round in `scenes/<name>/refine.md`. Use the same rig cameras and render paired sheets with `tools/check_render.py`.

1. Compare matched patches for light and exposure, then silhouette and shape, then colour, then missing or incorrect parts and surface detail. Bring rendered reference patches into the 0.6 to 1.4 range relative to their reference before judging downstream differences.
2. List each difference as a row: item, view, observation, and severity (big, medium, or small).
3. Record discarded approaches and why they failed. Treat the failures in [surface-reconstruction.md](references/surface-reconstruction.md) as known starting evidence, and change the method when repeated parameter changes do not fix the cause.
4. Close a row only when a new pair shows it fixed. Run at least three rounds. Stop when no big or medium row remains, or when a round closes fewer than three rows; carry every open row into the report.
5. A capture-resolution limit is a valid retained limitation. Before marking a row `kept`, try at least one different method that could remove it, then state the limit.

## Deliverables

- **`scenes/<name>/mesh/<name>.glb`:** one mesh with `COLOR_0`, one material per part, and no cameras or lights, in the rebuilt world frame. Export Z-up metres from Blender to glTF's Y-up convention.
- **`scenes/<name>/mesh/<name>_capture.glb`:** the same geometry and colours transformed with `world_to_capture` and exported with `export_yup=False`, so it overlays the raw capture. Quote the overlay check in `refine.md`.
- **`scenes/<name>/<name>.blend`:** the reconstructed subject, `0_Reference` rig and underlay, hidden `6_Physics` proxy, and the `capture`, `frame`, `scale_guess`, `capture_to_world`, and `world_to_capture` scene properties.
- **`scenes/<name>/explore.md` and `refine.md`:** the inspection record, frame relationship, decisions, measurements, differences, discarded attempts, and final limitations.
- **`scenes/<name>/reference/` and `renders/`:** the rig views, round pairs, final pairs, and a hero render.

The final report must separate measurements, library use, guesses, the capture's resolution limit, and remaining visible errors.

## Done when

- The mesh is one outward-oriented, watertight genus-0 surface with no inner sheet. Its silhouette sits on the splat silhouette in all eight yaw pairs and its height matches the recorded measurement.
- Subject parts and carried items are material zones of that surface. Their colours come from the capture, with unseen areas filled, and `Col` remains the single colour carrier.
- At least three refine rounds are recorded. No big or medium row remains open except a documented resolution limit.
- The subject has exactly one physics shape with a `materials.json` preset and is fixed.
- Both mesh frame variants, the `.blend` file, reference views, round pairs, `explore.md`, `refine.md`, and the report are present and consistent.
