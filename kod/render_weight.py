#!/usr/bin/env python3
"""'Her saat kilom 2 katına' uzun video şablonu (16:9): tartı → yerçekimi → gezegen → kara delik.
python3 render_weight.py episodes/long002_kilo.json tr out/long002_tr.mp4 [--preview DIR]"""
import json, math, os, random, subprocess, sys
import numpy as np
import cairo
import render_long as L
import render_scale as R
from render_scale import clamp, ease, back_out, text, rrect, stroke_fill
import voices

W, H, FPS, SR = 1920, 1080, 30, 44100
GY = 930
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
random.seed(3)
STARS = [(random.random() * W, random.random() * H, random.random() * 2.2 + 0.6, random.random() * 6) for _ in range(380)]
BLOBS = []
for _ in range(7):
    a, d = random.random() * 6.28, random.random() * 0.75
    BLOBS.append((math.cos(a) * d, math.sin(a) * d * 0.9, 0.18 + random.random() * 0.2,
                  [(random.random() * 0.5 + 0.75) for _ in range(9)]))

# ------------------------------------------------------------ sayı biçimleri
def fmt_mass(kg, lang):
    def num(v, d=1):
        s = f"{v:,.{d}f}" if v < 100 else f"{v:,.0f}"
        if lang == "tr":
            s = s.replace(",", "X").replace(".", ",").replace("X", ".")
        return s.rstrip("0").rstrip(",.") if ("," in s or "." in s) and v < 100 else s
    if kg < 1000:
        return f"{kg:.0f} kg"
    t = kg / 1000
    tr_w = [(1e18, "kentilyon"), (1e15, "katrilyon"), (1e12, "trilyon"), (1e9, "milyar"), (1e6, "milyon")]
    en_w = [(1e18, "quintillion"), (1e15, "quadrillion"), (1e12, "trillion"), (1e9, "billion"), (1e6, "million")]
    if kg < 5e23:
        if t < 1e6:
            return f"{num(t, 0)} ton" if lang == "tr" else f"{num(t, 0)} tons"
        for v, wd in (tr_w if lang == "tr" else en_w):
            if t >= v:
                return f"{num(t / v)} {wd} ton" + ("" if lang == "tr" else "s")
    if kg < 2e29:
        return f"{num(kg / 5.97e24)} " + ("Dünya" if lang == "tr" else "Earths")
    if kg < 1e41:
        return f"{num(kg / 1.989e30)} " + ("Güneş" if lang == "tr" else "Suns")
    g = kg / 3e42
    if g < 1e6:
        return f"{num(g)} " + ("Samanyolu" if lang == "tr" else "Milky Ways")
    for v, wd in ((1e9, "milyar" if lang == "tr" else "billion"), (1e6, "milyon" if lang == "tr" else "million")):
        if g >= v:
            return f"{num(g / v)} {wd} " + ("Samanyolu" if lang == "tr" else "Milky Ways")

def sci(kg, lang):
    e = int(math.floor(math.log10(kg)))
    m = kg / 10 ** e
    ms = f"{m:.1f}".replace(".", "," if lang == "tr" else ".")
    return f"≈ {ms} × 10{str(e).translate(SUP)} kg"

