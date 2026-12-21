# Structural checks

Read this reference after the layout and object construction are in place, and again after changes that affect shape, placement, or support.

The source camera shows only one projection. It can hide floating panels, missing supports, reversed chairs, or disconnected pieces. Structural checks test whether the model is internally coherent even when visual comparison looks plausible.

## Record expectations before checking

For each important object, record the intended construction from the photographs:

- **Facing:** which visible side is the front, opening, seat, back, or interface, and the evidence for it.
- **Support type:** legs, pedestals, panels, cantilever, wall bracket, rail, sled frame, cabinet feet, or another observed type.
- **Support set:** which members are expected to appear and where.
- **Connections:** seat to back, arm to shell, shelf to upright, back panel to posts, leg to frame, or cabinet to feet.
- **Ground contact:** which objects rest on the floor or sit on another specified surface.
- **Known exceptions:** objects shown leaning, suspended, mounted, or intentionally unsupported.

Expectations may be inferred for hidden sides, but they must follow the visible construction and stay simple.

## Check facing directions

For directional objects:

1. Find the object's local front from its visible geometry: the open side of an armchair, front of a seat, drawer face, screen, or handle side.
2. Compare that direction with the source photograph's visible anatomy and occlusion.
3. Record an explicit world direction or transform.
4. Do not assume all chairs face the centre of a table, all walls face inward, or all furniture aligns with the room.
5. If one photograph cannot establish the direction, mark it guessed rather than hiding the ambiguity behind symmetry.

An incorrect facing may still produce a plausible silhouette. Check it from above or in a schematic view and from the source camera.

## Check support construction

Inspect the support shape, not only a member count:

- a white table can have thin legs, broad pedestals, wall brackets, or a cantilever;
- a high chair can have four legs or a tubular sled frame;
- a cabinet can sit on feet, castors, a plinth, or directly on the floor;
- a chair back can join the seat through continuous uprights, arms, a shell, or a separate bracket;
- a shelf can attach to brackets, case sides, or a back panel.

Check that each required support member exists, has the photographed or inferred type, connects into the object, and reaches the specified surface. Do not replace a broad pedestal panel with decorative dining legs merely because legs are easier to generate.

## Check connected components and contact

Use geometry selection, parenting, or a script to inspect connections:

- seat and back;
- arms and shell or frame;
- back panel and posts;
- tabletop and legs or pedestal;
- shelf and supports;
- cabinet body and floor feet;
- repeated furniture and their attachments.

Allow small intended gaps when the photo or construction requires them. Everything else should connect through visible contact or an explicit mount. Check floor contact in the scene's working frame.

## Inspect from a second angle

Render or inspect from a viewpoint outside the source camera:

- a three-quarter view that reveals backs and supports;
- a top view for facing directions and footprints;
- a low side view for floating parts and leg contact.

This view does not need realistic materials or a background photograph. It exists to reveal construction errors. Record it as a diagnostic, not another observed reference.

## Automated checks

When the scene is scripted, keep stable expectations in `verify_scene.py` or an equivalent script. Useful checks include:

- expected positions and facing vectors derived from source evidence;
- expected parent-child or spatial relationships;
- expected support member names, types, and counts;
- dimensions that distinguish a broad panel from a thin leg;
- lowest point near the intended floor or support surface;
- no source photograph in delivered material nodes;
- a report of checks and failures in `verify.json`.

Automate only expectations actually established by the source or recorded as inferential design choices. A passing check proves consistency with the recorded plan, not correctness of a guess.

## Acceptance checklist

- Every directional object has a supported facing direction.
- Pulled-out and irregular furniture keeps its photographed orientation.
- Every table, chair, shelf, cabinet, and frame has the expected construction type.
- Backs and other panels connect to their object.
- Required legs, pedestals, feet, rails, and brackets reach the floor or mounting surface.
- Hidden sides are simple but coherent.
- A second-angle inspection shows no floating or accidentally disconnected parts.
- Automated or manual results are recorded before visual refinement is accepted as complete.
