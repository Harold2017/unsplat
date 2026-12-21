---
name: procedural-reconstruction
description: Reconstruct a named real outdoor place without a 3DGS capture as an editable Blender scene from public map, elevation or LiDAR data, and photographs. Use for streets, squares, and districts with public data; not capture-led rooms or outdoor areas, or isolated objects.
---

# Procedural reconstruction — build a named place from evidence

Repository paths such as `tools/`, `materials.json`, `assets/`, and `scenes/` are relative to the repository root, the directory containing `materials.json`. Paths beginning with `references/` are relative to this skill folder.

## Outcome and scope

Reconstruct a stated real outdoor place on a stated date as an editable, named, and separately addressable Blender scene. Build geometry from survey data and photographs. Use photographs to judge accuracy, measure architectural detail, and sample colour; generate delivered materials rather than inserting the photographs.

Use this skill when the place can be named, is real and outdoors, and has useful public map and elevation data. It applies to streets, squares, campuses, and districts and has no 300 m² floor cap. State the area, route, detail coverage, and reconstruction date before building. In an interactive session obtain agreement; when unattended, record the decision and continue.

Use [unsplat-place](../unsplat-place/SKILL.md) for a room, outdoor area, or place that exists primarily as a capture. Use [unsplat-subject](../unsplat-subject/SKILL.md) for one isolated object or creature. Do not use this skill for a private place with no useful survey data or a place that exists only inside a capture.

## Evidence and operating rules

