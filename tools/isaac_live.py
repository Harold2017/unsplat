"""Live Isaac Sim view of a rebuilt scene: the page sends a camera pose, this returns that view as a JPEG.
    python tools/isaac_live.py --usd scene.usd [--sky textures/sky.json] [--port 8091]
        [--exposure 0] [--gpu 0]
Listens on 127.0.0.1 only; reach it from the laptop with  ssh -N -L 8091:127.0.0.1:8091 gpu-server.
  GET /frame?e=x,y,z&d=x,y,z&fov=62&w=960&h=540&n=1&q=85&look=render
      e, d   camera position and view direction in the page's frame (+Y up, metres; scene (X, Y, Z) = (x, -z, y))
      fov    vertical field of view in degrees;  n  renders before the picture is taken (1 while moving, about 30 to let it settle)
      look=shape draws every surface in plain white (the renderer's white mode), to show the geometry alone.
      A request that is overtaken by a newer one gets 204.
  GET /info   {"name", "ready"}
  GET /lighting            the light groups of the scene and the setting in use
  GET /lighting?set=JSON   change it while running: {"exposure": stops for every light, "lights": {group: {"scale": x, "color": [r, g, b]}},
                           "glow": {material: [r, g, b] as shown on screen}}. A group is the name of the lights under /World/Lights
                           without their number (export_usd_room.py names them after the glowing material: light, daylight, ...).
--lighting FILE starts with such a setting (a scene's lighting condition, e.g. rebuilt/<dataset>/<scene>/usd/lighting_capture.json).
--sky is the file export_usd.py writes; with it a sun and a sky light are added exactly as isaac_render_views.py does. Without
it the scene's own lights are used and Isaac's built-in fill light is switched off (it lit the whole room evenly from nowhere). Real-time RTX renderer. The GPU is idle while nobody asks for a frame.
Prints plain lines; LIVEREADY when it accepts requests."""
import argparse
import json
import math
import os
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

os.environ["OMNI_KIT_ACCEPT_EULA"] = "YES"
ap = argparse.ArgumentParser()
ap.add_argument("--usd", required=True)
ap.add_argument("--sky", default="")
ap.add_argument("--port", type=int, default=8091)
ap.add_argument("--exposure", type=float, default=0.0, help="stops added to the lights (those made from --sky, else the scene's own)")
ap.add_argument("--lighting", default="", help="JSON file with a lighting setting, see /lighting")
ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE", help="extra renderer setting")
ap.add_argument("--gpu", type=int, default=0)
args = ap.parse_args()

from isaacsim import SimulationApp  # noqa: E402

app = SimulationApp({"headless": True, "active_gpu": args.gpu, "multi_gpu": False, "width": 1280, "height": 720, "renderer": "RaytracedLighting",
                     "extra_args": ["--/rtx/verifyDriverVersion/enabled=false", "--/rtx-transient/resourcemanager/enableTextureStreaming=false"]})

import carb  # noqa: E402
import cv2  # noqa: E402
import numpy as np  # noqa: E402
import omni.replicator.core as rep  # noqa: E402
import omni.timeline  # noqa: E402
import omni.usd  # noqa: E402
from pxr import Gf, Sdf, UsdGeom, UsdLux, UsdShade  # noqa: E402

T0 = time.time()


def log(*a):
    print("ISAACLIVE %5.0fs" % (time.time() - T0), *a, flush=True)


omni.usd.get_context().open_stage(os.path.abspath(args.usd))
stage = omni.usd.get_context().get_stage()
for _ in range(10):
    app.update()
if args.sky:
    S = json.load(open(args.sky))
    sky = np.array(S["sky_mean_radiance"])
    k = 607.0 / (0.18 / 2 ** S.get("exposure", 0.0)) * 2 ** args.exposure      # see isaac_render_views.py
    dome = UsdLux.DomeLight.Define(stage, "/World/Sky")
    dome.CreateIntensityAttr(float(sky.max()) * k)
    dome.CreateColorAttr(Gf.Vec3f(*(sky / sky.max())))
    if S.get("dome_file"):                                                     # the sky as a picture (export_usd_scene.py), sun dimmed in it
        dome.CreateTextureFileAttr(os.path.join(os.path.dirname(os.path.abspath(args.sky)), S["dome_file"]))
        dome.CreateTextureFormatAttr(UsdLux.Tokens.latlong)
        dome.GetIntensityAttr().Set(float(k))
        dome.GetColorAttr().Set(Gf.Vec3f(1, 1, 1))
        UsdGeom.Xformable(dome).AddRotateXYZOp().Set(Gf.Vec3f(*S.get("dome_rotate", (90, 0, 0))))
    d = np.array(S["sun_direction"], float)
    d /= np.linalg.norm(d)
    sun = UsdLux.DistantLight.Define(stage, "/World/Sun")
    sun.CreateAngleAttr(S["sun_angle_deg"])
    sun.CreateColorAttr(Gf.Vec3f(*S["sun_color"]))
    sun.CreateIntensityAttr(S["sun_irradiance"] * k / math.pi)
    z = Gf.Vec3d(*d)
    x = Gf.Cross(Gf.Vec3d(0, 0, 1), z).GetNormalized()
    y = Gf.Cross(z, x)
    UsdGeom.Xformable(sun).AddTransformOp().Set(Gf.Matrix4d(x[0], x[1], x[2], 0, y[0], y[1], y[2], 0, z[0], z[1], z[2], 0, 0, 0, 0, 1))
