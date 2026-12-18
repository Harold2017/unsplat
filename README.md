<h1 align="center">Unsplat</h1>

<p align="center"><b>From a 3DGS capture to a scene you control.</b></p>

<p align="center">
An AI agent rebuilds a 3D Gaussian Splatting capture in Blender, object by object.<br>
Every object gets its own look, its own physics shape and a material you can change,<br>
and the scene exports as one USD file for robot training in Isaac Sim.
</p>

<p align="center">
<a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>
<img alt="Blender 4.5" src="https://img.shields.io/badge/Blender-4.5-orange.svg">
<img alt="Isaac Sim" src="https://img.shields.io/badge/Isaac%20Sim-USD-76b900.svg">
</p>

<p align="center"><img src="media/build.gif" width="720" alt="Four captures being rebuilt by the agent, from grey blocks to finished scenes"></p>

<p align="center"><a href="demo/unsplat_demo.mp4">Watch the one-minute demo video</a></p>

## Why

A 3DGS capture looks real, but the simulator does not collide with the picture. It collides with a separate mesh: one lumpy surface, one material, nothing to edit. Where the mesh and the picture disagree, the robot hits things it cannot see.

<p align="center"><img src="media/mismatch.jpg" width="720" alt="A library capture with its collision mesh overlaid; red marks where they do not match"></p>

Unsplat rebuilds the same place from clean parts instead:

- **Separate objects.** Walls, chairs, cars and trees are their own objects, not one fused surface.
- **Per-object physics.** One simple collider per solid object, fixed or movable, with a named material.
- **Editable materials.** Change friction, bounciness, density and look per object in a small web editor.
- **Simulator-ready.** One USD file, Z up, metres, loads in Isaac Sim.

<p align="center"><img src="media/scenes.jpg" width="720" alt="Four rebuilt scenes: corridor, library, boat launch, car park"></p>

## How the agent rebuilds

Observe, build, refine, the way a 3D artist works from reference.

1. **Observe.** Before building anything, the agent studies the capture and writes down what is there, where, how big and what colour.
2. **Build top-down.** Space, then zones, then objects as plain blocks, then the real objects, detail, light and physics. Nothing lower starts until the level above is right.
3. **Refine in a loop.** The agent renders the rebuild through the capture's own cameras, compares each view with the real photo, fixes the worst difference, and repeats.

The capture is only a reference. No photo or 3DGS render is pasted onto the rebuilt geometry, so every surface stays clean and editable.

## Same scene, different physics

Same robot, same route, same controller. Only the ground material changes: asphalt as built, ice, and sand with uneven ground.

<p align="center"><img src="media/ground.gif" width="720" alt="A robot driving the same route in a car park on asphalt, ice and sand"></p>

Same footstool, same robot. As foam (3 kg) it is pushed away; as concrete (237 kg) it stops the robot.

<p align="center"><img src="media/push.gif" width="720" alt="A robot pushing a footstool set to foam and to concrete"></p>

## The editor

<p align="center"><img src="media/editor.png" width="720" alt="The Unsplat editor with the car park ground set to sand"></p>

Needs Python 3 only.

```bash
python3 app/serve.py 8081
# open http://localhost:8081/app/
```

Click an object, choose a preset, then **Save variant**. A variant is one small JSON file in `scenes/<scene>/variants/`:

```json
{"scene": "stationlot", "variant": "floor_sand",
 "objects": {"PHY_ground_asphalt_aisle_and_south_row": {"preset": "sand", "ground_model": "soft_sand"}}}
```

**Export USDZ** writes the variant into the scene's USD as physics materials and packs a `.usdz`. It needs Blender 4.5 (`--blender <path>`) and the scene's USD in `scenes/<scene>/usd/`.

## Rebuild your own capture

1. Open Blender with the Blender MCP connector and give the agent [`skills/unsplat-place/SKILL.md`](skills/unsplat-place/SKILL.md) plus the capture (a 3DGS file, or its photos, poses and collision mesh). For a capture of one thing alone (a person, an object, a creature with no room and no ground) give it [`skills/unsplat-subject/SKILL.md`](skills/unsplat-subject/SKILL.md) instead: the result is a single mesh asset. For a real outdoor place you can name but have no capture of, [`skills/procedural-reconstruction/SKILL.md`](skills/procedural-reconstruction/SKILL.md) builds it from public geodata (OSM footprints, national elevation) and photographs.
2. The agent explores the place, writes `scenes/<name>/explore.md`, builds it and checks it against the reference photos with `tools/check_render.py`.
3. Export for the simulator and the editor:

```bash
blender -b scenes/<name>/<name>_v1.blend --python tools/export_usd_scene.py -- scenes/<name>/usd/<name>.usd scenes/<name>/usd/textures
blender -b scenes/<name>/<name>_v1.blend --python tools/export_edit_scene.py -- scenes/<name>/edit materials.json
```

## Repository layout

| Path | What it is |
|---|---|
| `skills/unsplat-place/SKILL.md` | The place rebuild procedure the agent follows: explore, block out, refine, light, physics, export. |
| `skills/unsplat-subject/SKILL.md` | The single-subject procedure: reconstruct one thing's surface from the splat, bake colour, physics, mesh export. |
| `skills/procedural-reconstruction/SKILL.md` | The no-capture procedure for a named real place: set out from OSM + elevation, fit cameras from landmarks, build by district, verify, credits. |
| `app/` | The editor (one HTML page and a small Python server). |
| `tools/` | Blender and USD scripts: check renders, scene export, editor files, variant to physics, live Isaac Sim view. |
| `materials.json` | Material presets: density, friction, restitution, look. |
| `materials/`, `assets/` | Surface textures and library models used by the rebuilds. |
| `scenes/<name>/` | One folder per rebuilt scene: the agent's notes (`explore.md`, `refine.md`), check sheets, `edit/` and `variants/`. |

## Scene format

- USD, Z up, metres.
- `/World/Objects/<name>`: one visual mesh per object.
- `/World/Physics/<name>`: one collider per solid object, with its material name and fixed or movable.
- `/World/Looks`: materials.

## License

[MIT](LICENSE)
