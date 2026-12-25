# 3D deneme (25 Ara 2026): "Her uyuduğumda 10.000 yıl evrimleşseydim?" için 3D Kömür + 3D bahçe sahnesi.
# chars3d.py'deki karakter ve iskeleti kullanır, sahne/ışık/kamera ve evrim parçalarını ekler.
# Kare dizisini yazı olmadan üretir; yazılar ve sayaç render_hero.py (ep["bg3d"]) ile TR ve EN için ayrı eklenir.
# Kullanım: python3 evrim3d.py <plan.json> <çıktı_klasörü>   (TEST=1: her bölümden tek kare)
import sys, os, json, math
PLAN = json.load(open(sys.argv[-2], encoding="utf-8")); OUTDIR = sys.argv[-1]
os.makedirs(OUTDIR, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "chars3d.py"), encoding="utf-8").read()
src = src.split("# ------------------------------------------------------------------ sahne, ışık, kamera")[0]
sys.argv = ["chars3d", "komur", "none", os.path.join(OUTDIR, "_tmp")]
exec(compile(src, "chars3d.py", "exec"))      # rig, P, pose_clip, mat, prim, HC, HR ...
import bpy
from mathutils import Vector
TEST = os.environ.get("TEST") == "1"
FPS = PLAN["fps"]

def obj_prim(kind, loc, scale, m, rot=(0, 0, 0), smooth=True, **kw):
    if kind == "cube": bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    elif kind == "cyl": bpy.ops.mesh.primitive_cylinder_add(vertices=kw.get("v", 16), location=loc, rotation=rot)
    elif kind == "cone": bpy.ops.mesh.primitive_cone_add(vertices=kw.get("v", 16), location=loc, rotation=rot)
    elif kind == "ico": bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=kw.get("sub", 2), location=loc, rotation=rot)
    elif kind == "plane": bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot)
    o = bpy.context.object; o.scale = scale; o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    if kw.get("bevel"):
        bv = o.modifiers.new("b", "BEVEL"); bv.width = kw["bevel"]; bv.segments = 3
    return o

# ------------------------------------------------------------------ evrim parçaları (kafaya bağlı)
EVO = {k: [] for k in range(1, 6)}
M_EAR = mat("ear", (0.03, 0.03, 0.035), rough=0.35)
for d in (1, -1):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.07, depth=0.2, location=(d * 0.19, 0.0, 1.6), rotation=(0, -d * 0.55, 0))
    o = bpy.context.object; o.scale = (1, 0.45, 1); o.data.materials.append(M_EAR); bpy.ops.object.shade_smooth(); attach(o, "head"); EVO[1].append(o)
M_EYEG = mat("eyeg", (0.4, 1.0, 0.95), emit=6.0)
for d in (1, -1):
    EVO[2].append(prim("sphere", (d * 0.079, -0.207, 1.483), (0.026, 0.011, 0.03), M_EYEG, "head"))
M_GILL = mat("gill", (0.95, 0.35, 0.45), rough=0.4)
for d in (1, -1):
    for k in range(3):
        EVO[3].append(prim("cube", (d * 0.15, -0.09 + 0.045 * k, 1.36), (0.006, 0.012, 0.035), M_GILL, "head", rot=(0, d * 0.5, 0)))
M_3W = mat("w3", (0.97, 0.97, 0.95), rough=0.15); M_3P = mat("p3", (0.45, 0.15, 0.85), emit=1.5)
EVO[4].append(prim("sphere", (0, -0.18, 1.6), (0.045, 0.02, 0.055), M_3W, "head"))
EVO[4].append(prim("sphere", (0, -0.197, 1.6), (0.022, 0.008, 0.026), M_3P, "head"))
M_ANT = mat("ant", (0.03, 0.03, 0.035), rough=0.4); M_ANTB = mat("antb", (0.5, 1.0, 0.45), emit=8.0)
for d in (1, -1):
    for k, (a, b) in enumerate([((d * 0.05, 0, 1.66), (d * 0.1, 0, 1.8)), ((d * 0.1, 0, 1.8), (d * 0.18, -0.02, 1.88))]):
        limb(a, b, 0.008, M_ANT, "head")
        EVO[5] += list(bpy.context.selected_objects) if False else []
    EVO[5].append(prim("sphere", (d * 0.19, -0.02, 1.9), (0.028, 0.028, 0.028), M_ANTB, "head"))
# anten çubukları: limb() son üç nesneyi oluşturur; adlarından topla
ant_parts = [o for o in bpy.data.objects if o.parent_bone == "head" and o.active_material == M_ANT]
EVO[5] += ant_parts
def set_evo(level):
    for k, objs in EVO.items():
        for o in objs: o.hide_render = k > level

# ------------------------------------------------------------------ dünya: çimen, ev, ağaçlar, tepeler
M_GRASS = mat("grass", (0.2, 0.5, 0.16), rough=0.9, bump=0.4)
g = obj_prim("plane", (0, 6, 0), (60, 60, 1), M_GRASS, smooth=False)
M_PATH = mat("path", (0.75, 0.68, 0.55), rough=0.9)
obj_prim("cube", (0.4, 5, 0.005), (0.55, 6, 0.005), M_PATH, smooth=False)
M_WALL = mat("wall", (0.95, 0.88, 0.74), rough=0.8); M_ROOF = mat("roof", (0.75, 0.2, 0.15), rough=0.7)
M_WIN = mat("win", (0.55, 0.78, 0.95), rough=0.1, emit=0.3); M_DOOR = mat("door", (0.42, 0.25, 0.14), rough=0.7)
HXY = (0.6, 7.5)
obj_prim("cube", (HXY[0], HXY[1], 1.4), (2.2, 1.8, 1.4), M_WALL, bevel=0.03)
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=3.4, depth=1.6, location=(HXY[0], HXY[1], 3.6), rotation=(0, 0, math.pi / 4))
r = bpy.context.object; r.scale = (1, 0.82, 1); r.data.materials.append(M_ROOF)
obj_prim("cube", (HXY[0] + 0.1, HXY[1] - 1.81, 0.85), (0.38, 0.03, 0.85), M_DOOR, smooth=False)
for dx in (-1.3, 1.4):
    obj_prim("cube", (HXY[0] + dx, HXY[1] - 1.81, 1.7), (0.42, 0.03, 0.38), M_WIN, smooth=False)
