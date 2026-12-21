---
name: unsplat-place
description: Reconstruct a 3D Gaussian Splat, scan, or other reconstructed capture of a room or outdoor place up to 300 m² as a realistic editable Blender scene with separate objects and simple physics. Use when capture geometry or calibrated data exists; use photos-to-blender-scene for ordinary photo-only input.
---

# Unsplat — reconstruct a place from a capture

Repository paths such as `tools/`, `materials.json`, `assets/`, and `scenes/` are relative to the repository root, the directory containing `materials.json`. Paths beginning with `references/` are relative to this skill folder.

## Outcome and scope

Build a place that a robot can train in and a user can edit. It must look like the captured place to the robot's camera, preserve the layout and sizes of the reference, represent objects separately with changeable visual materials, and give each solid object one simple physics shape.

The capture and photos are evidence of what is present, its size, layout, colour, and wear. Rebuild the scene from clean objects and surfaces. Do not paste captured imagery into geometry, materials, or the final backdrop.

Use this skill for a room, building interior, outdoor area, or other place capture within the size limit when a 3DGS, scan, reconstructed geometry, or calibrated camera set supplies the spatial evidence. Use [photos-to-blender-scene](../photos-to-blender-scene/SKILL.md) when ordinary photographs are the only geometric input. Use [unsplat-subject](../unsplat-subject/SKILL.md) for one isolated person, object, or creature. Use [procedural-reconstruction](../procedural-reconstruction/SKILL.md) for a named outdoor place reconstructed from public map and elevation data.

## Operating constraints

- **Size limit.** The floor area may not exceed 300 m², whatever its shape. For example, 15 by 10 m, 20 by 15 m, and 30 by 10 m all fit. State the selected area, its size, and its covered capture region before building. Obtain agreement in an interactive session; when unattended, record the decision and continue.
- **Physics materials.** Use only physics preset names and physical values from `materials.json`. Visual material colours and roughness are chosen from the reference and lighting evidence, not from the physics presets.
- **Evidence labels.** End guessed geometry and values that need confirmation with `_guess`. Mark stand-ins with `_generic`.
- **Source restrictions.** Paid generators require an explicit user request. Library models and scanned surfaces come from Poly Haven under CC0 through the connector or from `assets/`.
- **Connector state.** Work in the user's open Blender through the Blender connector so edits remain visible. Start with `get_addon_status` and `get_scene_info`. Keep the connector's `user_prompt` field empty.
- **Interaction policy.** Present the exploration and first-build layout at the marked checkpoints when the user can respond. When running unattended, write the assumed decision and reason in `explore.md` and continue.

## Workflow

Work in three phases: **Explore**, **First build**, and **Refine**.

### 1. Explore

