"""Write the physics values into an exported scene and pack it: scene USD + presets + one variant file -> .usdz (or .usd).
Usage: blender -b --python usd_set_physics.py -- <scene.usd> <shapes.json> <variant.json or -> <out.usdz or out.usd>
(any Python with pxr works; Blender's is the one every machine here has). The scene USD is not changed.
For every collider under /World/Physics: its preset (unsplat:material, or the variant's "preset") gives static friction, dynamic friction,
restitution and density; numbers in the variant replace them. They are written as a physics material bound to the collider
(/World/PhysicsMaterials/...), which Isaac Sim reads as is. "ground_model" is carried as the attribute unsplat:ground_model;
a sinking ground is the simulator's job. "soft_sand" also changes the shape: the collider's top becomes a rigid, gently uneven sand surface
(ripples and low mounds lying 1 to 13 cm above the old top, the same every time), drawn by a new mesh /World/Objects/<collider>_sand. A preset may also carry "friction_combine" (average, min, multiply, max: how its friction meets
the other body's; ice uses min), "contact_stiffness" (N/m) and "contact_damping" (N s/m) for a soft surface that gives under load (mud);
they are written as PhysX material attributes. Colliders stay fixed (unsplat:fixed only says which ones are meant to move) unless the
variant says "movable": true: that collider and the meshes that belong to it are moved under /World/Bodies/<collider>, a rigid body
with the preset's density, placed where it was. Fixed colliders are written as triangle meshes (approximation none), movable ones stay convex hulls.
Look: "tint" (#rrggbb), "roughness", "metallic" change how the object is drawn. Its meshes (the one named like the collider, else those
under /World/Objects whose centre lies in the collider; the smallest collider wins) get their own copy of their material: the tint replaces a plain colour or multiplies a picture.
Variant file: {"scene": ..., "variant": ..., "objects": {"<collider>": {"preset"?, "static_friction"?, "dynamic_friction"?, "restitution"?, "density"?, "ground_model"?,
               "tint"?, "roughness"?, "metallic"?, "movable"?}}}"""
import json, math, os, random, shutil, struct, sys, tempfile, zlib
from pxr import Gf, Sdf, Usd, UsdGeom, UsdPhysics, UsdShade, UsdUtils

argv = sys.argv[sys.argv.index("--") + 1:]
SRC, SHAPES, VAR, OUT = argv[0], argv[1], argv[2], os.path.abspath(argv[3])
KEYS = ("static_friction", "dynamic_friction", "restitution", "density")
PHYSX = (("friction_combine", "physxMaterial:frictionCombineMode", Sdf.ValueTypeNames.Token), ("contact_stiffness", "physxMaterial:compliantContactStiffness", Sdf.ValueTypeNames.Float),
         ("contact_damping", "physxMaterial:compliantContactDamping", Sdf.ValueTypeNames.Float))
presets = json.load(open(SHAPES))["presets"]
objects = json.load(open(VAR)).get("objects", {}) if VAR != "-" else {}
stage = Usd.Stage.Open(SRC)
root = stage.GetPrimAtPath("/World/Physics")
made, n, unknown, sand = {}, 0, set(), []
for prim in (root.GetChildren() if root else []):
    ov = objects.get(prim.GetName(), {})
    if not ov.get("movable") and prim.GetTypeName() == "Mesh":   # fixed: collide with the mesh itself. As one convex hull a 40 m floor gave a wheeled robot wrong contacts (it tumbled at rest)
        UsdPhysics.MeshCollisionAPI.Apply(prim).CreateApproximationAttr("none")
    a = prim.GetAttribute("unsplat:material")
    name = ov.get("preset") or (a.Get() if a else "") or ""
    if name not in presets:
        unknown.add(name)
        continue
    vals = {k: float(ov.get(k, presets[name][k])) for k in KEYS}
    own = any(k in ov for k in KEYS)
    key = prim.GetName() if own else name
    if key not in made:
        m = UsdShade.Material.Define(stage, "/World/PhysicsMaterials/" + key)
        p = UsdPhysics.MaterialAPI.Apply(m.GetPrim())
        p.CreateStaticFrictionAttr(vals["static_friction"])
        p.CreateDynamicFrictionAttr(vals["dynamic_friction"])
        p.CreateRestitutionAttr(vals["restitution"])
        p.CreateDensityAttr(vals["density"])
        for k, attr, kind in PHYSX:
            if k in presets[name]:
                m.GetPrim().AddAppliedSchema("PhysxMaterialAPI")
                m.GetPrim().CreateAttribute(attr, kind).Set(presets[name][k])
        made[key] = m
    UsdShade.MaterialBindingAPI.Apply(prim).Bind(made[key], UsdShade.Tokens.weakerThanDescendants, "physics")
    prim.CreateAttribute("unsplat:material", Sdf.ValueTypeNames.String).Set(name)
    if ov.get("movable"):
        UsdPhysics.MassAPI.Apply(prim).CreateDensityAttr(vals["density"])
    if ov.get("ground_model"):
        prim.CreateAttribute("unsplat:ground_model", Sdf.ValueTypeNames.String).Set(str(ov["ground_model"]))
        if ov["ground_model"] == "soft_sand" and prim.GetTypeName() == "Mesh" and not ov.get("movable"):
            sand.append((prim, presets[name].get("color", "#d8c49a")))
    n += 1
