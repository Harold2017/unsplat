# Evidence, refinement, and reporting

Read this reference before writing `explore.md` or deciding whether the scene is finished.

## Evidence classes

Label important geometry and values as one of:

- **Observed:** directly visible in a photograph or supplied as a real measurement.
- **Inferred:** a plausible continuation supported by visible construction, perspective, contact, reflection, or another connected view.
- **Guessed:** a working choice made because evidence is absent or ambiguous.
- **Omitted or simplified:** deliberately left incomplete or represented by a simpler shape.

Use `_guess` in object or value names for guesses and `_generic` for deliberate stand-ins. The evidence class is not a claim about visual quality. A guessed simple object can be structurally correct; a detailed object can still be unsupported.

## Evidence record

For each important object record:

- identity and visible parts;
- approximate dimensions and their basis;
- position and facing evidence;
- support type, count, and visible connections;
- occlusions and contact surfaces;
- best full-frame and crop references;
- observed, inferred, guessed, or simplified status for each major part.

For furniture, record whether the supply understands:

- front or opening direction;
- pulled-out or rotated position;
- legs, pedestals, panels, sled frames, brackets, or cantilevers;
- connections among seat, back, arms, frame, and supports.

These details prevent construction defects that can look visually small in the source camera.

## Refinement order

Use pairs from the same reference view.

1. **Evidence and layout:** missing objects, wrong object kind, obvious scale, position, facing, contact, or occlusion.
2. **Structural coherence:** support type, support count, connections, hidden-side plausibility, second-angle inspection.
3. **Light and exposure:** compare matching bright and dark patches and shadow direction. Correct lighting before tuning materials.
4. **Materials:** base colours, roughness, reflectivity, pattern scale, and where wear is actually visible.
5. **Detail:** smaller geometry and surface detail only after the larger relations are stable.

If a material or silhouette change alters an object's implied construction, repeat its structural check.

## Fast and lit comparisons

Use a neutral or grey "fast" comparison to inspect:

- camera framing and perspective;
- object silhouette and apparent size;
- missing or extra objects;
- contact and occlusion;
- orientation and construction.

A lit comparison is required to judge:

- light and shadow direction;
- exposure and contrast;
- material colour and gloss;
- whether dark areas hide an object or defect.

Do not approve a model from grey renders. Do not try to diagnose missing support or orientation only from a lit render. Both checks catch different failures.

## Crops and secondary angles

Inspect full-resolution crops for small or occluded construction. Use the source camera for visual comparison.

Render or inspect from one additional angle without the source background to judge volume, attachment, and hidden sides. This secondary view is a diagnostic. It cannot turn inferred hidden geometry into observed reconstruction.

## Stopping rule

Stop when:

- major visible objects and relationships are stable;
- facings and supports are coherent;
- remaining differences are mostly low-contrast detail, distant approximation, or unsupported hidden geometry;
- changing the model further would mostly invent certainty absent from the photographs.

For a single photo, a clean simple hidden side is often better than detailed geometry that pretends to be recovered.

## Final report

Report, with object or region names:

- source photographs and camera/scale status;
- directly observed content;
- inferred connections and hidden sides;
- guessed positions, scale, and background geometry;
- significant simplifications and omissions;
- passing structural and verification results;
- remaining visual differences and why refinement stopped.