kl = 607.0 / (0.18 / 2 ** S.get("exposure", 0.0)) if args.sky and S.get("lights_radiance") else 1.0   # lamps and glow written as scene radiance
groups, glows = {}, {}                                                         # the scene's own lights by group, and its glowing materials
for prim in stage.Traverse():
    if prim.HasAPI(UsdLux.LightAPI) and str(prim.GetPath()).startswith("/World/Lights/"):
        api = UsdLux.LightAPI(prim)
        groups.setdefault(prim.GetName().rsplit("_", 1)[0], []).append((api, api.GetIntensityAttr().Get() * kl, api.GetColorAttr().Get()))
    elif prim.GetName() == "surface" and prim.GetAttribute("inputs:emissiveColor"):
        glows[prim.GetParent().GetName()] = (prim.GetAttribute("inputs:emissiveColor"), prim.GetAttribute("inputs:emissiveColor").Get() * kl)
clear = {str(p_.GetParent().GetPath()) for p_ in stage.Traverse() if p_.GetName() == "surface" and p_.GetAttribute("inputs:opacity")
         and not p_.GetAttribute("inputs:opacity").HasAuthoredConnections() and (p_.GetAttribute("inputs:opacity").Get() or 1.0) < 0.5}
for prim in stage.Traverse():                                                  # glass and sheer cloth let the daylight in: no shadow from them
    if prim.IsA(UsdGeom.Mesh):
        rel = prim.GetRelationship("material:binding")
        if rel and any(str(t_) in clear for t_ in rel.GetTargets()):
            UsdGeom.PrimvarsAPI(prim).CreatePrimvar("doNotCastShadows", Sdf.ValueTypeNames.Bool).Set(True)
lighting = dict(exposure=args.exposure, lights={}, glow={})
if args.lighting:
    lighting.update(json.load(open(args.lighting)))


def apply_lighting(new=None):
    if new:
        for k_ in ("exposure", "lights", "glow"):
            if k_ in new:
                lighting[k_] = new[k_]
    f = 2 ** float(lighting.get("exposure", 0.0))
    for name, items in groups.items():
        g = lighting["lights"].get(name, {})
        for api, i0, c0 in items:
            api.GetIntensityAttr().Set(float(i0 * f * g.get("scale", 1.0)))
            api.GetColorAttr().Set(Gf.Vec3f(*g["color"]) if "color" in g else c0)
    for name, (attr, c0) in glows.items():
        attr.Set((Gf.Vec3f(*lighting["glow"][name]) if name in lighting["glow"] else c0) * (f if kl != 1.0 else 1.0))   # radiance glow follows the exposure


if not args.sky or kl != 1.0:
    apply_lighting()
cam = UsdGeom.Camera.Define(stage, "/World/LiveCam")
cam.CreateClippingRangeAttr(Gf.Vec2f(0.05, 1000))
xf = UsdGeom.Xformable(cam).AddTransformOp()
st = carb.settings.get_settings()
st.set("/rtx/rendermode", "RaytracedLighting")
if not args.sky:
    st.set("/rtx/sceneDb/ambientLightIntensity", 0.0)                      # indoors: no built-in fill light, only the scene's lights count
for kv in args.set:
    key, _, val = kv.partition("=")
    st.set(key, {"true": True, "false": False}.get(val.lower(), float(val) if val.replace(".", "", 1).replace("-", "", 1).isdigit() else val))

view = dict(size=None, rp=None, rgb=None)


def resize(w, h):
    if view["size"] == (w, h):
        return
    if view["rgb"] is not None:
        view["rgb"].detach()
        view["rp"].destroy()
    view["rp"] = rep.create.render_product("/World/LiveCam", (w, h))
    view["rgb"] = rep.AnnotatorRegistry.get_annotator("rgb")
    view["rgb"].attach([view["rp"]])
    view["size"] = (w, h)
    for _ in range(4):
        app.update()
    rep.orchestrator.step(rt_subframes=2, delta_time=0.0)                  # the first read-back needs one explicit capture
    omni.timeline.get_timeline_interface().play()                          # the capture pauses the timeline; the picture only refreshes while it runs
    for _ in range(4):
        app.update()


