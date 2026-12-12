# Zombi Salgını 3D mekân plakaları. Kullanım: python3 plates.py <mekan> <cikti_klasoru>
# Her mekân için birkaç kamera açısı render eder (Cycles) ve karakter yer noktalarını JSON'a yazar.
import bpy, sys, math, random, json, os, time
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

LOC = sys.argv[-2]; OUT = sys.argv[-1]
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
random.seed(hash(LOC) % 1000)
_M = {}

def mat(col, emit=0.0, rough=0.8, metal=0.0, name=None):
    key = (tuple(round(c, 3) for c in col), emit, rough, metal)
    if key in _M: return _M[key]
    m = bpy.data.materials.new(name or "m"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    _M[key] = m
    return m

def box(loc, size, col, emit=0.0, rough=0.8, rot=(0, 0, 0), bevel=0.04, metal=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=[math.radians(r) for r in rot])
    o = bpy.context.object; o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    o.data.materials.append(mat(col, emit, rough, metal))
    if bevel:
        b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 2
    return o

def cyl(loc, r, h, col, emit=0.0, rot=(0, 0, 0), verts=16, rough=0.7):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=loc, rotation=[math.radians(a) for a in rot])
    o = bpy.context.object; o.data.materials.append(mat(col, emit, rough)); bpy.ops.object.shade_smooth()
    return o

def sphere(loc, r, col, emit=0.0):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=16, ring_count=10)
    o = bpy.context.object; o.data.materials.append(mat(col, emit)); bpy.ops.object.shade_smooth(); return o

def light(kind, loc, energy, col=(1, 1, 1), size=1.0, rot=(0, 0, 0), spot=1.2):
    bpy.ops.object.light_add(type=kind, location=loc, rotation=[math.radians(a) for a in rot])
    L = bpy.context.object; L.data.energy = energy; L.data.color = col
    if kind == "AREA": L.data.size = size
    if kind == "SPOT": L.data.spot_size = spot; L.data.spot_blend = 0.7
    if kind in ("POINT", "SPOT"): L.data.shadow_soft_size = size * 0.2
    return L

def world(col, strength=1.0):
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = strength

def sun(rot, energy, col):
    bpy.ops.object.light_add(type="SUN", rotation=[math.radians(a) for a in rot])
    s = bpy.context.object; s.data.energy = energy; s.data.color = col; s.data.angle = math.radians(3); return s

def car(x, y, rot, col):
    o = box((x, y, 0.75), (4.3, 1.9, 0.8), col, rough=0.35, rot=(0, 0, rot), bevel=0.12, metal=0.3)
    box((x, y, 1.4), (2.3, 1.7, 0.6), (0.05, 0.06, 0.08), rough=0.1, rot=(0, 0, rot), bevel=0.1)
    for dx in (-1.35, 1.35):
        for dy in (-0.9, 0.9):
            a = math.radians(rot); cx = x + dx * math.cos(a) - dy * math.sin(a); cy = y + dx * math.sin(a) + dy * math.cos(a)
            cyl((cx, cy, 0.38), 0.38, 0.3, (0.02, 0.02, 0.02), rot=(90, 0, rot))
    return o

