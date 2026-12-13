"""Check pictures for the unsplat refine loop: the rebuild through its reference cameras, each beside its photo.
Usage: blender -b <scene.blend> --python check_render.py -- <outdir> <fast|light> [width] [name,name,...]
  fast   real-time renderer under even grey light, about a second per view on a GPU. For layout, shape, pattern,
         colour of surfaces and missing objects. It says nothing about light, shadow or gloss.
  light  path tracer with the scene's own light, 24 samples, denoised, on the GPU when this Blender can use it
         (Blender 4.5 with the servers' driver; set CUDA_VISIBLE_DEVICES). For brightness, gloss and colour under light.
Renders every camera whose name contains one of the given names (all cameras with a background photo if none given).
Writes <outdir>/<camera>.jpg as photo | render (render only when the camera has no background photo) and
sheet_<n>.jpg with up to 12 pairs, and prints which camera is where on each sheet. The .blend is never saved."""
import os, sys, time
import bpy
import numpy as np

a = sys.argv[sys.argv.index("--") + 1:]
OUT, MODE = os.path.abspath(a[0]), a[1]
W = int(a[2]) if len(a) > 2 else 640
PICK = [n for n in a[3].split(",") if n] if len(a) > 3 else []
os.makedirs(OUT, exist_ok=True)
s = bpy.context.scene
T0 = time.time()


def log(*x):
    print("CHECK %5.0fs" % (time.time() - T0), *x, flush=True)


def photo(cam):
    return next((b.image for b in cam.data.background_images if b.image), None)


cams = [o for o in bpy.data.objects if o.type == "CAMERA" and (any(n in o.name for n in PICK) if PICK else photo(o))]
cams.sort(key=lambda o: o.name)
if MODE == "fast":
    engines = [i.identifier for i in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    s.render.engine = next(e for e in engines if "EEVEE" in e)
    w = bpy.data.worlds.new("check_even")
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.8, 0.8, 0.8, 1), 1.0
    s.world = w
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.hide_render = True
    for m in bpy.data.materials:                                  # glowing surfaces would wash the even light out
        for n in (m.node_tree.nodes if m.node_tree else []):
            for k in ("Emission Strength", "Strength"):
                if n.type in ("BSDF_PRINCIPLED", "EMISSION") and k in n.inputs and not n.inputs[k].is_linked:
                    n.inputs[k].default_value = min(n.inputs[k].default_value, 1.0)
    s.view_settings.view_transform, s.view_settings.exposure, s.view_settings.look = "Standard", 0.0, "None"
else:
    s.render.engine = "CYCLES"
    s.cycles.samples, s.cycles.use_denoising = 24, True
    prefs = bpy.context.preferences.addons["cycles"].preferences     # GPU when this Blender can use one (limit it with CUDA_VISIBLE_DEVICES)
    gpu = []
    for t in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = t
            prefs.get_devices()
            gpu = [d for d in prefs.devices if d.type == t]
        except Exception:
            gpu = []
        if gpu:
            break
    for d in prefs.devices:
        d.use = d in gpu
    s.cycles.device = "GPU" if gpu else "CPU"
    log("path tracer on", [d.name for d in gpu] or "CPU")
s.render.image_settings.file_format, s.render.image_settings.quality = "JPEG", 90
s.render.resolution_percentage = 100


def px(img):
    w_, h_ = img.size
    b = np.empty(w_ * h_ * 4, np.float32)
    img.pixels.foreach_get(b)
    return b.reshape(h_, w_, 4)


def save(arr, path):
    h_, w_ = arr.shape[:2]
    im = bpy.data.images.new("check_tmp", w_, h_, alpha=False)
    im.pixels.foreach_set(arr.astype(np.float32).ravel())
    im.filepath_raw, im.file_format = path, "JPEG"
    im.save()
    bpy.data.images.remove(im)


tiles = []
for cam in cams:
    ph = photo(cam)
    H = int(round(W * ph.size[1] / ph.size[0] / 2)) * 2 if ph else int(round(W * 0.75 / 2)) * 2
    s.camera, s.render.resolution_x, s.render.resolution_y = cam, W, H
    path = os.path.join(OUT, cam.name + ".jpg")
    s.render.filepath = path
    t = time.time()
    bpy.ops.render.render(write_still=True)
    r = bpy.data.images.load(path)
    tile = px(r)
    bpy.data.images.remove(r)
    if ph:
        c = ph.copy()
        c.scale(W, H)
        tile = np.concatenate([px(c), tile], 1)
        bpy.data.images.remove(c)
        save(tile, path)
    tiles.append((cam.name, tile))
    log(cam.name, "%.1f s" % (time.time() - t))
for i in range(0, len(tiles), 12):                               # sheets: 3 pairs across, 4 down, top row first
    grp = tiles[i:i + 12]
    h_, w_ = grp[0][1].shape[:2]
    sheet = np.zeros((4 * h_, 3 * w_, 4), np.float32)
    for j, (name, tile) in enumerate(grp):
        if tile.shape[:2] == (h_, w_):
            r_, c_ = 3 - j // 3, j % 3                             # pixel rows run bottom to top
            sheet[r_ * h_:(r_ + 1) * h_, c_ * w_:(c_ + 1) * w_] = tile
    save(sheet, os.path.join(OUT, "sheet_%d.jpg" % (i // 12)))
    log("sheet_%d, rows top to bottom, left to right:" % (i // 12), [n for n, _ in grp])
log("DONE", len(tiles), "views,", MODE)
