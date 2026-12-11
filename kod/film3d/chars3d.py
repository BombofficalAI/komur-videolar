# 3D karakterler (Blender, bpy): model + iskelet + animasyon klipleri -> şeffaf PNG kare dizileri
# Kullanım: python3 chars3d.py <karakter> <klip,klip|all> <çıktı_klasörü> [--test]
import bpy, sys, math, os, json, random
from mathutils import Vector, Euler
from bpy_extras.object_utils import world_to_camera_view

CH = sys.argv[-3]; CLIPS = sys.argv[-2]; OUT = sys.argv[-1]
TEST = os.environ.get("TEST") == "1"
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ------------------------------------------------------------------ malzemeler
def mat(name, col, rough=0.6, sss=0.0, emit=0.0, metal=0.0, bump=0.0, sheen=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = (0.9, 0.4, 0.25)
    if sheen: b.inputs["Sheen Weight"].default_value = sheen
    if emit:
        b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    if bump:
        tex = nt.nodes.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value = 180; tex.inputs["Detail"].default_value = 3
        bm = nt.nodes.new("ShaderNodeBump"); bm.inputs["Strength"].default_value = bump; bm.inputs["Distance"].default_value = 0.003
        nt.links.new(tex.outputs["Fac"], bm.inputs["Height"]); nt.links.new(bm.outputs["Normal"], b.inputs["Normal"])
    return m

SKIN = dict(light=(0.86, 0.66, 0.53), mid=(0.72, 0.5, 0.36), dark=(0.45, 0.3, 0.2), zombie=(0.42, 0.5, 0.42))
SPEC = {
    "komur": dict(black=True, top=(0.62, 0.05, 0.06), legs=(0.12, 0.22, 0.48), shoes="sneaker", hair=None),
    "nermin": dict(skin="light", top=(0.38, 0.22, 0.48), legs=(0.25, 0.22, 0.21), shoes="dark", hair=("bun", (0.75, 0.75, 0.75)), cardigan=True),
    "deniz": dict(skin="mid", top=(0.16, 0.38, 0.24), legs=(0.08, 0.08, 0.1), shoes="dark", hair=("short", (0.05, 0.04, 0.03)), lamp=True),
    "hikmet": dict(skin="light", top=(0.85, 0.35, 0.05), legs=(0.14, 0.14, 0.17), shoes="dark", hair=("bald", (0.85, 0.85, 0.85)), stache=True, stripes=True),
    "emre": dict(skin="light", top=(0.12, 0.25, 0.6), legs=(0.12, 0.22, 0.48), shoes="dark", hair=("messy", (0.28, 0.16, 0.08)), hood=True),
    "anne": dict(skin="light", top=(0.9, 0.92, 0.93), legs=(0.85, 0.87, 0.9), shoes="dark", hair=("long", (0.32, 0.18, 0.09)), glasses=True),
    "ad": dict(skin="mid", top=(0.26, 0.24, 0.22), legs=(0.12, 0.12, 0.14), shoes="dark", hair=("short", (0.45, 0.45, 0.45)), coat=True),
}
for i, c in enumerate([(0.38, 0.14, 0.12), (0.16, 0.2, 0.32), (0.3, 0.28, 0.22), (0.14, 0.26, 0.18)]):
    SPEC[f"z{i}"] = dict(skin="zombie", zombie=True, top=c, legs=[(0.12, 0.12, 0.16), (0.1, 0.18, 0.36), (0.22, 0.2, 0.16), (0.15, 0.15, 0.15)][i], shoes="dark",
                       hair=[("short", (0.1, 0.08, 0.06)), ("long", (0.22, 0.14, 0.08)), ("bald", (0, 0, 0)), ("messy", (0.3, 0.3, 0.28))][i])

def spec_for(name):
    if name.endswith("_z"):
        s = dict(SPEC[name[:-2]]); s["zombie"] = True; s["black"] = False; s["skin"] = "zombie"; s["lamp"] = False
        s["top"] = tuple(v * 0.6 for v in s["top"]); s["legs"] = tuple(v * 0.6 for v in s["legs"]); return s
    return SPEC[name]

S = spec_for(CH)
ZOMBIE = S.get("zombie", False)
M_TOP = mat("top", S["top"], rough=0.85, bump=0.6, sheen=0.4)
M_TOPD = mat("topd", tuple(v * 0.7 for v in S["top"]), rough=0.85, bump=0.6)
M_LEG = mat("leg", S["legs"], rough=0.75, bump=0.35)
M_SKIN = mat("skin", (0.03, 0.03, 0.035), rough=0.35) if S.get("black") else mat("skin", SKIN[S["skin"]], rough=0.5, sss=0.25 if not ZOMBIE else 0.1)
M_EYEW = mat("eyew", (0.95, 0.95, 0.93), rough=0.15)
M_PUP = mat("pup", (0.01, 0.01, 0.01), rough=0.1)
M_GLOW = mat("glow", (0.75, 1.0, 0.55), emit=12.0)
M_SHOE = mat("shoe", (0.93, 0.93, 0.92), rough=0.45) if S["shoes"] == "sneaker" else mat("shoe", (0.07, 0.06, 0.05), rough=0.5)
M_LACE = mat("lace", (0.05, 0.05, 0.05), rough=0.6)
M_SOLE = mat("sole", (0.85, 0.85, 0.85), rough=0.5)
M_HAIR = mat("hair", S["hair"][1], rough=0.55, bump=0.4) if S.get("hair") else None
M_MOUTH = mat("mouth", (0.12, 0.02, 0.03), rough=0.4)

# ------------------------------------------------------------------ iskelet
arm_data = bpy.data.armatures.new("rig"); rig = bpy.data.objects.new("rig", arm_data); sc.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT")
B = {}
def bone(n, h, t, parent=None):
    b = arm_data.edit_bones.new(n); b.head = h; b.tail = t; b.roll = 0
    if parent: b.parent = B[parent]; b.use_connect = False
    B[n] = b
bone("root", (0, 0, 0), (0, 0.2, 0))
bone("hips", (0, 0, 0.9), (0, 0, 1.0), "root")
bone("spine", (0, 0, 1.0), (0, 0, 1.24), "hips")
bone("head", (0, 0, 1.26), (0, 0, 1.6), "spine")
for s, d in (("L", 1), ("R", -1)):
    bone("uarm." + s, (d * 0.2, 0, 1.2), (d * 0.22, 0, 0.96), "spine")
    bone("farm." + s, (d * 0.22, 0, 0.96), (d * 0.23, 0, 0.74), "uarm." + s)
    bone("hand." + s, (d * 0.23, 0, 0.74), (d * 0.23, 0, 0.66), "farm." + s)
    bone("thigh." + s, (d * 0.09, 0, 0.9), (d * 0.1, 0, 0.48), "hips")
    bone("shin." + s, (d * 0.1, 0, 0.48), (d * 0.1, 0, 0.08), "thigh." + s)
    bone("foot." + s, (d * 0.1, 0, 0.08), (d * 0.1, -0.1, 0.03), "shin." + s)
bpy.ops.object.mode_set(mode="OBJECT")

def attach(o, bn):
    o.parent = rig; o.parent_type = "BONE"; o.parent_bone = bn
    # bone parenting kemiğin ucuna göre: dünyadaki yeri korunsun
    bpy.context.view_layer.update()
    pb = rig.pose.bones[bn]; mw = rig.matrix_world @ pb.matrix
    tail = rig.matrix_world @ pb.tail
    from mathutils import Matrix
    o.matrix_parent_inverse = (Matrix.Translation(tail) @ mw.to_3x3().to_4x4()).inverted()

def prim(kind, loc, scale, m, bn, rot=(0, 0, 0), smooth=True, **kw):
    if kind == "sphere": bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=loc, rotation=rot)
    elif kind == "cyl": bpy.ops.mesh.primitive_cylinder_add(vertices=24, location=loc, rotation=rot)
    elif kind == "cube": bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    elif kind == "torus": bpy.ops.mesh.primitive_torus_add(location=loc, rotation=rot, major_radius=kw.get("R", 0.05), minor_radius=kw.get("r", 0.006))
    o = bpy.context.object; o.scale = scale; o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    if kind == "cube" and kw.get("bevel", 0.0):
        bv = o.modifiers.new("b", "BEVEL"); bv.width = kw["bevel"]; bv.segments = 4
    attach(o, bn); return o