# ------------------------------------------------------------ ikonlar
def icon(ctx, kind, cx, by, s, t=0):
    """cx: merkez x, by: taban y, s: boyut (px)."""
    lw = max(2, s * 0.02)
    if kind == "person":
        R.figure(ctx, cx, by, s * 0.95, t + 1, "idle", "happy", cap=False, color=(0.35, 0.35, 0.4))
    elif kind == "sumo":
        ctx.save(); ctx.translate(cx, by - s * 0.42); ctx.scale(s * 0.36, s * 0.38); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        stroke_fill(ctx, (0.98, 0.84, 0.7), lw)
        ctx.rectangle(cx - s * 0.33, by - s * 0.3, s * 0.66, s * 0.12); stroke_fill(ctx, (0.25, 0.3, 0.6), lw)
        ctx.arc(cx, by - s * 0.88, s * 0.12, 0, 2 * math.pi); stroke_fill(ctx, (0.98, 0.84, 0.7), lw)
        for d in (-1, 1):
            ctx.rectangle(cx + d * s * 0.17 - s * 0.07, by - s * 0.12, s * 0.14, s * 0.12); stroke_fill(ctx, (0.98, 0.84, 0.7), lw)
        ctx.arc(cx, by - s * 1.0, s * 0.05, 0, 2 * math.pi); ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.fill()
    elif kind == "horse":
        c = (0.6, 0.38, 0.2)
        ctx.save(); ctx.translate(cx, by - s * 0.5); ctx.scale(s * 0.38, s * 0.18); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); stroke_fill(ctx, c, lw)
        for lx in (-0.3, -0.2, 0.2, 0.3):
            ctx.rectangle(cx + lx * s - s * 0.03, by - s * 0.42, s * 0.06, s * 0.42); stroke_fill(ctx, c, lw * 0.6)
        ctx.move_to(cx + s * 0.28, by - s * 0.6); ctx.line_to(cx + s * 0.42, by - s * 0.92); ctx.line_to(cx + s * 0.56, by - s * 0.82)
        ctx.line_to(cx + s * 0.4, by - s * 0.55); ctx.close_path(); stroke_fill(ctx, c, lw)
        ctx.move_to(cx - s * 0.38, by - s * 0.55); ctx.line_to(cx - s * 0.5, by - s * 0.3); ctx.set_source_rgb(0.3, 0.2, 0.1); ctx.set_line_width(lw * 2); ctx.stroke()
    elif kind == "car":
        rrect(ctx, cx - s * 0.5, by - s * 0.38, s, s * 0.24, s * 0.06); stroke_fill(ctx, (0.15, 0.55, 0.85), lw)
        ctx.move_to(cx - s * 0.3, by - s * 0.38); ctx.line_to(cx - s * 0.18, by - s * 0.58); ctx.line_to(cx + s * 0.2, by - s * 0.58)
        ctx.line_to(cx + s * 0.32, by - s * 0.38); ctx.close_path(); stroke_fill(ctx, (0.75, 0.9, 1.0), lw)
        for d in (-0.3, 0.3):
            ctx.arc(cx + d * s, by - s * 0.12, s * 0.11, 0, 2 * math.pi); stroke_fill(ctx, (0.15, 0.15, 0.15), lw)
    elif kind == "elephant":
        c = (0.6, 0.62, 0.68)
        ctx.save(); ctx.translate(cx - s * 0.05, by - s * 0.55); ctx.scale(s * 0.4, s * 0.28); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); stroke_fill(ctx, c, lw)
        for lx in (-0.32, -0.15, 0.08, 0.22):
            ctx.rectangle(cx + lx * s, by - s * 0.35, s * 0.11, s * 0.35); stroke_fill(ctx, c, lw * 0.7)
        ctx.arc(cx + s * 0.38, by - s * 0.66, s * 0.17, 0, 2 * math.pi); stroke_fill(ctx, c, lw)
        ctx.move_to(cx + s * 0.5, by - s * 0.62); ctx.curve_to(cx + s * 0.62, by - s * 0.45, cx + s * 0.55, by - s * 0.2, cx + s * 0.62, by - s * 0.12)
        ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(s * 0.09); ctx.stroke()
        ctx.move_to(cx + s * 0.5, by - s * 0.62); ctx.curve_to(cx + s * 0.62, by - s * 0.45, cx + s * 0.55, by - s * 0.2, cx + s * 0.62, by - s * 0.12)
        ctx.set_source_rgb(*c); ctx.set_line_width(s * 0.07); ctx.stroke()
        ctx.save(); ctx.translate(cx + s * 0.28, by - s * 0.66); ctx.scale(s * 0.12, s * 0.17); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); stroke_fill(ctx, (0.55, 0.57, 0.63), lw)
    elif kind == "whale":
        c = (0.25, 0.42, 0.7)
        ctx.move_to(cx - s * 0.5, by - s * 0.35); ctx.curve_to(cx - s * 0.3, by - s * 0.62, cx + s * 0.4, by - s * 0.6, cx + s * 0.5, by - s * 0.3)
        ctx.curve_to(cx + s * 0.4, by - s * 0.08, cx - s * 0.3, by - s * 0.1, cx - s * 0.5, by - s * 0.35); ctx.close_path(); stroke_fill(ctx, c, lw)
        ctx.move_to(cx - s * 0.48, by - s * 0.35); ctx.line_to(cx - s * 0.66, by - s * 0.52); ctx.line_to(cx - s * 0.62, by - s * 0.3)
        ctx.line_to(cx - s * 0.66, by - s * 0.15); ctx.close_path(); stroke_fill(ctx, c, lw)
        ctx.arc(cx + s * 0.3, by - s * 0.38, s * 0.03, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    elif kind == "eiffel":
        col = (0.5, 0.38, 0.28)
        pts = [(-0.3, 0), (-0.18, 0.2), (-0.08, 0.42), (-0.025, 0.8), (0, 1.0), (0.025, 0.8), (0.08, 0.42), (0.18, 0.2), (0.3, 0)]
        ctx.move_to(cx + pts[0][0] * s, by)
        for px, py in pts[1:]:
            ctx.line_to(cx + px * s, by - py * s * 1.1)
        ctx.close_path(); stroke_fill(ctx, col, lw)
    elif kind == "ship":
        ctx.move_to(cx - s * 0.6, by - s * 0.3); ctx.line_to(cx + s * 0.6, by - s * 0.3); ctx.line_to(cx + s * 0.5, by); ctx.line_to(cx - s * 0.52, by); ctx.close_path()
        stroke_fill(ctx, (0.12, 0.12, 0.15), lw)
        ctx.rectangle(cx - s * 0.45, by - s * 0.42, s * 0.85, s * 0.12); stroke_fill(ctx, (0.95, 0.95, 0.92), lw)
        for i in range(4):
            ctx.rectangle(cx - s * 0.32 + i * s * 0.2, by - s * 0.66, s * 0.1, s * 0.24); stroke_fill(ctx, (0.95, 0.65, 0.15), lw)
            ctx.rectangle(cx - s * 0.32 + i * s * 0.2, by - s * 0.66, s * 0.1, s * 0.06); stroke_fill(ctx, (0.1, 0.1, 0.1), lw * 0.5)
    elif kind == "building":
        ctx.rectangle(cx - s * 0.16, by - s * 0.8, s * 0.32, s * 0.8); stroke_fill(ctx, (0.7, 0.72, 0.78), lw)
        ctx.rectangle(cx - s * 0.1, by - s * 0.95, s * 0.2, s * 0.15); stroke_fill(ctx, (0.7, 0.72, 0.78), lw)
        ctx.move_to(cx, by - s * 0.95); ctx.line_to(cx, by - s * 1.1); ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(lw); ctx.stroke()
        for f in range(8):
            for c_ in range(3):
                ctx.rectangle(cx - s * 0.12 + c_ * s * 0.09, by - s * 0.75 + f * s * 0.09, s * 0.05, s * 0.05)
                ctx.set_source_rgb(1, 0.9, 0.5); ctx.fill()
    elif kind == "pyramid":
        ctx.move_to(cx - s * 0.6, by); ctx.line_to(cx, by - s * 0.62); ctx.line_to(cx + s * 0.6, by); ctx.close_path(); stroke_fill(ctx, (0.88, 0.75, 0.48), lw)
        ctx.move_to(cx, by - s * 0.62); ctx.line_to(cx + s * 0.6, by); ctx.line_to(cx + s * 0.12, by); ctx.close_path()
        ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    elif kind in ("ceres", "moon", "earth", "jupiter", "sun"):
        r = s * 0.42
        y = by - r
        cols = {"ceres": (0.55, 0.53, 0.5), "moon": (0.82, 0.82, 0.8), "earth": (0.25, 0.5, 0.9), "jupiter": (0.85, 0.7, 0.5), "sun": (1, 0.8, 0.2)}
        if kind == "sun":
            g = cairo.RadialGradient(cx, y, r * 0.5, cx, y, r * 1.8)
            g.add_color_stop_rgba(0, 1, 0.8, 0.2, 0.7); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
            ctx.arc(cx, y, r * 1.8, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
        ctx.arc(cx, y, r, 0, 2 * math.pi); ctx.set_source_rgb(*cols[kind]); ctx.fill()
        if kind == "earth":
            for bx, by_, br, _ in BLOBS[:4]:
                ctx.arc(cx + bx * r * 0.8, y + by_ * r * 0.8, br * r, 0, 2 * math.pi); ctx.set_source_rgb(0.3, 0.68, 0.32); ctx.fill()
        if kind == "jupiter":
            for i in range(4):
                ctx.rectangle(cx - r, y - r * 0.6 + i * r * 0.35, 2 * r, r * 0.12); ctx.set_source_rgba(0.6, 0.4, 0.25, 0.6); ctx.fill()
        if kind in ("moon", "ceres"):
            for i in range(4):
                ctx.arc(cx + math.cos(i * 1.7) * r * 0.5, y + math.sin(i * 2.3) * r * 0.45, r * 0.13, 0, 2 * math.pi)
                ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
        sh = cairo.RadialGradient(cx - r * 0.4, y - r * 0.4, r * 0.2, cx, y, r * 1.05)
        sh.add_color_stop_rgba(0, 1, 1, 1, 0.12); sh.add_color_stop_rgba(1, 0, 0, 0, 0.45)
        ctx.arc(cx, y, r, 0, 2 * math.pi); ctx.set_source(sh); ctx.fill()

# ------------------------------------------------------------ sahneler
def sky(ctx, top, bot):
    g = cairo.LinearGradient(0, 0, 0, GY); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()

def space(ctx, t):
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0.01, 0.01, 0.04); ctx.fill()
    for sx, sy, sr, ph in STARS:
        ctx.arc(sx, sy, sr, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.5 + 0.4 * math.sin(t * 2 + ph)); ctx.fill()

def ground(ctx, cracks=0.0):
    ctx.rectangle(0, GY, W, H - GY); ctx.set_source_rgb(0.3, 0.62, 0.3); ctx.fill()
    ctx.rectangle(0, GY, W, 12); ctx.set_source_rgb(0.22, 0.5, 0.22); ctx.fill()

def scene_scale(ctx, st, lt, prev, t):
    sky(ctx, (0.55, 0.82, 1.0), (0.8, 0.93, 1.0))
    ground(ctx)
    me = st["kg_now"]
    def tilt(kg_me, kg_obj):
        return 0.3 * math.tanh(math.log10(kg_me / kg_obj) * 1.6)
    th_new = tilt(me, st["icon_kg"])
    th_old = tilt(prev["kg_now"], prev.get("icon_kg", st["icon_kg"])) if prev else th_new
    e = ease((lt - 0.2) / 0.9)
    th = th_old + (th_new - th_old) * e
    th += math.sin(t * 3) * 0.006
    px, py, Lb = 1000, 470, 560
    # zemin çatlakları
    ncr = int(clamp(math.log10(me / 100) * 2.2, 0, 14))
    rnd = random.Random(9)
    ctx.set_source_rgb(0.15, 0.3, 0.15); ctx.set_line_width(4)
    for i in range(ncr):
        x0 = px - 200 + rnd.random() * 400
        ctx.move_to(x0, GY + 6)
        x, y = x0, GY + 6
        for _ in range(4):
            x += (rnd.random() - 0.5) * 80; y += 20 + rnd.random() * 25
            ctx.line_to(x, y)
        ctx.stroke()
    # ayak
    ctx.move_to(px - 120, GY); ctx.line_to(px + 120, GY); ctx.line_to(px + 30, py); ctx.line_to(px - 30, py); ctx.close_path()
    stroke_fill(ctx, (0.45, 0.47, 0.55), 5)
    lx, ly = px - Lb * math.cos(th), py + Lb * math.sin(th)
    rx, ry = px + Lb * math.cos(th), py - Lb * math.sin(th)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w in (((0, 0, 0), 30), ((0.85, 0.65, 0.2), 22)):
        ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.move_to(lx, ly); ctx.line_to(rx, ry); ctx.stroke()
    ctx.arc(px, py, 22, 0, 2 * math.pi); stroke_fill(ctx, (0.95, 0.8, 0.3), 5)
    for ex, ey in ((lx, ly), (rx, ry)):
        pan_y = ey + 150
        ctx.set_source_rgb(0.2, 0.2, 0.2); ctx.set_line_width(4)
        ctx.move_to(ex, ey); ctx.line_to(ex - 140, pan_y); ctx.stroke(); ctx.move_to(ex, ey); ctx.line_to(ex + 140, pan_y); ctx.stroke()
        rrect(ctx, ex - 170, pan_y, 340, 22, 10); stroke_fill(ctx, (0.85, 0.65, 0.2), 5)
    # ben
    L.figure3(ctx, lx, ly + 150, 330, t, st["pose"], st["expr"])
    # karşılaştırma
    pop = back_out(clamp(lt / 0.35))
    ctx.save(); ctx.translate(rx, ry + 150); ctx.scale(pop, pop)
    icon(ctx, st["icon"], 0, 0, 250, t)
    ctx.restore()
    text(ctx, st["icon_label"], rx, ry + 230, 36, sw=7)

DEBRIS = [(random.random() * 6.28, random.random(), random.choice(["rock", "rock", "car", "tree", "person", "rock"])) for _ in range(46)]

def scene_gravity(ctx, st, lt, prev, t):
    g = st["grav"]
    dark = clamp((g - 1) / 4)
    sky(ctx, (0.55 - 0.3 * dark, 0.75 - 0.4 * dark, 0.95 - 0.5 * dark), (0.95, 0.78 - 0.2 * dark, 0.6))
    ground(ctx)
    cx = 960
    sink_prev = prev.get("sink", 0) if prev and prev.get("phase") == "gravity" else 0
    sink = sink_prev + (st["sink"] - sink_prev) * ease(lt / 1.5)
    # krater
    cw = 260 + 120 * g
    ctx.save(); ctx.translate(cx, GY + 10); ctx.scale(cw, 40 + 25 * g); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.25, 0.17, 0.1); ctx.fill()
    for i in range(8 + g * 4):
        a = i / (8 + g * 4) * math.pi
        ctx.move_to(cx + math.cos(a) * cw * 0.9, GY + 10 + math.sin(a) * 30)
        ctx.line_to(cx + math.cos(a) * (cw + 120 + 40 * g), GY + 14 + math.sin(a) * 90)
        ctx.set_source_rgb(0.15, 0.25, 0.12); ctx.set_line_width(5); ctx.stroke()
    fh = 420
    base = GY + sink * fh
    ctx.save(); ctx.rectangle(0, 0, W, GY + 20); ctx.clip()
    L.figure3(ctx, cx, base, fh, t, st["pose"], st["expr"])
    ctx.restore()
    # parlama
    gl = cairo.RadialGradient(cx, base - fh * 0.5, 10, cx, base - fh * 0.5, 600)
    gl.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.0); gl.add_color_stop_rgba(0.4, 1, 0.8, 0.5, 0.05 * g); gl.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.rectangle(0, 0, W, H); ctx.set_source(gl); ctx.fill()
    # moloz
    speed = 0.25 + 0.2 * g
    n = 8 + g * 9
    for i, (ang, off, kind) in enumerate(DEBRIS[:n]):
        p = (t * speed + off) % 1.0
        dist = (1 - p) ** 1.5 * 1100 + 60
        a = ang + p * (1.2 + 0.4 * g)
        x = cx + math.cos(a) * dist
        y = base - fh * 0.45 + math.sin(a) * dist * 0.55
        sz = (14 + (i % 5) * 6) * (0.6 + 0.6 * (1 - p))
        al = clamp(p * 6) * clamp((1 - p) * 8)
        ctx.save(); ctx.translate(x, y); ctx.rotate(t * 3 + i)
        if kind == "rock":
            ctx.arc(0, 0, sz * 0.5, 0, 2 * math.pi); ctx.set_source_rgba(0.45, 0.38, 0.32, al); ctx.fill()
        elif kind == "car" and g >= 2:
            ctx.rectangle(-sz, -sz * 0.35, sz * 2, sz * 0.7); ctx.set_source_rgba(0.9, 0.2, 0.2, al); ctx.fill()
        elif kind == "tree" and g >= 2:
            ctx.move_to(0, -sz); ctx.line_to(sz * 0.7, sz * 0.5); ctx.line_to(-sz * 0.7, sz * 0.5); ctx.close_path()
            ctx.set_source_rgba(0.2, 0.55, 0.25, al); ctx.fill()
        elif kind == "person" and g >= 2:
            ctx.set_source_rgba(0.2, 0.2, 0.25, al); ctx.set_line_width(3)
            ctx.arc(0, -sz * 0.6, sz * 0.25, 0, 2 * math.pi); ctx.stroke(); ctx.move_to(0, -sz * 0.35); ctx.line_to(0, sz * 0.4); ctx.stroke()
        else:
            ctx.arc(0, 0, sz * 0.35, 0, 2 * math.pi); ctx.set_source_rgba(0.5, 0.42, 0.35, al); ctx.fill()
        ctx.restore()
    # ön toprak dudağı (batma etkisi)
    if sink > 0.02:
        ctx.save(); ctx.translate(cx, GY + 14); ctx.scale(cw * 0.75, 30); ctx.arc(0, 0, 1, 0, math.pi); ctx.restore()
        ctx.set_source_rgb(0.3, 0.62, 0.3); ctx.fill()