def render(p):
    w, h = p["w"], p["h"]
    resize(w, h)
    e, d = p["e"], p["d"]
    eye = Gf.Vec3d(e[0], -e[2], e[1])
    zc = -Gf.Vec3d(d[0], -d[2], d[1]).GetNormalized()                      # a camera looks along its -Z
    xc = Gf.Cross(Gf.Vec3d(0, 0, 1), zc)
    xc = xc.GetNormalized() if xc.GetLength() > 1e-6 else Gf.Vec3d(1, 0, 0)
    yc = Gf.Cross(zc, xc)
    xf.Set(Gf.Matrix4d(xc[0], xc[1], xc[2], 0, yc[0], yc[1], yc[2], 0, zc[0], zc[1], zc[2], 0, eye[0], eye[1], eye[2], 1))
    if view.get("lens") != (w, h, p["fov"]):                               # only when it changes: writing the lens restarts the read-back
        av = 24.0
        cam.CreateVerticalApertureAttr(av)
        cam.CreateHorizontalApertureAttr(av * w / h)
        cam.CreateFocalLengthAttr(av / 2 / math.tan(math.radians(p["fov"]) / 2))
        view["lens"] = (w, h, p["fov"])
        for _ in range(4):
            app.update()
    if view.get("look") != p["look"]:
        st.set("/rtx/debugMaterialType", 0 if p["look"] == "shape" else -1)
        view["look"] = p["look"]
        for _ in range(6):
            app.update()
    for _ in range(p["n"]):
        app.update()
    img = view["rgb"].get_data()
    if img is None or not len(img):
        return None
    ok, jpg = cv2.imencode(".jpg", np.ascontiguousarray(np.asarray(img)[:, :, 2::-1]), [cv2.IMWRITE_JPEG_QUALITY, p["q"]])
    return jpg.tobytes() if ok else None


lock = threading.Lock()
wake = threading.Event()
pending = [None]
todo = []
state = dict(ready=False, frames=0)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def reply(self, code, body=b"", ctype="text/plain", extra=()):
        self.send_response(code)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Expose-Headers", "X-Render-Ms")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        for k_, v_ in extra:
            self.send_header(k_, v_)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/info":
            return self.reply(200, json.dumps(dict(name=os.path.basename(args.usd), ready=state["ready"], frames=state["frames"])).encode(), "application/json")
        if u.path == "/lighting":
            q = parse_qs(u.query)
            if "set" in q:
                try:
                    new = json.loads(q["set"][0])
                except Exception:
                    return self.reply(400, b"bad json")
                job = dict(lighting=new, done=threading.Event())
                with lock:
                    todo.append(job)
                wake.set()
                job["done"].wait(10)
            return self.reply(200, json.dumps(dict(groups={k_: len(v_) for k_, v_ in groups.items()}, glow=sorted(glows), lighting=lighting)).encode(), "application/json")
        if u.path != "/frame":
            return self.reply(404)
        try:
            q = {k_: v_[0] for k_, v_ in parse_qs(u.query).items()}
            vec = lambda s: [float(v_) for v_ in s.split(",")][:3]
            p = dict(e=vec(q["e"]), d=vec(q["d"]), fov=min(150.0, max(5.0, float(q.get("fov", 62)))),
                     w=min(1920, max(64, int(q.get("w", 960)) // 2 * 2)), h=min(1080, max(64, int(q.get("h", 540)) // 2 * 2)),
                     n=min(64, max(1, int(q.get("n", 1)))), q=min(95, max(40, int(q.get("q", 85)))), look="shape" if q.get("look") == "shape" else "render")
            if len(p["e"]) != 3 or len(p["d"]) != 3 or not all(math.isfinite(v_) for v_ in p["e"] + p["d"]) or not any(p["d"]):
                raise ValueError
        except Exception:
            return self.reply(400, b"bad request")
        job = dict(p=p, done=threading.Event(), out=None, ms=0.0)
        with lock:
            old, pending[0] = pending[0], job
        if old:
            old["done"].set()                                                # overtaken
        wake.set()
        job["done"].wait(30)
        if job["out"] is None:
            return self.reply(204)
        self.reply(200, job["out"], "image/jpeg", [("X-Render-Ms", "%.0f" % job["ms"])])


srv = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
for _ in range(120):                                                         # let textures and geometry finish loading
    app.update()
resize(960, 540)
state["ready"] = True
log("stage", args.usd, "port", args.port)
print("LIVEREADY", flush=True)
while app.is_running():
    wake.wait(0.05)
    wake.clear()
    with lock:
        job, pending[0] = pending[0], None
        jobs, todo[:] = list(todo), []
    for j in jobs:
        try:
            apply_lighting(j["lighting"])
        except Exception as ex:
            log("lighting failed:", ex)
        j["done"].set()
    if not job:
        continue
    t1 = time.time()
    try:
        job["out"] = render(job["p"])
    except Exception as ex:                                                  # keep serving
        log("render failed:", ex)
    job["ms"] = 1000 * (time.time() - t1)
    job["done"].set()
    state["frames"] += 1
    if state["frames"] % 500 == 0:
        log("frames", state["frames"], "last %.0f ms" % job["ms"], job["p"]["w"], job["p"]["h"])
app.close()