def limb(a, b, r, m, bn):
    a, b = Vector(a), Vector(b); mid = (a + b) / 2; d = b - a
    rot = d.to_track_quat("Z", "Y").to_euler()
    prim("cyl", mid, (r, r, d.length / 2), m, bn, rot=rot)
    prim("sphere", a, (r, r, r), m, bn); prim("sphere", b, (r, r, r), m, bn)

# gövde
prim("cube", (0, 0, 1.08), (0.17, 0.11, 0.18), M_TOP, "spine", bevel=0.08)
prim("cube", (0, 0, 0.92), (0.155, 0.1, 0.07), M_LEG, "hips", bevel=0.05)
if S.get("cardigan") or S.get("coat") or S.get("hood"):
    prim("cube", (0, -0.112, 1.07), (0.012, 0.003, 0.17), M_TOPD, "spine")
if S.get("hood"):
    prim("sphere", (0, 0.07, 1.24), (0.15, 0.09, 0.07), M_TOPD, "spine")
if S.get("coat"):
    prim("cube", (0, 0, 0.84), (0.16, 0.105, 0.1), M_TOP, "hips", bevel=0.04)
if S.get("stripes"):
    M_REF = mat("refl", (0.95, 0.95, 0.3), rough=0.3, emit=0.3)
    prim("cube", (0, -0.0, 0.98), (0.175, 0.115, 0.012), M_REF, "spine")
