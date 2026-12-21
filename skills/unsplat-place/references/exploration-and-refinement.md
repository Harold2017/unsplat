# Exploration, reference rigs, and refinement

Read the relevant sections when setting up a place capture, writing `explore.md`, or diagnosing repeated refine-round failures. Repository paths such as `tools/` and `scenes/` are relative to the repository root. Paths beginning with `references/` are relative to this skill folder.

## Reference rig

Create a `0_Reference` collection in the Blender file. It is a non-rendering viewing aid.

- **Frame relationship.** Work in the capture's frame after rotating it to Z-up metres. Store `capture_to_world` and `world_to_capture` as row-major 4 by 4 JSON matrices on the scene and state the transformation in `explore.md` and `refine.md`. Exported geometry will not line up with the raw capture until the inverse mapping is applied.
- **Underlay.** Show the collision mesh or scan as wire when present. Trace walls, kerbs, trunks, and buildings over it. Without a collision mesh, use a bulk subset of Gaussian centres and later the rebuilt surface as wire.
- **Real cameras.** When photos provide poses and lenses, create one Blender camera per chosen photo in `0_Reference`. Set the matching pose, focal length, sensor, and fisheye model, and use the photo as the camera background. Looking through that camera should overlay the photo on the rebuild.
- **Splat-only captures.** When no real cameras or photos exist, choose a useful coverage pattern, render the splat through a pinhole renderer with alpha-blended 2D Gaussians and per-view visibility, and use the generated pictures and poses as the reference rig.
- **Rig check.** Through three widely separated cameras, the underlay must align with the reference at major features such as wall tops and kerbs. Correct the frame before measuring anything.
- **Reference render check.** Splat renders must be sRGB-encoded before display or colour sampling; linear radiance appears too bright and flat. Use a wider splat kernel for close views. Do not sample colour from close-ups rendered with a truncated kernel; those views are valid only for shape.

## Exploration

Write the exploration to `scenes/<name>/explore.md`. In an interactive session, present it before starting the first build.

1. **Gather sources.** Record the splat or source photos, camera poses, collision mesh, scan, and point cloud. State what is absent. Source photos are often sharper than the splat, so obtain and use them when available.
2. **Select photos by pose.** Include every photo taken inside or looking into the chosen area and inspect all of them. Record how many were selected and inspected.
3. **Inventory in a fixed order:** ground surfaces; walls, fences, and gates; buildings; trees and plants; vehicles; street furniture and small objects; sky and light. For each item record:
   - the real object kind, such as a wrought-iron gate or red coupe, rather than only its geometric shape;
   - position and size, with the source and measurement method;
   - shape details, materials, colours, and wear;
   - the two or three photos that show it best; these define its reference cameras;
   - numerical colours sampled in sunlight and shade;
   - confidence.
4. **Measure.** Use the collision mesh or scan for scale, layout, and shape when present. Otherwise use the splat and a known-size reference.
5. **Check coverage.** Revisit every selected photo against the inventory. Add anything visible that was omitted. List surfaces and sides that no photo shows and mark downstream work there as guesses.
6. **Plan each item.** State whether it will use a named library model, be built to measured dimensions, or have no suitable source. An item with no source must be raised for a decision or recorded as an unattended assumption before the build.

Resolve these recurring ambiguity traps during exploration:

- Take shape from the mesh and object identity from photos. Fisheye images bend straight lines; mesh reconstruction can close thin gaps such as two iron gates into a solid wall. Attribute each fact to its source.
- Fit and level the ground frame before reading heights. Verify it against courses, kerbs, or another known horizontal feature.
- Measure built heights from repeated courses, steps, or storeys when the mesh is biased. A LiDAR mesh can read about 0.1 m high.
- State one position frame at the top of the document and draw a top-down map in that frame.
- Check where the cameras stood. If every view came from one strip, list the unseen sides explicitly.
- For uncertain objects, identify what they really are and what they join or support. Corners may be wall ends beside fences; apparent street trees may belong to a garden.

### Wanderland dataset note

For a Wanderland scene, source photos are commonly `fisheye.tar.gz` or `images.tar.gz` in the scene's public-dataset folder. These names are dataset-specific; establish the actual path from the input.

## Refinement

Record every round in `scenes/<name>/refine.md`.

1. Inspect the reference again before looking at the rebuild or previous notes. Open the whole view and full-resolution crops for the item being refined. Describe its identity, outline, parts, patterns, colours, shine, lighting, and neighbours from the reference.
2. Render the same cameras as paired sheets with `tools/check_render.py` into `renders/refine_<round>/`.
3. List one row per difference: item, view, observation, and severity from robot height (big, medium, or small). Include missing items, wrong object kind, shape, pattern, colour, gloss, lighting, or realism.
4. Fix in order: light and exposure, large surfaces, wrong object kinds, then small objects and wear. In the first refinement round, replace first-build blocks with the planned real model or measured construction.
5. Keep a row open until a new paired render shows it fixed. Record the reason for every remaining row.
6. Run at least three rounds per zone. Stop when no big or medium row remains, or when a round closes fewer than three rows. Carry open rows into the report.

If a fresh agent is available, give it only the reference photos and renders for steps 1 through 3. A builder often overlooks problems in its own result. Otherwise repeat the inspection deliberately from the reference before viewing the render.

Check these recurring failure classes every round:

- **Light and exposure.** Compare 8 to 12 matching patches between photo and render and bring each to 0.6 to 1.4 times the photo. Correct colour cast in lamps and sky rather than by darkening materials.
- **Patterns.** Trace real outlines, bands, and patches from a straight-down reference and rebuild them from shapes and sampled colours. A photographic image may guide measurements but may not be linked into the scene. A noise texture that merely resembles a pattern is still a difference.
- **Object kind.** A different chair, cabinet, or plant is a difference even at the correct position and size. During each round, inspect crops of the three most wrong objects from at least three available sides.
- **Small objects.** Build or explicitly list every object on a table, shelf, or counter. Count the ones left out. These are visual objects without physics.
- **Screens and printed art.** Use generic stand-ins matching size, brightness, and main colours. Name them `_generic`.
- **Simulator output.** Repeat paired comparisons using the exported simulator image. A pattern, lamp, or glass detail lost on export is a visible difference.
