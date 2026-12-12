#!/usr/bin/env python3
"""ZOMBİ SALGINI — sinematik film renderer'ı. 3D plakalar (film3d/plates) + 2D karakterler + ışık + altyazı + ses.
Kullanım: python3 render_film.py <bölüm_no> <tr|en> <çıktı.mp4> [--preview DIR] [--frames a,b,c]"""
import os, sys, math, json, random, subprocess, wave, runpy
import numpy as np, cairo
import render_scale as R
from render_scale import rrect
from render_v2 import limb, shoe, RED, RED_D, JEAN, JEAN_L
import render_long as L
import story_voice as SV

ROOT = os.path.dirname(os.path.abspath(__file__))
PL_DIR = os.path.join(ROOT, "film3d", "plates")
VERT = os.environ.get("ORIENT", "h") == "v"     # Zombi filmi: yatay 16:9 (varsayılan). Dikey Shorts için ORIENT=v
W, H, FPS, SR = (720, 1280, 24, 44100) if VERT else (1280, 720, int(os.environ.get("FPS", "30")), 44100)
PW, PH = 1920, 1080
K = max(W / PW, H / PH)
MAXD = 177.5
USE3D = os.environ.get("CHARS3D", "0") == "1"   # Shorts: 3 dakikanın altında kal
PRE = 1.12                      # plakalar bu oranda ön-ölçeklenir (zoom payı)
BAR = 0 if VERT else 40         # sinema bantları
FONT = "Poppins"

WHO = {"an": "anlatici", "k": "komur", "n": "nermin", "d": "deniz", "h": "hikmet", "e": "emre", "a": "anne", "r": "radyo", "ad": "adam", "z": "zombi"}
NAMES = {"tr": dict(komur="KÖMÜR", nermin="NERMİN TEYZE", deniz="DENİZ", hikmet="HİKMET USTA", emre="EMRE", anne="ANNE", radyo="RADYO", adam="ADAM", zombi="???"),
         "en": dict(komur="INKY", nermin="MRS. NORA", deniz="DANA", hikmet="WALT", emre="JOSH", anne="MOM", radyo="RADIO", adam="MAN", zombi="???")}
NCOL = dict(komur=(0.95, 0.3, 0.3), nermin=(0.75, 0.6, 0.9), deniz=(0.45, 0.85, 0.55), hikmet=(1.0, 0.62, 0.2), emre=(0.45, 0.65, 1.0),
            anne=(0.95, 0.95, 0.95), radyo=(0.75, 0.75, 0.75), adam=(0.8, 0.8, 0.8), zombi=(0.7, 0.9, 0.6))
SERIES = dict(tr="ZOMBİ SALGINI", en="ZOMBIE OUTBREAK")

# ------------------------------------------------------------------ karakter görünüşleri
APP = {
    "komur": dict(head=(0.05, 0.05, 0.06), top=RED, top_d=RED_D, legs=JEAN, legs_l=JEAN_L, hair=None, black=True),
    "nermin": dict(head=(0.93, 0.83, 0.72), top=(0.46, 0.3, 0.56), top_d=(0.34, 0.2, 0.42), legs=(0.32, 0.28, 0.27), hair=("bun", (0.78, 0.78, 0.78))),
    "deniz": dict(head=(0.6, 0.42, 0.3), top=(0.22, 0.45, 0.3), top_d=(0.15, 0.32, 0.2), legs=(0.14, 0.14, 0.17), hair=("short", (0.09, 0.07, 0.06)), lamp=True),
    "hikmet": dict(head=(0.86, 0.7, 0.57), top=(0.92, 0.45, 0.1), top_d=(0.75, 0.32, 0.05), legs=(0.2, 0.2, 0.24), hair=("bald", (0.9, 0.9, 0.9)), stache=True),
    "emre": dict(head=(0.9, 0.76, 0.62), top=(0.2, 0.36, 0.72), top_d=(0.13, 0.25, 0.55), legs=JEAN, hair=("messy", (0.35, 0.22, 0.12))),
    "anne": dict(head=(0.93, 0.8, 0.68), top=(0.93, 0.95, 0.96), top_d=(0.75, 0.82, 0.85), legs=(0.88, 0.9, 0.92), hair=("long", (0.4, 0.25, 0.14)), glasses=True),
    "ad": dict(head=(0.88, 0.74, 0.6), top=(0.33, 0.31, 0.29), top_d=(0.22, 0.2, 0.19), legs=(0.18, 0.18, 0.2), hair=("short", (0.55, 0.55, 0.55))),
}
ZPAL = [(0.45, 0.2, 0.18), (0.25, 0.3, 0.42), (0.38, 0.36, 0.3), (0.2, 0.35, 0.25), (0.5, 0.45, 0.2), (0.3, 0.25, 0.35), (0.55, 0.55, 0.5)]
ZHAIR = [("short", (0.15, 0.12, 0.1)), ("long", (0.3, 0.2, 0.12)), ("bald", (0, 0, 0)), ("messy", (0.4, 0.4, 0.38)), ("bun", (0.6, 0.6, 0.6))]

def zombify(a):
    z = dict(a); mix = lambda c, k: tuple(c[i] * (1 - k) + (0.47, 0.55, 0.47)[i] * k for i in range(3))
    z["head"] = mix(a["head"], 0.65) if not a.get("black") else (0.3, 0.36, 0.3)
    dk = lambda c: tuple(v * 0.55 for v in c)
    z["top"], z["top_d"], z["legs"] = dk(a["top"]), dk(a.get("top_d", a["top"])), dk(a["legs"])
    z["black"] = False; z["zombie"] = True; z["lamp"] = False
    return z

def generic_zombie(seed):
    rg = random.Random(seed)
    c = rg.choice(ZPAL)
    return zombify(dict(head=rg.choice([(0.92, 0.8, 0.68), (0.7, 0.52, 0.38), (0.85, 0.7, 0.55)]), top=c, top_d=tuple(v * 0.75 for v in c),
                        legs=rg.choice([(0.2, 0.2, 0.25), JEAN, (0.3, 0.27, 0.22)]), hair=rg.choice(ZHAIR)))

# ------------------------------------------------------------------ çizim
def ellipse(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, 0.01), max(ry, 0.01)); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

GLOW = []      # zombi göz parlamaları (cihaz koordinatı)
BEAMS = []     # fener ışınları (cihaz koordinatı)