if ZOMBIE:
    for i in range(5):
        x = -0.13 + i * 0.065
        prim("cube", (x, 0, 0.89 - (i % 2) * 0.03), (0.03, 0.105, 0.03), M_TOP, "spine", rot=(0, 0.3 * (i % 2 - 0.5), 0))
# boyun + kafa
prim("cyl", (0, 0, 1.27), (0.045, 0.045, 0.04), M_SKIN, "spine")
HC = Vector((0, 0, 1.47)); HR = 0.21
prim("sphere", HC, (HR, HR * 0.97, HR * 1.02), M_SKIN, "head")
eyes = []
for d in (1, -1):
    ex = d * 0.075
    if ZOMBIE:
        prim("sphere", (ex, -0.185, 1.49), (0.045, 0.02, 0.05), M_PUP, "head")
        eyes.append(prim("sphere", (ex, -0.2, 1.49), (0.03, 0.012, 0.034), M_GLOW, "head"))
    else:
        big = 1.0
        prim("sphere", (ex, -0.188, 1.49), (0.048 * big, 0.022, 0.062 * big), M_EYEW, "head")
        prim("sphere", (ex + 0.004, -0.205, 1.483), (0.022, 0.01, 0.026), M_PUP, "head")
        prim("sphere", (ex + 0.012, -0.212, 1.495), (0.007, 0.004, 0.007), M_EYEW, "head")
if not S.get("black"):
    prim("sphere", (0, -0.2, 1.43), (0.018, 0.02, 0.02), M_SKIN, "head")     # burun
    prim("cube", (0, -0.198, 1.385), (0.04, 0.006, 0.006 if not ZOMBIE else 0.018), M_MOUTH, "head", bevel=0.004)
if S.get("stache"):
    prim("sphere", (0, -0.2, 1.405), (0.06, 0.02, 0.016), mat("st", (0.92, 0.92, 0.9), rough=0.7), "head")
