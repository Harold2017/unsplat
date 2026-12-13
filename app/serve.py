"""Serve the Unsplat app (home page + physics editor):  python3 app/serve.py [port=8081] [--export host:dir] [--blender path]
Then open  http://localhost:8081/app/
A scene shows up when it has scenes/<scene>/edit/ (made by tools/export_edit_scene.py; thumb.jpg there is its picture). This machine only.
  GET  /api/scenes   the scenes that can be edited, with their counts and floor size
  POST /save         writes the changes as scenes/<scene>/variants/<variant>.json
  POST /export       also runs tools/usd_set_physics.py on scenes/<scene>/usd/<scene>.usd -> scenes/<scene>/variants/<scene>_<variant>.usdz
                     --export host:dir  the USD lives on another machine (dir holds tools/ and scenes/ like this folder), reached by ssh and scp
                     --blender path     the Blender to run (default: blender)"""
import http.server, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = next((int(a) for a in sys.argv[1:] if a.isdigit()), 8081)


def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv[:-1] else default


EXPORT, BLENDER = opt("--export", ""), opt("--blender", "blender")
NAME = re.compile(r"^[a-z0-9_]{1,40}$")
KEYS = {"preset": str, "ground_model": str, "static_friction": (int, float), "dynamic_friction": (int, float), "restitution": (int, float), "density": (int, float),
        "tint": str, "roughness": (int, float), "metallic": (int, float), "movable": bool}


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map, **{".glb": "model/gltf-binary", ".usdz": "model/vnd.usdz+zip"})

    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def reply(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split("?")[0] == "/api/scenes":
            out = []
            for d in sorted(os.listdir("scenes")):
                f = os.path.join("scenes", d, "edit", "shapes.json")
                if NAME.match(d) and os.path.isfile(f):
                    sh = json.load(open(f))["shapes"]
                    xs = [p[0] for s in sh for p in s["points"]] or [0]
                    zs = [p[2] for s in sh for p in s["points"]] or [0]
                    out.append(dict(id=d, shapes=len(sh), movable=sum(1 for s in sh if not s["fixed"]), size=[round(max(xs) - min(xs), 1), round(max(zs) - min(zs), 1)],
                                    thumb=os.path.isfile(os.path.join("scenes", d, "edit", "thumb.jpg")), variants=len([v for v in os.listdir(os.path.join("scenes", d, "variants")) if v.endswith(".json")]) if os.path.isdir(os.path.join("scenes", d, "variants")) else 0))
            return self.reply(200, out)
        super().do_GET()

    def do_POST(self):
        path = self.path.split("?")[0]
        if path not in ("/save", "/export"):
            return self.reply(404, dict(error="no such address"))
        try:
            d = json.loads(self.rfile.read(min(int(self.headers.get("Content-Length", 0)), 1 << 20)))
            scene, var, objs = d["scene"], d["variant"], d["objects"]
            ok = NAME.match(scene) and NAME.match(var) and os.path.isdir(os.path.join("scenes", scene, "edit")) and all(
                re.match(r"^[A-Za-z0-9_]{1,80}$", k) and all(f in KEYS and isinstance(x, KEYS[f]) and (not isinstance(x, str) or (re.match(r"^#[0-9a-f]{6}$", x) if f == "tint" else NAME.match(x)))
                                                               for f, x in v.items()) for k, v in objs.items())
        except (ValueError, KeyError, TypeError, AttributeError):
            ok = False
        if not ok:
            return self.reply(400, dict(error="the variant is not in the expected form"))
        rel = "scenes/%s/" % scene
        os.makedirs(rel + "variants", exist_ok=True)
        file, usdz = rel + "variants/%s.json" % var, rel + "variants/%s_%s.usdz" % (scene, var)
        json.dump(dict(scene=scene, variant=var, objects=objs), open(file, "w"), indent=1)
        if path == "/save":
            return self.reply(200, dict(file=file))
        tool = [BLENDER, "-b", "--python", "tools/usd_set_physics.py", "--", rel + "usd/%s.usd" % scene, rel + "edit/shapes.json", file, usdz]
        host, _, root = EXPORT.partition(":")
        run = lambda *c: subprocess.run(c, capture_output=True, text=True, timeout=900, check=True).stdout
        try:
            if host:                                                  # every name in these commands passed NAME above
                run("ssh", host, "mkdir -p %s/%svariants" % (root, rel))
                run("scp", "-q", file, "%s:%s/%s" % (host, root, file))
                out = run("ssh", host, "cd %s && %s" % (root, " ".join(tool)))
                run("scp", "-q", "%s:%s/%s" % (host, root, usdz), usdz)
            else:
                out = run(*tool)
        except (subprocess.SubprocessError, OSError) as e:
            return self.reply(500, dict(error="the export did not run: " + (getattr(e, "stderr", "") or str(e))[-300:]))
        line = next((l for l in out.splitlines() if l.startswith("USDPHYS")), "")
        if not line.endswith("DONE") or not os.path.exists(usdz):
            return self.reply(500, dict(error="the export failed: " + (line or out[-300:])))
        self.reply(200, dict(file=file, usdz=usdz, bytes=os.path.getsize(usdz), log=line))


os.chdir(ROOT)
print("Unsplat at http://localhost:%d/app/" % PORT, flush=True)
http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