missing = sorted(set(objects) - {p.GetName() for p in (root.GetChildren() if root else [])})
grain = None
for prim, colour in sand:                                        # soft_sand: the top of the collider as an uneven surface, in the collider's own frame (metres)
    rnd = random.Random(7)
    ph = [rnd.uniform(0, 2 * math.pi) for _ in range(5)]
    height = lambda x, y: (0.07 + 0.03 * math.sin(2 * math.pi * (0.21 * x + 0.11 * y) + ph[0]) * math.sin(2 * math.pi * (0.17 * y - 0.06 * x) + ph[1])      # mounds, 4 to 6 m apart
                           + 0.02 * math.sin(2 * math.pi * x / 7.3 + ph[2]) * math.cos(2 * math.pi * y / 5.1 + ph[3])
                           + 0.012 * math.sin(2 * math.pi * ((0.8 * x + 0.6 * y) / 0.9 + 0.35 * math.sin(2 * math.pi * (0.6 * y - 0.8 * x) / 3.0)) + ph[4]))   # wavy ripples, 0.9 m apart
    mesh = UsdGeom.Mesh(prim)
    old = mesh.GetPointsAttr().Get()
    lo, hi = [min(q[i] for q in old) for i in range(3)], [max(q[i] for q in old) for i in range(3)]
    step = max(0.15, ((hi[0] - lo[0]) * (hi[1] - lo[1]) / 250000.0) ** 0.5)
    nx, ny = int((hi[0] - lo[0]) / step) + 2, int((hi[1] - lo[1]) / step) + 2
    xs, ys = [lo[0] + (hi[0] - lo[0]) * i / (nx - 1) for i in range(nx)], [lo[1] + (hi[1] - lo[1]) * j / (ny - 1) for j in range(ny)]
    hs = [[height(x, y) for x in xs] for y in ys]
    pts = [Gf.Vec3f(xs[i], ys[j], hi[2] + hs[j][i]) for j in range(ny) for i in range(nx)]
    nrm = []
    for j in range(ny):
        for i in range(nx):
            v = Gf.Vec3f(-(hs[j][min(i + 1, nx - 1)] - hs[j][max(i - 1, 0)]) / (xs[min(i + 1, nx - 1)] - xs[max(i - 1, 0)]),
                         -(hs[min(j + 1, ny - 1)][i] - hs[max(j - 1, 0)][i]) / (ys[min(j + 1, ny - 1)] - ys[max(j - 1, 0)]), 1.0)
            nrm.append(v.GetNormalized())
    idx = [k for j in range(ny - 1) for i in range(nx - 1) for k in (j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i)]
    top = UsdGeom.Mesh.Define(stage, "/World/Objects/%s_sand" % prim.GetName())
    top.MakeMatrixXform().Set(UsdGeom.Xformable(prim).ComputeLocalToWorldTransform(Usd.TimeCode.Default()))
    for m_, up in ((mesh, 0.0), (top, 0.002)):
        m_.CreatePointsAttr([q + Gf.Vec3f(0, 0, up) for q in pts])           # the drawn copy sits 2 mm above the collider
        m_.CreateFaceVertexCountsAttr([4] * ((nx - 1) * (ny - 1)))
        m_.CreateFaceVertexIndicesAttr(idx)
        m_.CreateSubdivisionSchemeAttr("none")
        m_.CreateExtentAttr([Gf.Vec3f(lo[0], lo[1], hi[2]), Gf.Vec3f(hi[0], hi[1], hi[2] + 0.14)])
        m_.CreateNormalsAttr(nrm)
        m_.SetNormalsInterpolation("vertex")
    UsdGeom.PrimvarsAPI(top).CreatePrimvar("st", Sdf.ValueTypeNames.TexCoord2fArray, "vertex").Set([Gf.Vec2f(q[0] / 0.6, q[1] / 0.6) for q in pts])
    if grain is None:                                            # one small picture of sand grain in the preset's colour, written next to the exported file
        rgb = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
        rows = b"".join(b"\0" + bytes(int(c * f) for f in [rnd.uniform(0.78, 1.0) for _ in range(256)] for c in rgb) for _ in range(256))
        chunk = lambda t, d_: struct.pack(">I", len(d_)) + t + d_ + struct.pack(">I", zlib.crc32(t + d_))
        grain = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 256, 256, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")
        look = UsdShade.Material.Define(stage, "/World/Looks/unsplat_sand")
        sh = UsdShade.Shader.Define(stage, "/World/Looks/unsplat_sand/surface")
        sh.CreateIdAttr("UsdPreviewSurface")
        sh.CreateInput("roughness", Sdf.ValueTypeNames.Float).Set(0.95)
        rd = UsdShade.Shader.Define(stage, "/World/Looks/unsplat_sand/st")
        rd.CreateIdAttr("UsdPrimvarReader_float2")
        rd.CreateInput("varname", Sdf.ValueTypeNames.Token).Set("st")
        tx = UsdShade.Shader.Define(stage, "/World/Looks/unsplat_sand/grain")
        tx.CreateIdAttr("UsdUVTexture")
        tx.CreateInput("file", Sdf.ValueTypeNames.Asset).Set(Sdf.AssetPath("./unsplat_sand.png"))
        tx.CreateInput("sourceColorSpace", Sdf.ValueTypeNames.Token).Set("sRGB")
        for w_ in ("wrapS", "wrapT"):
            tx.CreateInput(w_, Sdf.ValueTypeNames.Token).Set("repeat")
        tx.CreateInput("st", Sdf.ValueTypeNames.Float2).ConnectToSource(rd.ConnectableAPI(), "result")
        sh.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f).ConnectToSource(tx.ConnectableAPI(), "rgb")
        look.CreateSurfaceOutput().ConnectToSource(sh.ConnectableAPI(), "surface")
    UsdShade.MaterialBindingAPI.Apply(top.GetPrim()).Bind(UsdShade.Material(stage.GetPrimAtPath("/World/Looks/unsplat_sand")))