if S.get("glasses"):
    M_G = mat("gl", (0.05, 0.05, 0.05), rough=0.3)
    for d in (1, -1): prim("torus", (d * 0.075, -0.205, 1.49), (1, 1, 1), M_G, "head", rot=(math.pi / 2, 0, 0), R=0.055, r=0.006)
if S.get("lamp"):
    prim("cube", (0, -0.17, 1.63), (0.045, 0.025, 0.025), mat("lb", (0.1, 0.1, 0.1)), "head", bevel=0.01)
    prim("sphere", (0, -0.198, 1.63), (0.02, 0.008, 0.02), mat("lg", (1, 1, 0.85), emit=8), "head")
    prim("torus", (0, 0, 1.6), (1, 1, 0.5), mat("strap", (0.1, 0.1, 0.1)), "head", R=0.205, r=0.008)
hair = S.get("hair")
if hair and M_HAIR:
    st = hair[0]
    if st in ("short", "messy", "long", "bun"):
        prim("sphere", (0, 0.05, 1.535), (HR * 1.05, HR * 1.0, HR * 0.85), M_HAIR, "head")
        prim("cube", (0, -0.06, 1.47), (0.25, 0.2, 0.13), mat("cut", (0, 0, 0)), "head")   # yer tutucu, sonra silinir
        bpy.data.objects.remove(bpy.context.object)
    if st == "messy":
        for i in range(9):
            a = i / 9 * math.pi * 2
            prim("sphere", (math.cos(a) * 0.13, math.sin(a) * 0.12 + 0.02, 1.62), (0.06, 0.06, 0.05), M_HAIR, "head")
    if st == "bun": prim("sphere", (0, 0.1, 1.68), (0.08, 0.08, 0.07), M_HAIR, "head")
    if st == "long": prim("cube", (0, 0.1, 1.33), (0.2, 0.08, 0.17), M_HAIR, "head", bevel=0.06)
    if st == "bald":
        for d in (1, -1): prim("sphere", (d * 0.19, 0.03, 1.45), (0.04, 0.07, 0.07), M_HAIR, "head")
# kollar, eller
for s, d in (("L", 1), ("R", -1)):
    limb((d * 0.2, 0, 1.2), (d * 0.22, 0, 0.96), 0.052, M_TOP, "uarm." + s)
    limb((d * 0.22, 0, 0.96), (d * 0.23, 0, 0.76), 0.046, M_TOP, "farm." + s)
    prim("sphere", (d * 0.23, 0, 0.71), (0.045, 0.04, 0.055), M_SKIN, "hand." + s)
    limb((d * 0.09, 0, 0.88), (d * 0.1, 0, 0.48), 0.07, M_LEG, "thigh." + s)
    limb((d * 0.1, 0, 0.48), (d * 0.1, 0, 0.12), 0.06, M_LEG, "shin." + s)
    prim("cube", (d * 0.1, -0.04, 0.05), (0.06, 0.12, 0.05), M_SHOE, "foot." + s, bevel=0.035)
    if S["shoes"] == "sneaker":
        prim("cube", (d * 0.1, -0.04, 0.012), (0.063, 0.124, 0.014), M_SOLE, "foot." + s, bevel=0.01)
        for k in range(3):
            prim("cube", (d * 0.1, -0.06 - k * 0.03, 0.1), (0.045, 0.006, 0.008), M_LACE, "foot." + s)
# fener (sağ el)
M_FL = mat("fl", (0.2, 0.2, 0.22), rough=0.3, metal=0.6)
fl = prim("cyl", (-0.23, -0.08, 0.71), (0.025, 0.025, 0.08), M_FL, "hand.R", rot=(math.pi / 2, 0, 0))
flg = prim("sphere", (-0.23, -0.16, 0.71), (0.024, 0.006, 0.024), mat("flg", (1, 0.97, 0.85), emit=20), "hand.R")
for o in (fl, flg): o.hide_render = True