def person(ctx, x, gy, h, t, ap, expr="neutral", pose="idle", face=1, walking=False, seed=0):
    if h < 6: return
    zombie = ap.get("zombie", False)
    if zombie and pose == "idle": pose = "zombie"
    ol = max(1.0, 0.0065 * h)
    ctx.save()
    ctx.translate(x, gy); ctx.scale(face, 1)
    if zombie:
        ctx.rotate(math.sin(t * 1.3 + seed) * 0.05 + 0.07); ctx.translate(math.sin(t * 0.9 + seed) * 0.01 * h, 0)
    if expr in ("scared",) and not zombie:
        ctx.translate(math.sin(t * 47) * 0.004 * h, 0)
    bob = math.sin(t * 2.0 + seed) * 0.004 * h
    r = 0.125 * h; cy = -h + r + bob; neck = cy + r * 0.95; sh = neck + 0.03 * h; hip = -0.43 * h; ankle = -0.05 * h
    outline = (0.02, 0.02, 0.03) if zombie else (1, 1, 1)
    # bacaklar
    jw = 0.078 * h
    ph = t * 7 + seed
    for d in (-1, 1):
        sw = math.sin(ph + (0 if d < 0 else math.pi)) * 0.06 * h if walking or zombie and walking else 0
        lift = max(0, math.cos(ph + (0 if d < 0 else math.pi))) * 0.03 * h if walking else 0
        limb(ctx, [(d * 0.035 * h, hip), (d * 0.115 * h + sw, ankle - lift)], jw, ap["legs"], ol)
        if ap.get("black"):
            shoe(ctx, d * 0.115 * h + sw, -lift, h, d, ol)
        else:
            ellipse(ctx, d * 0.13 * h + sw, -0.025 * h - lift, 0.07 * h, 0.03 * h)
            ctx.set_source_rgb(*((0.12, 0.1, 0.09) if not zombie else (0.15, 0.15, 0.13))); ctx.fill()
    # gövde
    tw_top, tw_bot = 0.085 * h, 0.08 * h
    ctx.new_path(); ctx.move_to(-tw_top, sh + 0.02 * h)
    ctx.curve_to(-tw_top, sh - 0.01 * h, -tw_top * 0.6, sh - 0.015 * h, 0, sh - 0.015 * h)
    ctx.curve_to(tw_top * 0.6, sh - 0.015 * h, tw_top, sh - 0.01 * h, tw_top, sh + 0.02 * h)
    if zombie:   # yırtık etek
        ctx.line_to(tw_bot, hip + 0.06 * h)
        for i in range(6):
            xx = tw_bot - (i + 1) * 2 * tw_bot / 6
            ctx.line_to(xx + tw_bot / 6, hip + (0.02 if i % 2 else 0.09) * h)
        ctx.line_to(-tw_bot, hip + 0.06 * h)
    else:
        ctx.line_to(tw_bot, hip + 0.035 * h); ctx.line_to(-tw_bot, hip + 0.035 * h)
    ctx.close_path()
    ctx.set_source_rgb(*outline); ctx.set_line_width(ol * (4.2 if not zombie else 2.5)); ctx.stroke_preserve()
    ctx.set_source_rgb(*ap["top"]); ctx.fill_preserve(); ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(ol * 2); ctx.stroke()
    # kollar
    sway = math.sin(t * 2.2 + seed) * 0.012 * h
    Lp, Rp = (-0.07 * h, sh + 0.02 * h), (0.07 * h, sh + 0.02 * h)
    if pose == "arms_up":
        b = math.sin(t * 6) * 0.02 * h
        arms = [[Lp, (-0.16 * h, sh - 0.06 * h), (-0.22 * h, sh - 0.19 * h + b)], [Rp, (0.16 * h, sh - 0.06 * h), (0.22 * h, sh - 0.19 * h - b)]]
    elif pose == "wave":
        a = -1.3 + math.sin(t * 9) * 0.35; ex, ey = 0.18 * h, sh - 0.01 * h
        arms = [[Lp, (-0.13 * h, sh + 0.13 * h), (-0.15 * h, sh + 0.25 * h + sway)], [Rp, (ex, ey), (ex + math.cos(a) * 0.14 * h, ey + math.sin(a) * 0.14 * h)]]
    elif pose == "hands_head":
        arms = [[Lp, (-0.21 * h, sh + 0.01 * h), (-r * 1.02, cy + 0.25 * r)], [Rp, (0.21 * h, sh + 0.01 * h), (r * 1.02, cy + 0.25 * r)]]
    elif pose == "point":
        arms = [[Lp, (-0.13 * h, sh + 0.13 * h), (-0.15 * h, sh + 0.25 * h + sway)], [Rp, (0.17 * h, sh + 0.06 * h), (0.31 * h, sh)]]
    elif pose == "flash":
        aim = math.sin(t * 1.1 + seed) * 0.01 * h
        arms = [[Lp, (-0.13 * h, sh + 0.13 * h), (-0.12 * h, sh + 0.25 * h + sway)], [Rp, (0.16 * h, sh + 0.08 * h), (0.3 * h, sh + 0.06 * h + aim)]]
    elif pose == "zombie":
        a1 = math.sin(t * 1.7 + seed) * 0.02 * h
        arms = [[Lp, (0.1 * h, sh + 0.05 * h), (0.3 * h, sh + 0.04 * h + a1)], [Rp, (0.18 * h, sh + 0.07 * h), (0.36 * h, sh + 0.08 * h - a1)]]
    else:
        arms = [[Lp, (-0.13 * h, sh + 0.13 * h), (-0.15 * h, sh + 0.25 * h + sway)], [Rp, (0.13 * h, sh + 0.13 * h), (0.15 * h, sh + 0.25 * h - sway)]]
    for a in arms:
        limb(ctx, a, 0.052 * h, ap["top"], ol)
        (x1, y1), (x2, y2) = a[-2], a[-1]
        ln = math.hypot(x2 - x1, y2 - y1) or 1; ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
        ctx.move_to(x2 - ux * 0.035 * h, y2 - uy * 0.035 * h); ctx.line_to(x2 - ux * 0.012 * h, y2 - uy * 0.012 * h)
        ctx.set_source_rgb(*ap.get("top_d", ap["top"])); ctx.set_line_width(0.052 * h); ctx.stroke()
        ctx.arc(x2 + ux * 0.012 * h, y2 + uy * 0.012 * h, 0.03 * h, 0, 2 * math.pi)
        ctx.set_source_rgb(*outline); ctx.set_line_width(ol * 3); ctx.stroke_preserve()
        ctx.set_source_rgb(*(ap["head"] if not ap.get("black") else (0.05, 0.05, 0.06))); ctx.fill()
    if pose == "flash":
        hx, hy = arms[1][-1]
        ctx.save(); ctx.translate(hx, hy); ctx.rotate(-0.05)
        rrect(ctx, -0.02 * h, -0.025 * h, 0.12 * h, 0.05 * h, 0.01 * h); ctx.set_source_rgb(0.25, 0.25, 0.27); ctx.fill()
        ctx.arc(0.1 * h, 0, 0.03 * h, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.97, 0.85); ctx.fill()
        ex, ey = ctx.user_to_device(0.11 * h, 0); dx, dy = ctx.user_to_device(0.6 * h, 0)
        ctx.restore()
        BEAMS.append((ex, ey, dx - ex, dy - ey, h))
    # kafa
    ctx.arc(0, cy, r + ol * 1.8, 0, 2 * math.pi); ctx.set_source_rgb(*outline); ctx.fill()
    hair = ap.get("hair")
    if hair and hair[0] == "long":
        rrect(ctx, -r * 1.12, cy - r * 0.9, r * 2.24, r * 2.3, r * 0.6); ctx.set_source_rgb(*hair[1]); ctx.fill()
    ctx.arc(0, cy, r, 0, 2 * math.pi); ctx.set_source_rgb(*ap["head"]); ctx.fill()
    if hair:
        st, hc = hair; ctx.set_source_rgb(*hc)
        if st == "bun":
            ctx.arc(0, cy - r * 0.35, r * 1.0, math.pi * 1.05, math.pi * 1.95); ctx.close_path(); ctx.fill(); ctx.arc(-r * 0.1, cy - r * 1.15, r * 0.38, 0, 2 * math.pi); ctx.fill()
        elif st == "short" or st == "long":
            ctx.arc(0, cy, r * 1.04, math.pi * 1.02, math.pi * 1.98); ctx.arc_negative(r * 0.1, cy - r * 0.2, r * 0.75, math.pi * 1.9, math.pi * 1.15); ctx.close_path(); ctx.fill()
        elif st == "messy":
            for i in range(7):
                a = math.pi * (1.0 + i / 6.0); ctx.arc(math.cos(a) * r * 0.85, cy + math.sin(a) * r * 0.85, r * 0.32, 0, 2 * math.pi); ctx.fill()
        elif st == "bald":
            for d in (-1, 1): ellipse(ctx, d * r * 0.92, cy + r * 0.05, r * 0.16, r * 0.32); ctx.fill()
    if ap.get("lamp"):
        rrect(ctx, -r * 0.3, cy - r * 0.98, r * 0.6, r * 0.3, r * 0.08); ctx.set_source_rgb(0.15, 0.15, 0.15); ctx.fill()
        ctx.arc(0, cy - r * 0.83, r * 0.12, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 0.85); ctx.fill()
    # yüz
    if zombie:
        for side in (-1, 1):
            ex, ey = side * 0.37 * r + 0.07 * r, cy - 0.06 * r
            ellipse(ctx, ex, ey, 0.2 * r, 0.24 * r); ctx.set_source_rgb(0.08, 0.1, 0.08); ctx.fill()
            ellipse(ctx, ex, ey, 0.13 * r, 0.16 * r); ctx.set_source_rgb(0.85, 0.95, 0.7); ctx.fill()
            gx, gy2 = ctx.user_to_device(ex, ey); GLOW.append((gx, gy2, r * abs(ctx.get_matrix()[0])))
        ellipse(ctx, 0.08 * r, cy + 0.48 * r, 0.22 * r, 0.12 * r + 0.04 * r * abs(math.sin(t * 2 + seed))); ctx.set_source_rgb(0.08, 0.05, 0.05); ctx.fill()
    elif ap.get("black"):
        L.eyes(ctx, 0, cy, r, t + seed, expr); L.mouth(ctx, 0, cy, r, t, expr)
    else:
        face_eyes(ctx, 0, cy, r, t + seed, expr)
    if ap.get("glasses") and not zombie:
        ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.set_line_width(r * 0.06)
        for side in (-1, 1): ctx.arc(side * 0.37 * r + 0.07 * r, cy - 0.06 * r, 0.24 * r, 0, 2 * math.pi); ctx.stroke()
    if ap.get("stache"):
        ellipse(ctx, 0.08 * r, cy + 0.33 * r, 0.3 * r, 0.09 * r); ctx.set_source_rgb(0.92, 0.92, 0.92); ctx.fill()
    ctx.restore()