looked, moved = 0, 0
if root and any(k in ov for ov in objects.values() for k in ("tint", "roughness", "metallic", "movable")):
    cache, layer, boxes = UsdGeom.BBoxCache(Usd.TimeCode.Default(), ["default", "render", "guide"]), stage.GetRootLayer(), []
    for prim in root.GetChildren():
        b = cache.ComputeWorldBound(prim)
        r, m, w = b.GetRange(), b.GetMatrix(), b.ComputeAlignedRange().GetSize()
        pad = Gf.Vec3d(*[0.05 / max(Gf.Vec3d(m[i][0], m[i][1], m[i][2]).GetLength(), 1e-6) for i in range(3)])      # 5 cm in the collider's own units
        boxes.append((w[0] * w[1] * w[2], prim.GetName(), Gf.Range3d(r.GetMin() - pad, r.GetMax() + pad), m.GetInverse()))
    boxes.sort(key=lambda t: t[0])
    lin = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    def restyle(holder, owner, ov):                                                       # holder: a mesh or one of its face groups
        bind = UsdShade.MaterialBindingAPI(holder)
        src = bind.GetDirectBinding().GetMaterialPath()
        if not src or not layer.GetPrimAtPath(src):
            return 0
        dst = Sdf.Path("/World/Looks/%s__%s" % (src.name, owner))
        if not layer.GetPrimAtPath(dst):
            Sdf.CopySpec(layer, src, layer, dst)
            for sh in Usd.PrimRange(stage.GetPrimAtPath(dst)):
                shader = UsdShade.Shader(sh)
                if not shader or shader.GetIdAttr().Get() != "UsdPreviewSurface":
                    continue
                if "tint" in ov:
                    rgb = [lin(int(ov["tint"][i:i + 2], 16) / 255.0) for i in (1, 3, 5)]
                    inp = shader.GetInput("diffuseColor") or shader.CreateInput("diffuseColor", Sdf.ValueTypeNames.Color3f)
                    tex = inp.GetConnectedSources()[0] if inp.HasConnectedSource() else []
                    if tex:
                        UsdShade.Shader(tex[0].source.GetPrim()).CreateInput("scale", Sdf.ValueTypeNames.Float4).Set(Gf.Vec4f(rgb[0], rgb[1], rgb[2], 1.0))
                    else:
                        inp.Set(Gf.Vec3f(*rgb))
                for k in ("roughness", "metallic"):
                    if k in ov:
                        inp = shader.GetInput(k) or shader.CreateInput(k, Sdf.ValueTypeNames.Float)
                        inp.DisconnectSource()
                        inp.Set(float(ov[k]))
        UsdShade.MaterialBindingAPI.Apply(holder).Bind(UsdShade.Material(stage.GetPrimAtPath(dst)))
        return 1

    def move(prim, owner):                                                                # under the rigid body, keeping its place in the world
        dst = Sdf.Path("/World/Bodies/%s/%s" % (owner, prim.GetName()))
        M = UsdGeom.Xformable(prim).ComputeLocalToWorldTransform(Usd.TimeCode.Default())
        Sdf.CopySpec(layer, prim.GetPath(), layer, dst)
        stage.RemovePrim(prim.GetPath())
        UsdGeom.Xformable(stage.GetPrimAtPath(dst)).MakeMatrixXform().Set(M)
        return 1

    for name in [n_ for _, n_, _, _ in boxes if objects.get(n_, {}).get("movable")]:
        UsdPhysics.RigidBodyAPI.Apply(UsdGeom.Xform.Define(stage, "/World/Bodies/" + name).GetPrim())
    for mesh in [p for p in Usd.PrimRange(stage.GetPrimAtPath("/World/Objects")) if p.GetTypeName() == "Mesh"]:
        c = cache.ComputeWorldBound(mesh).ComputeCentroid()
        owner = next((name for _, name, r, inv in boxes if name.split("_", 1)[-1] == mesh.GetName()), "") or next((name for _, name, r, inv in boxes if r.Contains(inv.Transform(c))), "")   # its namesake first (a terrain's centre lies above its box)
        ov = objects.get(owner, {})
        if any(k in ov for k in ("tint", "roughness", "metallic")):
            looked += max([restyle(mesh, owner, ov)] + [restyle(g.GetPrim(), owner, ov) for g in UsdGeom.Subset.GetAllGeomSubsets(UsdGeom.Imageable(mesh))])
        if ov.get("movable"):
            moved += move(mesh, owner)
    for name in [n_ for _, n_, _, _ in boxes if objects.get(n_, {}).get("movable")]:
        move(root.GetChild(name), name)