def building_row(side, x0, x1, ybase, cols, win_p=0.2, depth=10, hmin=8, hmax=24, lit=True):
    x = x0
    while x < x1:
        w = random.uniform(6, 11); h = random.uniform(hmin, hmax)
        box((x + w / 2, side * (ybase + depth / 2), h / 2), (w - 0.3, depth, h), random.choice(cols), bevel=0.08)
        box((x + w / 2, side * (ybase - 0.05), h + 0.25), (w - 0.1, 0.4, 0.5), (0.15, 0.15, 0.16))
        for fy in range(2, int(h) - 1, 3):
            for fx in range(int(w // 2.4)):
                wx = x + 1.2 + fx * 2.4
                if wx > x + w - 0.8: continue
                on = lit and random.random() < win_p
                box((wx, side * (ybase - 0.06), fy), (1.1, 0.12, 1.5), (1.0, 0.62, 0.28) if on else (0.03, 0.04, 0.05), emit=3.5 if on else 0, rough=0.2, bevel=0)
        x += w

def street(lit_lamps=True, cars=True):
    box((0, 0, -0.05), (240, 10, 0.1), (0.05, 0.055, 0.06), rough=0.3, bevel=0)
    for i in range(-110, 120, 6):
        box((i, 0, 0.005), (2.5, 0.15, 0.01), (0.6, 0.6, 0.55), rough=0.5, bevel=0)
    for s in (-1, 1):
        box((0, s * 6.5, 0.1), (240, 3, 0.2), (0.22, 0.22, 0.23), bevel=0.02)
        for lx in range(-100, 110, 18):
            box((lx, s * 5.3, 2.6), (0.14, 0.14, 5.2), (0.08, 0.08, 0.08), bevel=0)
            box((lx, s * 4.9, 5.2), (0.7, 0.9, 0.16), (1, 0.75, 0.45), emit=20 if lit_lamps else 0)
            if lit_lamps: light("SPOT", (lx, s * 4.9, 5.05), 1300, (1, 0.72, 0.42), spot=1.7)
    if cars:
        car(6, -2.3, 4, (0.42, 0.05, 0.04)); car(-14, 2.4, 172, (0.12, 0.2, 0.32)); car(22, -1.6, -18, (0.75, 0.72, 0.65))
        car(-30, -2.2, 8, (0.15, 0.15, 0.15)); car(38, 2.0, 160, (0.35, 0.3, 0.1))
    for i in range(14):
        box((random.uniform(-40, 40), random.uniform(-4, 4), 0.04), (random.uniform(0.2, 0.6), random.uniform(0.2, 0.5), 0.05),
            (0.6, 0.58, 0.5), rot=(0, 0, random.uniform(0, 90)), bevel=0)

# ---------------------------------------------------------------- mekânlar
COLS_CITY = [(0.36, 0.33, 0.3), (0.22, 0.27, 0.31), (0.4, 0.29, 0.24), (0.27, 0.3, 0.27), (0.45, 0.42, 0.38)]

def build_sokak(day=False):
    building_row(-1, -110, 110, 8, COLS_CITY, win_p=0.05 if day else 0.16)
    building_row(1, -110, 110, 8, COLS_CITY, win_p=0.05 if day else 0.16)
    building_row(1, -110, 110, 30, COLS_CITY, hmin=20, hmax=45, win_p=0.0 if day else 0.1)
    street(lit_lamps=not day)
    # devrilmiş çöp kutuları, bariyer
    cyl((3, 5.4, 0.5), 0.35, 1.0, (0.15, 0.25, 0.15)); cyl((4, 5.0, 0.25), 0.35, 1.0, (0.15, 0.25, 0.15), rot=(90, 0, 30))
    box((12, 0, 0.5), (0.2, 6, 1.0), (0.85, 0.75, 0.1), bevel=0.02); box((12, 0, 0.9), (0.22, 6, 0.2), (0.9, 0.2, 0.1), bevel=0)
    if day:
        world((0.42, 0.47, 0.52), 1.0); sun((55, 0, 40), 1.2, (0.85, 0.88, 0.95))
    else:
        world((0.008, 0.012, 0.025), 1.0); sun((60, 0, 30), 0.35, (0.5, 0.62, 1.0))
    S = dict(L=(-6, -1.5), C=(-3, 0.2), R=(-1, 2.0), far=(14, 0.5), far2=(24, -1.5), walk=(-2, 5.5))
    return dict(
        genis=dict(cam=((-22, 3.5, 3.0), (10, -0.5, 1.8), 26), spots=S),
        alcak=dict(cam=((-12, -1.0, 0.7), (6, 1.0, 1.6), 22), spots=S),
        ara=dict(cam=((-8, -4.6, 1.7), (12, 1.5, 2.0), 30), spots=S),
    )

def build_daire(night=True):
    # oda 9x7, kamera güneyden kuzeye
    box((0, 0, -0.05), (9, 7, 0.1), (0.36, 0.24, 0.15), rough=0.6, bevel=0)                  # parke
    box((0, 3.55, 1.5), (9, 0.1, 3), (0.5, 0.47, 0.42), bevel=0)                                # arka duvar
    box((-4.55, 0, 1.5), (0.1, 7, 3), (0.46, 0.44, 0.4), bevel=0)                               # sol
    box((4.55, 0, 1.5), (0.1, 7, 3), (0.46, 0.44, 0.4), bevel=0)                                # sağ
    box((0, 0, 3.05), (9, 7, 0.1), (0.4, 0.38, 0.35), bevel=0)                                  # tavan
    # pencere (arka duvar) + şehir
    box((-1.2, 3.5, 1.7), (2.6, 0.14, 1.6), (0.02, 0.03, 0.05), rough=0.05, bevel=0)
    for k in (-0.7, 0.0, 0.7):
        pass
    box((-1.2, 3.42, 1.7), (2.7, 0.06, 0.08), (0.9, 0.9, 0.88), bevel=0); box((-1.2, 3.42, 1.7), (0.08, 0.06, 1.7), (0.9, 0.9, 0.88), bevel=0)
    for i in range(16):
        h = random.uniform(4, 16); x = random.uniform(-10, 8)
        box((x, random.uniform(14, 30), h / 2 - 3), (random.uniform(2, 4), 3, h), (0.05, 0.06, 0.09), bevel=0)
        for j in range(3):
            if random.random() < 0.5:
                box((x + random.uniform(-1, 1), 12.4, random.uniform(-2, h - 4)), (0.4, 0.05, 0.5), (1, 0.6, 0.3), emit=6, bevel=0)
    # kapı (sağ duvar)
    box((4.48, -1.6, 1.05), (0.06, 1.0, 2.1), (0.32, 0.2, 0.12), bevel=0.02)
    sphere((4.42, -1.95, 1.0), 0.05, (0.8, 0.7, 0.3))
    # koltuk
    box((-1.0, 1.9, 0.25), (3.0, 1.0, 0.5), (0.25, 0.32, 0.45), bevel=0.12); box((-1.0, 2.35, 0.7), (3.0, 0.3, 0.9), (0.25, 0.32, 0.45), bevel=0.12)
    box((-2.6, 1.9, 0.45), (0.3, 1.0, 0.6), (0.25, 0.32, 0.45), bevel=0.1); box((0.6, 1.9, 0.45), (0.3, 1.0, 0.6), (0.25, 0.32, 0.45), bevel=0.1)
    box((-1.0, 0.6, 0.22), (1.4, 0.7, 0.06), (0.3, 0.2, 0.12), bevel=0.02)
    for dx in (-0.6, 0.6):
        for dy in (-0.3, 0.3): box((-1.0 + dx, 0.6 + dy, 0.1), (0.05, 0.05, 0.2), (0.2, 0.13, 0.08), bevel=0)
    # tv dolabı (sol)
    box((-4.2, -0.3, 0.3), (0.5, 2.2, 0.6), (0.2, 0.15, 0.1)); box((-4.4, -0.3, 1.2), (0.08, 1.8, 1.0), (0.01, 0.01, 0.012), rough=0.1)
    # mutfak tezgâhı (sağ arka)
    box((3.4, 2.9, 0.45), (2.0, 1.0, 0.9), (0.7, 0.68, 0.62)); box((3.4, 2.9, 0.92), (2.1, 1.05, 0.05), (0.2, 0.2, 0.22))
    box((4.0, 2.2, 0.95), (0.9, 0.8, 1.9), (0.82, 0.82, 0.8))
    # raf, kitaplar, halı
    box((2.2, 3.4, 1.8), (1.6, 0.3, 0.05), (0.3, 0.2, 0.12))
    for i in range(7): box((1.6 + i * 0.17, 3.4, 1.95), (0.12, 0.22, random.uniform(0.2, 0.3)), random.choice([(0.6, 0.1, 0.1), (0.1, 0.3, 0.5), (0.7, 0.6, 0.2)]), bevel=0)
    box((-1.0, 0.8, 0.01), (3.5, 2.4, 0.02), (0.45, 0.1, 0.08), bevel=0)
    # ışık
    cyl((-3.3, 2.8, 0.8), 0.04, 1.6, (0.1, 0.1, 0.1)); cyl((-3.3, 2.8, 1.65), 0.25, 0.35, (1, 0.8, 0.5), emit=6 if night else 0)
    if night:
        light("POINT", (-3.3, 2.8, 1.6), 160, (1, 0.7, 0.4), size=0.3); light("POINT", (3.0, -1.2, 2.6), 25, (1, 0.75, 0.5), size=0.5)
        light("AREA", (-1.2, 3.3, 1.7), 70, (0.45, 0.6, 1.0), size=2.0, rot=(90, 0, 0))
        world((0.005, 0.008, 0.02), 1.0)
    else:
        light("AREA", (-1.2, 3.3, 1.7), 220, (0.85, 0.9, 1.0), size=2.5, rot=(90, 0, 0)); light("POINT", (0, 0, 2.8), 120, (0.9, 0.9, 1.0), size=1)
        world((0.3, 0.33, 0.38), 0.6)
    S = dict(L=(-2.5, -0.5), C=(-0.6, -0.8), R=(1.6, -0.6), door=(3.7, -1.6), window=(-1.2, 2.9), sofa=(-1.0, 1.4))
    return dict(
        genis=dict(cam=((2.8, -3.3, 1.7), (-1.5, 1.8, 0.9), 20), spots=S),
        kapi=dict(cam=((-1.5, -2.6, 1.5), (4.4, -1.4, 1.1), 24), spots=S),
        pencere=dict(cam=((0.8, -2.9, 1.2), (-1.2, 3.5, 1.6), 24), spots=S),
    )

def build_koridor():
    L = 22
    box((0, L / 2, -0.05), (3, L, 0.1), (0.3, 0.29, 0.27), rough=0.5, bevel=0)
    box((0, L / 2, 2.85), (3, L, 0.1), (0.5, 0.5, 0.48), bevel=0)
    for s in (-1, 1):
        box((s * 1.55, L / 2, 1.4), (0.1, L, 2.8), (0.42, 0.45, 0.4), bevel=0)
        box((s * 1.5, L / 2, 0.45), (0.04, L, 0.9), (0.25, 0.3, 0.28), bevel=0)
        for i, y in enumerate(range(3, L - 2, 5)):
            box((s * 1.48, y, 1.05), (0.06, 1.0, 2.1), [(0.32, 0.2, 0.12), (0.2, 0.22, 0.25), (0.4, 0.12, 0.1)][(i + (s > 0)) % 3], bevel=0.02)
            box((s * 1.45, y, 2.3), (0.02, 0.3, 0.12), (0.8, 0.75, 0.6), bevel=0)
    for k, y in enumerate(range(2, L, 5)):
        on = k != 2
        box((0, y, 2.78), (0.25, 1.3, 0.05), (0.85, 0.95, 1.0), emit=8 if on else 0.2, bevel=0)
        if on: light("AREA", (0, y, 2.7), 35, (0.8, 0.9, 1.0), size=0.8, rot=(0, 0, 0))
    for i in range(10):   # merdiven sonda yukarı
        box((0, L + 0.15 + i * 0.3, 0.09 + i * 0.18), (3, 0.3, 0.18), (0.35, 0.34, 0.32), bevel=0.01)
    box((0, L + 4, 1.4), (3.2, 0.1, 6), (0.2, 0.22, 0.2), bevel=0)
    box((1.2, L - 0.5, 2.4), (0.4, 0.05, 0.15), (0.1, 0.9, 0.2), emit=5, bevel=0)  # çıkış tabelası
    world((0.0, 0.0, 0.0), 0.0)
    S = dict(C=(0, 3.0), L=(-0.6, 4.5), R=(0.6, 4.0), mid=(0, 9), far=(0, 15), stair=(0, 20))
    return dict(
        uzun=dict(cam=((0.3, -1.6, 1.55), (0, 12, 1.3), 24), spots=S),
        kapi=dict(cam=((0.9, 1.6, 1.3), (-1.4, 3.6, 1.1), 22), spots=S),
    )

def build_cati(dusk=True):
    box((0, 0, -0.05), (30, 18, 0.1), (0.32, 0.3, 0.28), rough=0.9, bevel=0)
    for s in (-1, 1):
        box((0, s * 9, 0.5), (30, 0.3, 1.0), (0.4, 0.38, 0.35), bevel=0.02)
    box((15, 0, 0.5), (0.3, 18, 1.0), (0.4, 0.38, 0.35), bevel=0.02)
    for (x, y) in ((-6, 4), (-2, 5)):
        cyl((x, y, 1.6), 1.0, 2.2, (0.55, 0.55, 0.58), verts=20); cyl((x, y, 2.8), 1.05, 0.15, (0.45, 0.45, 0.48), verts=20)
        for dx in (-0.6, 0.6): box((x + dx, y, 0.3), (0.12, 0.12, 0.6), (0.2, 0.2, 0.2), bevel=0)
    for i in range(6):
        x = random.uniform(-12, 10); box((x, random.uniform(-7, 7), 1.5), (0.05, 0.05, 3), (0.2, 0.2, 0.2), bevel=0)
        box((x, 0, 2.8), (0.8, 0.05, 0.05), (0.2, 0.2, 0.2), bevel=0)
    box((8, -5, 1.2), (2.2, 2.2, 2.4), (0.45, 0.43, 0.4)); box((7.0, -5, 1.0), (0.05, 0.9, 2.0), (0.25, 0.18, 0.12), bevel=0)
    for i in range(8): box((random.uniform(-12, 12), random.uniform(-8, 8), 0.25), (0.6, 0.6, 0.5), (0.3, 0.3, 0.3))
    # komşu çatılar ve uzak şehir
    for k in range(40):
        x = random.uniform(-80, 90); y = random.uniform(25, 160) * random.choice((1, 1, -1)); h = random.uniform(-6, 30)
        box((x, y, h / 2 - 8), (random.uniform(8, 18), random.uniform(8, 18), h + 16), random.choice(COLS_CITY), bevel=0.1)
    box((25, 0, -6), (18, 16, 12), (0.33, 0.3, 0.28), bevel=0.05); box((25, 0, 0.0), (18, 16, 0.1), (0.3, 0.29, 0.27), bevel=0)
    if dusk:
        world((0.12, 0.09, 0.13), 1.0); sun((84, 0, 70), 2.0, (1.0, 0.45, 0.25))
    else:
        world((0.4, 0.43, 0.47), 1.0); sun((40, 0, 30), 0.8, (0.9, 0.92, 0.95))
    S = dict(L=(-4, -2.5), C=(-1.5, -1.5), R=(1.5, -2.5), edge=(13.5, 0.0), far=(25, 0.5))
    return dict(
        genis=dict(cam=((-13, -7, 2.0), (6, 0, 1.4), 22), spots=S),
        kenar=dict(cam=((4, -2.5, 1.7), (25, 1, 0.6), 26), spots=S),
    )

def build_market():
    box((0, 10, -0.05), (16, 30, 0.1), (0.62, 0.62, 0.6), rough=0.25, bevel=0)
    box((0, 10, 4.05), (16, 30, 0.1), (0.35, 0.36, 0.38), bevel=0)
    for s in (-1, 1): box((s * 8, 10, 2), (0.1, 30, 4), (0.55, 0.57, 0.55), bevel=0)
    pal = [(0.8, 0.2, 0.15), (0.95, 0.75, 0.1), (0.15, 0.45, 0.8), (0.2, 0.6, 0.25), (0.9, 0.5, 0.15), (0.9, 0.9, 0.85)]
    for ax in (-5, -1.5, 2, 5.5):
        box((ax, 12, 0.9), (1.0, 16, 1.8), (0.75, 0.75, 0.75), metal=0.4, bevel=0.02)
        for lvl in (0.4, 0.9, 1.4):
            box((ax, 12, lvl - 0.05), (1.15, 16, 0.03), (0.6, 0.6, 0.62), metal=0.5, bevel=0)
            for p in range(46):
                if random.random() < 0.78:
                    for side in (-1, 1):
                        if random.random() < 0.85:
                            box((ax + side * 0.42, 4.5 + p * 0.33, lvl + 0.12), (0.22, 0.25, random.uniform(0.18, 0.3)), random.choice(pal), bevel=0.01)
    for i in range(10):   # yere düşmüş ürünler
        box((random.uniform(-6, 6), random.uniform(2, 18), 0.08), (0.25, 0.22, 0.16), random.choice(pal), rot=(0, 0, random.uniform(0, 90)), bevel=0.01)
    box((-3, 1.0, 0.5), (2.2, 0.9, 1.0), (0.3, 0.3, 0.32)); box((3, 1.0, 0.5), (2.2, 0.9, 1.0), (0.3, 0.3, 0.32))
    box((4.5, 0.4, 0.5), (0.8, 0.5, 0.9), (0.6, 0.6, 0.62), metal=0.5)  # devrik araba yerine sepet
    for k, y in enumerate(range(2, 26, 4)):
        on = k in (0, 2, 3)
        for x in (-3.3, 3.7):
            box((x, y, 3.95), (0.3, 1.8, 0.06), (0.9, 0.95, 1.0), emit=10 if on else 0.3, bevel=0)
        if on: light("AREA", (0, y, 3.85), 120, (0.85, 0.92, 1.0), size=2.0)
    world((0, 0, 0), 0)
    S = dict(C=(0.2, 2.6), L=(-0.4, 4.0), R=(0.6, 3.6), aisle=(0.2, 8), far=(0.2, 15), kasa=(-3, 0.0))
    return dict(
        koridor=dict(cam=((0.25, -0.6, 1.55), (0.2, 14, 1.0), 22), spots=S),
        kasa=dict(cam=((6.0, -3.0, 2.2), (-2.0, 3.0, 0.6), 22), spots=S),
    )

def build_metro():
    L = 70
    box((0, L / 2, -0.05), (12, L, 0.1), (0.12, 0.11, 0.1), rough=0.9, bevel=0)
    box((-3.5, L / 2, 0.55), (5, L, 1.1), (0.45, 0.43, 0.4), bevel=0.02)   # peron
    box((-1.05, L / 2, 1.11), (0.25, L, 0.02), (0.85, 0.7, 0.1), bevel=0)
    for x in (0.9, 2.3):
        box((x, L / 2, 0.08), (0.1, L, 0.12), (0.45, 0.43, 0.42), metal=0.8, rough=0.3, bevel=0)
    for y in range(0, L, 1): box((1.6, y, 0.03), (2.2, 0.25, 0.06), (0.18, 0.14, 0.1), bevel=0)
    # tünel kemeri: iki duvar + tavan
    box((-6, L / 2, 2.5), (0.2, L, 5), (0.28, 0.3, 0.3), bevel=0); box((4.2, L / 2, 2.5), (0.2, L, 5), (0.24, 0.25, 0.26), bevel=0)
    box((-1, L / 2, 5), (10.5, L, 0.2), (0.2, 0.2, 0.21), bevel=0)
    for y in range(4, L, 9):
        box((-5.8, y, 2.6), (0.1, 3, 1.4), (0.75, 0.75, 0.72), bevel=0)   # afiş/fayans paneli
        box((4.05, y + 4, 2.2), (0.1, 0.25, 0.15), (1.0, 0.1, 0.05), emit=12, bevel=0)
        light("POINT", (3.8, y + 4, 2.2), 25, (1.0, 0.15, 0.08), size=0.2)
    box((-3.5, 8, 4.7), (0.3, 3, 0.08), (0.9, 0.95, 1), emit=6, bevel=0); light("AREA", (-3.5, 8, 4.6), 60, (0.8, 0.9, 1.0), size=1.5)
    world((0, 0, 0), 0)
    S = dict(C=(1.6, 4.5), L=(1.0, 6), R=(2.4, 5.5), far=(1.6, 18), far2=(1.6, 30), peron=(-3.0, 6.0))
    return dict(
        tunel=dict(cam=((1.6, -0.5, 1.4), (1.6, 30, 1.2), 24), spots=S),
        peron=dict(cam=((-5.2, 1.0, 2.6), (1.0, 12, 0.8), 22), spots=S),
    )

def build_atolye(power=True):
    box((0, 0, -0.05), (12, 10, 0.1), (0.3, 0.3, 0.29), rough=0.7, bevel=0)
    box((0, 5, 2), (12, 0.1, 4), (0.4, 0.38, 0.34), bevel=0); box((-6, 0, 2), (0.1, 10, 4), (0.38, 0.36, 0.33), bevel=0)
    box((6, 0, 2), (0.1, 10, 4), (0.38, 0.36, 0.33), bevel=0); box((0, 0, 4), (12, 10, 0.1), (0.2, 0.2, 0.2), bevel=0)
    for z in range(0, 30): box((5.94, 0, 0.1 + z * 0.12), (0.03, 4.5, 0.1), (0.5, 0.52, 0.55), metal=0.6, bevel=0)   # kepenk
    box((-3, 4.4, 0.45), (4, 1.0, 0.9), (0.4, 0.28, 0.18)); box((-3, 4.85, 1.9), (4, 0.05, 1.6), (0.25, 0.2, 0.15), bevel=0)
    for i in range(12): box((-4.6 + i * 0.3, 4.8, random.uniform(1.4, 2.4)), (0.05, 0.05, random.uniform(0.2, 0.5)), (0.6, 0.6, 0.62), metal=0.7, bevel=0)
    # jeneratör
    box((2.5, 3.2, 0.45), (1.6, 1.0, 0.8), (0.85, 0.55, 0.1), bevel=0.05); box((2.5, 3.2, 0.95), (1.4, 0.9, 0.2), (0.15, 0.15, 0.15))
    cyl((3.4, 3.2, 0.5), 0.25, 0.3, (0.2, 0.2, 0.2), rot=(0, 90, 0))
    for i in range(5): box((random.uniform(-5, 5), random.uniform(-3, 3), 0.3), (0.5, 0.5, 0.6), (0.5, 0.15, 0.1))   # bidonlar
    cyl((2.5, 1.0, 0.02), 0.03, 6, (0.05, 0.05, 0.05), rot=(90, 0, 60))
    for x in (-2.5, 1.5):
        cyl((x, 0.5, 3.4), 0.01, 1.2, (0.1, 0.1, 0.1)); sphere((x, 0.5, 2.8), 0.12, (1, 0.8, 0.5), emit=25 if power else 0)
        if power: light("POINT", (x, 0.5, 2.7), 140, (1, 0.72, 0.42), size=0.25)
    if not power: light("SPOT", (-5, -4, 3), 30, (0.4, 0.5, 1.0), rot=(60, 0, -50))
    world((0, 0, 0), 0)
    S = dict(C=(0, 1.0), L=(-2.2, 1.6), R=(1.5, 0.6), gen=(2.5, 2.2), door=(5.2, 0.0))
    return dict(
        genis=dict(cam=((-4.5, -4.2, 1.8), (2.0, 3.0, 1.0), 20), spots=S),
        jenerator=dict(cam=((-1.6, -2.4, 1.5), (3.0, 3.2, 0.7), 24), spots=S),
    )

def build_stadyum():
    box((0, 0, -0.05), (110, 70, 0.1), (0.1, 0.3, 0.1), rough=0.9, bevel=0)
    for i in range(-50, 55, 10): box((i, 0, 0.0), (5, 70, 0.012), (0.12, 0.36, 0.12), bevel=0)
    box((0, 0, 0.01), (0.2, 68, 0.02), (0.9, 0.9, 0.9), bevel=0)
    for side in (-1, 1):
        for r in range(12):
            box((0, side * (40 + r * 1.2), 0.5 + r * 0.8), (120, 1.2, 1.0), (0.3, 0.32, 0.36), bevel=0)
            for k in range(-55, 56, 2):
                if random.random() < 0.7: box((k, side * (39.6 + r * 1.2), 1.1 + r * 0.8), (0.5, 0.4, 0.25), random.choice([(0.6, 0.1, 0.1), (0.1, 0.2, 0.5)]), bevel=0)
    for (x, y) in ((-48, -32), (48, -32), (-48, 32), (48, 32)):
        box((x, y, 15), (0.8, 0.8, 30), (0.3, 0.3, 0.3), bevel=0)
        box((x, y, 30.5), (5, 1, 3), (0.95, 0.97, 1.0), emit=14, bevel=0)
    light("SPOT", (-48, -32, 30), 60000, (0.95, 0.97, 1.0), rot=(55, 0, -55), spot=1.2)
    light("SPOT", (48, 32, 30), 30000, (0.95, 0.97, 1.0), rot=(55, 0, 125), spot=1.2)
    box((-55, 0, 1.6), (0.2, 7.3, 0.12), (0.9, 0.9, 0.9), bevel=0)
    for y in (-3.6, 3.6): box((-55, y, 1.2), (0.12, 0.12, 2.4), (0.9, 0.9, 0.9), bevel=0)
    sun((50, 0, -40), 0.9, (0.85, 0.9, 1.0))
    world((0.01, 0.014, 0.03), 1.0)
    S = dict(C=(-30, 0), L=(-32, -3), R=(-28, 2.5), far=(-5, 0), far2=(10, 5), tunnel=(-40, -30))
    return dict(
        saha=dict(cam=((-42, -6, 1.8), (0, 4, 2.0), 22), spots=S),
        tribun=dict(cam=((-10, -50, 14), (-25, 0, 0), 24), spots=S),
    )

def build_hastane():
    L = 26
    box((0, L / 2, -0.05), (4, L, 0.1), (0.75, 0.77, 0.75), rough=0.2, bevel=0)
    box((0, L / 2, 2.95), (4, L, 0.1), (0.8, 0.8, 0.8), bevel=0)
    for s in (-1, 1):
        box((s * 2.05, L / 2, 1.5), (0.1, L, 3), (0.72, 0.8, 0.78), bevel=0)
        box((s * 2.0, L / 2, 0.9), (0.06, L, 0.06), (0.35, 0.55, 0.6), bevel=0)
        for y in range(4, L, 6): box((s * 1.98, y, 1.1), (0.06, 1.4, 2.2), (0.55, 0.65, 0.68), bevel=0.02)
    box((-1.4, 6, 0.55), (1.1, 2.6, 1.1), (0.85, 0.85, 0.82))   # hemşire masası
    box((-1.4, 6, 1.12), (1.2, 2.7, 0.05), (0.4, 0.6, 0.65))
    box((-1.3, 5.6, 1.35), (0.05, 0.45, 0.32), (0.05, 0.07, 0.1)); box((-1.28, 5.6, 1.35), (0.02, 0.4, 0.27), (0.4, 0.8, 0.7), emit=2, bevel=0)
    box((1.2, 10, 0.5), (0.9, 2.0, 0.5), (0.9, 0.9, 0.9)); box((1.2, 10, 0.15), (0.8, 1.9, 0.3), (0.4, 0.4, 0.42), metal=0.6)   # sedye
    box((0.6, 16, 0.5), (0.5, 0.5, 1.0), (0.6, 0.6, 0.62), metal=0.6, rot=(0, 0, 20))
    for k, y in enumerate(range(2, L, 4)):
        on = k % 3 != 1
        box((0, y, 2.88), (0.6, 1.2, 0.04), (0.9, 1.0, 0.95), emit=7 if on else 0.2, bevel=0)
        if on: light("AREA", (0, y, 2.8), 40, (0.75, 0.95, 0.9), size=0.9)
    box((0, L - 0.6, 2.5), (1.0, 0.05, 0.3), (0.1, 0.9, 0.3), emit=5, bevel=0)
    world((0, 0, 0), 0)
    S = dict(C=(0.2, 3.0), L=(-0.6, 4.0), R=(0.8, 4.2), masa=(-0.4, 6.2), far=(0.2, 14), far2=(0.0, 20))
    return dict(
        koridor=dict(cam=((0.6, -1.4, 1.6), (0, 14, 1.2), 22), spots=S),
        masa=dict(cam=((1.6, 2.6, 1.4), (-1.6, 6.4, 1.1), 22), spots=S),
    )

def build_liman(dawn=True):
    box((0, -40, -0.6), (400, 300, 0.1), (0.03, 0.08, 0.12), rough=0.05, bevel=0)   # deniz
    box((0, 8, 0.0), (60, 16, 1.0), (0.4, 0.38, 0.35), bevel=0.02)                     # rıhtım
    box((-2, -6, 0.05), (3, 14, 0.15), (0.4, 0.28, 0.17), bevel=0.01)                  # iskele
    for y in range(-12, 1, 3):
        for x in (-3.3, -0.7): cyl((x, y, -0.3), 0.12, 1.0, (0.25, 0.18, 0.12))
    # gemi
    box((7, -14, 0.6), (22, 6, 2.6), (0.75, 0.75, 0.75), bevel=0.3); box((7, -14, -0.4), (22.2, 6.1, 0.6), (0.6, 0.08, 0.06), bevel=0.2)
    box((10, -14, 3.0), (8, 4.5, 2.4), (0.9, 0.9, 0.88)); box((10.5, -14, 4.8), (3, 3, 1.4), (0.85, 0.85, 0.82))
    for i in range(6): box((7 + i * 1.3, -11.7, 3.0), (0.8, 0.06, 0.6), (1, 0.8, 0.5), emit=3, bevel=0)
    cyl((13, -14, 6.5), 0.5, 2.0, (0.6, 0.1, 0.08))
    for x in (-20, -12, 18, 26):   # vinç, konteyner
        box((x, 10, 1.8), (6, 2.5, 2.6), random.choice([(0.6, 0.2, 0.1), (0.1, 0.3, 0.5), (0.2, 0.45, 0.25)]))
    box((-26, 6, 10), (1, 1, 20), (0.8, 0.5, 0.1), bevel=0); box((-22, 6, 19.5), (10, 1, 1), (0.8, 0.5, 0.1), bevel=0)
    for k in range(25):
        x = random.uniform(-120, 120); y = random.uniform(30, 120); h = random.uniform(5, 40)
        box((x, y, h / 2), (random.uniform(6, 14), 8, h), (0.15, 0.15, 0.2), bevel=0.1)
    if dawn:
        world((0.55, 0.35, 0.3), 1.0); sun((86, 0, 160), 3.0, (1.0, 0.55, 0.3))
    else:
        world((0.01, 0.012, 0.025), 1.0); sun((60, 0, 30), 0.3, (0.5, 0.6, 1.0))
    S = dict(C=(-2, -1), L=(-2.7, 1.5), R=(-1.0, 2.5), pier=(-2, -8), quay=(-8, 3), boat=(4, -11))
    return dict(
        iskele=dict(cam=((-4.5, 12, 1.9), (-1, -10, 1.0), 22), spots=S),
        gemi=dict(cam=((-9, 4, 2.2), (8, -12, 2.0), 24), spots=S),
    )

BUILD = dict(sokak=lambda: build_sokak(False), sokakgun=lambda: build_sokak(True), daire=lambda: build_daire(True),
             dairegun=lambda: build_daire(False), koridor=build_koridor, cati=lambda: build_cati(True), catigun=lambda: build_cati(False),
             market=build_market, metro=build_metro, atolye=lambda: build_atolye(True), atolyekaranlik=lambda: build_atolye(False),
             stadyum=build_stadyum, hastane=build_hastane, liman=lambda: build_liman(True), limangece=lambda: build_liman(False))

def depth_material():
    m = bpy.data.materials.new("depth"); m.use_nodes = True; nt = m.node_tree
    for nd in list(nt.nodes): nt.nodes.remove(nd)
    cd = nt.nodes.new("ShaderNodeCameraData"); a = nt.nodes.new("ShaderNodeMath"); a.operation = "ADD"; a.inputs[1].default_value = 8.0
    d = nt.nodes.new("ShaderNodeMath"); d.operation = "DIVIDE"; d.inputs[0].default_value = 8.0
    em = nt.nodes.new("ShaderNodeEmission"); out = nt.nodes.new("ShaderNodeOutputMaterial")
    zout = cd.outputs.get("View Z Depth") or cd.outputs[1]
    nt.links.new(zout, a.inputs[0]); nt.links.new(a.outputs[0], d.inputs[1]); nt.links.new(d.outputs[0], em.inputs["Color"])
    em.inputs["Strength"].default_value = 1.0; nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m

def render_depth(path):
    vl = sc.view_layers[0]; old_w = sc.world; old_s = sc.cycles.samples; old_d = sc.cycles.use_denoising
    old_vt, old_look = sc.view_settings.view_transform, sc.view_settings.look
    bw = bpy.data.worlds.new("blk"); bw.use_nodes = True; bw.node_tree.nodes["Background"].inputs[1].default_value = 0.0
    sc.world = bw; vl.material_override = depth_material(); sc.cycles.samples = 2; sc.cycles.use_denoising = False
    sc.cycles.filter_width = 0.01
    for vt in ("Raw", "Standard"):
        try: sc.view_settings.view_transform = vt; break
        except Exception: pass
    try: sc.view_settings.look = "None"
    except Exception: pass
    fs = sc.render.image_settings; old_fmt = (fs.color_mode, fs.color_depth)
    fs.color_mode = "BW"; fs.color_depth = "16"
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)
    fs.color_mode, fs.color_depth = old_fmt
    sc.world = old_w; vl.material_override = None; sc.cycles.samples = old_s; sc.cycles.use_denoising = old_d; sc.cycles.filter_width = 1.5
    sc.view_settings.view_transform = old_vt; sc.view_settings.look = old_look

angles = BUILD[LOC]()
cam_data = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cam_data); sc.collection.objects.link(cam); sc.camera = cam
W, H = 1920, 1080
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.resolution_percentage = int(os.environ.get("PCT", 100))
sc.render.engine = "CYCLES"; sc.cycles.samples = int(os.environ.get("SAMPLES", 20)); sc.cycles.use_denoising = True; sc.cycles.device = "CPU"
sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2; sc.cycles.transmission_bounces = 2
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
only = os.environ.get("ONLY")
meta = {}
for name, a in angles.items():
    if only and name != only: continue
    (loc, tgt, lens) = a["cam"]
    cam.location = Vector(loc); d = Vector(tgt) - Vector(loc); cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam_data.lens = lens; cam_data.clip_end = 600
    bpy.context.view_layer.update()
    spots = {}
    for k, (x, y) in a["spots"].items():
        p0 = world_to_camera_view(sc, cam, Vector((x, y, 0))); p1 = world_to_camera_view(sc, cam, Vector((x, y, 1.7)))
        if p0.z <= 0: continue
        spots[k] = [round(p0.x * W, 1), round((1 - p0.y) * H, 1), round((p1.y - p0.y) * H, 1)]
    fn = f"{LOC}_{name}.png"; sc.render.filepath = os.path.join(OUT, fn)
    t = time.time(); bpy.ops.render.render(write_still=True)
    # derinlik plakası: 8/(8+z) (yakın=1, uzak=0), 16 bit gri PNG
    dfn = f"{LOC}_{name}_z.png"
    if os.environ.get("DEPTH", "1") == "1":
        render_depth(os.path.join(OUT, dfn))
    meta[f"{LOC}_{name}"] = dict(file=fn, depth=dfn, spots=spots)
    print("PLATE", LOC, name, round(time.time() - t, 1), flush=True)
mp = os.path.join(OUT, "spots.json")
allm = json.load(open(mp)) if os.path.exists(mp) else {}
allm.update(meta); json.dump(allm, open(mp, "w"), indent=1)