def mini_head(ctx, x, y, r, t, expr):
    ctx.arc(x, y, r + 3, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.fill()
    L.eyes(ctx, x, y, r, t, expr)
    L.mouth(ctx, x, y, r, t, expr)

def scene_planet(ctx, st, lt, prev, t):
    space(ctx, t)
    cx, cy, r = 900, 560, 300
    pv = prev if prev and prev.get("phase") == "planet" else None
    e = ease(lt / 1.5)
    crack = (pv["crack"] if pv else 0) + (st["crack"] - (pv["crack"] if pv else 0)) * e
    moon = (pv["moon"] if pv else 1.0) + (st["moon"] - (pv["moon"] if pv else 1.0)) * e
    rr = r * (1 - 0.12 * crack)
    gl = cairo.RadialGradient(cx, cy, rr * 0.9, cx, cy, rr * 1.25)
    gl.add_color_stop_rgba(0, 0.4, 0.7, 1, 0.5); gl.add_color_stop_rgba(1, 0.4, 0.7, 1, 0)
    ctx.arc(cx, cy, rr * 1.25, 0, 2 * math.pi); ctx.set_source(gl); ctx.fill()
    ctx.arc(cx, cy, rr, 0, 2 * math.pi); ctx.set_source_rgb(0.18, 0.42, 0.85); ctx.fill()
    ctx.save(); ctx.arc(cx, cy, rr, 0, 2 * math.pi); ctx.clip()
    for bx, by_, br, rad in BLOBS:
        ctx.new_path()
        for k, f in enumerate(rad):
            a = k / len(rad) * 2 * math.pi
            px_ = cx + (bx + math.cos(a) * br * f) * rr
            py_ = cy + (by_ + math.sin(a) * br * f) * rr
            ctx.line_to(px_, py_)
        ctx.close_path(); ctx.set_source_rgb(0.28, 0.65, 0.3); ctx.fill()
    if crack > 0.01:
        rnd = random.Random(4)
        for i in range(int(18 * crack) + 1):
            a = rnd.random() * 6.28
            ctx.move_to(cx, cy)
            d = 0
            while d < rr:
                d += 40 + rnd.random() * 40
                a += (rnd.random() - 0.5) * 0.5
                ctx.line_to(cx + math.cos(a) * d, cy + math.sin(a) * d)
            ctx.set_source_rgba(1, 0.55, 0.15, 0.85 * crack); ctx.set_line_width(5); ctx.stroke()
    sh = cairo.RadialGradient(cx - rr * 0.4, cy - rr * 0.4, rr * 0.2, cx, cy, rr * 1.05)
    sh.add_color_stop_rgba(0, 1, 1, 1, 0.1); sh.add_color_stop_rgba(1, 0, 0, 0, 0.5)
    ctx.rectangle(0, 0, W, H); ctx.set_source(sh); ctx.fill()
    ctx.restore()
    core = cairo.RadialGradient(cx, cy, 5, cx, cy, 130)
    core.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.95); core.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
    ctx.arc(cx, cy, 130, 0, 2 * math.pi); ctx.set_source(core); ctx.fill()
    mini_head(ctx, cx, cy, 46, t, st["expr"])
    text(ctx, "BEN" if st["lang"] == "tr" else "ME", cx, cy + 92, 34, sw=7)
    # Ay
    md = rr + 120 + 380 * moon
    ma = -0.5 + t * 0.15 * (1.6 - moon)
    icon(ctx, "moon", cx + math.cos(ma) * md, cy + math.sin(ma) * md * 0.45 + 30, 80, t)
    # karşılaştırma kutusu
    panel_x, panel_y = 1440, 560
    rrect(ctx, panel_x - 190, panel_y - 170, 380, 330, 30); ctx.set_source_rgba(1, 1, 1, 0.08); ctx.fill()
    pop = back_out(clamp(lt / 0.35))
    ctx.save(); ctx.translate(panel_x, panel_y + 80); ctx.scale(pop, pop); icon(ctx, st["icon"], 0, 0, 200, t); ctx.restore()
    text(ctx, st["icon_label"], panel_x, panel_y + 135, 30, sw=6)
    text(ctx, "BENDEN HAFİF" if st["lang"] == "tr" else "LIGHTER THAN ME", panel_x, panel_y - 125, 28, fill=(1, 0.84, 0.1), sw=6)