if OUT.endswith(".usdz"):
    d = tempfile.mkdtemp(prefix="_pack_", dir=os.path.dirname(os.path.abspath(SRC)))                      # next to the source, so its pictures resolve
    tmp = os.path.join(d, os.path.basename(OUT)[:-1])                                                    # the layer inside the package carries the variant's name
    stage.Export(tmp)
    pic = os.path.join(os.path.dirname(os.path.abspath(SRC)), "unsplat_sand.png")                        # pictures are looked up next to the source; this one only while packing
    if grain:
        open(pic, "wb").write(grain)
    ok = UsdUtils.CreateNewUsdzPackage(Sdf.AssetPath(tmp), OUT)
    shutil.rmtree(d)
    if grain:
        os.remove(pic)
else:
    ok = stage.Export(OUT)
    if grain:
        open(os.path.join(os.path.dirname(OUT), "unsplat_sand.png"), "wb").write(grain)
print("USDPHYS colliders", n, "physics materials", len(made), "changed in variant", len(objects), "sand surfaces", len(sand), "meshes restyled", looked, "rigid bodies", sum(1 for ov in objects.values() if ov.get("movable")), "meshes moved with them", moved, "not in scene", missing, "no preset for", sorted(unknown),
      "file MB %.1f" % (os.path.getsize(OUT) / 1e6 if ok and os.path.exists(OUT) else 0), "DONE" if ok else "FAILED", flush=True)
