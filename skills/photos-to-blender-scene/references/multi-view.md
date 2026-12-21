# Multi-view reconstruction

Read this reference when the input contains more than one photograph. Determine first whether the images actually constrain the same space and time.

## Classify the photo set

For each image record:

- whether it shows the same place, set, or object;
- which objects and landmarks it shares with other images;
- approximate camera change and amount of overlap;
- which surfaces it reveals that no other view shows;
- whether the lighting, arrangement, or objects changed between images;
- whether camera intrinsics, poses, dimensions, or known-size objects are supplied.

Classify groups as:

- **Connected views:** enough shared features and overlap to estimate relative cameras or at least reconcile layout.
- **Partly connected views:** some views connect while others provide detail only.
- **Independent references:** images show similar or related objects without a defensible shared spatial frame.

Apply single-view treatment within independent groups. Only combine them through an explicit inferred layout.

## Use connected views

Use an available camera-match or structure-from-motion workflow as a proposal when it is appropriate and installed. Validate the result against visible landmarks and the source images. Record:

- which photographs received cameras;
- supplied versus fitted intrinsics;
- key landmarks and residuals;
- scale source: measured baseline, known object, supplied dimensions, or guess;
- regions that one view reveals but another contradicts.

If camera matching is unavailable or unstable, manually create one reference camera per useful view and fit the layout that best explains shared silhouettes, contact points, and occlusions. Mark that comparison constraint as estimated.

Create one reference camera per usable photograph in `0_Reference`, each with its photograph as background. A photograph that cannot establish a trustworthy pose remains a detail or appearance reference.

## Reconcile geometry

Use multiple views to improve:

- depth order and distance between objects;
- object footprint and support contacts;
- regions hidden in one view but visible in another;
- seat, back, opening, and interface orientation;
- proportions that one perspective exaggerates.

Do not average conflicting observations into an invented shape. Inspect whether the difference comes from camera estimate, occlusion, moving objects, lighting, or an environmental change. Record unresolved disagreement.

Scale remains unknown unless the set includes known dimensions, calibrated cameras with a baseline, measured device motion, or a known-size object. Multiple images improve relative depth but do not automatically produce true metric scale.

## Coverage and detail

Build a coverage list from the actual images:

- surfaces visible from several directions;
- surfaces visible in one view;
- inferred surfaces connecting visible regions;
- unobserved surfaces.

Use detail proportional to evidence. A multi-view set does not require every side of every object to receive equal detail; cover the reconstructed viewing region and simplify unobserved or peripheral regions.

For a closed environment, decide explicitly whether the deliverable is a complete room or an open set. The photographs may justify only the visible side of walls, room limits, or exterior layers.

## Failure and fallback

Return to [single-view.md](single-view.md) when:

- there are too few shared features to fit or compare cameras;
- images were taken in different arrangements or places;
- the apparent depth change is contradicted by contact and occlusion;
- cameras cannot be validated on visible landmarks.

Record the fallback. Do not claim multi-view reconstruction merely because several images were supplied.
