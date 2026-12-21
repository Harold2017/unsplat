---
name: photos-to-blender-scene
description: Reconstruct a plausible editable Blender scene from one or several ordinary photographs when photos are the only geometric evidence. Use for photo-only rooms, tabletop scenes, or small sets; not 3DGS captures, scans, calibrated reconstruction data, or public-survey places.
---

# Photos to Blender scene

Repository paths such as `tools/`, `assets/`, and `scenes/` are relative to the repository root, the directory containing `materials.json`. Paths beginning with `references/` are relative to this skill folder.

## Outcome and scope

Build a visually faithful, editable Blender scene from the photographs and whatever camera, scale, or measurement evidence accompanies them. Preserve the visible composition, object identities, approximate placement, facing directions, material families, and lighting direction. Keep every important object separable and editable.

A photograph is evidence, not a texture to paste over a scene. Use it to measure, sample colour, infer occlusion and depth order, and compare renders. A single photograph establishes appearance and composition more reliably than absolute depth or hidden geometry. Several photographs improve reconstruction only where visible overlap, common landmarks, calibrated cameras, or known dimensions connect them.

Use this skill when ordinary photographs are the only source of scene geometry. Use [unsplat-place](../unsplat-place/SKILL.md) for a room or place with a 3DGS, scan, or other reconstructed underlay with usable cameras or geometry. Use [unsplat-subject](../unsplat-subject/SKILL.md) for one isolated subject supplied as 3D geometry. Use [procedural-reconstruction](../procedural-reconstruction/SKILL.md) for a named real outdoor place with public map and elevation data.

## Operating rules

- **Evidence labels.** Record the basis of important geometry as `observed`, `inferred`, `guessed`, or `omitted`. Mark guessed values and shapes with `_guess` and stand-ins with `_generic`.
- **Photo boundary.** Keep source photographs as non-rendering camera backgrounds or measurement references. Do not link them into delivered materials, billboards, or geometry unless the user explicitly requests a photo-backdrop deliverable.
- **Photo-derived layout.** Determine object position and facing from visible anatomy, perspective, contact, and occlusion. Do not impose a tidy arrangement such as radial chair alignment when the photograph shows pulled-out furniture.
- **Scale status.** State what establishes each dimension. Prefer known dimensions; otherwise choose an explicit nominal size and mark the resulting scale as a guess.
- **Optional physics.** Add physics only when requested. Give each solid object one simple box, cylinder, or sphere sized to its envelope; visual detail has no proxy.
- **Interaction.** Present the evidence record before a substantial build. When the user can respond, obtain agreement on ambiguous scope, scale, or hidden geometry. When unattended, record the assumption and continue.

## Workflow

### 1. Audit the photographs

Inspect every supplied photograph, including full-resolution crops of the objects being modelled. Record image count, resolution, EXIF or supplied camera data, overlap, shared landmarks, known dimensions, visible grounding, occlusion, and missing views.

Classify the task before choosing methods:

- **One usable view:** use [single-view.md](references/single-view.md). Treat the scene as a plausible reconstruction whose hidden depth and scale require inference.
- **Several related views:** use [multi-view.md](references/multi-view.md). Use overlap and shared features to tighten camera and geometry estimates. Fall back to single-view treatment where the views do not connect.
- **Only reference photographs unrelated in space:** use them for object inventory, appearance, and detail, then define one working layout explicitly as inferred.

### 2. Write the evidence record

Create `scenes/<name>/explore.md` before building the final scene. It must include:

- the source list and the evidence above;
- the scene extent and a simple plan or ground-plane hypothesis;
- the working camera and scale basis from [camera-and-scale.md](references/camera-and-scale.md);
- an inventory of the significant objects, surfaces, background layers, and direct light sources;
- for each object: visible identity, parts, approximate size, position, facing, support construction, visible contacts, occlusions, reference crops, and evidence label;
- surfaces and sides no photograph shows, with the planned simplification;
- the detail budget: objects to model in detail, simplify, or omit.

For a chair, visible anatomy may establish which way its open seat faces. For a table, the photograph may show thin legs, broad pedestals, cantilevers, or wall brackets. Record the construction type as well as a count. Do not substitute a common furniture arrangement for the one actually shown.

### 3. Establish cameras and scale

Create the reference rig in `0_Reference` and keep its source photographs as camera backgrounds. Record the camera focal length, sensor assumption, pose, and uncertainty basis in `rig.json`. Set the scene floor or working support plane and metric scale.