def scene_blackhole(ctx, st, lt, prev, t):
    space(ctx, t)
    cx, cy, r = 900, 560, 170
    # lensing ışıması
    gl = cairo.RadialGradient(cx, cy, r, cx, cy, r * 3.2)
    gl.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.35); gl.add_color_stop_rgba(1, 1, 0.4, 0.1, 0)
    ctx.arc(cx, cy, r * 3.2, 0, 2 * math.pi); ctx.set_source(gl); ctx.fill()
    def disk(half):
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.18); ctx.scale(1, 0.26)
        for i in range(26):
            rad = r * 1.35 + i * 14
            a0, a1 = (math.pi, 2 * math.pi) if half == "back" else (0, math.pi)
            ph = t * (2.5 - i * 0.06)
            ctx.set_line_width(13)
            for k in range(12):
                aa = a0 + (a1 - a0) * k / 12
                bb = a0 + (a1 - a0) * (k + 1) / 12
                br = 0.55 + 0.45 * math.sin(aa * 3 + ph)
                ctx.set_source_rgba(1, 0.55 + 0.4 * (1 - i / 26), 0.15 + 0.3 * (1 - i / 26), (0.9 - i / 30) * br)
                ctx.arc(0, 0, rad, aa, bb); ctx.stroke()
        ctx.restore()
    disk("back")
    # yutulan nesne (spiral)
    eat = st["eat"]
    p = clamp((lt - 0.6) / 6.0)
    if eat in ("earth", "jupiter", "sun"):
        d = (1 - p) * 650 + r * 0.6
        a = 0.4 + p * 5.0
        sz = {"earth": 120, "jupiter": 200, "sun": 260}[eat] * (1 - 0.8 * p)
        x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * 0.4
        if p < 0.98:
            ctx.save(); ctx.translate(x, y); ctx.scale(1 + p * 1.2, 1 - p * 0.5); icon(ctx, eat, 0, sz * 0.42, sz, t); ctx.restore()
    elif eat == "orbit":
        ctx.save(); ctx.set_dash([10, 10]); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(3)
        ctx.translate(cx, cy); ctx.scale(1, 0.4); ctx.arc(0, 0, r * 1.15, 0, 2 * math.pi); ctx.restore(); ctx.stroke()
        text(ctx, "Dünya'nın yörüngesi" if st["lang"] == "tr" else "Earth's orbit", cx + r * 1.2, cy - r * 0.55, 30, sw=6, align="left")
    elif eat in ("galaxy", "universe"):
        n = 340 if eat == "galaxy" else 520
        rnd = random.Random(2)
        for i in range(n):
            arm = i % 2
            u = rnd.random()
            rad = r * 1.6 + u * 700
            a = arm * math.pi + u * 5 + t * (0.8 / (0.3 + u)) * 0.3
            x, y = cx + math.cos(a) * rad, cy + math.sin(a) * rad * 0.42
            col = (0.75, 0.85, 1) if eat == "galaxy" else ((1, 0.7, 0.85) if i % 3 == 0 else (0.7, 0.8, 1))
            ctx.arc(x, y, 1.6 + rnd.random() * 2.4, 0, 2 * math.pi); ctx.set_source_rgba(*col, 0.85); ctx.fill()
        if eat == "universe":
            for i in range(14):
                a = i / 14 * 6.28 + t * 0.1
                x, y = cx + math.cos(a) * 820, cy + math.sin(a) * 380
                ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.scale(1, 0.4)
                g2 = cairo.RadialGradient(0, 0, 2, 0, 0, 40); g2.add_color_stop_rgba(0, 1, 1, 0.9, 0.9); g2.add_color_stop_rgba(1, 0.6, 0.6, 1, 0)
                ctx.arc(0, 0, 40, 0, 2 * math.pi); ctx.set_source(g2); ctx.fill(); ctx.restore()
    # olay ufku
    ctx.arc(cx, cy, r * 1.06, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.75, 0.35, 0.95); ctx.set_line_width(7); ctx.stroke()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgb(0, 0, 0); ctx.fill()
    L.eyes(ctx, cx, cy - 10, r * 0.9, t, st["expr"])
    L.mouth(ctx, cx, cy - 10, r * 0.9, t, st["expr"])
    disk("front")

