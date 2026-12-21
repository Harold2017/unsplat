# Rendering, simulation export, and editing

Read this reference when configuring headless checks, exporting for a simulator, editing physics afterward, or producing capture-frame mesh assets.

## Headless paired checks

Use one Blender version for an entire scene. Different Blender versions can shade the same file differently, so do not mix browsers or renderers while judging one scene. Benchmark the current machine rather than relying on old timing notes; the original reference environment reported Blender 4.5 using GPU path tracing at about 1 to 2 seconds per check and Blender 5.3 falling back to CPU. Those observations describe that environment only.

Run:

```powershell
blender -b scene.blend --python tools/check_render.py -- <outdir> <fast|light> [width] [camera names]
```

The script renders rig cameras beside their background pictures and creates sheets of up to 12 pairs.

- `fast` uses even grey lighting and is for layout, shape, patterns, and missing objects.
- `light` uses the path tracer and is for brightness, gloss, and colour under scene lighting.
- Render the broad coverage set in the first and final rounds, up to roughly 60 cameras across the place. In intermediate rounds, render mainly the cameras for changed items.
- Inspect complete sheets first. Open individual pairs only when a sheet shows an issue. Inspect every sheet from the final round.

## Simulator export

When requested, `tools/export_usd_scene.py` writes one USD containing a prim per object, physics proxies, and sky. `tools/isaac_live.py` displays that scene in Isaac Sim. Relief and light filtering through leaves may be lost in USD; state those losses in the report.

For later physics edits, `tools/export_edit_scene.py` writes `scenes/<name>/edit/` with a grey visual mesh and separate physics shapes. Run `python3 app/serve.py` to open the editor. Exporting from the editor runs `tools/usd_set_physics.py`, which writes friction, bounciness, and density as USD physics materials, applies approved tint, roughness, or metallic changes to the object's materials, and packs a `.usdz`.

## Capture-frame mesh asset

When exporting an individual asset such as `scenes/<name>/mesh/<name>.glb`, also write `scenes/<name>/mesh/<name>_capture.glb`. The world asset uses the rebuilt frame and glTF Y-up. The capture copy applies `world_to_capture` to the same geometry and colour data and exports with `export_yup=False`. State which file uses which frame in `refine.md` and quote the nearest-Gaussian overlay distance for the capture copy.
