import bpy, sys, time, random, math
eng = sys.argv[-2]; out = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
random.seed(3)

def mat(name, col, emit=0.0, rough=0.8):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    return m

def box(loc, size, m, rot=0):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=(0, 0, rot))
    o = bpy.context.object; o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); o.data.materials.append(m)
    bev = o.modifiers.new("b", "BEVEL"); bev.width = 0.06; bev.segments = 2
    return o

road = mat("road", (0.05, 0.055, 0.06), rough=0.35)
walk = mat("walk", (0.25, 0.25, 0.26))
wins = mat("win", (1.0, 0.65, 0.3), emit=4)
lamp = mat("lamp", (1.0, 0.75, 0.45), emit=25)
cols = [(0.35, 0.33, 0.3), (0.22, 0.28, 0.32), (0.4, 0.3, 0.25), (0.28, 0.3, 0.27)]
box((0, 0, -0.05), (200, 10, 0.1), road)
for s in (-1, 1):
    box((0, s * 7, 0.05), (200, 4, 0.3), walk)
    x = -60
    while x < 60:
        w = random.uniform(6, 11); h = random.uniform(8, 26); d = 10
        b = box((x + w / 2, s * (9 + d / 2), h / 2), (w - 0.4, d, h), mat("b", random.choice(cols)))
        for fy in range(2, int(h) - 1, 3):
            for fx in range(int(w // 2.5)):
                if random.random() < 0.18:
                    box((x + 1.2 + fx * 2.5, s * 8.95, fy), (1.1, 0.1, 1.4), wins)
        x += w
    for lx in range(-50, 60, 16):
        box((lx, s * 5.6, 2.5), (0.15, 0.15, 5), mat("pole", (0.1, 0.1, 0.1)))
        box((lx, s * 5.2, 5), (0.6, 0.9, 0.15), lamp)
        bpy.ops.object.light_add(type="SPOT", location=(lx, s * 5.2, 4.9)); L = bpy.context.object
        L.data.energy = 1500; L.data.color = (1, 0.7, 0.4); L.data.spot_size = 1.6; L.data.spot_blend = 0.8
# araba
car = mat("car", (0.5, 0.05, 0.04), rough=0.3)
box((4, -2.2, 0.8), (4.2, 1.9, 0.9), car); box((3.7, -2.2, 1.55), (2.2, 1.7, 0.7), car)
# ay ışığı + dünya
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(60), 0, math.radians(30))); s = bpy.context.object
s.data.energy = 0.4; s.data.color = (0.5, 0.65, 1.0)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.01, 0.015, 0.03, 1)
# kamera
bpy.ops.object.camera_add(location=(-14, 1.5, 2.2), rotation=(math.radians(86), 0, math.radians(-78)))
sc.camera = bpy.context.object; sc.camera.data.lens = 28
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
if eng == "eevee":
    sc.render.engine = "BLENDER_EEVEE"
else:
    sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.cycles.device = "CPU"
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.render.filepath = out
t = time.time(); bpy.ops.render.render(write_still=True); print("RENDER", eng, round(time.time() - t, 1))
