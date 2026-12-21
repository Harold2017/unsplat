# Single-view reconstruction

Use this reference when one photograph must establish the scene, or when several photographs do not share enough evidence to constrain cameras and layout.

## Read the image as geometry

Inspect the full frame and full-resolution crops before building. Record:

- the ground plane, horizon, vertical directions, and obvious perspective convergence;
- object contact points with the floor and adjacent objects;
- occlusion order from foreground to background;
- which surfaces and object interiors are visible;
- visible shadows and the direction of direct light;
- repeated objects and whether their visible seat, back, opening, or front establishes a facing direction;
- support construction: legs, pedestals, panels, cantilevers, brackets, rails, or frames;
- parts that are cropped, blurred, reflected, or resolved poorly.

A crop of one object is often more informative than the whole image. Use it to decide visible construction before choosing a library model or primitive.

## Working camera

A phone or camera EXIF focal length gives a useful starting field of view. Place one reference camera in `0_Reference`, set that lens on a stated sensor size, and attach the photograph as its background. Set camera position, height, pitch, and distance from perspective and composition; these are estimates unless measured.

Keep one source view as the primary composition reference. If adapting a standard 3/4 or product view, estimate the camera from the visible tabletop plane, wall convergence, object top surfaces, and contact positions rather than choosing an attractive arbitrary angle.

## Working layout

Start with the floor or support plane, the main objects, and the partitions or background. Place objects by their photographed relationships:

- contact position on the floor or surface;
- apparent scale relative to a nearby known or assumed object;
- occlusion with neighbours;
- the direction implied by visible front, back, seat, opening, or interface.

Do not impose symmetry, radial alignment, or a common facing point unless the image shows it. Pulled-out chairs, rotated cabinets, and asymmetrical background furniture are normal.

Tune placement and camera together. The useful order is:

1. adjust the dominant object scale and support plane;
2. adjust camera distance and look-at height for the main composition;
3. move foreground objects that become cropped or too dominant;
4. place background and backdrop objects;
5. then refine materials and lighting.

When the camera changes substantially, recheck all contact points and side occlusions.

## Hidden surfaces and detail budget

Give closest visible objects enough geometry to reproduce their silhouette, opening, back, support, and distinctive construction. Simplify distant, blurred, mostly hidden, or peripheral objects, but keep them structurally coherent.

Use only one or two elements to establish a background or exterior layer when the image shows it through a window, doorway, or reflection. Mark that layer guessed. Do not treat a simplified backdrop as recovered geometry.

Unseen backs and room limits can follow the simplest plausible continuation of the visible object. A back panel still needs attachment; a table still needs a coherent support; an enclosure still needs walls, floor, or a declared open boundary.

## Refinement and stopping

Use the source camera for composition checks. Fix large placement, silhouette, and missing-object differences before material detail. Use lighting checks only after the layout is stable.

Stop when the major objects, visible compositions, facings, and supports are coherent. Detail that cannot be checked from the single view should remain simple and be reported. A second-angle structural inspection is still required, but it is not evidence that the photo observed those sides.