# ------------------------------------------------------------------ pozlar
P = rig.pose.bones
for pb in P: pb.rotation_mode = "XYZ"
def setp(bn, x=0, y=0, z=0):
    if bn.split(".")[0] in ("uarm", "farm", "hand"): z = -z
    if not bn.startswith("shin"): x = -x
    P[bn].rotation_euler = Euler((math.radians(x), math.radians(y), math.radians(z)))
def clear():
    for pb in P: pb.rotation_euler = Euler((0, 0, 0)); pb.location = (0, 0, 0)
def key(f):
    for pb in P: pb.keyframe_insert("rotation_euler", frame=f); pb.keyframe_insert("location", frame=f)

NF = 24
def base(t, k=1.0):
    br = math.sin(t * 2 * math.pi) * k
    setp("spine", 1.5 * br, 0, 0); setp("head", -1 * br, 0, 1.5 * math.sin(t * math.pi * 2 + 1))
    setp("uarm.L", 0, 0, 4 + br); setp("uarm.R", 0, 0, -4 - br); setp("farm.L", -6, 0, 0); setp("farm.R", -6, 0, 0)
def pose_clip(name, f):
    t = f / NF; clear(); base(t)
    s = math.sin(t * 2 * math.pi); c = math.cos(t * 2 * math.pi)
    if name == "walk":
        for sd, ph in (("L", 0), ("R", math.pi)):
            a = math.sin(t * 2 * math.pi + ph)
            setp("thigh." + sd, -28 * a, 0, 0); setp("shin." + sd, max(0, 40 * math.sin(t * 2 * math.pi + ph + 1.3)), 0, 0)
            setp("uarm." + sd, 22 * a, 0, 4 if sd == "L" else -4); setp("farm." + sd, -18, 0, 0)
        P["hips"].location = (0, 0, 0.02 * abs(math.sin(t * 4 * math.pi)))
    elif name == "talk":
        setp("head", -4 * math.sin(t * 6 * math.pi), 0, 6 * math.sin(t * 2 * math.pi))
        setp("uarm.R", 30 + 10 * s, 0, -10); setp("farm.R", -60 - 15 * s, 0, 0)
    elif name == "scared":
        j = math.sin(t * 40 * math.pi) * 1.5
        setp("uarm.L", 25, 0, 50 + j); setp("uarm.R", 25, 0, -50 - j); setp("farm.L", -120, 0, 0); setp("farm.R", -120, 0, 0)
        setp("spine", -6, 0, 0); setp("head", 8 + j, 0, 0); setp("thigh.L", 0, 0, 3); setp("thigh.R", 0, 0, -3)
    elif name == "hands_head":
        setp("uarm.L", 10, 0, 140); setp("uarm.R", 10, 0, -140); setp("farm.L", -100, 0, 20); setp("farm.R", -100, 0, -20); setp("head", 6 + 3 * s, 0, 0)
    elif name == "flash":
        setp("uarm.R", 80 + 2 * s, 0, -8); setp("farm.R", -5, 0, 0); setp("hand.R", 0, 0, 0)
        setp("head", 0, 0, -3)
    elif name == "point":
        setp("uarm.R", 85, 0, -20); setp("farm.R", -3, 0, 0); setp("head", 0, 0, -8)
    elif name == "wave":
        setp("uarm.R", 0, 0, -150); setp("farm.R", 0, 0, -25 + 25 * math.sin(t * 6 * math.pi))
    elif name == "arms_up":
        setp("uarm.L", 0, 0, 160 + 6 * s); setp("uarm.R", 0, 0, -160 - 6 * s)
    elif name == "zombie":
        setp("spine", 12, 0, 4 * s); setp("head", 10, 6 * s, 8 * c)
        setp("uarm.L", 80 + 4 * s, 0, 6); setp("uarm.R", 75 - 4 * s, 0, -6); setp("farm.L", -10, 0, 0); setp("farm.R", -18, 0, 0)
        setp("thigh.L", 4 * s, 0, 2); setp("thigh.R", -4 * s, 0, -2)
    elif name == "zwalk":
        setp("spine", 14, 0, 6 * s); setp("head", 12, 8 * s, 10 * c)
        setp("uarm.L", 80 + 6 * s, 0, 6); setp("uarm.R", 72 - 6 * s, 0, -6); setp("farm.L", -10, 0, 0); setp("farm.R", -20, 0, 0)
        for sd, ph in (("L", 0), ("R", math.pi)):
            a = math.sin(t * 2 * math.pi + ph)
            setp("thigh." + sd, -18 * a, 0, 0); setp("shin." + sd, max(0, 25 * math.sin(t * 2 * math.pi + ph + 1.3)), 0, 0)
        P["hips"].location = (0.02 * s, 0, 0.015 * abs(math.sin(t * 4 * math.pi)))
    elif name == "sleep":
        setp("head", 20, 0, 0); setp("spine", 10, 0, 0)