M_TRUNK = mat("trunk", (0.36, 0.22, 0.12), rough=0.8); M_LEAF = mat("leaf", (0.16, 0.45, 0.14), rough=0.8)
for (x, y, s) in [(-3.2, 4.5, 1.1), (4.2, 5.5, 1.3), (-5.5, 9, 1.5), (6.5, 10, 1.4), (-1.8, 13, 1.2)]:
    obj_prim("cyl", (x, y, 0.7 * s), (0.12 * s, 0.12 * s, 0.7 * s), M_TRUNK)
    obj_prim("ico", (x, y, 1.9 * s), (0.85 * s, 0.85 * s, 0.95 * s), M_LEAF, smooth=False, sub=1)
M_HILL = mat("hill", (0.3, 0.55, 0.25), rough=0.9)
for (x, y, s) in [(-14, 30, 9), (6, 34, 11), (20, 28, 8)]:
    obj_prim("ico", (x, y, -s * 0.45), (s * 1.6, s, s), M_HILL, sub=2)
M_FENCE = mat("fence", (0.98, 0.98, 0.96), rough=0.6)
for i in range(-8, 9):
    obj_prim("cube", (i * 0.55 + 0.4, 3.0, 0.35), (0.04, 0.04, 0.35), M_FENCE, smooth=False)
obj_prim("cube", (0.4, 3.0, 0.5), (4.6, 0.025, 0.035), M_FENCE, smooth=False)

w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
nt = w.node_tree; bg = nt.nodes["Background"]
bg.inputs[0].default_value = (0.22, 0.5, 1.0, 1); bg.inputs[1].default_value = 1.0
sunL = bpy.data.lights.new("sun", "SUN"); sunL.energy = 3.2; sunL.angle = math.radians(8); sunL.color = (1.0, 0.96, 0.88)
so = bpy.data.objects.new("sun", sunL); sc.collection.objects.link(so); so.rotation_euler = (math.radians(50), 0, math.radians(-35))
fill = bpy.data.lights.new("fill", "AREA"); fill.energy = 120; fill.size = 3; fill.color = (0.8, 0.88, 1.0)
fo = bpy.data.objects.new("fill", fill); fo.location = (2.5, -3.5, 2.5); sc.collection.objects.link(fo)
fo.rotation_euler = (Vector((0, 0, 1.0)) - fo.location).to_track_quat("-Z", "Y").to_euler()

cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.dof.use_dof = True; cam_d.dof.aperture_fstop = 2.8
SHOTS = {   # konum, bakış, lens
    "med":   ((0.5, -3.6, 1.15), (0, 0, 1.0), 40),
    "close": ((0.25, -1.35, 1.52), (0, 0, 1.5), 45),
    "low":   ((1.6, -3.2, 0.35), (0, 0, 1.15), 26),
    "side":  ((-2.0, -2.4, 1.35), (0, 0, 1.1), 40),
    "wide":  ((1.2, -6.5, 1.8), (0, 1.5, 1.2), 30),
}
def place(shot, u):
    (p, l, lens) = SHOTS[shot]
    p = Vector(p); l = Vector(l)
    d = (l - p).normalized(); p = p + d * (0.25 * u)          # yavaş yaklaşma
    p = p + Vector((0.12 * math.sin(u * 2.0), 0, 0))
    cam.location = p; cam.rotation_euler = (l - p).to_track_quat("-Z", "Y").to_euler(); cam_d.lens = lens
    cam_d.dof.focus_distance = (Vector((0, 0, 1.3)) - p).length

sc.render.film_transparent = False
sc.render.engine = "CYCLES"; sc.cycles.samples = int(os.environ.get("SAMPLES", 12)); sc.cycles.use_denoising = True
sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2; sc.cycles.device = "CPU"
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.render.resolution_x, sc.render.resolution_y = PLAN.get("res", (540, 960))
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"

done = 0
for k, seg in enumerate(PLAN["segments"]):
    n = max(1, int(math.ceil(seg["dur"] * FPS)))
    shots = seg["shots"]                       # [[shot, saniye], ...] sırayla, son çekim bölüm sonuna kadar
    frames = [0] if TEST else range(n)
    for i in frames:
        path = os.path.join(OUTDIR, f"s{k:02d}_{i:04d}.png")
        if os.path.exists(path):
            continue
        t = i / FPS
        acc = 0; cur = shots[-1][0]; t0 = 0
        for name, sd in shots:
            if t < acc + sd: cur = name; t0 = acc; break
            acc += sd
        else:
            t0 = acc - shots[-1][1]
        place(cur, (t - t0))
        set_evo(seg["evo"])
        pose = seg["pose"] if t >= seg.get("sleep", 0) else "sleep"
        f = (t * 12) % 24
        pose_clip(pose if pose != "idle" else "talk", f)
        bpy.context.view_layer.update()
        sc.render.filepath = path; bpy.ops.render.render(write_still=True)
        done += 1
    print("SEG", k, n, flush=True)
print("DONE", done)