SCENES = {"scale": scene_scale, "gravity": scene_gravity, "planet": scene_planet, "blackhole": scene_blackhole}

# ------------------------------------------------------------ zaman çizelgesi
def build(ep, lang, cache):
    os.makedirs(cache, exist_ok=True)
    cfg = ep.get("voice_cfg", {})
    def vo(key, txt):
        p = os.path.join(cache, f"{lang}_{key}.npy")
        if os.path.exists(p) and open(p + ".txt", encoding="utf-8").read() == txt:
            return np.load(p)
        a = voices.speak(txt, lang, cfg)
        np.save(p, a); open(p + ".txt", "w", encoding="utf-8").write(txt)
        return a
    base = ep["base_kg"]
    segs = []
    hk = ep["hook"]
    v = vo("hook", hk["say"][lang])
    S0 = dict(hk, h=0, label=hk["label"][lang], icon_label=hk["icon_label"][lang])
    segs.append(dict(kind="hook", st=S0, prev=None, kg0=base, kg1=base, h0=0, h1=0, say=hk["say"][lang],
                     vstart=0.3, voice=v, dur=len(v) / SR + 0.9, idx=-1))
    prev, prev_kg, prev_h, phase = S0, base, 0, "scale"
    for i, stg in enumerate(ep["stages"]):
        st = dict(stg, label=stg["label"][lang])
        if "icon_label" in stg:
            st["icon_label"] = stg["icon_label"][lang]
        kg = base * 2 ** stg["h"]
        if stg["phase"] != phase:
            c = ep["cards"][stg["phase"]][lang]
            segs.append(dict(kind="card", st=dict(prev), prev=prev, kg0=prev_kg, kg1=prev_kg, h0=prev_h, h1=prev_h, say="",
                             card=c, vstart=0, voice=np.zeros(1, np.float32), dur=2.2, idx=i - 1))
            phase = stg["phase"]
        if stg.get("countdown"):
            v = vo(f"cd{i}", stg["cd"][lang])
            segs.append(dict(kind="countdown", st=dict(prev), prev=prev, kg0=prev_kg, kg1=prev_kg, h0=prev_h, h1=prev_h, say="",
                             vstart=0.2, voice=v, dur=len(v) / SR + 0.5, idx=i - 1))
        v = vo(f"st{i}", stg["say"][lang])
        segs.append(dict(kind="stage", st=st, prev=prev, kg0=prev_kg, kg1=kg, h0=prev_h, h1=stg["h"], say=stg["say"][lang],
                         vstart=0.45, voice=v, dur=max(3.4, len(v) / SR + 1.2), idx=i))
        prev, prev_kg, prev_h = st, kg, stg["h"]
    e = ep["end"]
    v = vo("end", e["say"][lang])
    segs.append(dict(kind="end", st=dict(prev, expr="laugh"), prev=prev, kg0=prev_kg, kg1=prev_kg, h0=prev_h, h1=prev_h,
                     say=e["say"][lang], vstart=0.6, voice=v, dur=len(v) / SR + 1.6, idx=len(ep["stages"]) - 1))
    t = 0
    for s in segs:
        s["t0"] = t; s["vdur"] = len(s["voice"]) / SR
        t += s["dur"]
    return segs, t

