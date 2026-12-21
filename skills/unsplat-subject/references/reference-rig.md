# Reference rig and colour bake

Use this reference when creating reference views for a splat-only subject or when baking colour. Repository paths such as `tools/` and `scenes/` are relative to the repository root. Paths beginning with `references/` are relative to this skill folder.

## Reference rig

Create a `0_Reference` collection in the Blender file. It is a viewing aid and never renders in the delivered scene.

- **Poses.** Choose an orbit with eight yaw views (front, front-right, right, back-right, back, back-left, left, front-left) at approximately chest height, plus four close-ups (head, torso, legs, face). Keep lens and distance consistent within each set.
- **Splat-only captures.** When real cameras and photos are absent, render the splat through a pinhole renderer with alpha-blended 2D Gaussians and per-view visibility. Write the pictures to `reference/<name>.png`. Create one Blender camera per pose and use the picture as its background.
- **Underlay.** Show a bulk subset of Gaussian centres as wire points. Once the rebuilt surface exists, show it as wire over the same views.
- **Rig check.** In every yaw view, the rebuilt silhouette must sit on the splat silhouette at the shoulders, hem, cuffs, ankles, and other defining landmarks. Check the reference rig before trusting comparisons made through it.
- **Render checks.** Verify that splat renders are sRGB-encoded rather than written as linear radiance. Linear output looks too bright and flat. Close views need a wider splat kernel; a truncated kernel smears detail and is suitable only for shape checks, never colour sampling.
- **Pair checks.** Use `tools/check_render.py` to render the rig cameras beside the reference pictures and make paired sheets. Inspect sheets first and open individual pairs only when a sheet reveals a difference.

## Colour bake

- Bake per-vertex colour into a `Col` attribute from clean wide views only. Use facing-weighted, ray-cast visibility against the mesh, bilinear sampling, and an sRGB-to-linear conversion.
- Fill unseen vertices by diffusion over the mesh, then smooth lightly.
- For parts smaller than the bake resolution, write their sampled flat colour onto the corner-domain loops of their own faces. This preserves crisp part borders without requiring texture maps.
- Keep `Col` as the single colour carrier. Every material reads `Col`; after export, `baseColorFactor` should remain `(1, 1, 1, 1)`. Materials whose colour exists only in `baseColorFactor` appear white in viewers that read vertex colours alone.
- Do not add generated procedural colour variation on top of the capture-derived bake. The capture already supplies the subject's variation.
- Export vertex colours as `COLOR_0` on the dense mesh. Add UVs and baked textures only when the mesh needs them.

Observed starting ranges from the reference run were roughness around 0.55 for skin and hair, 0.85 to 0.9 for cloth, 0.65 for shoes, and 0.15 for shiny plastic. Treat them as measurements of observed materials and adjust them from the current references.