Create `0_Reference` first and write the evidence to `scenes/<name>/explore.md`. Read [exploration-and-refinement.md](references/exploration-and-refinement.md#exploration) for the detailed rig setup, source checks, inventory fields, measurement pitfalls, and coverage audit.

The exploration must establish:

- a non-rendering reference rig that overlays selected photos on the capture or the rebuilt scene, with `capture_to_world` and `world_to_capture` recorded;
- all available capture sources, photos, poses, scans, and collision geometry, including what is missing;
- a pose-selected photo set that was actually inspected, with counts recorded;
- a top-down map in one stated position frame;
- an inventory in this fixed order: ground; walls, fences, and gates; buildings; trees and plants; vehicles; street furniture and small objects; sky and light;
- for each inventory item, what it really is, location, size and measurement source, details, sampled colours, best reference photos, and confidence;
- which surfaces and sides no photo shows and which details are therefore guesses;
- whether each item will use a named library model, measured construction, or a marked fallback.

Use the capture and scan for shape and layout. Use photos for identity, detailed construction, material, colour, and wear. Verify that the rig matches the reference before taking measurements.

### 2. First build

Build the hierarchy top-down. Do not modify a lower level while the level above is still being checked.

1. **Space.** Establish the floor outline and area, true up, camera height, sun direction, and the surroundings visible from every direction. Model the surroundings at a distance appropriate to their visibility so no view ends in a void. Add a closing boundary only when the user requests one, and mark it `_guess`; do not present it as captured geometry.
2. **Zones.** Split the floor into a few surface areas such as pavement, road, lawn, or interior floor. First represent them as flat coloured regions and check the plan.
3. **Objects.** Create each object as a temporary correctly sized and positioned block first. Name it for its inventory item. Replace every block with the real library or measured object during refinement.
4. **Detail.** Add surface relief, vegetation, leaves, small tabletop items, wear, and other visual features. Detail has no physics proxy.
5. **Light.** Use a refitted sky and sun from the observed direction. Read [appearance-and-materials.md](references/appearance-and-materials.md) when choosing models, textures, vegetation, variation, or lighting.
6. **Physics.** For every solid object, add one box, cylinder, or sphere sized to its envelope in a non-rendering `Physics` collection. Name it after its object and assign a valid `materials.json` preset plus fixed or movable state. A wall becomes one box; a tree becomes one trunk cylinder. Visual detail receives no separate proxy.

Check the first-build layout through at least eight reference cameras spanning four directions. Every temporary object must sit on its photographed counterpart. Record the layout, area, and object sizes for the interactive checkpoint. Once checked, treat position, size, and object identity as fixed; later rounds refine appearance and detail.

For outdoor terrain, LiDAR gaps, heavy vegetation, or large photo sets, read the applicable section of [scene-types.md](references/scene-types.md).

### 3. Refine

Refine against paired reference and render images from the same cameras. Read [exploration-and-refinement.md](references/exploration-and-refinement.md#refinement) for the detailed review procedure and recurring failure classes, and [rendering-and-export.md](references/rendering-and-export.md) for headless checks and render-selection rules.

Each round must:

1. inspect the reference and compare it with a new paired render;
2. fix light and exposure before judging surfaces, object kinds, patterns, colour, gloss, and small detail;
3. record each difference as a row with item, view, observation, and big, medium, or small severity;
4. re-render a changed item and close the row only when the new pair shows it fixed;
5. record discarded approaches and why they failed.

Run at least three rounds. Stop when no big or medium row is open, or when a round closes fewer than three rows. Write every remaining row and its reason into `refine.md` and the final report. A final blockout or placeholder violates the goal unless it is explicitly reported as a limitation.

### 4. Package, verify, and report

Create the physics collection, save the `.blend` under `scenes/<name>/`, and ensure the saved file contains no delivery dependency on the reference-image collection or on the console's live state. Reopen the saved file for final paired checks when possible.

When a simulator export or editable physics scene is requested, follow [rendering-and-export.md](references/rendering-and-export.md#simulator-export). When exporting a mesh asset, also produce its capture-frame overlay copy as described in that reference.

The final report must separate:

- measurements and direct observations from the capture or photos;
- library models and their sources;
- generated or modelled details;
- guesses and `_generic` stand-ins;
- omissions and remaining visible errors.

## Completion criteria

- From robot height and in every direction, the scene reads as a real place and is recognisably the same place as its references. No view ends in a void and no unreported placeholder remains.
- Layout, object size, and camera coverage agree with the reference rig and underlay. Every inventory item is present or explicitly reported as omitted.
- Every solid object has exactly one simple physics shape with a `materials.json` preset and a fixed or movable state. Detail has none.
- No capture image or map screenshot is linked into delivered geometry, textures, or backgrounds.
- At least three refine rounds are recorded. No big or medium difference remains open without a documented reason.
- The agreed area is at most 300 m² and matches the saved scene.
- `explore.md`, `refine.md`, the `.blend` file, and the final paired renders are complete and consistent. If simulator output was requested, that export runs and its losses are reported.