# ------------------------------------------------------------ arayüz
def draw_ui(ctx, ep, lang, seg, lt, kg, hours, prog):
    text(ctx, ep["title"][lang], W / 2, 70, 46, sw=9)
    x0, x1, y = 460, 1460, 104
    rrect(ctx, x0, y - 6, x1 - x0, 12, 6); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    rrect(ctx, x0, y - 6, max(12, (x1 - x0) * prog), 12, 6); ctx.set_source_rgb(1.0, 0.82, 0.1); ctx.fill()
    L.panel(ctx, 36, 140, 470, 160)
    cx, cy, cr = 116, 220, 52
    ctx.arc(cx, cy, cr, 0, 2 * math.pi); stroke_fill(ctx, (1, 1, 1), 6)
    el = hours * 3600
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for frac, ln, lw_, col in ((el / 43200, 0.5, 7, (0, 0, 0)), (el / 3600, 0.75, 5, (0, 0, 0)), (el / 60, 0.85, 3, (0.85, 0.1, 0.1))):
        a = frac * 2 * math.pi - math.pi / 2
        ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a) * cr * ln, cy + math.sin(a) * cr * ln)
        ctx.set_source_rgb(*col); ctx.set_line_width(lw_); ctx.stroke()
    text(ctx, "GEÇEN SÜRE" if lang == "tr" else "TIME PASSED", 190, 198, 28, fill=(1.0, 0.84, 0.1), sw=5, align="left")
    text(ctx, L.fmt_elapsed(el, lang), 190, 262, 52, sw=8, align="left")
    L.panel(ctx, W - 560, 140, 524, 200)
    st = seg["st"]
    sc = back_out(clamp(lt / 0.3)) if seg["kind"] == "stage" else 1
    ctx.save(); ctx.translate(W - 298, 205); ctx.scale(sc, sc)
    text(ctx, st["label"], 0, 0, 58, fill=(1.0, 0.84, 0.1), sw=10)
    ctx.restore()
    m = fmt_mass(kg, lang)
    ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(46)
    pre = "KİLOM: " if lang == "tr" else "WEIGHT: "
    fs = 46 if ctx.text_extents(pre + m).x_advance < 490 else 46 * 490 / ctx.text_extents(pre + m).x_advance
    text(ctx, pre + m, W - 298, 272, fs, sw=8)
    text(ctx, sci(kg, lang), W - 298, 318, 28, fill=(0.85, 0.9, 1), sw=5)