def face_eyes(ctx, x, cy, r, t, expr):
    blink = (t % 3.9) < 0.11
    big = {"surprised": 1.25, "scared": 1.3}.get(expr, 1.0)
    for side in (-1, 1):
        ex, ey = x + side * 0.37 * r + 0.07 * r, cy - 0.06 * r
        if expr in ("happy", "laugh"):
            ctx.set_source_rgb(0.05, 0.05, 0.05); ctx.set_line_width(0.08 * r); ctx.arc(ex, ey + 0.05 * r, 0.14 * r, math.pi * 1.1, math.pi * 1.9); ctx.stroke(); continue
        if expr == "sleep":
            ctx.set_source_rgb(0.05, 0.05, 0.05); ctx.set_line_width(0.07 * r); ctx.arc(ex, ey, 0.14 * r, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke(); continue
        ellipse(ctx, ex, ey, 0.11 * r * big, (0.15 if not blink else 0.02) * r * big); ctx.set_source_rgb(0.05, 0.05, 0.05); ctx.fill()
        if not blink:
            ctx.arc(ex + 0.03 * r, ey - 0.05 * r, 0.035 * r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.set_source_rgb(0.1, 0.07, 0.05); ctx.set_line_width(0.06 * r)
        if expr == "angry":
            ctx.move_to(ex - side * 0.2 * r, ey - 0.32 * r); ctx.line_to(ex + side * 0.12 * r, ey - 0.2 * r); ctx.stroke()
        elif expr in ("worried", "scared"):
            ctx.move_to(ex - side * 0.18 * r, ey - 0.22 * r); ctx.line_to(ex + side * 0.15 * r, ey - 0.33 * r); ctx.stroke()
    mx, my = x + 0.08 * r, cy + 0.45 * r
    ctx.set_source_rgb(0.12, 0.06, 0.05)
    if expr in ("scared", "surprised"):
        ellipse(ctx, mx, my, 0.1 * r, 0.13 * r); ctx.fill()
    elif expr == "laugh":
        ctx.move_to(mx - 0.22 * r, my - 0.04 * r); ctx.curve_to(mx - 0.2 * r, my + 0.25 * r, mx + 0.2 * r, my + 0.25 * r, mx + 0.22 * r, my - 0.04 * r); ctx.close_path(); ctx.fill()
    else:
        ctx.set_line_width(0.05 * r)
        k = {"happy": 0.1, "angry": -0.05, "worried": -0.07}.get(expr, 0.0)
        ctx.move_to(mx - 0.15 * r, my); ctx.curve_to(mx - 0.05 * r, my + k * r, mx + 0.05 * r, my + k * r, mx + 0.15 * r, my); ctx.stroke()


# ------------------------------------------------------------------ 3D karakter spriteları (film3d/chars)
CH_DIR = os.path.join(ROOT, "film3d", "chars")
_SPR, _SMETA = {}, {}
def sprite_meta(name):
    if name not in _SMETA:
        fp = os.path.join(CH_DIR, name, "meta.json")
        _SMETA[name] = json.load(open(fp)) if os.path.exists(fp) else None
    return _SMETA[name]

def sprite(name, clip, i):
    k = (name, clip, i)
    if k not in _SPR:
        fp = os.path.join(CH_DIR, name, clip, f"{i:02d}.png")
        _SPR[k] = cairo.ImageSurface.create_from_png(fp) if os.path.exists(fp) else None
    return _SPR[k]

def sprite_name(o, seed):
    n = o["name"]
    if n == "z": return f"z{int(seed) % 4}"
    return n

def pick_clip(name, o, walking, speaking):
    if name.startswith("z") and name[1:].isdigit() or name.endswith("_z"):
        return "zwalk" if walking else "zombie"
    if walking: return "walk"
    if o["pose"] in ("flash", "point", "wave", "arms_up", "hands_head"): return o["pose"]
    if o["expr"] == "scared": return "scared"
    if speaking: return "talk"
    return "idle"

def sprite_person(ctx, name, o, x, y, h, t, walking, speaking, seed):
    m = sprite_meta(name)
    if not m: return False
    clip = pick_clip(name, o, walking, speaking)
    if clip not in m["clips"]: clip = "zombie" if "zombie" in m["clips"] else "idle"
    nfr = len(m["clips"][clip]); fi = int(t * 12 + seed * 5) % nfr
    srf = sprite(name, clip, fi)
    if srf is None: return False
    sw, sh = srf.get_width(), srf.get_height()
    fx, fy = m["foot"][0] * sw, m["foot"][1] * sh
    ph = (m["foot"][1] - m["top"][1]) * sh
    sc_ = h / ph
    mir = 1 if o["face"] == 1 else -1
    DSC = abs(ctx.get_matrix().xx)
    # temas gölgesi
    ctx.save(); ctx.translate(x, y); ctx.scale(h * 0.2, h * 0.035)
    gp = cairo.RadialGradient(0, 0, 0, 0, 0, 1); gp.add_color_stop_rgba(0, 0, 0, 0, 0.55); gp.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(gp); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.fill(); ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.scale(sc_ * mir, sc_); ctx.translate(-fx, -fy)
    ctx.set_source_surface(srf, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint()
    info = m["clips"][clip][fi]
    def dev(px, py):
        return ctx.user_to_device(px * sw, py * sh)
    if "eyes" in info:
        for ex, ey in info["eyes"]:
            gx, gy2 = dev(ex, ey); GLOW.append((gx, gy2, h * DSC * 0.11))
    if "beam" in info:
        bx, by = dev(*info["beam"]); dx, dy = ctx.user_to_device_distance(-0.6 * ph, 0.05 * ph)
        BEAMS.append((bx, by, dx, dy, h))
    ctx.restore()
    return True

# ------------------------------------------------------------------ cast ayrıştırma
def parse_cast(s):
    out = []
    for i, tok in enumerate(s.split()):
        parts = tok.split("/")
        name, spot = parts[0].split("@")
        o = dict(name=name, spot=spot, expr="neutral", pose="idle", face=1, dx=0.0, move=0.0, scale=1.0, idx=i)
        for p in parts[1:]:
            if p in ("flash", "point", "hands_head", "arms_up", "wave", "zombie"): o["pose"] = p
            elif p == "walk": o["walkflag"] = True
            elif p.startswith("f") and p[1:].lstrip("-").isdigit(): o["face"] = int(p[1:])
            elif p.startswith("x") and len(p) > 1: o["dx"] = float(p[1:])
            elif p.startswith("m") and len(p) > 1 and p[1] in "+-0123456789": o["move"] = float(p[1:])
            elif p.startswith("s") and len(p) > 1 and p[1].isdigit(): o["scale"] = float(p[1:])
            else: o["expr"] = p
        out.append(o)
    return out

def appearance(name, seed):
    if name == "z": return generic_zombie(seed)
    if name.endswith("_z"): return zombify(APP[name[:-2]])
    return APP[name]

# ------------------------------------------------------------------ plakalar
_PL, _HL = {}, {}
META = json.load(open(os.path.join(PL_DIR, "spots.json"))) if os.path.exists(os.path.join(PL_DIR, "spots.json")) else {}

def plate(name):
    if name in _PL: return _PL[name], _HL[name]
    import cv2
    fp = os.path.join(PL_DIR, META.get(name, {}).get("file", "yok.png"))
    img = cv2.imread(fp) if os.path.exists(fp) else np.full((PH, PW, 3), 30, np.uint8)
    sw, sh = int(PW * K * PRE), int(PH * K * PRE)
    img = cv2.resize(img, (sw, sh), interpolation=cv2.INTER_AREA)
    lum = img.max(axis=2).astype(np.float32) / 255
    a = np.clip((lum - 0.55) / 0.35, 0, 1)
    a = cv2.GaussianBlur(a, (0, 0), 2.0)
    def surf(rgb, alpha):
        arr = np.zeros((sh, sw, 4), np.uint8)
        arr[..., :3] = (rgb.astype(np.float32) * alpha[..., None]).astype(np.uint8); arr[..., 3] = (alpha * 255).astype(np.uint8)
        return arr
    base = np.zeros((sh, sw, 4), np.uint8); base[..., :3] = img; base[..., 3] = 255
    hl = surf(img, a)
    s1 = cairo.ImageSurface.create_for_data(memoryview(base), cairo.FORMAT_ARGB32, sw, sh)
    s2 = cairo.ImageSurface.create_for_data(memoryview(hl), cairo.FORMAT_ARGB32, sw, sh)
    _PL[name], _HL[name] = (s1, base), (s2, hl)
    dfp = os.path.join(PL_DIR, META.get(name, {}).get("depth", "yok.png"))
    if os.path.exists(dfp):
        d = cv2.imread(dfp, cv2.IMREAD_UNCHANGED).astype(np.float32)
        d = cv2.resize(d, (sw, sh), interpolation=cv2.INTER_AREA)
        lo, hi = np.percentile(d, 2), np.percentile(d, 98)
        d = np.clip((d - lo) / max(hi - lo, 1e-3), 0, 1)
        d = cv2.GaussianBlur(d, (0, 0), 2.5)
        _DP[name] = (d - float(np.median(d))).astype(np.float32)
    return _PL[name], _HL[name]

_DP, _GRID, _KEEP = {}, {}, []
PAR_A = float(os.environ.get("PARALLAX", "34"))   # derinlik paralaksı (plaka pikseli, 1920 uzayında)

def depth_at(name, x, y):
    D = _DP.get(name)
    if D is None: return 0.0
    sh, sw = D.shape; f = K * PRE
    return float(D[min(sh - 1, max(0, int(y * f))), min(sw - 1, max(0, int(x * f)))])

def plate_frame(name, u, dz, cx, cy):
    """Derinlik haritasıyla 2.5D paralaks: yakın pikseller kamera kaymasıyla daha çok kayar, dolly'de daha çok büyür."""
    (s1, base), (s2, hl) = plate(name)
    D = _DP.get(name)
    if D is None or (abs(u) < 0.3 and abs(dz) < 1e-4): return s1, s2
    import cv2
    sh, sw = D.shape; f = K * PRE
    if (sw, sh) not in _GRID:
        gx, gy = np.meshgrid(np.arange(sw, dtype=np.float32), np.arange(sh, dtype=np.float32)); _GRID[(sw, sh)] = (gx, gy)
    gx, gy = _GRID[(sw, sh)]
    mx = gx - D * (u * f) - (gx - cx * f) * D * dz
    my = gy - (gy - cy * f) * D * dz
    b2 = cv2.remap(base, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    h2 = cv2.remap(hl, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    _KEEP[:] = [b2, h2]
    return (cairo.ImageSurface.create_for_data(memoryview(b2), cairo.FORMAT_ARGB32, sw, sh),
            cairo.ImageSurface.create_for_data(memoryview(h2), cairo.FORMAT_ARGB32, sw, sh))

# ------------------------------------------------------------------ hazır dokular
def make_textures():
    rg = np.random.default_rng(7)
    grains = []
    for i in range(6):
        n = rg.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)
        arr = np.zeros((H // 2, W // 2, 4), np.uint8); al = 9
        arr[..., 0] = arr[..., 1] = arr[..., 2] = (n.astype(np.uint16) * al // 255).astype(np.uint8); arr[..., 3] = al
        grains.append((cairo.ImageSurface.create_for_data(memoryview(arr), cairo.FORMAT_ARGB32, W // 2, H // 2), arr))
    import cv2
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.68)) ** 2)
    va = (np.clip((d - 0.55) / 0.6, 0, 1) ** 1.6 * 210).astype(np.uint8)
    varr = np.zeros((H, W, 4), np.uint8); varr[..., 3] = va
    vig = (cairo.ImageSurface.create_for_data(memoryview(varr), cairo.FORMAT_ARGB32, W, H), varr)
    fog = rg.random((H // 8, W // 4)).astype(np.float32)
    fog = cv2.GaussianBlur(fog, (0, 0), 6); fog = (fog - fog.min()) / (np.ptp(fog) + 1e-6)
    fog = cv2.resize(fog, (W * 2 // 2, H // 2))
    vy = np.sin(np.linspace(0, np.pi, H // 2)) ** 1.5
    fx_ = np.minimum(1, np.minimum(np.linspace(0, 6, W), np.linspace(6, 0, W)))
    fa = (fog * vy[:, None] * fx_[None, :] * 90).astype(np.uint8)
    farr = np.zeros((H // 2, W, 4), np.uint8); farr[..., 0] = farr[..., 1] = farr[..., 2] = (fa.astype(np.uint16) * 200 // 255).astype(np.uint8); farr[..., 3] = fa
    fogs = (cairo.ImageSurface.create_for_data(memoryview(farr), cairo.FORMAT_ARGB32, W, H // 2), farr)
    rain = []
    for k in range(2):
        rs = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(rs)
        c.set_line_width(1.2)
        for _ in range(260):
            x = rg.random() * W; y = rg.random() * H; ln = 14 + rg.random() * 22
            c.set_source_rgba(0.75, 0.8, 0.9, 0.18 + rg.random() * 0.2); c.move_to(x, y); c.line_to(x - ln * 0.18, y + ln); c.stroke()
        rain.append(rs)
    return dict(grains=grains, vig=vig, fog=fogs, rain=rain, dark=cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H))

# ------------------------------------------------------------------ yazı
def tx(ctx, s, cx, y, size, fill=(1, 1, 1), stroke=(0, 0, 0), sw=None, alpha=1.0, weight=cairo.FONT_WEIGHT_BOLD, align="center"):
    ctx.save(); ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, weight); ctx.set_font_size(size)
    e = ctx.text_extents(s); x = cx - e.x_advance / 2 if align == "center" else cx
    ctx.move_to(x, y); ctx.text_path(s)
    if stroke and sw != 0:
        ctx.set_source_rgba(*stroke, alpha); ctx.set_line_width(sw or size * 0.16); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgba(*fill, alpha); ctx.fill(); ctx.restore()
    return e.x_advance

def wrap(ctx, s, size, maxw, weight=cairo.FONT_WEIGHT_BOLD):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, weight); ctx.set_font_size(size)
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if ctx.text_extents(t).x_advance > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    if cur: lines.append(cur)
    return lines

# ------------------------------------------------------------------ zaman çizelgesi
def load_ep(n):
    ep = None
    for f in (("ya_a.py",) if n >= 100 else ("zf_a.py", "zf_b.py")):
        E = runpy.run_path(os.path.join(ROOT, "episodes", f))["EPS"]
        if n in E: ep = E[n]
    if ep is None: raise SystemExit("bölüm yok")
    X = runpy.run_path(os.path.join(ROOT, "episodes", "zf_extra.py"))["EXTRA"].get(n, [])
    if n < 100 and not VERT:   # yatay film: 3:10+ için ek sahneler
        X = X + runpy.run_path(os.path.join(ROOT, "episodes", "zf_extra2.py"))["EXTRA2"].get(n, [])
    shots = list(ep["shots"]); last = {}
    for anchor, shot in X:
        if shot is None: continue
        if anchor in last: i = last[anchor]
        else:
            i = next((k for k, s in enumerate(shots) if anchor in s.get("tr", "")), None)
            if i is None: print("ANCHOR YOK", n, anchor); continue
        shots.insert(i + 1, shot); last[anchor] = i + 1
    return dict(ep, shots=shots)

def mimic(x):
    """Taklit sesi: aslı + alçak perdeli gecikmeli ikinci ses + yankı + cızırtı + titreme."""
    x = x.astype(np.float32)
    n = len(x); idx = np.arange(int(n / 0.86)) * 0.86
    low = np.interp(idx, np.arange(n), x)[: n + int(0.09 * SR)]
    y = np.zeros(max(n, len(low)) + int(0.9 * SR), np.float32)
    y[:n] += x * 0.85
    d = int(0.075 * SR); y[d:d + len(low)] += low[: len(y) - d] * 0.55
    for k, g in ((0.19, 0.32), (0.37, 0.2), (0.61, 0.12)):
        o = int(k * SR); y[o:o + n] += x * g
    tt = np.arange(len(y)) / SR
    y *= (0.82 + 0.18 * np.sin(2 * math.pi * 7.5 * tt)).astype(np.float32)
    rg = np.random.default_rng(len(x))
    cr = (rg.random(len(y)) < 0.0009).astype(np.float32) * rg.normal(0, 0.25, len(y)).astype(np.float32)
    y += cr + rg.normal(0, 0.004, len(y)).astype(np.float32)
    return (y / (np.abs(y).max() + 1e-6) * 0.62).astype(np.float32)

def word_times(text, x, t0):
    """Kelimelerin başlangıç zamanları (ses zarfına göre orantılı)."""
    a = np.abs(x); fr = int(0.02 * SR)
    env = np.array([a[i:i + fr].mean() for i in range(0, len(a), fr)]) if len(a) else np.zeros(1)
    on = np.where(env > env.max() * 0.08)[0] if env.max() > 0 else np.array([0])
    s, e = (on[0] * 0.02, on[-1] * 0.02 + 0.02) if len(on) else (0, len(x) / SR)
    words = text.split(); wts = [len(w) + 2 + (4 if w[-1] in ".,?!…" else 0) for w in words]
    tot = sum(wts); out, acc = [], 0
    for w, k in zip(words, wts):
        out.append((t0 + s + (e - s) * acc / tot, w)); acc += k
    return out, t0 + e

_TC = {}
def atempo(x, f):
    if abs(f - 1) < 0.005: return x
    k = (len(x), float(np.asarray(x[::97], np.float64).sum()), round(f, 3))
    if k in _TC: return _TC[k]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={f:.4f}", "-f", "f32le", "-"],
                         input=np.asarray(x, np.float32).tobytes(), capture_output=True, check=True).stdout
    _TC[k] = np.frombuffer(raw, np.float32).copy(); return _TC[k]

def build(n, lang):
    ep, segs, t, vo = build1(n, lang, 1.0)
    if VERT and t > MAXD:
        f = vo / max(1.0, vo - (t - MAXD + 0.5))
        ep, segs, t, vo = build1(n, lang, min(f, 1.3))
        if t > MAXD + 1: print("UYARI: süre", n, lang, round(t, 1), flush=True)
    return ep, segs, t

def build1(n, lang, tempo):
    ep = load_ep(n); nm = ep["name"][0 if lang == "tr" else 1]
    vo_tot = 0.0
    segs, t = [], 0.0
    shots = ep["shots"]
    last_plate = shots[0]["p"]
    for i, s in enumerate(shots):
        if s.get("title"):
            if n >= 100: say = nm + "?" if lang == "tr" else "What if " + nm[0].lower() + nm[1:] + "?"
            else: say = f"Zombi Salgını. Bölüm {n}. {nm}." if lang == "tr" else f"Zombie Outbreak. Episode {n}. {nm}."
            x = atempo(SV.speak(say, "anlatici", lang), tempo); vo_tot += len(x) / SR
            segs.append(dict(kind="title", t0=t, dur=len(x) / SR + 1.4, vo=x, vo_t=t + 0.5, text="", who="anlatici", name=nm, plate=last_plate,
                             series=ep.get("series", (None, None))[0 if lang == "tr" else 1]))
            t += segs[-1]["dur"]; continue
        if "rule" in s:
            body = s[lang]
            say = (f"Hayatta kalma kuralı {s['rule']}. " if lang == "tr" else f"Survival rule number {s['rule']}. ") + body
            x = atempo(SV.speak(say, "komur", lang), tempo); vo_tot += len(x) / SR
            segs.append(dict(kind="rule", t0=t, dur=len(x) / SR + 1.6, vo=x, vo_t=t + 0.45, text=body, who="komur", rule=s["rule"], plate=last_plate))
            t += segs[-1]["dur"]; continue
        last_plate = s["p"]
        who = s["who"]; mim = who.startswith("m:")
        key = WHO[who[2:] if mim else who]
        txt = s[lang]
        if txt:
            x = atempo(SV.speak(txt, key, lang), tempo)
            if mim: x = mimic(x)
            vo_tot += len(x) / SR
            lead = 0.55 if i == 0 else 0.12
            dur = lead + len(x) / SR + 0.45
        else:
            x, lead, dur = None, 0, s.get("dur", 2.6)
        segs.append(dict(kind="shot", t0=t, dur=dur, vo=x, vo_t=t + lead, text=txt, who=key, mimic=mim, s=s))
        t += dur
    # 3 dakikanın altındaysa sahne aralarına nefes payı ekle (en fazla +0.9 sn/sahne)
    target = 168.0 if (n < 100 and VERT) else 0.0   # yatay filmde sessizlik eklenmez; kısa bölüme sahne eklenir
    short = target - t
    if short > 0:
        shots_only = [g for g in segs if g["kind"] == "shot"]
        add = min(0.9, short / max(1, len(shots_only)))
        tt = 0.0
        for g in segs:
            shift = tt - g["t0"]
            g["t0"] += shift; g["vo_t"] += shift
            if g["kind"] == "shot": g["dur"] += add
            tt = g["t0"] + g["dur"]
        t = tt
    nxt = ("Bölüm " + str(n + 1) + " yarın." if n < 17 else "Son.") if lang == "tr" else ("Episode " + str(n + 1) + " tomorrow." if n < 17 else "The end.")
    say = (nxt + " Hayatta kalmak istiyorsan, abone ol.") if lang == "tr" else (nxt + " If you want to survive, subscribe.")
    if n >= 100: say = "Yarın yeni bir Ya Olsaydı var. Kaçırmamak için abone ol." if lang == "tr" else "New What If tomorrow. Subscribe so you don't miss it."
    x = atempo(SV.speak(say, "komur", lang), tempo); vo_tot += len(x) / SR
    segs.append(dict(kind="end", t0=t, dur=len(x) / SR + 2.2, vo=x, vo_t=t + 0.6, text="", who="komur", plate=last_plate))
    t += segs[-1]["dur"]
    for g in segs:
        if g.get("vo") is not None and g["kind"] == "shot" and g["text"]:
            g["words"], g["vo_end"] = word_times(g["text"], g["vo"], g["vo_t"])
    return ep, segs, t, vo_tot

# ------------------------------------------------------------------ ses
def tone(f, d, amp=1.0, kind="sine"):
    tt = np.arange(int(d * SR)) / SR
    if kind == "saw": return amp * (2 * ((tt * f) % 1) - 1)
    return amp * np.sin(2 * math.pi * f * tt)

def env(n, a=0.01, r=0.3):
    e = np.ones(n); ai = int(a * SR); ri = int(r * SR)
    if ai: e[:ai] = np.linspace(0, 1, ai)
    if ri and ri < n: e[-ri:] *= np.linspace(1, 0, ri)
    return e

def lp(x, k):   # basit tek kutuplu alçak geçiren
    from scipy.signal import lfilter
    return lfilter([k], [1, k - 1], x)

def noise(d, seed=0): return np.random.default_rng(seed).normal(0, 1, int(d * SR))

def thud(f=60, d=0.35, seed=0):
    x = tone(f, d) * np.exp(-np.arange(int(d * SR)) / SR * 14) + lp(noise(d, seed), 0.08) * 0.6 * np.exp(-np.arange(int(d * SR)) / SR * 25)
    return x

def sfx_lib():
    S = {}
    S["knock"] = np.concatenate([thud(90, 0.3, 1), np.zeros(int(0.12 * SR)), thud(85, 0.3, 2), np.zeros(int(0.12 * SR)), thud(95, 0.35, 3)]) * 0.9
    S["slam"] = thud(45, 0.9, 4) * 1.2
    S["steps"] = np.concatenate([np.concatenate([thud(70, 0.22, k) * 0.5, np.zeros(int(0.38 * SR))]) for k in range(6)])
    sc = noise(1.2, 5); sc = np.diff(np.concatenate([[0], sc])) * 0.3; sc *= (0.5 + 0.5 * np.sin(np.arange(len(sc)) / SR * 2 * math.pi * 3)) ** 4
    S["scratch"] = sc * 0.8
    S["thunder"] = lp(noise(3.0, 6), 0.02) * np.exp(-np.arange(int(3 * SR)) / SR * 1.2) * 4
    S["glass"] = noise(0.4, 7) * np.exp(-np.arange(int(0.4 * SR)) / SR * 12) * 0.35
    S["horn"] = lp(tone(98, 2.4, 0.5, "saw") + tone(147, 2.4, 0.3, "saw"), 0.06) * env(int(2.4 * SR), 0.15, 0.6) * 1.6
    S["beep"] = np.concatenate([np.concatenate([tone(800, d, 0.25) * env(int(d * SR), 0.005, 0.01), np.zeros(int(0.1 * SR))]) for d in (0.1, 0.1, 0.1, 0.3, 0.3, 0.3, 0.1, 0.1, 0.1)])
    tt = np.arange(int(3 * SR)) / SR
    S["siren"] = 0.18 * np.sin(2 * math.pi * np.cumsum(np.where((tt * 3) % 1 < 0.5, 900, 650)) / SR)
    S["flare"] = noise(2.0, 8) * 0.12 * env(int(2 * SR), 0.05, 0.8)
    br = lp(noise(2.4, 9), 0.15) * (np.sin(np.arange(int(2.4 * SR)) / SR * 2 * math.pi * 0.42) ** 2)
    S["breath"] = br * 0.9
    S["click"] = noise(0.03, 10) * 0.5
    sw = 520 + 300 * np.sin(2 * math.pi * 0.6 * np.arange(int(1.8 * SR)) / SR) + 18 * np.sin(2 * math.pi * 6 * np.arange(int(1.8 * SR)) / SR)
    sc2 = 0.15 * np.sin(2 * math.pi * np.cumsum(sw) / SR) * env(int(1.8 * SR), 0.2, 0.9) + noise(1.8, 11) * 0.03
    S["scream"] = sc2
    S["static"] = noise(1.0, 12) * 0.05
    cl = sum(tone(f, 2.2, 0.12) for f in (110, 116.5, 155.6, 233, 246.9)) * env(int(2.2 * SR), 0.01, 1.8)
    S["sting"] = cl + noise(2.2, 13) * 0.05 * env(int(2.2 * SR), 0.01, 2.0)
    hb = np.concatenate([thud(50, 0.18, 14) * 0.9, np.zeros(int(0.12 * SR)), thud(45, 0.2, 15) * 0.6, np.zeros(int(0.36 * SR))])
    S["hb_one"] = hb
    S["gen"] = None
    for k in S:
        if S[k] is not None: S[k] = S[k].astype(np.float32)
    return S

def build_audio(segs, dur, path, music):
    N = int((dur + 0.5) * SR)
    vo, fx, amb = np.zeros(N, np.float32), np.zeros(N, np.float32), np.zeros(N, np.float32)
    SL = sfx_lib()
    def add(buf, clip, t, g=1.0):
        i = int(t * SR)
        if i >= N or clip is None: return
        c = clip[: N - i]; buf[i:i + len(c)] += c * g
    tt = np.arange(N) / SR
    drone = (np.sin(2 * math.pi * 55 * tt) + np.sin(2 * math.pi * 55.6 * tt) * 0.8 + np.sin(2 * math.pi * 82.4 * tt) * 0.3) * (0.5 + 0.5 * np.sin(2 * math.pi * 0.05 * tt))
    amb += (drone * 0.05 + lp(noise(N / SR, 21), 0.01) * 0.6).astype(np.float32)
    rainn = (lp(noise(N / SR, 22), 0.5) * 0.05).astype(np.float32)
    genh = (lp(tone(50, N / SR, 1, "saw"), 0.05) * 0.05).astype(np.float32)
    duck = np.ones(N, np.float32)
    for g in segs:
        a, b = int(g["t0"] * SR), int((g["t0"] + g["dur"]) * SR)
        if g.get("vo") is not None:
            add(vo, g["vo"], g["vo_t"], 1.0)
            i0, i1 = int(g["vo_t"] * SR), int((g["vo_t"]) * SR) + len(g["vo"])
            duck[max(0, i0 - 4000):min(N, i1 + 6000)] = 0.45
        fxs = (g.get("s") or {}).get("fx", "").split()
        if g["kind"] in ("title",): add(fx, SL["sting"], g["t0"] + 0.1, 0.9); add(fx, SL["slam"], g["t0"] + 0.1, 0.8)
        if g["kind"] == "rule": add(fx, SL["click"], g["t0"], 1.0)
        for f in fxs:
            if f == "rain": amb[a:b] += rainn[a:b]
            elif f == "gen": amb[a:b] += genh[a:b]
            elif f == "hb":
                k = g["t0"]
                while k < g["t0"] + g["dur"] - 0.3: add(fx, SL["hb_one"], k, 0.55); k += 0.86
            elif f == "static":
                amb[a:b] += (noise((b - a) / SR, a)[: b - a] * 0.018).astype(np.float32)
            elif f in SL and SL[f] is not None:
                add(fx, SL[f], g["t0"] + (0.05 if f not in ("sting", "slam") else 0.0), 0.8)
    # müzik
    mus = np.zeros(N, np.float32)
    if music:
        m = R.load_music(os.path.join(ROOT, "music", music), dur + 1).astype(np.float32)
        m = m.mean(axis=1) if m.ndim > 1 else m
        nz = np.nonzero(np.abs(m) > 1e-4)[0]; m = m[: (nz[-1] + 1) if len(nz) else len(m)]
        xf = int(3 * SR)
        while len(m) < N and len(m) > 2 * xf:   # müzik kısa kalırsa yumuşak geçişle döngüye al
            seg = R.load_music(os.path.join(ROOT, "music", music), dur + 1).astype(np.float32).mean(axis=1)
            seg = seg[: (np.nonzero(np.abs(seg) > 1e-4)[0][-1] + 1)]
            ramp = np.linspace(0, 1, xf, dtype=np.float32)
            m = np.concatenate([m[:-xf], m[-xf:] * (1 - ramp) + seg[:xf] * ramp, seg[xf:]])
        mus[: min(N, len(m))] = m[:N]
    duck_s = np.convolve(duck, np.ones(2000) / 2000, mode="same").astype(np.float32)
    out = vo * 1.0 + fx * 0.55 + amb * 0.8 + mus * 0.16 * duck_s
    fade = int(0.8 * SR); out[:fade] *= np.linspace(0, 1, fade); out[-fade:] *= np.linspace(1, 0, fade)
    out = out / (np.abs(out).max() + 1e-6) * 0.9
    st = np.stack([out, out], axis=1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())

# ------------------------------------------------------------------ kare
LIGHT = dict(day=0.0, dim=0.22, night=0.32, dark=0.52, black=0.74)

def cam_params(g, lt):
    s = g["s"]; mode = s.get("cam") or "in"; d = g["dur"]; p = min(1, lt / max(d, 0.1))
    e = p * p * (3 - 2 * p)
    rg = random.Random(hash(s["p"] + s["tr"][:10]) & 0xffff)
    cx0 = 960 + rg.uniform(-60, 60); cy0 = 540 + rg.uniform(-30, 30)
    if mode == "in": z = 1.0 + 0.07 * e
    elif mode == "out": z = 1.07 - 0.07 * e
    else: z = 1.04
    sh = 2.5 if mode != "shake" else 11 * max(0.25, 1 - lt / 1.2)
    t = g["t0"] + lt
    ox = (math.sin(t * 1.7) + math.sin(t * 2.9 + 1) * 0.6) * sh
    oy = (math.sin(t * 2.3 + 2) + math.sin(t * 3.7) * 0.5) * sh
    return z, cx0 + ox, cy0 + oy

def smooth(p): p = min(1, max(0, p)); return p * p * (3 - 2 * p)

def cast_points(g, cast, pname):
    spots = META.get(pname, {}).get("spots", {})
    sp, allp = [], []
    for o in cast:
        if o["spot"] not in spots or o["name"] == "horde": continue
        x, y, h = spots[o["spot"]]; x += o["dx"]; h = min(max(h, 40), 820) * o["scale"]
        allp.append((x, y, h))
        who = g.get("who")
        if o["name"] == who or (who == "anlatici" and o["name"] == "komur") or (g.get("mimic") and (o["name"].endswith("_z") or o["name"] == "z")):
            sp.append((x, y, h))
    return (sp[0] if sp else None), allp

def alt_plates(pname, cast):
    loc = pname.split("_")[0]; out = []
    for q in META:
        if q == pname or q.split("_")[0] != loc: continue
        sp = META[q].get("spots", {}); ok = True
        for o in cast:
            if o["name"] == "horde": continue
            if o["spot"] not in sp: ok = False; break
            x, y, h = sp[o["spot"]]
            if not (160 < x + o["dx"] < 1760 and 250 < y < 1120 and 70 < h < 900): ok = False; break
        if ok: out.append(q)
    return out

def subcuts(g):
    """Uzun sahneyi 2-4 sn'lik kamera açılarına böler: senaryodaki açı, yakın plan, başka açı, orta plan."""
    if "_cuts" in g: return g["_cuts"]
    s = g["s"]; d = g["dur"]; cast = parse_cast(s.get("cast", ""))
    rg = random.Random(hash(s["p"] + s["tr"][:24]) & 0xffffff)
    k = 1 if (VERT or d < 4.4) else max(2, int(round(d / 3.1)))
    b = [0.0] + sorted(d * (i + rg.uniform(-0.12, 0.12)) / k for i in range(1, k)) + [d]
    sp, allp = cast_points(g, cast, s["p"])
    alts = alt_plates(s["p"], cast)
    seq = ["close", "alt", "medium", "close", "wide", "alt", "medium"] if allp else ["medium", "alt", "wide", "medium", "alt"]
    off = rg.randrange(len(seq)); cuts = []
    for i in range(k):
        dr = rg.choice((-1, 1))
        c = dict(t0=b[i], t1=b[i + 1], plate=s["p"], mode="base", dir=dr)
        if i > 0:
            m = seq[(off + i) % len(seq)]
            if m == "alt" and not alts: m = "medium"
            if m == "close" and not (sp or allp): m = "medium"
            if m == "alt":
                c["plate"] = alts[(i + off) % len(alts)]; c["mode"] = "wide"
                c.update(fx=960 + rg.uniform(-80, 80), fy=540, z0=1.02, z1=1.08, pan=rg.uniform(-50, 50))
            elif m == "close":
                x, y, h = sp or allp[(i + off) % len(allp)]
                z = min(2.15, max(1.5, 1080 / (1.15 * h)))
                c.update(mode="close", fx=x + rg.uniform(-0.15, 0.15) * h, fy=y - 0.72 * h, z0=z, z1=z * 1.05, pan=rg.uniform(-30, 30))
            elif m == "medium":
                if allp:
                    xs = [p[0] for p in allp]; ys = [p[1] - 0.55 * p[2] for p in allp]; hh = max(p[2] for p in allp)
                    fx_, fy_ = sum(xs) / len(xs), sum(ys) / len(ys); z = min(1.6, max(1.2, 1080 / (1.9 * hh)))
                else:
                    fx_, fy_, z = 960 + rg.uniform(-300, 300), 540 + rg.uniform(-80, 80), 1.3
                c.update(mode="medium", fx=fx_, fy=fy_, z0=z, z1=z * 1.06, pan=rg.uniform(-60, 60))
            else:
                c.update(mode="wide", fx=960 + rg.uniform(-60, 60), fy=540, z0=1.0, z1=1.06, pan=rg.uniform(-70, 70))
        cuts.append(c)
    g["_cuts"] = cuts
    return cuts

def shot_cam(g, lt):
    cuts = subcuts(g); c = cuts[-1]
    for cc in cuts:
        if cc["t0"] <= lt < cc["t1"]: c = cc; break
    e = smooth((lt - c["t0"]) / max(0.1, c["t1"] - c["t0"]))
    if c["mode"] == "base":
        z, cx, cy = cam_params(g, lt)
        dz = 0.05 * e if (g["s"].get("cam") or "in") == "in" else (0.05 * (1 - e) if g["s"].get("cam") == "out" else 0.0)
    else:
        t = g["t0"] + lt
        z = c["z0"] + (c["z1"] - c["z0"]) * e
        cx = c["fx"] + c["pan"] * (e - 0.5) + (math.sin(t * 1.7) + math.sin(t * 2.9 + 1) * 0.6) * 2.0
        cy = c["fy"] + (math.sin(t * 2.3 + 2) + math.sin(t * 3.7) * 0.5) * 2.0
        dz = 0.03 * e
    u = c["dir"] * PAR_A * (e - 0.5) * 2
    return c["plate"], z, cx, cy, u, dz

def draw_scene(ctx, g, lt, TX, lang, plate_name=None, light=None, cast=None, fxs=None):
    t = g["t0"] + lt
    GLOW.clear(); BEAMS.clear()
    if g["kind"] == "shot":
        s = g["s"]; light = s.get("l", "night"); cast = parse_cast(s.get("cast", "")); fxs = s.get("fx", "").split()
        plate_name, z, cx, cy, u, dz = shot_cam(g, lt)
    else:
        z, cx, cy = 1.03 + 0.02 * lt / g["dur"], 960, 540
        u, dz = 18 * (lt / g["dur"] - 0.5), 0.03 * lt / g["dur"]
    ps, hs = plate_frame(plate_name, u, dz, cx, cy)
    if VERT:
        spots0 = META.get(plate_name, {}).get("spots", {})
        pts, sp = [], []
        for o in (cast or []):
            if o["spot"] not in spots0 or o["name"] == "horde": continue
            xx = spots0[o["spot"]][0] + o["dx"]; pts.append(xx)
            if g["kind"] == "shot" and (o["name"] == g["who"] or (g.get("mimic") and (o["name"].endswith("_z") or o["name"] == "z"))): sp.append(xx)
        if not pts:
            hz = [spots0[o["spot"]][0] for o in (cast or []) if o["spot"] in spots0]
            pts = hz
        focus = sp[0] if sp else (sum(pts) / len(pts) if pts else 960)
        cx = focus + (cx - 960) * 0.6
    zmax = 1.0 / PRE
    zz = max(z, 1.0)
    halfw = W / 2 / (K * zz); halfh = H / 2 / (K * zz)
    cx = min(max(cx, halfw), PW - halfw); cy = min(max(cy, halfh), PH - halfh)
    ctx.save()
    ctx.translate(W / 2, H / 2); ctx.scale(K * zz, K * zz); ctx.translate(-cx, -cy)
    ctx.save(); ctx.scale(PW / ps.get_width(), PH / ps.get_height()); ctx.set_source_surface(ps, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()
    spots = META.get(plate_name, {}).get("spots", {})
    # karakterleri derinliğe göre sırala
    items = []
    for o in (cast or []):
        if o["spot"] not in spots: continue
        x, y, h = spots[o["spot"]]
        h = min(max(h, 40), 820) * o["scale"] * (0.92 if o["name"] == "komur" else 1.0)
        x += o["dx"]
        dd = depth_at(plate_name, x, y)
        x += dd * u + (x - cx) * dd * dz; y += (y - cy) * dd * dz; h *= 1 + dd * dz
        mv = o["move"]; walking = False
        if o.get("walkflag"): walking = True
        if mv and g["kind"] == "shot":
            p = min(1.0, lt / min(2.6, g["dur"] * 0.8)); x += mv * (1 - p * p * (3 - 2 * p)); walking = p < 1
        if o["name"] == "horde":
            rg = random.Random(o["idx"] * 7 + len(plate_name))
            for k in range(7):
                dd = rg.uniform(-0.25, 0.25)
                items.append((y + dd * h * 0.25, x + rg.uniform(-1.6, 1.6) * h * 0.45, h * (1 + dd * 0.4), generic_zombie(rg.random()), dict(o, name="z"), rg.random() * 10))
        else:
            items.append((y, x, h, appearance(o["name"], o["idx"] * 13 + len(plate_name)), o, o["idx"] * 1.7, walking))
    items.sort(key=lambda it: it[0])
    for it in items:
        y, x, h, ap, o, seed = it[:6]
        walking = it[6] if len(it) > 6 else False
        speaking = g["kind"] == "shot" and o["name"] == g.get("who") and g.get("vo") is not None and g["vo_t"] <= t <= g.get("vo_end", 0)
        if not (USE3D and sprite_person(ctx, sprite_name(o, seed), o, x, y, h, t, walking, speaking, seed)):
            person(ctx, x, y, h, t, ap, o["expr"], o["pose"], o["face"], walking, seed)
    ctx.restore()
    # karanlık + fener
    dark = LIGHT.get(light or "night", 0.42)
    if g["kind"] != "shot": dark = max(dark, 0.55)
    if fxs and "flicker" in fxs:
        dark = min(0.95, dark + (0.25 if (math.sin(t * 23) + math.sin(t * 37)) > 1.2 else 0))
    if fxs and "lightning" in fxs and (lt % 3.1) < 0.12: dark = 0.0
    if dark > 0.01:
        ds = TX["dark"]; dc = cairo.Context(ds)
        dc.set_operator(cairo.OPERATOR_SOURCE); dc.set_source_rgba(0.0, 0.012, 0.035, dark); dc.paint(); dc.set_operator(cairo.OPERATOR_OVER)
        dc.set_operator(cairo.OPERATOR_DEST_OUT)
        for (ex, ey, vx, vy, hh) in BEAMS:
            ln = math.hypot(vx, vy) or 1; ux, uy = vx / ln, vy / ln
            reach = max(260, hh * K * 1.6); tx_, ty_ = ex + ux * reach, ey + uy * reach
            rad = reach * 0.55
            gpat = cairo.RadialGradient(tx_, ty_, 0, tx_, ty_, rad); gpat.add_color_stop_rgba(0, 0, 0, 0, 0.95); gpat.add_color_stop_rgba(1, 0, 0, 0, 0)
            dc.set_source(gpat); dc.arc(tx_, ty_, rad, 0, 2 * math.pi); dc.fill()
            px, py = -uy, ux
            lg = cairo.LinearGradient(ex, ey, tx_, ty_); lg.add_color_stop_rgba(0, 0, 0, 0, 0.85); lg.add_color_stop_rgba(1, 0, 0, 0, 0.5)
            dc.set_source(lg); dc.move_to(ex + px * 4, ey + py * 4); dc.line_to(tx_ + px * rad * 0.8, ty_ + py * rad * 0.8)
            dc.line_to(tx_ - px * rad * 0.8, ty_ - py * rad * 0.8); dc.line_to(ex - px * 4, ey - py * 4); dc.close_path(); dc.fill()
        ctx.set_source_surface(ds, 0, 0); ctx.paint()
        # yanan pencereler/lambalar karanlıkta parlamaya devam etsin
        ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(K * zz, K * zz); ctx.translate(-cx, -cy); ctx.scale(PW / hs.get_width(), PH / hs.get_height())
        ctx.set_source_surface(hs, 0, 0); ctx.paint_with_alpha(min(1.0, dark * 1.05)); ctx.restore()
        for (ex, ey, vx, vy, hh) in BEAMS:   # ışık huzmesi parıltısı
            ln = math.hypot(vx, vy) or 1; ux, uy = vx / ln, vy / ln
            gp = cairo.RadialGradient(ex, ey, 0, ex, ey, 40); gp.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.8); gp.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
            ctx.set_source(gp); ctx.arc(ex, ey, 40, 0, 2 * math.pi); ctx.fill()
    # zombi gözleri
    for (gx, gy, rr) in GLOW:
        rad = max(2.0, min(rr * 0.16, 14))
        gp = cairo.RadialGradient(gx, gy, 0, gx, gy, rad * 2.4); gp.add_color_stop_rgba(0, 0.9, 1.0, 0.75, 0.9); gp.add_color_stop_rgba(0.35, 0.7, 0.95, 0.5, 0.35); gp.add_color_stop_rgba(1, 0.6, 0.9, 0.4, 0)
        ctx.set_source(gp); ctx.arc(gx, gy, rad * 2.4, 0, 2 * math.pi); ctx.fill()
    if fxs:
        if "red" in fxs: ctx.set_source_rgba(0.55, 0.02, 0.02, 0.22); ctx.paint()
        if "fog" in fxs:
            fs = TX["fog"][0]; off = (t * 18) % W
            for k in (0, 1):
                ctx.set_source_surface(fs, -off + k * W, H * 0.33); ctx.paint_with_alpha(0.55)
        if "rain" in fxs and plate_name.split("_")[0] in ("sokak", "sokakgun", "cati", "catigun", "liman", "limangece", "stadyum"):
            for k, rs in enumerate(TX["rain"]):
                oy = (t * (900 + k * 300)) % H; ox = -oy * 0.18
                for dy in (-H, 0):
                    ctx.set_source_surface(rs, ox % W - W, oy + dy); ctx.paint(); ctx.set_source_surface(rs, ox % W, oy + dy); ctx.paint()
        if "static" in fxs:
            gsurf = TX["grains"][int(t * 30) % 6][0]
            ctx.save(); ctx.scale(2, 2); ctx.set_source_surface(gsurf, 0, 0); ctx.paint_with_alpha(1.0); ctx.restore()
        if "sting" in fxs and lt < 0.12:
            ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - lt / 0.12)); ctx.paint()

def caption(ctx, g, lt, lang):
    if g["kind"] != "shot" or not g["text"]: return
    t = g["t0"] + lt
    who = g["who"]; mim = g.get("mimic")
    # üst cümle kutusu
    FS, BW = (25, W - 70) if VERT else (21, 920)
    TOP = 150 if VERT else BAR + 14
    lines = wrap(ctx, g["text"], FS, BW - 50, cairo.FONT_WEIGHT_NORMAL)
    name = "" if who == "anlatici" else NAMES[lang].get(who, "")
    if mim: name = "???"
    bh = 16 + int(FS * 1.35) * len(lines) + (26 if name else 0)
    a = min(1, lt / 0.25)
    rrect(ctx, W / 2 - BW / 2, TOP, BW, bh, 12); ctx.set_source_rgba(0, 0, 0, 0.55 * a); ctx.fill()
    y = TOP + 8 + FS
    if name:
        tx(ctx, name, W / 2, y - 4, 17, fill=(0.95, 0.3, 0.25) if mim else NCOL.get(who, (1, 1, 1)), stroke=None, alpha=a); y += 24
    for ln in lines:
        tx(ctx, ln, W / 2, y, FS, fill=(1, 1, 1), stroke=None, alpha=0.92 * a, weight=cairo.FONT_WEIGHT_NORMAL); y += int(FS * 1.35)
    # ortadaki tek kelime
    cur = None
    for (wt, w) in g.get("words", []):
        if t >= wt: cur = (wt, w)
    if cur and t < g.get("vo_end", 0) + 0.35:
        wt, w = cur; p = min(1, (t - wt) / 0.12); sc = 1.25 - 0.25 * p
        ctx.save(); ctx.translate(W / 2, H * (0.71 if VERT else 0.8)); ctx.scale(sc, sc)
        if mim: ctx.translate(math.sin(t * 60) * 2, math.cos(t * 47) * 2)
        col = (1.0, 0.82, 0.8) if mim else (1, 1, 1)
        tx(ctx, w, 0, 0, 66 if VERT else 58, fill=col, stroke=(0, 0, 0), sw=12)
        ctx.restore()

def card_title(ctx, g, lt, lang, n):
    a = min(1, lt / 0.4) * min(1, (g["dur"] - lt) / 0.4)
    ctx.set_source_rgba(0, 0, 0, 0.55 * a); ctx.paint()
    sc = 1.0 + 0.03 * lt
    ctx.save(); ctx.translate(W / 2, H * 0.47); ctx.scale(sc, sc)
    j = math.sin(lt * 50) * 1.5 if lt < 0.4 else 0
    if VERT:
        ser = g.get("series") or SERIES[lang]
        for k, wd in enumerate(ser.split()):
            tx(ctx, wd, j, -60 + k * 96, 96, fill=(0.88, 0.12, 0.1), stroke=(0, 0, 0), sw=10, alpha=a)
        if n < 100: tx(ctx, (f"BÖLÜM {n}" if lang == "tr" else f"EPISODE {n}"), 0, 120, 36, fill=(1, 1, 1), stroke=(0, 0, 0), sw=5, alpha=a)
        for k, ln in enumerate(wrap(ctx, g["name"].upper(), 40, W - 80)):
            tx(ctx, ln, 0, 170 + k * 50 - (50 if n >= 100 else 0), 40, fill=(1, 1, 1), stroke=(0, 0, 0), sw=5, alpha=a)
    else:
        tx(ctx, SERIES[lang], j, 0, 96, fill=(0.88, 0.12, 0.1), stroke=(0, 0, 0), sw=10, alpha=a)
        tx(ctx, (f"BÖLÜM {n}" if lang == "tr" else f"EPISODE {n}") + "  •  " + g["name"].upper(), 0, 62, 30, fill=(1, 1, 1), stroke=(0, 0, 0), sw=5, alpha=a)
    ctx.restore()

def card_rule(ctx, g, lt, lang):
    a = min(1, lt / 0.3) * min(1, (g["dur"] - lt) / 0.3)
    ctx.set_source_rgba(0, 0, 0, 0.72 * a); ctx.paint()
    hd = (f"HAYATTA KALMA KURALI #{g['rule']}" if lang == "tr" else f"SURVIVAL RULE #{g['rule']}")
    BW2 = (W - 50) if VERT else 940; lines = wrap(ctx, g["text"], 40, BW2 - 70); bh2 = max(240, 150 + 50 * len(lines))
    rrect(ctx, W / 2 - BW2 / 2, H / 2 - bh2 / 2, BW2, bh2, 18); ctx.set_source_rgba(0.06, 0.06, 0.07, 0.9 * a); ctx.fill_preserve()
    ctx.set_source_rgba(0.85, 0.15, 0.12, a); ctx.set_line_width(4); ctx.stroke()
    tx(ctx, hd, W / 2, H / 2 - bh2 / 2 + 58, 30 if VERT else 34, fill=(0.95, 0.2, 0.15), stroke=None, alpha=a)
    y = H / 2 + 30 - (len(lines) - 1) * 25
    for ln in lines:
        tx(ctx, ln, W / 2, y, 40, fill=(1, 1, 1), stroke=(0, 0, 0), sw=5, alpha=a); y += 50

def card_end(ctx, g, lt, lang, n):
    a = min(1, lt / 0.5)
    ctx.set_source_rgba(0, 0, 0, 0.8 * a); ctx.paint()
    big = (f"BÖLÜM {n + 1} YARIN" if lang == "tr" else f"EPISODE {n + 1} TOMORROW") if n < 17 else ("SON?" if lang == "tr" else "THE END?")
    if n >= 100: big = "YARIN YENİ VİDEO" if lang == "tr" else "NEW VIDEO TOMORROW"
    if VERT and (n < 17 or n >= 100):
        b1, b2 = big.rsplit(" ", 1)
        tx(ctx, b1, W / 2, H * 0.40, 80, fill=(0.9, 0.14, 0.1), stroke=(0, 0, 0), sw=8, alpha=a); tx(ctx, b2, W / 2, H * 0.40 + 86, 80, fill=(0.9, 0.14, 0.1), stroke=(0, 0, 0), sw=8, alpha=a)
    else:
        tx(ctx, big, W / 2, H * 0.45, 76, fill=(0.9, 0.14, 0.1), stroke=(0, 0, 0), sw=8, alpha=a)
    tx(ctx, SERIES[lang] if n < 100 else ("KÖMÜR | YA OLSAYDI?" if lang == "tr" else "INKY | WHAT IF?"), W / 2, H * (0.40 + 0.11 if VERT else 0.45) + (30 if VERT else 56), 28, fill=(1, 1, 1), stroke=None, alpha=a)
    pul = 1 + 0.05 * math.sin(lt * 5)
    ctx.save(); ctx.translate(W / 2, H * 0.66); ctx.scale(pul, pul)
    rrect(ctx, -150, -34, 300, 68, 34); ctx.set_source_rgba(0.85, 0.1, 0.1, a); ctx.fill()
    tx(ctx, "ABONE OL" if lang == "tr" else "SUBSCRIBE", 0, 12, 32, fill=(1, 1, 1), stroke=None, alpha=a)
    ctx.restore()

def frame(ctx, ep, segs, t, TX, lang, n):
    g = segs[-1]
    for s in segs:
        if s["t0"] <= t < s["t0"] + s["dur"]: g = s; break
    lt = t - g["t0"]
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    if g["kind"] == "shot":
        draw_scene(ctx, g, lt, TX, lang)
    else:
        draw_scene(ctx, g, lt, TX, lang, plate_name=g["plate"], light="dark", cast=[], fxs=["fog"])
    # vinyet, gren, bantlar
    ctx.set_source_surface(TX["vig"][0], 0, 0); ctx.paint()
    gs = TX["grains"][int(t * FPS / 2) % 6][0]
    ctx.save(); ctx.scale(2, 2); ctx.set_source_surface(gs, 0, 0); ctx.get_source().set_filter(cairo.FILTER_FAST); ctx.paint(); ctx.restore()
    ctx.set_source_rgb(0, 0, 0); ctx.rectangle(0, 0, W, BAR); ctx.rectangle(0, H - BAR, W, BAR); ctx.fill()
    if g["kind"] == "title": card_title(ctx, g, lt, lang, n)
    elif g["kind"] == "rule": card_rule(ctx, g, lt, lang)
    elif g["kind"] == "end": card_end(ctx, g, lt, lang, n)
    else: caption(ctx, g, lt, lang)
    if t < 0.8:
        ctx.set_source_rgba(0, 0, 0, 1 - t / 0.8); ctx.paint()

MUSIC = ["komiku_tension.mp3", "holizna_tension_in_the_air.mp3"]

def main():
    n = int(sys.argv[1]); lang = sys.argv[2]; out = sys.argv[3]
    prev = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    ep, segs, dur = build(n, lang)
    print(f"bölüm {n} {lang} süre {dur:.1f}", flush=True)
    TX = make_textures()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    if prev:
        os.makedirs(prev, exist_ok=True)
        ts = [g["t0"] + min(g["dur"] * 0.6, 2.0) for g in segs]
        if "--frames" in sys.argv: ts = [float(v) for v in sys.argv[sys.argv.index("--frames") + 1].split(",")]
        for i, t in enumerate(ts):
            frame(ctx, ep, segs, t, TX, lang, n); surf.write_to_png(os.path.join(prev, f"f{i:03d}.png"))
        return
    wav = out + ".wav"
    build_audio(segs, dur, wav, MUSIC[n % 2])
    nf = int(dur * FPS)
    if "--limit" in sys.argv: nf = min(nf, int(float(sys.argv[sys.argv.index("--limit") + 1]) * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                          "-vf", ("scale=1080:1920:flags=bilinear" if VERT else "scale=1920:1080:flags=bilinear"), "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "2500k", "-bufsize", "5000k", "-pix_fmt", "yuv420p",
                          "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for i in range(nf):
        frame(ctx, ep, segs, i / FPS, TX, lang, n)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
        if i % (FPS * 20) == 0: print(f"  {i / FPS:.0f}/{dur:.0f}s", flush=True)
    p.stdin.close(); p.wait(); os.remove(wav)
    print("ok", out, f"{dur:.1f}", flush=True)

if __name__ == "__main__":
    main()
