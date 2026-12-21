# Appearance and materials

Read this reference when choosing models, constructing surfaces, adding vegetation, or increasing realism. Values described as visual shading settings are separate from physics-material presets in `materials.json`.

## Models and surfaces

- **Objects.** Use a library model when it matches the real object kind. Otherwise build to measured size and use a suitable scanned surface where appropriate. A finished tree, plant, car, or person should not be an assembled blockout. If no suitable model exists, ask, leave the item out, or use a clearly marked stand-in and report it.
- **Texture scale.** Apply scanned materials at real-world scale. Use object coordinates with box projection and scale `1 / texture size in metres`, applying scale on the object, so brick and paver sizes and orientation remain correct.
- **Relief.** Add real geometric displacement to close surfaces such as walls and kerbs. About 1 to 2 cm is a useful starting range; library defaults near 10 cm are often excessive. Distant surfaces usually need only a normal map.
- **Repeat control.** Break repetition in large tiled surfaces with another texture scale, patches, or physical stains. Prefer instances and 1k to 2k textures to control memory; reserve 4k maps for close-up objects that need the detail.

## Plants and surfaces

- **Plants.** Scatter suitable model tufts as instances sharing one mesh. Use a fixed seed and varied rotation and scale. Thin leaves need translucency or a brighter transmitted colour, otherwise they render almost black.
- **Ground detail.** Add weeds in joints, leaves, stains, branches, and similar small features where the capture shows them. Avoid bare, untouched surfaces when the reference contains evidence of use.
- **Surface variation.** Every surface larger than a hand should have restrained material variation derived from the reference: stone speckle, brushed metal streaks, wood grain, cloth weave, small tone shifts between panels, and wear where it actually occurs. Start with colour shifts of a few percent and roughness or shine shifts of roughly 0.1. If the variation is visible from across the room, it is too strong.
- **Texture coordinates.** Follow the surface for directional patterns. Use UVs on cylinders and turned parts; object coordinates can make grain or stripes run in the wrong direction.
- Keep generated variation off screens, lamps, and clear glass. Exclude wear the photos do not show. Use generated texture detail only as a response to observed material and wear; do not introduce invented marks.

## Light

Use a sky image and a sun at the measured angle. Raise exposure to match the reference rather than compensating with brighter material colours. Keep physical material presets from `materials.json` unchanged unless the measured physical property genuinely differs and the change is recorded.