def draw_card(ctx, seg, lt):
    a = clamp(lt / 0.25) * clamp((seg["dur"] - lt) / 0.25)
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgba(0, 0.05, 0.05, 0.15, a); g.add_color_stop_rgba(1, 0.25, 0.02, 0.08, a)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    sc = back_out(clamp(lt / 0.4))
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.scale(sc, sc)
    text(ctx, seg["card"][0], 0, -60, 60, fill=(1, 0.84, 0.1), sw=8, alpha=a)
    text(ctx, seg["card"][1], 0, 70, 150, sw=20, alpha=a)
    ctx.restore()
    mini_head(ctx, W / 2, H / 2 + 230, 50 * a + 1, lt, "happy")

# ------------------------------------------------------------ kare
def render_frame(ctx, ep, lang, segs, t):
    seg, lt = L.state_at(segs, t)
    st = dict(seg["st"]); st["lang"] = lang
    e1 = ease((lt - 0.1) / 1.0) if seg["kind"] == "stage" else 1
    kg = math.exp(math.log(seg["kg0"]) + (math.log(seg["kg1"]) - math.log(seg["kg0"])) * e1)
    hours = seg["h0"] + (seg["h1"] - seg["h0"]) * e1
    st["kg_now"] = kg
    prev = seg["prev"]
    if prev is not None:
        prev = dict(prev); prev["kg_now"] = seg["kg0"]
    stage_like = seg["kind"] == "stage"
    punch = 1 + 0.04 * (1 - clamp(lt / 0.35)) if stage_like else 1
    shake = math.sin(lt * 90) * 8 * (1 - clamp(lt / 0.4)) if stage_like else 0
    if st.get("phase") == "gravity":
        shake += math.sin(t * 61) * 1.5 * st.get("grav", 1)
    ctx.save(); ctx.translate(W / 2 + shake, H / 2); ctx.scale(punch, punch); ctx.translate(-W / 2, -H / 2)
    SCENES[st["phase"]](ctx, st, lt if stage_like else 5.0, prev if stage_like else None, t)
    ctx.restore()
    n = len(ep["stages"])
    prog = clamp(0 if seg["idx"] < 0 else (seg["idx"] + (e1 if stage_like else 1)) / n)
    draw_ui(ctx, ep, lang, seg, lt, kg, hours, prog)
    if seg["kind"] == "card":
        draw_card(ctx, seg, lt)
    elif seg["kind"] == "countdown":
        L.draw_countdown(ctx, seg, lt)
    elif seg["kind"] == "end":
        L.draw_end(ctx, ep["end"], lang, lt); L.draw_caption(ctx, seg, lt)
    else:
        L.draw_caption(ctx, seg, lt)
    if stage_like and lt < 0.15:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - lt / 0.15)); ctx.fill()

