# Façade, ground, and roof construction

Read the relevant section when building a photographed façade, choosing a ground material, or fitting roofs and skyline geometry. Exact results from the original projects are in [case-study-notes.md](case-study-notes.md); treat those numbers as evidence to reproduce with new measurements, not as defaults.

## Façade from photographs

Use this pipeline for a flat, regular wall with at least one good photograph.

1. **Rectify a development reference.** Define the wall plane from its footprint corners and height. Project the photograph back through the fitted camera to create an orthographic wall image under `survey/`. Choose enough pixels per metre to resolve joints, bands, and occlusion edges, and record the `u` and potential `v` origin convention on the wall object. Keep this image out of the delivered scene.
2. **Measure the repeating structure.** Derive storey, band, or ribbon spacing from autocorrelation or peaks in a row profile. Measure it from the image rather than dividing total height by a storey count. Remove any earlier band geometry that contradicts the measured rhythm.
3. **Mask non-wall pixels.** Derive occluder thresholds from clear storeys rather than arbitrary colour values. Mask vegetation, foreground objects, and sky. Refill occluded wall by copying from the nearest clear region in the same column and at the same band phase, using the smallest vertical period that reaches clear wall. Keep the original, mask, and clean result under `survey/` and record the refilled share.
4. **Generate one tileable material per visible surface type.** Measure module size, joint spacing, panel height, and ribbon units from the clean elevation. Generate panel, cladding, glass, and similar tiles in `textures/` from those measurements. Sample base colour only from rows belonging to that material. Set roughness per material using visible reflection behaviour. Write UVs in metres, such as perimeter distance and world Z, and set material mapping scale to the reciprocal of the recorded tile size. A 0 to 1 UV stretches joints when wall length changes.
5. **Fit brightness on paired images.** Generate materials first, then compare photo and render patches. Put any overall correction into the façade material or lighting controls that preserve texture contrast. Record the final gains and comparison numbers.
6. **Build significant relief as geometry.** Bands, fins, mullions, sunshades, balconies, coping, recesses, and guard rails that change silhouette or cast shadows need meshes. Read their positions, heights, and depths from clean elevation profiles and shadows. Locate repeated fins individually where lens distortion makes spacing drift. Inspect cropped, camera-projected regions before deciding whether a dark strip is a slab, fascia, balustrade, or shadow.
7. **Keep measurement and texture coordinates aligned.** Store band and feature lists in one stated order, normally bottom to top, and consume them in that order. Use the same wall `u` coordinate for geometry and texture so mullions and bands meet. For openings, cut the wall grid, build recess walls, and clip mullions or slats to the opening spans.
8. **Remove painted duplicates.** Where relief is also present in the texture, clone clear wall from an integer number of bays and cross-fade the seam. Mirror a clean corner section where the source plane turns away. Record what remains represented only in the texture.
9. **Recess glazing after fitting.** Set glass bands behind the cladding plane with head and sill reveals. Start mullion fins behind the wall face so they can meet the recessed glass. Treat recess depth as a measured value when a shadow supports it; otherwise mark it `_guess` and verify the resulting shadow line.
10. **Verify and credit.** Keep generated material maps and tile dimensions in `verify.json`. Assert that no reference or survey image is linked to delivered materials. Name the photo, licence, generating script, and development-reference path in `credits.md`.

## Large ground surfaces

Choose the surface method from the real detail and viewing distance:

- Use scans for roads, bark, brick, and irregular surfaces with real captured detail.
- On broad, plain areas, check the render for visible scan repetition or over-brightening. Prefer a generated tile made from a measured block or slab grid when a scan repeats and the surface is simple.
- Derive block size, repeat length, joint width, tonal variation, and roughness from the photo and visible construction. Tune final brightness on paired images rather than by feel.

## Roofs, canopies, and skyline

A single vertical view cannot reliably separate overhang from fascia height or resolve the roof plan. Use an orthophoto, plan data, and oblique evidence together.

1. **Obtain a straight-down image.** Fetch and stitch the best open-licence orthophoto for the area. Rotate it so a principal wall direction is vertical. Overlay the survey footprint and retain the control points used for alignment.
2. **Fit the roof plate directly.** Read all roof edges and courtyard notches from the orthophoto in the building's own `u/d` frame. Do not create a symmetric offset from a footprint. Compare the fitted plate with the survey outline and record differences.
3. **Reconcile the footprint.** Where survey geometry extends beyond the roof image, revise the edge only when supported by photo, elevation, or other survey evidence. Preserve measurement coordinates anchored to a stable corner.
4. **Model visible rooftop objects as geometry.** Plant rooms, lanterns, skylights, panel rows, chimneys, and parapets must appear in plan and height. Read plan positions from the orthophoto and heights from appropriate elevation or oblique references. Record which source sets each dimension.
5. **Fit wall tops and roof planes.** Represent slopes or changes in roof height explicitly and cut walls, ledges, and decks to the fitted plane. Keep the plan simple where the evidence supports a rectangle; do not add a chamfer or wing to chase a silhouette created by a neighbouring object.
6. **Resolve close layers.** Assign the correct material to each face; a dark roof top and light coping edge are different surfaces. Offset intentionally close coplanar layers enough to avoid shadow acne while preserving measured thickness.
7. **Triangulate concave caps explicitly.** Blender's generic n-gon tessellation may cross a courtyard notch. Use ear clipping with a strict interior test for collinear boundary points, remove a duplicated closing vertex before offsetting, and verify that offsets map to the intended wall segments.
8. **Check in plan and view.** Overlay the model roof outline on the orthophoto and inspect the silhouette from the fitted photographs and one independent oblique direction.