# ------------------------------------------------------------------ sahne, ışık, kamera
cam_d = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (1.2, -4.2, 1.15); d = Vector((0, 0, 0.88)) - cam.location; cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
cam_d.lens = 50
def light(kind, loc, energy, col, size=1.0):
    L = bpy.data.lights.new(kind, kind); L.energy = energy; L.color = col
    if kind == "AREA": L.size = size
    o = bpy.data.objects.new(kind, L); o.location = loc; sc.collection.objects.link(o)
    o.rotation_euler = (Vector((0, 0, 1.0)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
light("AREA", (-2.2, -2.5, 3.0), 260, (1.0, 0.93, 0.85), 2.0)     # anahtar
light("AREA", (2.5, -1.5, 1.6), 90, (0.65, 0.75, 1.0), 2.0)       # dolgu (soğuk)
light("AREA", (0.5, 2.5, 2.6), 220, (0.7, 0.85, 1.0), 1.0)        # kontur
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.055, 0.07, 1)
sc.render.film_transparent = True
sc.render.engine = "CYCLES"; sc.cycles.samples = int(os.environ.get("SAMPLES", 10)); sc.cycles.use_denoising = True
sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 2
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.render.resolution_x, sc.render.resolution_y = (240, 480) if TEST else (360, 720)
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"

def proj(p):
    v = world_to_camera_view(sc, cam, p); return [round(v.x, 4), round(1 - v.y, 4)]

ALL_H = ["idle", "walk", "talk", "scared", "hands_head", "flash", "point", "wave", "arms_up"]
ALL_Z = ["zombie", "zwalk"]
clips = (ALL_Z if ZOMBIE else ALL_H) if CLIPS == "all" else CLIPS.split(",")
bpy.context.view_layer.update()
meta = dict(foot=proj(Vector((0, 0, 0))), top=proj(Vector((0, 0, 1.7))), clips={})
for cl in clips:
    os.makedirs(os.path.join(OUT, cl), exist_ok=True)
    fl.hide_render = flg.hide_render = cl != "flash"
    fr = []
    frames = range(0, NF, 2) if not TEST else [0]
    for f in frames:
        pose_clip(cl, f); bpy.context.view_layer.update()
        sc.render.filepath = os.path.join(OUT, cl, f"{f // 2:02d}.png")
        if os.environ.get("META_ONLY") != "1": bpy.ops.render.render(write_still=True)
        info = {}
        if cl == "flash": info["beam"] = proj(flg.matrix_world.translation)
        if ZOMBIE: info["eyes"] = [proj(e.matrix_world.translation) for e in eyes]
        fr.append(info)
    meta["clips"][cl] = fr
    print("CLIP", CH, cl, flush=True)
with open(os.path.join(OUT, "meta.json"), "w") as fh:
    json.dump(meta, fh); fh.flush(); os.fsync(fh.fileno())