def main():
    ep_path, lang, out = sys.argv[1], sys.argv[2], sys.argv[3]
    preview = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    root = os.path.dirname(os.path.abspath(__file__))
    ep = json.load(open(ep_path, encoding="utf-8"))
    segs, dur = build(ep, lang, os.path.join(root, "cache", ep["id"]))
    chap = []
    for s in segs:
        if s["kind"] in ("hook", "stage"):
            m, sec = divmod(int(s["t0"]), 60)
            chap.append(f"{m}:{sec:02d} {s['st']['label']}")
    open(out + ".chapters.txt", "w", encoding="utf-8").write("\n".join(chap))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    if preview:
        os.makedirs(preview, exist_ok=True)
        for k, s in enumerate(segs):
            t = s["t0"] + min(s["dur"] - 0.05, s["vstart"] + s["vdur"] * 0.5 + (0.9 if s["kind"] == "card" else 0))
            render_frame(ctx, ep, lang, segs, t)
            surf.write_to_png(os.path.join(preview, f"f{k:02d}.png"))
        print("preview", round(dur, 1)); return
    wav = out + ".wav"
    for s in segs:
        if s["kind"] == "card":
            s["kind_audio"] = "card"
    L.build_audio(ep, segs, dur, wav, root)
    nfr = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(nfr):
        render_frame(ctx, ep, lang, segs, f / FPS)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait(); os.remove(wav)
    print("ok", out, f"{dur:.1f}s")

if __name__ == "__main__":
    main()