Read [camera-and-scale.md](references/camera-and-scale.md) before estimating a missing focal length, camera pose, or physical scale. A capture-to-world transform is not required: record `camera_status` and `scale_basis` instead.

### 4. Build the layout

Create collections that separate the reference rig, main subject area, background, and optional exterior or backdrop. Start with a small set of editable objects at the measured or estimated positions:

1. floor, ground, walls, or enclosure visible in the photo;
2. main objects and their support footprints;
3. background and exterior layers at a deliberately simpler detail level.

Check the block layout through the reference cameras. Tune the camera together with object placement; moving the camera closer can reveal that foreground objects need repositioning. Match the compositional relationships visible in the photos before adding surface detail.

### 5. Construct coherent objects

Replace the layout blocks with library models, measured primitives, or purpose-built meshes. Keep important objects separate and named by identity. Use the simplest construction that communicates the photographed object, especially on unseen sides.

Handles, backs, armrests, shelves, legs, cabinets, and supports must form a physically coherent object. A back panel must connect to the seat or frame. A table must have the photographed support construction. A hidden side may be a simpler version of the visible construction, but it still cannot float or lack required support.

When several iterations change positions or geometry, keep the construction in a scene-local build script. Rebuild from parameters rather than editing the same objects inconsistently by hand.

### 6. Run the structural pass

After layout and construction, before lighting refinement is considered complete, read [structural-checks.md](references/structural-checks.md). Check:

- every directional object against its photo-derived facing, without forcing unrelated objects toward one target;
- the expected support type, count, connections, and floor contact;
- connected backs, arms, legs, posts, shelves, and cabinets;
- physically coherent hidden geometry from a second inspection angle.

Record stable expectations in a `verify_scene.py` script or equivalent check when the scene is generated. Structural checks concern the model's coherence; they do not upgrade guessed geometry into observed geometry.

### 7. Establish materials, light, and refine

Read [evidence-and-refinement.md](references/evidence-and-refinement.md) for evidence grading, fast and lit checks, refinement order, and stopping rules.

Use `fast` paired renders for layout, silhouettes, object completeness, camera alignment, and missing items. Use `light` paired renders for exposure, colour, material response, gloss, and shadow direction. Fix light and large visible differences before fine detail.

After every material change that suggests a new object or support, return to the structural pass. Visual plausibility does not establish a connection, support, or facing.

### 8. Verify, stop, and report

Inspect the scene from at least one additional angle with no source-photo background. This second view is for structural and volumetric review, not as a new observed reference.

Stop when the main visible objects, composition, directions, supports, and lighting relationships are coherent, and when further detail would mostly invent unsupported geometry. Record every remaining visible or structural difference.

Add a rerunnable `verify_scene.py` check when the scene is scripted. Check:

- every source photograph used only as a reference stays outside delivered materials and geometry;
- expected object positions and photo-derived facing vectors;
- required support members, their construction type, and floor contact;
- connected components for backs, seats, frames, shelves, and legs;
- useful scene counts, units, cameras, and image references.

Write a final report that separates observed geometry, inferred working geometry, guesses, simplifications, and remaining errors.

## Deliverables

- `scenes/<name>/<name>.blend` with editable collections and separated important objects;
- `0_Reference` cameras using the source photos as non-rendering backgrounds, and `rig.json`;
- `explore.md` with the evidence record, camera hypothesis, working scale, and omissions;
- `refine.md` with layout, material, lighting, and structural findings;
- paired fast and lit renders, a standalone final render, and any useful second-angle inspection render;
- `verify_scene.py` and `verify.json` when the scene is generated or structurally checked;
- the final report of evidence, limitations, and remaining differences.

Export a standalone mesh or scene to GLB or USD only when the user requests that format.

## Done when

- The primary photographed composition is recognisable, and the major visible objects, colours, contacts, and occlusions agree with the source.
- Objects are separately editable and covered by the planned detail budget. No unreported placeholder box remains for a visible object.
- Camera and scale have explicit evidence statuses. No exact geometric accuracy is claimed for guessed depth or size.
- Chair and furniture positions and facings reflect what the photographs show, including irregular or pulled-out arrangements.
- Support construction, member count, connections, and floor contact are coherent in the final scene.
- The source photograph is not linked to delivered geometry or materials.
- Verification passes, and a second angle confirms hidden or simplified geometry is structurally plausible.
- The report clearly states observed, inferred, guessed, simplified, and omitted content.