Record every source with its URL, licence, and required credit. The main source classes are OpenStreetMap geometry, national elevation or LiDAR as DSM and DTM, open aerial orthophotos, street and oblique photographs, architectural records, and CC0 models, textures, and skies. Detailed source rules are in [survey-and-cameras.md](references/survey-and-cameras.md#sources-and-provenance).

- **Photographic boundary.** Reference and survey photographs may inform measurements, shapes, colours, and checks. Never paste them or map screenshots into delivered geometry, windows, textures, or backdrops. A rectified façade image remains under `survey/` as a development reference; shipped maps are generated from its measurements.
- **Provenance.** Preserve licence and attribution requirements in `credits.md` and scene properties. Proprietary viewing imagery remains in git-ignored survey notes unless its licence permits redistribution.
- **Physics boundary.** When the result is for a simulator, give every solid object exactly one simple box, cylinder, or sphere in hidden `6_Physics`. Use a `materials.json` preset and a fixed or movable state. Visual detail has no physics proxy. `materials.json` controls physics material names and values, not the artistic material settings inferred from photographs.
- **Evidence labels.** End guessed dimensions and geometry with `_guess` and stand-ins with `_generic`. Separate surveyed data, photo observations, generated textures, guesses, and simplifications in the report.
- **Incremental delivery.** Use an oblique viewer or orthophoto for the first shape check before mesh construction. Record changes in a numbered trial log.

## Workflow

### 1. Establish sources and frame

Gather map footprints and street lines, DSM and DTM elevations, reference photographs, and applicable architectural records. Read [survey-and-cameras.md](references/survey-and-cameras.md) for source-specific licence and accuracy considerations.

Create one metric local survey frame:

- origin at a chosen WGS84 or projected-grid point;
- +Y aligned to a stated true bearing;
- Z representing elevation above the stated vertical datum;
- at least 5 to 8 control elevations along the route, recorded as both survey and final-model values.

Store origin, bearing, place, date, credits, and licences as scene properties. Keep survey geometry, terrain, and fitted cameras in this same frame. If a 3DGS capture covers part of the area, include it as an additional aligned reference layer.

### 2. Survey before modelling

Write the survey to `scenes/<name>/explore.md` before mesh generation.

1. **Plan view.** Draw a top-down orthographic plan with a grid, roads and paths, building footprints and IDs, approximate building heights from elevation data, named landmarks, and spot heights every 10 to 15 m from the DTM. Define the user-checked reconstruction area and route.
2. **Levels.** Tabulate control elevations and their uncertainty.
3. **Inventory.** For every visible or relevant object, record what it really is, position and measured size, the source of each measurement, two or three best photographs, sampled colours, and confidence.
4. **Coverage.** State what maps, elevations, and photos establish; which faces and small features have no usable evidence; which parts will be inferred; and how the detailed route area transitions into simpler skyline massing.

The survey establishes evidence for the plan; do not commit to final forms yet. Resolve source disagreements explicitly. For example, retain the survey footprint while recording a photographed silhouette mismatch until an orthophoto or other evidence supports a correction.

### 3. Set the scene hierarchy

Use the same top-down structure as a capture-led place:

1. **Space.** Boundary, area, true up, route, sun direction, and surrounding massing needed to preserve the skyline and occlusion.
2. **Zones.** Named districts or build regions, such as individual blocks or streets. Each is a unit for generation and checking.
3. **Objects.** Buildings, streets, lamps, trees, vehicles, signs, stairs, bins, and other separately editable objects. Initially use measured blocks for layout checks; replace them in the first build pass.
4. **Detail.** Window bays, string courses, cornices, dormers, chimneys, door cases, railings, kerbs, paving, gutters, and small street furniture. Detail is visual unless it is a solid collision object.
5. **Light.** Sky and sun.
6. **Physics.** Only when required by the target simulator.

Name objects unambiguously within their zone, place pivots at the object's base, and store inventory ID, measured size, confidence, and guess state as custom properties. Repeated elements such as windows, lamps, or balusters share prototype meshes through instancing. Collections should mirror the zone and object hierarchy.

Match detail density to the route: build paving, kerbs, shopfronts, steps, lamps, bins, and near façades in detail; preserve massing, skyline, and occlusion farther away.

### 4. Generate from the data

Build through a staged, rerunnable headless pipeline. Create `tools/build.py` or `src/build.py` if the repository does not already contain one. Use stages for `prepare`, per-zone `build`, scene `assemble`, `check`, and one-view `preview` that does not overwrite the saved project. Independent zone builds may run in parallel when their inputs and cache writes do not overlap.

- **Determinism.** Seed each item from a stable hash of its zone and name rather than a global running counter, so adding one item does not reshuffle others.
- **Caches.** Store per-zone intermediate data and invalidate it when source data changes. Load only caches generated by the current trusted pipeline.
- **Recovery.** Do not overwrite a saved `.blend`. Save a new version or move the prior file aside before replacement.
- **Repetition.** Generate repeated geometry and textures with scripts rather than copying individual objects or maps by hand.
- **Geometry order.** Build ground and slopes from street centre-lines and DTM first, split by surface and component. Extrude building bodies from footprints to measured roofline. Then add façade structure, openings, roofs, dormers, chimneys, street furniture, vehicles, and vegetation where the evidence supports them.
- **Exemplars first.** Finish one representative window, lamp, railing, or façade module to the correct shape, size, material, and check camera before repeating it.
- **Weathering.** Generate rain shadow, damp, oxidation, and runoff from the geometry of openings, ledges, pipes, and gravity flow. Keep generated wear consistent with visible evidence rather than adding arbitrary stains.
- **Wet ground.** When the reference shows wet road or paving, model standing water separately with the photographed edge, a shallow depth falloff, and lower roughness and relevant reflection response. Keep its dry-wet boundary where observed.

For photographed façades, large plain surfaces, or roofs, read [facade-and-roof.md](references/facade-and-roof.md). It defines rectification, material generation, geometric relief, ground tiling, orthophoto roof fitting, and concave-cap handling. The exact measurements from original projects are isolated in [case-study-notes.md](references/case-study-notes.md); use them to understand failure modes, not as defaults for another site.

### 5. Light and refine

Read [survey-and-cameras.md](references/survey-and-cameras.md#camera-poses) before fitting new photo cameras. Keep reference cameras and their source images in `0_Reference` and record their parameters in `rig.json`.

- Use a CC0 sky, mix two skies when the reference shows a blend, and rotate the sky to the observed sun azimuth. Set sun direction from shadows. Correct sunlit surface brightness before tuning sky fill.
- Adjust exposure and light energy to match paired reference patches. Do not compensate for lighting errors by brightening materials. Inspect the highlight range; no delivered pixel should have all three of R, G, and B reaching 255.
- Record numbered trials in `refine.md`. For each trial, render the same cameras beside the reference, list differences as rows, fix in order, and recheck. Close a row only when a new pair shows it fixed.
- Check light and exposure first; then large surfaces; then the wrong object kind; then small missing details. Inspect shading and hard normals, seams and gaps, intersections, skyline and occlusion, roof fit, material identity, and clipping in each relevant round.
- After merging separately built zones, re-render views centred on the joins.
- Produce standalone delivered stills without a reference background. Record each still's file, dimensions, focal settings, samples, and hash in `views.json`.

### 6. Verify and deliver

Write a rerunnable verification script. Create `src/verify.py` if the repository has no equivalent. Reopen the saved `.blend` in a fresh Blender process and assert the measurable delivery contract:

- metric units and scale 1.0;
- reference camera parameters match `rig.json`, and delivered view parameters match `views.json`;
- no reference photo, map screenshot, or survey projection is linked to delivered assets;
- every delivered image is a declared generated material map or a credited CC0 scan, and any declared photo-derived texture is actually a measured derivative, not the linked source picture;
- no undeclared linked libraries; assets are packed or resolvable on disk;
- all inventory objects exist and object, mesh, face, and material counts match expectations;
- when physics is required, every `6_Physics` shape has a valid `materials.json` preset and fixed or movable state;
- area and route extent match the survey decision;
- the saved file's SHA-256 is recorded.

Write machine-check output to `scenes/<name>/verify.json` and a readable summary to `verification.md`.

## Deliverables

- `scenes/<name>/<name>.blend` and `verify.json`;
- `explore.md` with survey, sources, plan, coverage, and control elevations;
- `refine.md` with the numbered trial and discrepancy log;
- `camera.md` when pose fitting is substantial, including control points, residuals, and sensitivity;
- `rig.json` for reference cameras and `views.json` for delivered stills;
- `credits.md` for all third-party data, images, models, textures, skies, and fonts;
- `textures/` with generated maps and the script that creates them;
- `reference/` with redistributable evidence photographs or hashes and source references;
- a report separating surveyed data, photo observations, measured comparisons, guesses, simplifications, and omissions.

The original Edinburgh reconstruction is a useful workflow reference: `w1379/Edinburgh-Through-the-Lens`, with `docs/survey.md`, `docs/camera.md`, `docs/process.md`, `docs/verification.md`, `tools/build.py`, and `src/verify.py`. Its code is MIT; its models and renders are CC BY 4.0. Treat it as an external example, not a runtime dependency.

## Done when

- The paired views are recognisably the same place; layout, levels, skyline, and occlusion agree with survey data, control elevations, and photographic evidence.
- The route area has complete visible detail, while outlying geometry preserves skyline and occlusion without claiming unsupported detail.
- No unreported placeholder box remains where evidence shows a distinct object.
- The trial log records the rounds, checked failure classes, and every open big or medium row with a reason.
- Verification passes for units, cameras, source-image isolation, generated textures, inventory, counts, physics when applicable, area, and file hash.
- Credits, manifests, the verification summary, and the source-versus-guess report are complete.
- If simulator output is required, every solid object has one valid physics proxy and the USD export runs.
