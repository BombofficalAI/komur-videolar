#!/usr/bin/env python3
"""3D mekân plakaları (Blender/Cycles). Kullanım: python3 mekan.py <plaka,plaka|all> <cikti_klasoru> [parça/toplam]
Her plaka: <ad>.jpg + <ad>.json (3x4 izdüşüm matrisi; motor.py karakterleri dünya koordinatıyla yerleştirir).
Birim metre. Karakter y=0 düzleminde durur, kamera -y tarafından bakar."""
import bpy, sys, math, random, json, os, time
from mathutils import Vector, Matrix

W, H = 1242, 2208
R = math.radians

def hx(s):
    s = s.lstrip("#"); s = "".join(q * 2 for q in s) if len(s) == 3 else s; c = [int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)

_M = {}
def mat(col, emit=0.0, rough=0.75, metal=0.0, tex=None, alpha=None, col2=None, scale=4.0):
    if isinstance(col, str): col = hx(col)
    if isinstance(col2, str): col2 = hx(col2)
    key = (col, emit, rough, metal, tex, alpha, col2, scale)
    if key in _M: return _M[key]
    m = bpy.data.materials.new("m"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    if alpha is not None:
        b.inputs["Transmission Weight"].default_value = 1 - alpha; b.inputs["IOR"].default_value = 1.1
    if tex:
        c2 = col2 or tuple(v * 0.7 for v in col)
        tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); nt.links.new(tc.outputs["Object"], mp.inputs[0])
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        src = geo.outputs["Position"]
        if tex == "check":
            n = nt.nodes.new("ShaderNodeTexChecker"); n.inputs["Scale"].default_value = scale; n.inputs["Color1"].default_value = (*col, 1); n.inputs["Color2"].default_value = (*c2, 1)
            nt.links.new(src, n.inputs["Vector"]); nt.links.new(n.outputs["Color"], b.inputs["Base Color"])
        else:
            if tex == "wood":
                n = nt.nodes.new("ShaderNodeTexWave"); n.inputs["Scale"].default_value = scale; n.inputs["Distortion"].default_value = 3; n.inputs["Detail"].default_value = 2; f = n.outputs["Fac"]
            elif tex == "brick":
                n = nt.nodes.new("ShaderNodeTexBrick"); n.inputs["Scale"].default_value = scale; n.inputs["Color1"].default_value = (*col, 1); n.inputs["Color2"].default_value = (*c2, 1); n.inputs["Mortar"].default_value = (*[v * 0.5 + 0.2 for v in col], 1); f = None
                mp2 = nt.nodes.new("ShaderNodeMapping"); mp2.inputs["Rotation"].default_value = (R(90), 0, 0); nt.links.new(src, mp2.inputs[0]); nt.links.new(mp2.outputs[0], n.inputs["Vector"])
                nt.links.new(n.outputs["Color"], b.inputs["Base Color"])
            else:
                n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = 5; f = n.outputs["Fac"]
            if f is not None:
                nt.links.new(src, n.inputs["Vector"]); r = nt.nodes.new("ShaderNodeValToRGB")
                r.color_ramp.elements[0].color = (*col, 1); r.color_ramp.elements[1].color = (*c2, 1); r.color_ramp.elements[0].position = 0.35; r.color_ramp.elements[1].position = 0.65
                nt.links.new(f, r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"])
    _M[key] = m; return m

import bmesh
def _obj(bm, m, loc, rot=(0, 0, 0), smooth=None):
    me = bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("o", me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = [R(a) for a in rot]; me.materials.append(m if not isinstance(m, (str, tuple)) else mat(m))
    if smooth == "all": me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    elif smooth == "side": me.polygons.foreach_set("use_smooth", [len(p.vertices) == 4 for p in me.polygons])
    return o
def box(x, y, z, sx, sy, sz, m, rot=0, bevel=0.02, rx=0, ry=0):
    """x,y merkez; z ALT kenar."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    o = _obj(bm, m, (x, y, z + sz / 2), (rx, ry, rot)); bv = min(bevel, min(sx, sy, sz) * 0.4)
    if bv > 0.004: b = o.modifiers.new("b", "BEVEL"); b.width = bv; b.segments = 2
    return o
def cyl(x, y, z, r, h, m, rot=(0, 0, 0), v=24, r2=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r if r2 is None else max(r2, 1e-4), depth=h)
    return _obj(bm, m, (x, y, z + h / 2), rot, "side")
def sph(x, y, z, r, m, s=(1, 1, 1), seg=24):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r); o = _obj(bm, m, (x, y, z), smooth="all"); o.scale = s; return o
def blob(x, y, z, r, m, amp=0.25, seed=0, s=(1, 1, 1), sub=3, sc=1.2):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r); o = _obj(bm, m, (x, y, z), smooth="all"); o.scale = s
    t = bpy.data.textures.new("t", "CLOUDS"); t.noise_scale = sc * r; d = o.modifiers.new("d", "DISPLACE"); d.texture = t; d.strength = amp * r; d.texture_coords = "GLOBAL"; return o
def light(kind, x, y, z, e, col="#ffffff", size=1.0, rot=(0, 0, 0), spot=60):
    bpy.ops.object.light_add(type=kind, location=(x, y, z), rotation=[R(a) for a in rot]); L = bpy.context.object.data
    L.energy = e; L.color = hx(col)
    if kind == "AREA": L.size = size
    elif kind == "SUN": L.angle = R(size)
    else: L.shadow_soft_size = size * 0.2
    if kind == "SPOT": L.spot_size = R(spot); L.spot_blend = 0.6
    return L
def world(top, bottom=None, st=1.0, stars=False):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes["Background"]
    bg.inputs[1].default_value = st; bg.inputs[0].default_value = (*hx(top), 1)
    if bottom or stars:
        tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); r = nt.nodes.new("ShaderNodeValToRGB")
        nt.links.new(tc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs["Z"], r.inputs[0])
        r.color_ramp.elements[0].color = (*hx(bottom or top), 1); r.color_ramp.elements[1].color = (*hx(top), 1); r.color_ramp.elements[1].position = 0.55
        out = r.outputs[0]
        if stars:
            v = nt.nodes.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = 110; r2 = nt.nodes.new("ShaderNodeValToRGB")
            r2.color_ramp.elements[0].color = (1.6, 1.6, 1.5, 1); r2.color_ramp.elements[0].position = 0.0; r2.color_ramp.elements[1].color = (0, 0, 0, 1); r2.color_ramp.elements[1].position = 0.09
            nt.links.new(tc.outputs["Generated"], v.inputs["Vector"]); nt.links.new(v.outputs["Distance"], r2.inputs[0])
            ad = nt.nodes.new("ShaderNodeMix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; ad.inputs[0].default_value = 1
            nt.links.new(out, ad.inputs[6]); nt.links.new(r2.outputs[0], ad.inputs[7]); out = ad.outputs[2]
        nt.links.new(out, bg.inputs[0])
def text3(s, x, y, z, size, m, rot=(90, 0, 0), ext=0.01):
    bpy.ops.object.text_add(location=(x, y, z), rotation=[R(a) for a in rot]); o = bpy.context.object; o.data.body = s; o.data.size = size; o.data.extrude = ext
    o.data.align_x = "CENTER"; o.data.align_y = "CENTER"
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",):
        if os.path.exists(f): o.data.font = bpy.data.fonts.load(f, check_existing=True)
    o.data.materials.append(m if not isinstance(m, (str, tuple)) else mat(m)); return o
def cam(x=0, y=-5.2, z=1.35, tx=0, ty=0, tz=1.25, vis=3.4, dof=1.6, fy=0.0):
    """vis: hedef noktada görünen dikey yükseklik (m)."""
    c = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o
    p, t = Vector((x, y, z)), Vector((tx, ty, tz)); o.location = p; o.rotation_euler = (t - p).to_track_quat("-Z", "Y").to_euler()
    c.sensor_fit = "VERTICAL"; c.angle = 2 * math.atan(vis / 2 / (t - p).length); c.clip_end = 2000
    if dof: c.dof.use_dof = True; c.dof.focus_distance = max(0.3, (Vector((tx, fy, tz)) - p).length); c.dof.aperture_fstop = dof
    return o

# ================================================================= ortak parçalar
def room(wall="#d9c7a3", floor=("#a87343", "#8a5a31"), ftex="wood", w=4.4, d=1.9, h=2.8, wall2=None, skirting="#f4efe4", fscale=1.6):
    fm = mat(floor[0], tex=ftex, col2=floor[1], scale=fscale, rough=0.45)
    box(0, -1.5, -0.1, w + 4, 9, 0.1, fm, bevel=0)
    wm = mat(wall, rough=0.9)
    box(0, d + 0.05, 0, w + 0.4, 0.1, h, wm, bevel=0)
    for s in (-1, 1): box(s * (w / 2 + 0.05), -0.6, 0, 0.1, 5.2, h, mat(wall2 or wall, rough=0.9), bevel=0)
    box(0, d - 0.01, 0, w, 0.03, 0.12, skirting); box(0, d - 0.01, h - 0.1, w, 0.05, 0.1, skirting)
def window(x, z, w=1.1, h=1.25, y=1.88, glass="#bfe3ff", emit=2.0, frame="#f7f3ea", curtain=None, night=False, dep=0.0):
    box(x, y, z, w, 0.04, h, mat(glass, emit=emit), bevel=0)
    for dx in (-w / 2, 0, w / 2): box(x + dx, y - 0.04, z - 0.03, 0.06, 0.08, h + 0.06, frame)
    for dz in (0, h * 0.5, h): box(x, y - 0.04, z + dz - 0.03, w + 0.06, 0.08, 0.06, frame)
    box(x, y - 0.1, z - 0.09, w + 0.25, 0.22, 0.06, frame)
    if night:
        for i in range(9):
            rnd = random.Random(i + int(x * 10)); bx = x - w / 2 + 0.08 + rnd.random() * (w - 0.16); hh = 0.15 + rnd.random() * h * 0.38
            box(bx, y - 0.025, z, 0.14, 0.01, hh, mat("#0c1226"), bevel=0)
            for k in range(3): box(bx + rnd.uniform(-0.04, 0.04), y - 0.032, z + rnd.random() * hh * 0.9, 0.02, 0.005, 0.025, mat("#ffc46b", emit=4), bevel=0)
    if curtain:
        cyl(x, y - 0.16, z + h + 0.1, 0.018, w + 0.8, mat("#6b4a2b"), rot=(0, 90, 0)).location.z = z + h + 0.13
        for s in (-1, 1):
            for k in range(5): cyl(x + s * (w / 2 + 0.08 + k * 0.065), y - 0.16 - 0.02 * (k % 2), z - 0.35, 0.045, h + 0.5, mat(curtain, rough=0.95), v=12)
def lamp_ceiling(x=0, y=0.4, z=2.35, col="#ffdca3", e=60, shade="#e8b04a"):
    cyl(x, y, z + 0.2, 0.008, 0.6, "#333333"); cyl(x, y, z, 0.26, 0.2, shade, r2=0.1); sph(x, y, z - 0.01, 0.07, mat(col, emit=12)); light("POINT", x, y, z - 0.15, e, col, 1.0)
def rug(x, y, w, d, c1="#a83232", c2="#e8c56a", c3="#2c4770"):
    box(x, y, 0.0, w, d, 0.02, c1); box(x, y, 0.012, w * 0.86, d * 0.8, 0.015, c2); box(x, y, 0.02, w * 0.8, d * 0.72, 0.014, c1); box(x, y, 0.026, w * 0.3, d * 0.34, 0.014, c3, rot=45)
def plant(x, y, z=0, s=1.0, pot="#c4643a"):
    cyl(x, y, z, 0.12 * s, 0.2 * s, pot, r2=0.15 * s)
    for i in range(11):
        a = i * 2.4; L = (0.35 + 0.1 * (i % 3)) * s
        o = sph(x + math.cos(a) * 0.13 * s, y + math.sin(a) * 0.13 * s, z + 0.35 * s + 0.04 * (i % 4), 0.5 * L, mat("#3f8f4a" if i % 2 else "#2f7a3e"), s=(0.22, 0.08, 1), seg=12); o.rotation_euler = (R(28) * math.sin(-a), R(28) * math.cos(a), a)
def tree(x, y, h=4, col="#4f9a3f", seed=0, tr="#6d4a2d"):
    cyl(x, y, 0, 0.07 * h ** 0.8, h * 0.55, tr, r2=0.04 * h ** 0.8, v=10)
    for i in range(5):
        r = random.Random(seed * 9 + i); blob(x + r.uniform(-.16, .16) * h, y + r.uniform(-.12, .12) * h, h * (0.6 + 0.09 * i), h * r.uniform(.17, .24), mat(col, tex="noise", scale=3), 0.5, sub=3)
def door(x, y=1.86, w=0.95, h=2.1, col="#7b4a2a", mat_="#8c2f2f", knob="#e2b84a", frame="#f1e8d6"):
    box(x, y, 0, w + 0.2, 0.1, h + 0.1, frame); box(x, y - 0.05, 0, w, 0.08, h, mat(col, rough=0.4))
    for dz, hh in ((0.18, 0.75), (1.12, 0.78)):
        for dx in (-0.21, 0.21): box(x + dx * w / 0.95, y - 0.095, dz, 0.3, 0.03, hh, mat(tuple(v * 0.75 for v in hx(col)), rough=0.4), bevel=0.012)
    sph(x + w * 0.4, y - 0.14, 1.02, 0.045, mat(knob, metal=1, rough=0.25)); cyl(x, y - 0.1, 1.5, 0.02, 0.02, mat(knob, metal=1, rough=0.3), rot=(90, 0, 0))
    if mat_: box(x, y - 0.42, 0, 0.8, 0.45, 0.02, mat(mat_, rough=1))
def building(x, y, w, d, h, col, win="#2b3a4c", lit=0.0, balcony=True, seed=0, face=-1, floor=2.9, axis="y"):
    r = random.Random(seed); box(x, y, 0, w, d, h, mat(col, rough=0.9), bevel=0.05); box(x, y, h, w + 0.25, d + 0.25, 0.22, "#8a7f72")
    n = max(1, int(h // floor)); fr = mat("#efe9dc")
    for f in range(n):
        z = 0.9 + f * floor
        L = w if axis == "y" else d; k = max(1, int(L // 1.9))
        for i in range(k):
            u = -L / 2 + L * (i + 0.5) / k; on = r.random() < lit; m = mat("#ffc870", emit=3) if on else mat(win, rough=0.12)
            if axis == "y":
                yy = y + face * d / 2; box(x + u, yy, z - 0.06, 1.12, 0.1, 1.42, fr, bevel=0.01); box(x + u, yy + face * 0.05, z, 0.95, 0.06, 1.28, m, bevel=0)
                if balcony and i % 2 == 0 and f: box(x + u, yy + face * 0.4, z - 0.5, 1.5, 0.8, 0.1, "#cfc6b6"); [box(x + u + q * 0.14, yy + face * 0.78, z - 0.4, 0.03, 0.03, 0.7, "#555b63", bevel=0) for q in range(-5, 6)]; box(x + u, yy + face * 0.78, z + 0.3, 1.5, 0.05, 0.05, "#555b63", bevel=0)
            else:
                xx = x + face * w / 2; box(xx, y + u, z - 0.06, 0.1, 1.12, 1.42, fr, bevel=0.01); box(xx + face * 0.05, y + u, z, 0.06, 0.95, 1.28, m, bevel=0)
                if balcony and i % 2 == 0 and f: box(xx + face * 0.4, y + u, z - 0.5, 0.8, 1.5, 0.1, "#cfc6b6"); box(xx + face * 0.78, y + u, z - 0.4, 0.05, 1.5, 0.72, mat("#6f7f8f", rough=0.3))
COLS = ["#e6b98a", "#d98e73", "#b9c4b0", "#e9d7a8", "#a9bccb", "#d8a6a0", "#c9b2d0"]
def car(x, y, rot, col, z=0):
    def L(dx, dy): a = R(rot); return x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a)
    m = mat(col, rough=0.25); box(x, y, z + 0.3, 3.9, 1.7, 0.6, m, rot=rot, bevel=0.18); cx, cy = L(-0.2, 0); box(cx, cy, z + 0.85, 2.1, 1.5, 0.58, mat("#22303c", rough=0.08), rot=rot, bevel=0.2); box(cx, cy, z + 1.38, 1.7, 1.35, 0.09, m, rot=rot, bevel=0.04)
    for dx in (-1.2, 1.2):
        for dy in (-0.82, 0.82): px, py = L(dx, dy); cyl(px, py, z + 0.2, 0.32, 0.22, "#15171a", rot=(90, 0, rot)).location.z = z + 0.32; 
    for dy in (-0.55, 0.55): px, py = L(1.94, dy); box(px, py, z + 0.55, 0.06, 0.3, 0.16, mat("#fff3c4", emit=2), rot=rot); px, py = L(-1.94, dy); box(px, py, z + 0.55, 0.06, 0.3, 0.16, mat("#d32222", emit=1.2), rot=rot)
def street(night=False, cars=True, shops=True, base=3.6, n=5, sand=0.0, cols=COLS, lit=0.35, asphalt="#5b6068"):
    box(0, 40, -0.12, 7, 110, 0.12, mat(asphalt, rough=0.85, tex="noise", scale=2, col2="#4f545c"), bevel=0)
    for k in range(18): box(0, -6 + k * 3.2, 0.0, 0.14, 1.5, 0.012, "#e9e4d2", bevel=0)
    for s in (-1, 1):
        box(s * 4.5, 40, -0.1, 2.2, 110, 0.22, mat("#b9b3a6", tex="check", col2="#a8a295", scale=2), bevel=0)
        y = -2.5
        for i in range(n * 2):
            d = 6 + (i * 7 + (s > 0) * 3) % 4; h = 9 + ((i * 5 + (s > 0) * 7) % 4) * 2.9; c = cols[(i * 3 + (s > 0) * 2) % len(cols)]
            building(s * (base + 5), y + d / 2, 6, d - 0.15, h, c, lit=lit if night else 0, seed=i + 50 * (s > 0), face=-s, axis="x")
            if shops and i < 5:
                xx = s * (base + 2 - 0.02); aw = ["#c8372d", "#2f7d5b", "#d98f1f", "#2d5fa8"][(i + (s > 0)) % 4]
                box(xx - s * 0.02, y + d / 2, 0.1, 0.1, d * 0.8, 2.1, mat("#ffe2a8", emit=0.9) if night else mat("#31404c", rough=0.1), bevel=0)
                for q in range(6): box(xx - s * 0.5, y + d * 0.1 + d * 0.8 * (q + 0.5) / 6, 2.25, 1.0, d * 0.8 / 6, 0.05, aw if q % 2 else "#f5efe0", ry=s * 18, bevel=0)
            y += d
    for s, y in ((-1, 3), (1, 8), (-1, 15), (1, 21)): tree(s * 3.95, y, 3.6, seed=int(y))
    for s, y in ((1, 2.2), (-1, 9), (1, 16)):
        cyl(s * 3.55, y, 0, 0.06, 4.6, "#3a4048"); box(s * 3.15, y, 4.55, 0.9, 0.22, 0.1, "#3a4048"); box(s * 2.9, y, 4.5, 0.4, 0.18, 0.05, mat("#ffdca0", emit=12 if night else 1))
        if night: light("SPOT", s * 2.9, y, 4.45, 500, "#ffcf8a", spot=120)
    if cars:
        car(-2.3, 9, 90, "#c93b30"); car(2.3, 6.5, -90, "#2f6fb0"); car(-2.3, 17, 90, "#efe7d5"); car(2.3, 14.5, -90, "#e0a92b"); car(-2.35, 24, 90, "#4a8b57")
def day(e=3.2, rot=(48, 12, -35), sky=("#5fb4ee", "#d8efff"), st=0.75, col="#fff1d6"): world(sky[0], sky[1], st); light("SUN", 0, 0, 9, e, col, 3, rot)
def key(e=90, col="#ffe3bd", x=-1.6, y=-2.4, z=2.7, size=1.6): L = light("AREA", x, y, z, e, col, size); o = bpy.context.object; o.rotation_euler = (Vector((0, 0.3, 0.9)) - o.location).to_track_quat("-Z", "Y").to_euler()

# ================================================================= mekânlar
P = {}
def plate(f): P[f.__name__] = f; return f

def _bed(day_):
    room("#7fa3b8" if day_ else "#4d6a8c", ("#b07a48", "#8f5f35"), w=3.4, wall2="#6f93a8" if day_ else "#43608a")
    window(0.55, 1.05, 1.15, 1.15, glass="#cfeaff" if day_ else "#1c2c58", emit=2.6 if day_ else 0.5, curtain="#e0a03a" if day_ else "#c98b3a", night=not day_)
    box(-0.15, 0.95, 0, 2.3, 1.5, 0.34, mat("#8a5630", rough=0.4), bevel=0.05); box(-0.15, 0.9, 0.3, 2.2, 1.45, 0.24, "#f3efe6", bevel=0.09)
    box(-1.32, 0.95, 0, 0.12, 1.6, 1.05, mat("#8a5630", rough=0.4), bevel=0.05)
    for k in range(3): box(-1.02, 1.55 - 0.0 * k, 1.5 + k * 0.0, 0.001, 0.001, 0.001, "#ffffff", bevel=0)
    box(-1.0, 1.84, 1.35, 0.62, 0.03, 0.85, "#2f3b52"); sph(-1.0, 1.8, 1.8, 0.2, mat("#e56b3c"), s=(1, .1, 1)); sph(-0.88, 1.79, 1.92, 0.07, mat("#ffd76b"), s=(1, .1, 1))
    box(1.4, 1.3, 0, 0.45, 0.45, 0.5, mat("#a56a3a")); cyl(1.4, 1.3, 0.5, 0.05, 0.16, "#d9d2c2"); cyl(1.4, 1.3, 0.64, 0.15, 0.2, mat("#ffd38a", emit=0.4 if day_ else 3), r2=0.09)
    rug(0.1, -0.35, 1.9, 1.2, "#355d7e", "#e8dcc0", "#c9543a")
@plate
def yatak_gece():
    _bed(False); world("#26345c", st=0.55); key(38, "#8fb0ff"); light("POINT", 1.35, 1.0, 1.0, 26, "#ffb55e", 1); cam(z=1.55, tz=1.2)
@plate
def yatak_gun():
    _bed(True); world("#bcd8ee", st=0.8); key(120); cam(z=1.55, tz=1.2)
def _stairs(col="#d8c9a6", band="#7f9e86"):
    room(col, ("#cfc8ba", "#8f9a94"), "check", w=3.6, d=1.7, fscale=2.4, wall2=col); box(0, 1.69, 0.12, 3.6, 0.04, 1.03, band); box(0, 1.68, 1.13, 3.6, 0.04, 0.04, "#5f7d68")
    door(-0.55, 1.66); 
    for i in range(9): box(1.15, 1.45 - i * 0.0, i * 0.0, 0.01, 0.01, 0.01, "#fff", bevel=0)
    for i in range(10): box(1.35, 0.35 + i * 0.13, 0, 0.85, 0.16, 0.17 * (i + 1), mat("#e5dfd2", rough=0.35), bevel=0.012)
    for i in range(0, 10, 1): cyl(0.92, 0.35 + i * 0.13, 0.17 * (i + 1), 0.012, 0.75, "#3b3f45", v=8)
    o = box(0.92, 0.93, 1.67, 0.06, 1.75, 0.06, mat("#8a4f2a", rough=0.3), rx=52, bevel=0.02)
    box(-1.45, 1.35, 0, 0.55, 0.4, 0.75, mat("#a56a3a")); plant(-1.45, 1.35, 0.75, 0.8)
    for i, c in enumerate(["#d4483b", "#f2f2f2", "#33507a"]): box(-1.42 + i * 0.0, 0.95 - i * 0.17, 0, 0.26, 0.11, 0.09, c, bevel=0.04)
@plate
def merdiven():
    _stairs(); lamp_ceiling(-0.2, 0.5, 2.3, e=45); world("#8d8a80", st=0.45); key(55); cam(z=1.45, tz=1.25)
@plate
def merdiven2():
    _stairs("#c6cfd6", "#8c6f86"); lamp_ceiling(-0.2, 0.5, 2.3, e=45); world("#8d8a80", st=0.4); key(45); cam(x=0.9, y=-4.6, z=0.75, tx=0.1, tz=1.4, vis=3.5)
@plate
def bosdaire():
    room("#7f8794", ("#6f5a47", "#54432f"), w=3.8, wall2="#6e7683"); window(0.45, 0.8, 1.3, 1.6, glass="#9fbdf0", emit=2.6)
    blob(-1.25, 1.1, 0.42, 0.5, mat("#d9dce2", rough=1), 0.35, s=(1, .8, 1)); box(-0.75, 1.75, 1.35, 0.5, 0.03, 0.6, "#8d95a2"); 
    for i in range(5): box(-1.5 + i * 0.25, 0.2 + 0.1 * (i % 2), 0, 0.22, 0.14, 0.02, "#a59a86", rot=i * 31, bevel=0)
    light("SPOT", 0.6, 1.6, 2.6, 420, "#a9c6ff", rot=(-52, 0, 8), spot=70); world("#1d2740", st=0.55); key(16, "#8fb0ff"); cam(z=1.3, tz=1.2)
def _roof():
    box(0, 2, -0.2, 14, 14, 0.2, mat("#6d5f58", tex="brick", col2="#5b4f49", scale=1.2), bevel=0)
    for x in (-6, 6): box(x * 0.45, 4.6, 0, 5.2, 0.25, 0.7, "#8d7f74")
    box(-1.35, 2.6, 0, 0.7, 0.7, 1.5, mat("#a4553d", tex="brick", col2="#8d4632", scale=3)); box(-1.35, 2.6, 1.5, 0.85, 0.85, 0.1, "#777")
    cyl(1.25, 3.0, 0.55, 0.4, 1.3, mat("#c9d2d8", metal=0.6, rough=0.3), rot=(0, 90, 0)).location.z = 1.25; box(1.25, 2.55, 0.1, 1.3, 0.05, 1.0, mat("#1f3a63", rough=0.1), rx=-40)
    cyl(0.2, 3.6, 0, 0.03, 2.4, "#555"); [box(0.2, 3.6, 1.6 + k * 0.22, 0.9 - k * 0.15, 0.03, 0.03, "#777", bevel=0) for k in range(4)]
    sph(-0.45, 3.2, 0.9, 0.38, mat("#d8dbe0"), s=(1, .35, 1)); cyl(-0.45, 3.3, 0, 0.035, 0.7, "#666")
def _skyline(night=True, y=22, n=16, lit=0.35, seed=3, cols=("#1c2542", "#26304f", "#18203a")):
    for i in range(n):
        r = random.Random(i + seed * 40); x = -15 + 30 * i / (n - 1); h = r.uniform(3, 10); yy = y + r.uniform(-3, 6)
        box(x, yy, -8, 2.2, 2.2, h + 8, cols[i % len(cols)])
        for k in range(int(h * 2.4)):
            if r.random() < lit: box(x + r.uniform(-0.8, 0.8), yy - 1.12, r.uniform(-1, h - 0.4), 0.22, 0.03, 0.3, mat("#ffc66e", emit=3.5), bevel=0)
@plate
def cati_gece():
    _roof(); _skyline(); world("#0c1636", "#3a4a86", 0.8, stars=True); light("SUN", 0, 0, 9, 1.1, "#a8c0ff", 4, (40, 10, -30)); key(35, "#b9ccff"); cam(z=0.9, tz=1.75, vis=4.3)
@plate
def cati_gok():
    _roof(); _skyline(); world("#0c1636", "#3a4a86", 0.8, stars=True); light("SUN", 0, 0, 9, 1.1, "#a8c0ff", 4, (40, 10, -30)); key(35, "#b9ccff"); cam(y=-4.5, z=0.55, tz=2.6, ty=2, vis=7.2, dof=0)
@plate
def market():
    room("#eef0ea", ("#e4e6e2", "#cdd2cf"), "check", w=4.4, d=2.6, fscale=1.6); cs = ["#d8412f", "#f0b429", "#2f7f4f", "#2d62b0", "#e87fa0", "#f4f1e6", "#7b4fa3", "#e2762a"]
    for lv in range(5):
        box(0, 2.35, 0.25 + lv * 0.5, 4.2, 0.45, 0.04, "#b9bec4")
        for i in range(24):
            r = random.Random(i + lv * 30); c = cs[r.randrange(8)]; hh = r.uniform(0.2, 0.38); x = -2 + i * 0.172
            (box(x, 2.25, 0.29 + lv * 0.5, 0.14, 0.2, hh, c) if (i // 4 + lv) % 2 else cyl(x, 2.25, 0.29 + lv * 0.5, 0.065, hh, c))
    box(0.75, 0.75, 0, 1.7, 0.75, 0.85, mat("#d63a2e", rough=0.35), bevel=0.04); box(0.75, 0.75, 0.85, 1.75, 0.8, 0.05, "#34383d"); box(1.2, 0.8, 0.9, 0.4, 0.35, 0.2, "#2b2e33"); box(1.2, 0.85, 1.1, 0.42, 0.06, 0.3, mat("#5fb3d9", emit=1.2), rx=-15)
    for i, c in enumerate(["#f0b429", "#2f7f4f", "#e87fa0"]): box(0.15 + i * 0.22, 0.7, 0.9, 0.15, 0.15, 0.2, c)
    cyl(0.1, 1.1, 0.85, 0.025, 1.3, "#999"); box(0.1, 1.08, 2.1, 0.5, 0.08, 0.35, mat("#36b35a", emit=1.5)); 
    for x in (-1, 1): box(x, 0.3, 2.75, 0.25, 2.2, 0.05, mat("#ffffff", emit=6))
    world("#e8eef2", st=0.7); key(120, "#ffffff"); cam(z=1.45, tz=1.25, vis=3.5)
@plate
def sokak(): street(); day(); cam(y=-6, z=1.3, tz=1.75, vis=4.3, dof=2.5)
@plate
def sokak_alcak(): street(); day(rot=(48, 12, 40)); cam(x=0.8, y=-5, z=0.45, tx=0, tz=1.75, vis=4.2, dof=2.5)
@plate
def sokak_aksam(): street(); day(3.6, (74, 0, -25), ("#5d6fb5", "#ffb27a"), 0.7, "#ffb066"); cam(y=-6, z=1.3, tz=1.75, vis=4.3, dof=2.5)
@plate
def sokak_gece(): street(night=True); world("#0b1430", "#2c3a6b", 0.7); light("SUN", 0, 0, 9, 0.5, "#9db8ff", 4, (40, 10, -30)); cam(y=-6, z=1.3, tz=1.75, vis=4.3, dof=2.5)
@plate
def dolmus():
    fl = mat("#5b6168"); box(0, 1, -0.05, 2.6, 7, 0.05, fl, bevel=0); w = mat("#e9e3d2")
    for s in (-1, 1):
        box(s * 1.12, 1, 0, 0.08, 7, 0.85, w); box(s * 1.12, 1, 1.75, 0.08, 7, 0.35, w)
        for k in range(5): box(s * 1.12, -1.6 + k * 1.15, 0.8, 0.09, 0.1, 1.0, w)
        for k in range(3):
            y = 2.35 - k * 0.95; c = "#a8322c"
            box(s * 0.68, y, 0.32, 0.72, 0.5, 0.16, c, bevel=0.05); box(s * 0.68, y - 0.27, 0.42, 0.72, 0.13, 0.75, c, bevel=0.06); box(s * 0.68, y - 0.27, 1.12, 0.5, 0.11, 0.16, "#f0e9da", bevel=0.05)
        cyl(s * 0.4, 1, 1.9, 0.018, 6, mat("#d8dde2", metal=1, rough=0.2), rot=(90, 0, 0)).location = (s * 0.4, 1, 1.9)
    box(0, 1, 2.05, 2.4, 7, 0.06, "#efe9da"); box(0, 4.3, 0.0, 2.4, 0.3, 0.95, "#3a3f46"); box(0, 4.3, 1.75, 2.4, 0.3, 0.4, w)
    box(-0.55, 3.55, 0.35, 0.6, 0.12, 0.85, "#2d3138", bevel=0.06); cyl(-0.55, 4.05, 0.9, 0.2, 0.03, "#1d1f22", rot=(65, 0, 0)); sph(0.1, 4.1, 1.62, 0.06, "#2b6fd0"); sph(0.1, 4.05, 1.62, 0.03, "#ffffff")
    for i in range(9): cyl(-1.0 + i * 0.25, 4.1, 1.62, 0.012, 0.16, "#d9a32b", v=8)
    box(0, 40, -0.6, 30, 70, 0.1, "#5b6068", bevel=0)
    for s in (-1, 1):
        for i in range(6): building(s * 9, 9 + i * 8, 6, 7.6, 10 + (i * 3) % 7, COLS[(i + (s > 0) * 3) % 7], axis="x", face=-s, seed=i)
    day(2.8, (50, 10, -30)); key(80); light("AREA", 0, 1.2, 2.0, 25, "#fff2dc", 1.5); cam(y=-3.6, z=1.45, tz=1.2, vis=2.6, dof=2)
@plate
def stadyum():
    for r_ in range(13):
        y, z = 0.55 + r_ * 0.75, 0.05 + r_ * 0.42; box(0, y + 0.3, z - 0.5, 16, 0.8, 0.5, "#b9bec4", bevel=0.01)
        for i in range(-13, 14):
            x = i * 0.52; rr = random.Random(i * 31 + r_ * 77); box(x, y + 0.35, z, 0.42, 0.08, 0.5, "#2458a6"); 
            if r_ > 0 and rr.random() < 0.86:
                c = ["#d8412f", "#f4f1e6", "#2d62b0", "#f0b429", "#d8412f", "#333a44"][rr.randrange(6)]; sk = ["#f0c39a", "#c98f62", "#8a5a38", "#f5d3b3"][rr.randrange(4)]
                box(x, y + 0.12, z + 0.1, 0.34, 0.24, 0.5, c, bevel=0.1); sph(x, y + 0.1, z + 0.78, 0.13, sk, seg=12); 
                if rr.random() < .5: sph(x, y + 0.1, z + 0.83, 0.135, c, s=(1, 1, .7), seg=12)
    box(0, 0.25, 0, 16, 0.06, 0.02, "#e8c13a"); box(0, -2, -0.1, 16, 5, 0.1, "#a9aeb4", bevel=0); day(3.0, (45, 15, 30)); cam(z=1.5, tz=1.35, vis=3.4)
@plate
def mutfak():
    room("#f0dcae", ("#e9e1d2", "#c4583f"), "check", w=3.8, fscale=2.0, wall2="#e6cf9c"); box(0, 1.86, 0.88, 3.8, 0.03, 0.62, mat("#f7f4ec", tex="brick", col2="#e8f0ee", scale=3, rough=0.2))
    cb = mat("#5f9ea0", rough=0.4); box(0.35, 1.55, 0.08, 2.9, 0.6, 0.78, cb); box(0.35, 1.52, 0.86, 3.0, 0.66, 0.05, mat("#8a5a34", rough=0.3))
    for i in range(5): box(-0.8 + i * 0.58, 1.235, 0.14, 0.52, 0.02, 0.66, mat("#74b3b3", rough=0.4)); sph(-0.62 + i * 0.58, 1.21, 0.62, 0.022, mat("#e2b84a", metal=1, rough=.3))
    for i in range(2): box(1.15 + i * 0.62 - 0.0, 1.72, 1.72, 0.58, 0.34, 0.75, cb); box(1.15 + i * 0.62, 1.54, 1.76, 0.5, 0.02, 0.66, mat("#74b3b3", rough=.4))
    window(-0.05, 1.42, 1.05, 0.95, emit=2.4, curtain="#d8553d"); box(-1.45, 1.45, 0, 0.72, 0.7, 1.9, mat("#f4f4f0", rough=0.25), bevel=0.06); box(-1.45, 1.09, 0.72, 0.7, 0.02, 0.02, "#b9bcc0"); box(-1.17, 1.05, 0.85, 0.03, 0.05, 0.4, "#9aa0a6")
    box(0.95, 1.5, 0.91, 0.62, 0.5, 0.03, "#24272b"); cyl(0.82, 1.5, 0.94, 0.13, 0.17, mat("#c9ced3", metal=0.9, rough=0.2), r2=0.11); cyl(0.82, 1.5, 1.11, 0.09, 0.12, mat("#c9ced3", metal=0.9, rough=.2), r2=0.075); sph(0.82, 1.5, 1.25, 0.025, "#222")
    cyl(0.95, 1.5, 0.99, 0.02, 0.14, mat("#c9ced3", metal=.9, rough=.2), rot=(0, 60, 0)); cyl(1.12, 1.5, 0.94, 0.11, 0.1, "#c8402f")
    for i in range(4): cyl(-0.55 + i * 0.13, 1.6, 0.91, 0.045, 0.16 - i * 0.02, ["#d8553d", "#e8c13a", "#5a9a58", "#f1ece0"][i])
    world("#efe6d6", st=0.65); key(110); lamp_ceiling(0.2, 0.4, 2.4, e=25); cam(z=1.45, tz=1.25)
@plate
def copluk():
    box(0, 20, -0.1, 80, 80, 0.1, mat("#8a7355", tex="noise", col2="#6f5b42", scale=.8), bevel=0)
    for i, (x, y, r_) in enumerate([(-3, 6, 2.6), (3.2, 7, 3.0), (0, 13, 4.6), (-8, 15, 5), (8.5, 16, 5.6)]):
        blob(x, y, 0.1, r_, mat("#8f7f6a", tex="noise", col2="#6c6152", scale=1.4), 0.5, s=(1.25, 1, 0.75))
    cs = ["#d8412f", "#f4f1e6", "#2d62b0", "#f0b429", "#4b5058", "#6aa36a", "#c9c2b4"]
    for i in range(170):
        r = random.Random(i); a = r.uniform(-5, 5); y = r.uniform(1.2, 9); s = r.uniform(.12, .5); zz = max(0, 1.6 - abs(abs(a) - 3) * .9 - abs(y - 6) * .25) * r.random()
        if abs(a) < 1.0 and y < 3: continue
        box(a, y, zz, s, s * r.uniform(.5, 1.2), s * r.uniform(.2, 1), cs[r.randrange(7)], rot=r.uniform(0, 90), rx=r.uniform(-30, 30))
    for x, y in ((-1.5, 3.2), (1.6, 3.8)): cyl(x, y, 0, 0.36, 0.24, "#1a1c1f", rot=(70, 0, 20)); 
    box(1.2, 5, 0, .8, .7, 1.5, "#f0f0ec", rot=20, rx=-15); day(3.4, (72, 0, -40), ("#7a86b8", "#ffc48a"), 0.75, "#ffbf80"); cam(y=-5.6, z=1.2, tz=1.6, vis=4.1, dof=2.2)
@plate
def sinif():
    room("#cfe0d6", ("#c9a36d", "#b08a55"), w=4.4, wall2="#bcd3c6"); box(0.1, 1.84, 0.95, 2.5, 0.05, 1.2, "#7b4a2a"); box(0.1, 1.81, 1.0, 2.38, 0.04, 1.1, mat("#1f5a43", rough=0.8)); box(0.1, 1.72, 0.92, 2.3, 0.12, 0.04, "#8a5a34")
    for x in (-0.85, 0.95): box(x, 0.35, 0.68, 0.85, 0.5, 0.05, mat("#d9a860", rough=.35)); [box(x + a, 0.35 + b, 0, 0.05, 0.05, 0.68, "#56606a") for a in (-.36, .36) for b in (-.2, .2)]
    box(-1.62, 1.83, 1.2, 0.6, 0.03, 0.8, "#e9dcb8"); blob(-1.62, 1.8, 1.6, 0.16, "#7aa65a", .6, s=(1.2, .1, .8)); cyl(1.72, 1.82, 1.9, 0.17, 0.05, "#ffffff", rot=(90, 0, 0)); box(1.72, 1.78, 2.0, 0.02, 0.02, 0.1, "#111"); 
    for x in (-1, 1): box(x, 0.3, 2.75, 0.22, 1.6, 0.05, mat("#ffffff", emit=5))
    world("#dfe9ea", st=0.65); key(110, "#fff6e6"); cam(z=1.45, tz=1.25)
@plate
def asansor():
    st = mat("#aab3bb", metal=0.55, rough=0.28); st2 = mat("#8d979f", metal=0.55, rough=0.3); box(0, 0.2, -0.05, 2.3, 2.6, 0.05, mat("#4a4038", tex="check", col2="#5c5148", scale=3), bevel=0)
    for i in range(4): box(-0.84 + i * 0.56, 0.95, 0, 0.545, 0.06, 2.35, st if i % 2 else st2, bevel=0.01)
    for s in (-1, 1):
        for k in range(3): box(s * 1.13, 0.6 - k * 0.72, 0, 0.06, 0.7, 2.35, st2 if k % 2 else st, bevel=0.01)
        cyl(s * 1.05, 0.2, 0.95, 0.022, 1.3, mat("#e6c15a", metal=1, rough=.2), rot=(90, 0, 0)).location = (s * 1.05, 0.2, 0.95)
    cyl(0, 0.86, 0.95, 0.022, 1.9, mat("#e6c15a", metal=1, rough=.2), rot=(0, 90, 0)).location = (0, 0.86, 0.95); box(0, 0.915, 1.12, 1.35, 0.02, 1.0, mat("#9fb4c2", rough=0.25, emit=.12)); [box(-.35 + k * .3, .9, 1.14, .05 + .05 * k, .005, .96, mat("#c3d3dd", emit=.15), ry=18, bevel=0) for k in range(3)]
    box(0, 0.1, 2.35, 2.4, 2, 0.05, "#d9d4c8"); [box(x, 0.2, 2.32, 0.5, 0.5, 0.03, mat("#fff2d2", emit=7)) for x in (-0.5, 0.5)]
    box(0.98, 0.3, 0.9, 0.12, 0.34, 0.85, "#3b4046"); world("#77808a", st=0.35); key(50); light("AREA", 0, 0, 2.25, 45, "#ffeccc", 1.2); cam(y=-4.4, z=1.35, tz=1.2, vis=2.75, dof=2.4)
@plate
def yeralti():
    cs = ["#8a6a48", "#7a5338", "#6a4634", "#573a35", "#452f35", "#35252d"]
    for i, c in enumerate(cs):
        for s in (-1, 1): blob(s * 3.2, 1.6, 6.8 - i * 1.7, 1.9, mat(c, tex="noise", col2=tuple(v * .65 for v in hx(c)), scale=2), .6, s=(1, .8, .62), sub=4, sc=.7)
        box(0, 3.4, 6 - i * 1.7, 9, .5, 1.7, mat(c, tex="noise", scale=1.4), bevel=0)
    for x, z in ((-1.35, 3.6), (1.3, 2.4)):
        for k in range(5): o = sph(x + .13 * k - .25, .55, z + .05 * math.sin(k), .055, "#e9e0c8", s=(.5, .5, 2.2)); o.rotation_euler = (0, R(20 - k * 9), 0)
        sph(x + .45, .55, z + .1, .16, "#e9e0c8", s=(1.4, .7, .9))
    for i, x in enumerate((-1.2, .1, 1.25)): blob(x, 1.2, -.9, .9, mat("#ff5a12", emit=2.0), .4); 
    light("POINT", 0, -.4, -.3, 500, "#ff6a22", 3); light("AREA", 0, -4, 6, 160, "#ffd9a8", 3, (45, 0, 0)); world("#1a1016", st=.5); cam(y=-6.5, z=2.2, tz=2.2, vis=5.6, dof=0)
def _park(stars):
    box(0, 15, -0.1, 60, 60, 0.1, mat("#33603a", tex="noise", col2="#274d30", scale=1.2), bevel=0); box(0.2, 3, 0, 1.5, 14, 0.015, mat("#8b8272", tex="noise", scale=3), bevel=0)
    tr = mat("#5b4330", tex="noise", col2="#3f2d20", scale=5); cyl(0.55, 1.9, 0, .55, 2.9, tr, r2=.38, v=14)
    for a in range(6): c = cyl(.55 + math.cos(a) * .5, 1.9 + math.sin(a) * .4, -.05, .2, .5, tr, r2=.02, v=8)
    for i in range(9): r = random.Random(i); blob(.55 + r.uniform(-1.8, 1.8), 2.2 + r.uniform(-.5, 1.4), 3.4 + r.uniform(-.4, 1.4), r.uniform(.8, 1.25), mat("#2f6b3f", tex="noise", col2="#24552f", scale=3), .5, sub=3)
    for x in (-1.45,): box(x, 1.3, .42, 1.1, .42, .06, "#9a6a3c"); box(x, 1.5, .55, 1.1, .05, .4, "#9a6a3c"); [box(x + d, 1.35, 0, .06, .4, .42, "#2b2f33") for d in (-.45, .45)]
    cyl(-1.0, 2.6, 0, .05, 2.9, "#23272c"); sph(-1.0, 2.6, 3.0, .17, mat("#ffdf9e", emit=14)); light("POINT", -1.0, 2.3, 2.9, 160, "#ffcf86", 1)
    for i in range(7): r = random.Random(i + 9); blob(-5 + i * 1.7, 6 + r.random() * 2, .3, .8, mat("#24552f", tex="noise", scale=3), .5)
    _skyline(lit=.4, y=26); world("#0d1738", "#46508c", .75, stars=stars); light("SUN", 0, 0, 9, .8, "#a8c0ff", 4, (40, 10, -30)); key(40, "#cbd8ff")
@plate
def park(): _park(False); cam(y=-5.6, z=1.15, tz=1.6, vis=4.0, dof=2)
@plate
def park_yildiz(): _park(True); cam(y=-5.6, z=1.15, tz=1.6, vis=4.0, dof=2)
@plate
def priz():
    _park(False); box(.35, 1.18, .55, .5, .08, .6, "#e9e4d6", bevel=.06); cyl(.35, 1.125, .85, .2, .04, "#cfc9ba", rot=(90, 0, 0), v=40); [cyl(.35 + d, 1.1, .85 + e, .028, .03, "#1b1d20", rot=(90, 0, 0)) for d, e in ((-.09, 0), (.09, 0), (0, .09))]; cam(x=.1, y=-1.6, z=.95, tx=.3, ty=1.2, tz=.85, vis=1.5, dof=0)
def _sky_city(stars):
    _skyline(y=16, lit=.5, n=20); _skyline(y=30, lit=.5, n=22, seed=8); world("#0a1230", "#4a5494", .85, stars=stars); light("SUN", 0, 0, 9, .7, "#a8c0ff", 4, (40, 10, -30)); cam(y=-8, z=4, tz=8.5, ty=16, vis=17, dof=0)
@plate
def gok_bos(): _sky_city(False)
@plate
def gok_yildiz(): _sky_city(True)
@plate
def gok_gun():
    _skyline(y=16, lit=0, n=20, cols=("#d8a890", "#e6cfa4", "#a9bccb")); day(3, (50, 0, -30)); 
    for i in range(9): r = random.Random(i + 5); blob(r.uniform(-6, 6), 24 + r.random() * 8, r.uniform(8, 18), r.uniform(.8, 1.7), mat("#ffffff", rough=1), .5, s=(1.9, 1, .75))
    cam(y=-8, z=4, tz=9, ty=16, vis=17, dof=0)
def _salon(wall="#c98f6b", sofa="#3f7f7a", night=False, sheet=False):
    room(wall, ("#9a6538", "#7c4e29"), w=4.2, wall2=wall); window(.95, .95, 1.2, 1.35, curtain="#efe3c4", emit=.5 if night else 2.4, glass="#1c2c58" if night else "#cfeaff", night=night)
    m = mat(sofa, rough=.95); box(-.55, 1.3, .12, 1.9, .8, .34, m, bevel=.08); box(-.55, 1.62, .35, 1.9, .22, .72, m, bevel=.09); [box(-.55 + s * .98, 1.28, .12, .22, .82, .58, m, bevel=.09) for s in (-1, 1)]; [box(-1.0 + i * .9, 1.42, .52, .42, .14, .4, c, rot=8, rx=-14, bevel=.07) for i, c in enumerate(("#e8b84a", "#d8553d"))]
    rug(0, -.25, 2.5, 1.5); box(-.75, 1.85, 1.55, .75, .04, .55, "#7b4a2a"); box(-.75, 1.82, 1.6, .65, .03, .45, "#8fb7c9"); blob(-.8, 1.8, 1.7, .16, "#5f8f58", .4, s=(1.6, .1, .7)); plant(1.75, 1.5, 0, 1.4)
@plate
def salon(): _salon(); world("#ecdcc6", st=.6); key(115); cam(z=1.45, tz=1.25)
@plate
def salon_gece(): _salon(night=True); world("#2a3357", st=.5); key(45, "#ffcf9a"); light("POINT", 1.6, 1.0, 1.5, 40, "#ffb55e", 1); cam(z=1.45, tz=1.25)
@plate
def salon_pencere(): _salon(); world("#ecdcc6", st=.6); key(100, x=1.6); cam(x=-.4, y=-2.7, z=1.55, tx=.85, ty=1.6, tz=1.5, vis=2.5, fy=.4)
@plate
def pazar():
    box(0, 15, -.1, 40, 60, .1, mat("#a59c8d", tex="brick", col2="#938a7b", scale=2), bevel=0)
    def stall(x, y, a1, a2, s=1):
        box(x, y, .0, 2.3, .9, .75, "#8a5a34"); 
        for i in range(8): box(x - 1.15 + 2.6 * (i + .5) / 8 - .15, y - .1, 2.35, 2.6 / 8, 1.7, .05, a1 if i % 2 else a2, rx=14, bevel=0)
        for dx in (-1.2, 1.2): cyl(x + dx, y - .6, 0, .035, 2.3, "#6b4a2b"); cyl(x + dx, y + .6, 0, .035, 2.6, "#6b4a2b")
        for i, c in enumerate(("#d93b2b", "#4f9a3f", "#f0a62a", "#6b3b78")):
            xx = x - .84 + i * .56; box(xx, y - .1, .75, .52, .8, .1, "#c89a5e", rx=10)
            for k in range(22): r = random.Random(k + i * 40); sph(xx + r.uniform(-.2, .2), y - .1 + r.uniform(-.32, .32), .92 + r.uniform(0, .1) + (.06 if k > 14 else 0), .068, mat(c, rough=.3), seg=12)
    stall(.35, 1.45, "#d8412f", "#f5efe0"); stall(-3.2, 4.2, "#2d62b0", "#f5efe0"); stall(3.4, 4.8, "#2f7f4f", "#f5efe0"); stall(-.6, 8, "#e0a92b", "#f5efe0"); stall(-3.6, 10, "#d8412f", "#f5efe0"); stall(3.3, 11, "#2d62b0", "#f5efe0")
    for i in range(7): sph(-2.4 + i * .8, .55, 2.55 - .12 * math.cos((i - 3) * .6), .05, mat("#ffe0a0", emit=8), seg=12)
    for i in range(9): building(-14 + i * 3.6, 22, 3.4, 4, 8 + (i * 5) % 7, COLS[i % 7], seed=i)
    day(3.0, (52, 10, -30)); key(70); cam(y=-5.2, z=1.45, tz=1.35, vis=3.5)
def _earth(x, y, z, r, clouds=38):
    m = bpy.data.materials.new("e"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 1.7; n.inputs["Detail"].default_value = 7
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Generated"], n.inputs["Vector"]); rr = nt.nodes.new("ShaderNodeValToRGB"); e = rr.color_ramp.elements; e[0].position = .5; e[0].color = (*hx("#1f63b8"), 1); e[1].position = .53; e[1].color = (*hx("#5a9a4a"), 1); q = e.new(.62); q.color = (*hx("#b89a5a"), 1)
    nt.links.new(n.outputs["Fac"], rr.inputs[0]); nt.links.new(rr.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .5
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(x, y, z), segments=96, ring_count=48); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth()
    for i in range(clouds):
        k = random.Random(i); a, c = k.uniform(0, 6.28), k.uniform(-1, 1); s = math.sqrt(1 - c * c); blob(x + r * 1.02 * s * math.cos(a), y + r * 1.02 * s * math.sin(a), z + r * 1.02 * c, r * .07, mat("#ffffff", rough=1), .5, s=(1.6, 1.6, .5), sub=2)
@plate
def uzay(): _earth(0, 9, -4.6, 6, 0); world("#04060f", "#04060f", 1, stars=True); light("SUN", 0, 0, 9, 4, "#fff4e0", 1, (55, 0, -40)); key(70, "#dfe8ff"); cam(z=1.2, tz=1.4, vis=4.0, dof=0)
@plate
def ay():
    g = mat("#b9b9bd", tex="noise", col2="#9b9ba1", scale=2.2, rough=1); box(0, 30, -.1, 160, 90, .1, g, bevel=0)
    for i, (x, y, r_) in enumerate([(-1.6, 3, .8), (1.9, 4.5, 1.2), (-4, 8, 2), (4.5, 11, 2.4), (0, 9, 1.3), (-1.2, 14, 2)]):
        bpy.ops.mesh.primitive_torus_add(location=(x, y, 0), major_radius=r_, minor_radius=r_ * .17, major_segments=40); o = bpy.context.object; o.scale = (1, 1, .55); o.data.materials.append(g); bpy.ops.object.shade_smooth(); cyl(x, y, -.03, r_ * .93, .05, mat("#8d8d94", rough=1))
    for i in range(26): r = random.Random(i); blob(r.uniform(-5, 5), r.uniform(1.4, 12), .02, r.uniform(.05, .28), g, .5, sub=2)
    for i in range(6): blob(-22 + i * 9, 44, 0, 7, g, .5, s=(1.3, 1, .6))
    _earth(1.3, 26, 9.2, 2.4, 0); world("#04060f", "#04060f", 1, stars=True); light("SUN", 0, 0, 9, 4.2, "#fff8ec", 1, (58, 0, -45)); key(60, "#e6ecff"); cam(y=-5.6, z=1.2, tz=1.9, vis=4.6, dof=0)
def _facade(col="#e6b98a", rug_=False):
    box(0, 2.3, -8, 9, 1, 22, mat(col, rough=.9), bevel=0)
    for f in (-1, 0, 1):
        z = f * 3.0; box(0, 1.2, z - .16, 2.9, 1.5, .16, "#d9d0bf"); box(-.55, 1.78, z + .0, .95, .1, 2.15, "#f3ede0"); box(-.55, 1.74, z + .06, .8, .08, 2.0, mat("#2f4354", rough=.1)); box(.75, 1.78, z + .85, 1.0, .1, 1.25, "#f3ede0"); box(.75, 1.74, z + .92, .86, .08, 1.1, mat("#ffdf9e", emit=.5))
        if f: [box(-1.4 + i * .14, .48, z, .03, .03, .85, "#4a5058", bevel=0) for i in range(21)]; box(0, .48, z + .85, 2.9, .06, .05, "#4a5058")
    for s in (-1, 1): [box(s * 1.42, .55 + i * .16, 0, .03, .03, .85, "#4a5058", bevel=0) for i in range(8)]
    plant(-1.15, 1.45, 0, 1.0); plant(1.2, 1.5, 0, .8, "#3f6f9a")
    for i, c in enumerate(("#f4f1e6", "#d8553d", "#4f8fc0")): box(-.1 + i * .42, 1.35, 1.95 - .5, .34, .02, .48, c)
    cyl(.35, 1.35, 1.95, .008, 1.8, "#ddd", rot=(0, 90, 0)).location = (.35, 1.35, 1.95)
def _rail(y=-.18): [box(-1.45 + i * .15, y, 0, .035, .035, .9, "#3c434b", bevel=0) for i in range(20)]; box(0, y, .9, 3.0, .08, .06, mat("#7b4a2a", rough=.4)); box(0, .4, -.16, 3.0, 1.3, .16, "#d9d0bf")
@plate
def balkon(): _facade(); box(0, -1.5, -.15, 9, 5.2, .16, mat("#c9b79c", tex="tile", col2="#d9cbb2", scale=2)); day(3, (52, 5, -28)); key(60); cam(z=1.5, tz=1.05, vis=3.6)
@plate
def balkon_asagi():
    street(cars=True); day(3, (40, 10, -35)); cam(x=0, y=-4, z=17, tx=0, ty=5.5, tz=0, vis=15, dof=0)
@plate
def cephe():
    for f in range(9): z = f * 3
    building(0, 6, 7, 5, 26, "#e6b98a", seed=2, face=-1); building(-8, 7, 7, 5, 21, "#a9bccb", seed=3, face=-1); building(8, 7, 7, 5, 24, "#d98e73", seed=5, face=-1); box(0, 0, -.1, 40, 14, .1, "#5b6068", bevel=0); box(0, 2.3, 0, 40, 2.2, .15, "#b9b3a6"); [tree(x, 2, 3.4, seed=x + 9) for x in (-4, 4)]; day(3, (52, 5, -28)); cam(y=-16, z=6, tz=8.5, ty=3, vis=17.5, dof=0)
@plate
def bakkal75():
    box(0, 12, -.1, 40, 50, .1, mat("#9c8a70", tex="brick", col2="#8a7961", scale=2), bevel=0); box(0, 3.2, 0, 7, 2, 7, mat("#d3b88a", rough=.95), bevel=.03); box(.35, 2.18, 0, 2.7, .1, 2.25, "#6b4a2b"); box(.8, 2.12, .7, 1.6, .06, 1.35, mat("#ffe2a8", emit=.7)); box(-.65, 2.12, 0, .8, .08, 2.05, "#4f6f58")
    box(.35, 2.05, 2.4, 2.8, .1, .5, "#a8322c"); 
    for i in range(8): box(-.95 + i * .37, 1.65, 2.28, .37, 1.0, .04, "#b5482f" if i % 2 else "#efe3c4", rx=20, bevel=0)
    for i in range(4): box(-.0 + i * .5, 1.55, 0, .45, .45, .3, "#a97b48"); [sph(-.0 + i * .5 + random.Random(k).uniform(-.15, .15), 1.5 + random.Random(k + 9).uniform(-.15, .15), .34, .07, ("#d93b2b", "#f0a62a", "#7da34a", "#c9a36d")[i], seg=12) for k in range(9)]
    car(-3.0, 4.5, 80, "#7fa08c"); [box(-2.6 + i * 5.2, 3.0, 3.4, 1.0, 2, 1.5, mat("#3b4654", rough=.2)) for i in range(2)]; day(2.8, (60, 0, -35), ("#d9b98a", "#f3dcae"), .75, "#ffd59a"); key(60, "#ffd59a"); cam(z=1.4, tz=1.35, vis=3.6)
@plate
def osmanli():
    box(0, 12, -.1, 40, 50, .1, mat("#8f877a", tex="noise", col2="#777064", scale=6), bevel=0)
    for s in (-1, 1):
        for i in range(4):
            y = 1.5 + i * 4.2; c = ["#8c4a33", "#6b5138", "#a4714a", "#7c3f34"][(i + (s > 0)) % 4]; m = mat(c, tex="wood", scale=3, col2=tuple(v * .75 for v in hx(c))); box(s * 4.6, y, 0, 3, 4, 2.6, "#d8c9a6"); box(s * 4.2, y, 2.6, 3.4, 4.1, 2.8, m); box(s * 4.2, y, 5.4, 4.0, 4.6, .2, "#8a4a35"); [(box(s * 2.48, y + d, 3.1, .08, .9, 1.6, "#efe3c8"), box(s * 2.44, y + d, 3.2, .08, .74, 1.4, "#3a4a52"), [box(s * 2.4, y + d + q * .18, 3.2, .04, .03, 1.4, "#8a5a34", bevel=0) for q in (-1, 0, 1)]) for d in (-1.2, 0, 1.2)]; box(s * 3.08, y - .8, 0, .08, .9, 2.0, "#5b3a20")
    x, y = .5, 30; sph(x, y, 5.4, 3.3, "#7f93a1", s=(1, 1, .9)); box(x, y, 0, 8.5, 7, 5.5, "#cfc4ae"); [ (cyl(x + d, y - 1, 0, .4, 15, "#d8cfbc"), cyl(x + d, y - 1, 15, .45, 2.6, "#7d8f9c", r2=.02)) for d in (-6, 6)]
    day(2.8, (62, 0, 35), ("#e2a86a", "#fbe0b0"), .75, "#ffce8a"); key(55, "#ffd59a"); cam(y=-5.6, z=1.3, tz=1.9, vis=4.6, dof=2.5)
@plate
def orman():
    box(0, 15, -.1, 60, 60, .1, mat("#4f7a3a", tex="noise", col2="#3a5f2c", scale=1.5), bevel=0); v = mat("#5a4a48", tex="noise", col2="#40353a", scale=.5); cyl(1.5, 34, 0, 13, 13, v, r2=2.2, v=24); sph(1.5, 34, 13, 2.0, mat("#ff6a1a", emit=6), s=(1, 1, .3)); 
    for i in range(6): blob(1.5 + i * .5, 34, 15 + i * 1.7, 1.6 + i * .45, mat("#6d6470", rough=1), .5)
    for i in range(20):
        r = random.Random(i); x = r.choice((-1, 1)) * r.uniform(1.7, 6); y = r.uniform(1.5, 14); h = r.uniform(2.5, 6); cyl(x, y, 0, .13, h, "#6b5138", r2=.09, v=8)
        for k in range(8): a = k * .785; o = sph(x + math.cos(a) * .7, y + math.sin(a) * .7, h - .05, .85, "#3f8f4a" if k % 2 else "#357a3f", s=(1, .2, .06), seg=12); o.rotation_euler = (0, R(22), a)
    for i in range(16): r = random.Random(i + 40); plant(r.choice((-1, 1)) * r.uniform(1.0, 3), r.uniform(.5, 6), -.2, r.uniform(1.2, 2.4), "#4f7a3a")
    day(2.8, (55, 0, 30), ("#e29a6a", "#ffe0a8"), .8, "#ffd59a"); cam(y=-5.6, z=1.2, tz=1.9, vis=4.6, dof=2.5)
def _misafir():
    room("#7c2f3a", ("#8a5a34", "#6b4224"), w=4.2, wall2="#6e2932"); [box(-2 + i * .4, 1.88, .9, .06, .02, 1.8, "#934552", bevel=0) for i in range(11)]; box(0, 1.86, .86, 4.2, .04, .06, "#e2b84a")
    window(-.0, .95, 1.1, 1.5, curtain="#d9b45a", emit=.4, glass="#1c2c58", night=True); g = mat("#d9b45a", metal=.8, rough=.3); sh = mat("#f3efe6", rough=1)
    for x in (-1.25, 1.25): blob(x, 1.15, .42, .55, sh, .22, s=(.95, .8, .85), sub=4); box(x, 1.45, .3, .85, .25, .95, sh, bevel=.12)
    box(0, .75, .42, .95, .6, .05, mat("#5b3a20", rough=.2)); [box(a, .75 + b, 0, .05, .05, .42, g) for a in (-.42, .42) for b in (-.24, .24)]; cyl(0, .75, .47, .3, .008, "#ffffff", v=32); cyl(-.25, .72, .475, .13, .06, mat("#cfe6ee", rough=.05), r2=.17); [sph(-.25 + random.Random(k).uniform(-.08, .08), .72 + random.Random(k + 5).uniform(-.08, .08), .56, .035, ("#d8412f", "#e8c13a", "#4f8fc0", "#8fbf5a")[k % 4], seg=10) for k in range(9)]
    cyl(0, .5, 2.55, .01, .5, "#d9b45a"); [ (sph(math.cos(a * .785) * .33, .5 + math.sin(a * .785) * .33, 2.42, .045, mat("#ffe6b0", emit=16), seg=12), cyl(math.cos(a * .785) * .33, .5 + math.sin(a * .785) * .33, 2.2, .012, .16, mat("#e8f2ff", rough=.05), v=6)) for a in range(8)]; cyl(0, .5, 2.36, .36, .03, g)
    box(-1.75, 1.7, 0, .7, .35, 2.0, "#4a2c18"); [box(-1.75, 1.5, .5 + k * .45, .6, .04, .02, g) for k in range(3)]; [cyl(-1.95 + i * .13, 1.55, .52 + k * .45, .035, .15, mat("#e8f2ff", rough=.05)) for i in range(4) for k in range(3)]; rug(0, -.3, 2.6, 1.6, "#7a2230", "#d9b45a", "#1f3a63")
    light("POINT", 0, .3, 2.2, 75, "#ffd59a", 1.2); world("#3a2430", st=.4); key(40, "#ffd9a8")
@plate
def misafir(): _misafir(); cam(z=1.45, tz=1.3)
@plate
def misafir_yakin(): _misafir(); cam(x=.15, y=-1.5, z=1.15, tx=-.02, ty=.75, tz=.62, vis=1.35, dof=4, fy=.75)
def _kor(day_=False):
    room("#c9b48c", ("#8a5a34", "#6b4224"), w=2.9, d=1.7, wall2="#b8a27a"); door(.1, 1.66, 1.0, 2.15, "#5b3320", None); box(.1, 1.56, 0, .95, .06, .03, mat("#ffdc8a", emit=14)); light("AREA", .1, 1.35, .08, 14, "#ffcf7a", .6, (70, 0, 0)); box(-1.05, 1.62, 1.35, .45, .03, .6, "#7b4a2a"); box(-1.05, 1.59, 1.4, .36, .03, .5, "#d9d0b8"); box(1.05, 1.62, 1.5, .35, .03, .45, "#7b4a2a"); box(1.05, 1.59, 1.54, .27, .03, .37, "#a8bcc0")
    box(-1.0, 1.4, 0, .6, .35, .8, mat("#6b4224")); cyl(-1.0, 1.4, .8, .07, .25, "#4f8fc0", r2=.04); rug(.1, -.1, 1.1, 2.6, "#7a2230", "#d9b45a", "#1f3a63")
@plate
def koridor(): _kor(); world("#e6d9c0", st=.5); key(80); cam(z=1.45, tz=1.25)
@plate
def koridor_gece(): _kor(); world("#1b2440", st=.55); key(18, "#8fb0ff"); cam(z=1.35, tz=1.25)
def _poset(c1, c2, back, e, seed):
    m = mat(c1, rough=.18, col2=c2, tex="noise", scale=1.2)
    for i in range(13):
        a = i / 13 * 6.283 + .3; r_ = 2.5 + .3 * (i % 2)
        for k in range(4): blob(math.cos(a) * r_ * .8, 1.2 + k * 2.2, 1.7 + math.sin(a) * r_ * 1.1, 1.25, m, .9, s=(1, 1.2, 1), sub=4, sc=.35)
    for i in range(14): r = random.Random(i + seed); blob(r.uniform(-1.6, 1.6), r.uniform(.8, 3), r.uniform(-.1, .12), r.uniform(.18, .4), mat(r.choice((c1, c2, "#f4f4f2", back)), rough=.2), .9, sub=3, sc=.4)
    box(0, 0, -.35, 8, 14, .3, m, bevel=0); sph(0, 11, 2.0, 1.7, mat(back, emit=e * .33)); light("POINT", 0, 8, 2, 190, back, 3); light("AREA", 0, -2.5, 3.4, 90, "#ffffff", 2, (35, 0, 0)); world(c2, st=.5); cam(z=1.4, tz=1.4, vis=3.6)
@plate
def poset1(): _poset("#4f93c9", "#e8eef2", "#dff2ff", 3, 1)
@plate
def poset2(): _poset("#d9a73a", "#c8553a", "#ffe6a8", 3, 2)
@plate
def poset3(): _poset("#8a6a48", "#5f4632", "#ffb45e", 3, 3)
def _desert(deep):
    s = mat("#e6bd78", tex="noise", col2="#d9a95e", scale=.8, rough=1); box(0, 40, -.1, 200, 130, .1, s, bevel=0)
    for i in range(10): r = random.Random(i + 2); blob(r.uniform(-14, 14), 4 + i * 4, -.6, r.uniform(2.5, 5), s, .3, s=(2, 1.1, .4))
    for i, (x, y, h) in enumerate([(-5, 9, 7), (5.2, 11, 9), (-1, 20, 11), (-10, 18, 8), (10, 21, 12), (4, 30, 9)]): building(x, y, 5, 5, h - deep * 2.5, COLS[i], seed=i)
    for x, y in ((-2.2, 5), (2.4, 6.5)): cyl(x, y, 0, .14, 3, "#8a6238", r2=.09, rot=(0, 6, 0)); [setattr(sph(x + .3 + math.cos(k * .9) * .7, y + math.sin(k * .9) * .7, 3.0, .85, "#4f8f45", s=(1, .22, .07), seg=12), "rotation_euler", (0, R(24), k * .9)) for k in range(7)]
    day(3.6, (50, 0, -35), ("#4fa8e8", "#ffe9c0"), .75, "#fff0cf"); cam(y=-5.6, z=1.25, tz=1.7, vis=4.3, dof=2.5)
@plate
def col(): _desert(1)
@plate
def sokak_kum():
    street(cars=False); s = mat("#e6bd78", tex="noise", col2="#d9a95e", scale=.8, rough=1); box(0, 40, -.02, 7.2, 110, .1, s, bevel=0)
    for i in range(16): r = random.Random(i); blob(r.uniform(-3.4, 3.4), 1.6 + i * 1.6, -.1, r.uniform(.9, 1.8), s, .3, s=(1.6, 1.2, .5))
    car(-1.6, 6.5, 80, "#c93b30", -.55); car(1.7, 9.5, -95, "#2f6fb0", -.75); day(3.2, sky=("#7fb6dd", "#ffe4b8"), col="#ffe3b0"); cam(y=-6, z=1.3, tz=1.75, vis=4.3, dof=2.5)
@plate
def bahce():
    box(0, 15, -.1, 60, 60, .1, mat("#6aa84a", tex="noise", col2="#58963c", scale=1.4), bevel=0); [box(-4 + i * .32, 3.4, 0, .2, .05, 1.0 + .06 * (i % 2), "#f3ede0", bevel=.02) for i in range(26)]; box(0, 3.45, .35, 8.4, .05, .1, "#e6dfcf"); box(0, 3.45, .75, 8.4, .05, .1, "#e6dfcf")
    tree(-1.5, 2.6, 3.8, seed=4); blob(.75, 1.0, -.05, .5, mat("#7a5232", tex="noise", col2="#5f3f26", scale=5), .4, s=(1.3, 1, .6)); cyl(.0, .65, .0, .38, .012, "#4a301d"); building(3.5, 8, 6, 5, 6, "#e6b98a", seed=2); building(-5, 9, 5, 5, 6, "#d98e73", seed=3); [plant(x, 2.9, -.1, .8, "#c4643a") for x in (.2, .9, 1.6)]; day(3.2, (50, 0, -30)); cam(y=-5.4, z=1.35, tz=1.4, vis=3.7)
@plate
def kutup():
    ic = mat("#e8f4fb", tex="noise", col2="#cfe6f3", scale=1.2, rough=.6); box(0, 20, -.1, 120, 80, .1, ic, bevel=0)
    for i in range(12): r = random.Random(i); x = r.uniform(-9, 9); blob(x + (2.2 if x > 0 else -2.2), 5 + i * 1.8, 0, r.uniform(1, 2.6), mat("#bfe3f5", rough=.25), .7, s=(.8, .8, 1.5), sub=2)
    blob(.75, .9, -.05, .42, ic, .4, s=(1.3, 1, .6)); cyl(0, .65, 0, .34, .012, "#6fa8c8"); day(2.6, (66, 0, -35), ("#5f8fd0", "#ffe0d8"), .8, "#ffe6d8"); cam(y=-5.4, z=1.35, tz=1.5, vis=3.9)
@plate
def dolap():
    _kor(); box(0, .95, 0, 1.75, .7, 2.35, "#6b4224"); box(0, .72, .08, 1.6, .5, 2.2, "#2b1a0f")
    k = 0
    for z in range(6):
        for i in range(3): r = random.Random(k); k += 1; box(-.5 + i * .5 + r.uniform(-.03, .03), .6, .1 + z * .34, r.uniform(.38, .47), .4, .32, mat(r.choice(("#c99a5e", "#b98748", "#d4aa72"))), rot=r.uniform(-6, 6)); box(-.5 + i * .5, .39, .24 + z * .34, .16, .02, .1, "#f3efe6")
    [box(s * 1.25, .35, 0, .8, .05, 2.3, "#7b4a2a", rot=s * -58) for s in (-1, 1)]; light("POINT", 0, -.6, 2.0, 30, "#ffd59a", 1); world("#1b2440", st=.5); key(35, "#c9d6ff"); cam(z=1.35, tz=1.2)
@plate
def cekmece():
    w = mat("#8a5a34", tex="wood", col2="#7a4c2a", scale=2, rough=.4); box(0, .3, -.1, 7, 7, .1, "#5b3a20", bevel=0); box(0, 0, 0, 1.25, .95, .03, "#c99a62"); [box(a, b, 0, c, d, .28, w) for a, b, c, d in ((0, .5, 1.35, .06), (0, -.5, 1.35, .06), (-.65, 0, .06, 1.0), (.65, 0, .06, 1.0))]
    for i in range(12): r = random.Random(i); box(r.uniform(-.5, .5), r.uniform(-.38, .38), .03, r.uniform(.06, .16), r.uniform(.05, .1), .04, r.choice(("#e8c13a", "#2b2e33", "#d8412f", "#cfd4d8", "#4f8fc0")), rot=r.uniform(0, 180))
    for i in range(5): r = random.Random(i + 60); cyl(r.uniform(-.45, .45), r.uniform(-.3, .3), .06, .028, .12, r.choice(("#c9ced3", "#3f8f4a", "#b5722f")), rot=(90, 0, r.uniform(0, 180)))
    world("#e6d9c0", st=.6); key(30, x=-1, y=-1, z=2, size=1); cam(y=-.75, z=2.0, ty=0, tz=0, vis=1.75, dof=0)

if __name__ == "__main__":
    names, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    names = list(P) if names == "all" else names.split(",")
    if len(sys.argv) > 3: a, b = map(int, sys.argv[3].split("/")); names = names[a::b]
    SM = int(os.environ.get("SM", 40)); K = float(os.environ.get("K", 1))
    for n in names:
        t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); _M.clear(); random.seed(1)
        try: P[n]()
        except Exception as e: print("HATA", n, repr(e)); import traceback; traceback.print_exc(); continue
        s = bpy.context.scene; bpy.ops.preferences.addon_enable(module="cycles"); s.render.engine = "CYCLES"; s.cycles.samples = SM; s.cycles.use_denoising = True; s.cycles.max_bounces = 4; s.cycles.sample_clamp_indirect = 4
        s.render.threads_mode = "FIXED"; s.render.threads = int(os.environ.get("TH", 4)); s.render.resolution_x = int(W * K); s.render.resolution_y = int(H * K); s.view_settings.view_transform = "Standard"; s.view_settings.look = "None"
        s.render.image_settings.file_format = "JPEG"; s.render.image_settings.quality = 94; s.render.filepath = os.path.join(out, n + ".jpg")
        dg = bpy.context.evaluated_depsgraph_get(); c = s.camera; M = c.calc_matrix_camera(dg, x=W, y=H) @ c.matrix_world.inverted()
        json.dump([list(r) for r in M], open(os.path.join(out, n + ".json"), "w")); bpy.ops.render.render(write_still=True); print("OK", n, round(time.time() - t0, 1), flush=True)
