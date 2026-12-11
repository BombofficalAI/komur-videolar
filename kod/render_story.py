#!/usr/bin/env python3
"""Dikey hikâye Shorts'u: "Eşyalar Konuşsaydı" serisi.
python3 render_story.py episodes/seri1_b1.py tr out/seri1_b1_tr.mp4 [--preview DIR]
Senaryo bir .py dosyası: EP = dict(...). Her 'beat' bir konuşma satırı (ya da sessiz an)."""
import math, os, subprocess, sys, wave, runpy
import numpy as np, cairo
import render_scale as R
import render_long as L
from render_scale import clamp, ease, text, rrect, stroke_fill, wrap
import story_voice as SV
import social

W, H = 1080, 1920
FPS = 30
CUR = ['tr']
FEET = 1390   # kameranın 'odak y' değeri ekranda bu yüksekliğe gelir
SR = 44100
OL = (0.08, 0.08, 0.1)
ROOT = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ yüz (eşyalar için)
def face(ctx, cx, cy, r, t, talk=0.0, expr="happy", night_glow=False, look=0.0, mouth=True, seed=0):
    if os.environ.get("NOFACE"): return
    blink = ((t + seed * 0.77) % 3.4) < 0.11 and expr not in ("sleep", "evil")
    for side in (-1, 1):
        ex, ey = cx + side * 0.42 * r, cy - 0.1 * r
        if expr == "sleep":
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*OL); ctx.set_line_width(0.09 * r)
            ctx.arc(ex, ey - 0.05 * r, 0.2 * r, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke(); continue
        big = {"surprised": 1.2, "scared": 1.28}.get(expr, 1.0)
        ew, eh = 0.27 * r * big, 0.33 * r * big * (0.1 if blink else 1)
        ctx.save(); ctx.translate(ex, ey); ctx.scale(ew, eh); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        if expr == "evil" or night_glow:
            ctx.set_source_rgb(1.0, 0.85, 0.2) if expr != "evil" else ctx.set_source_rgb(1.0, 0.25, 0.15)
            ctx.fill_preserve(); ctx.set_source_rgb(*OL); ctx.set_line_width(0.05 * r); ctx.stroke()
        else:
            stroke_fill(ctx, (1, 1, 1), 0.05 * r, OL)
        if blink:
            continue
        pr = {"surprised": 0.1, "scared": 0.08}.get(expr, 0.14) * r
        ctx.arc(ex + look * 0.12 * r, ey + 0.03 * r, pr, 0, 2 * math.pi); ctx.set_source_rgb(*OL); ctx.fill()
        ctx.arc(ex + look * 0.12 * r + pr * 0.4, ey - pr * 0.3, pr * 0.33, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        # kaşlar
        ctx.set_source_rgb(*OL); ctx.set_line_width(0.07 * r); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        by = ey - eh - 0.12 * r
        if expr in ("angry", "evil"):
            ctx.move_to(ex - side * 0.05 * r, by + 0.12 * r); ctx.line_to(ex + side * 0.28 * r, by - 0.05 * r); ctx.stroke()
        elif expr in ("worried", "scared"):
            ctx.move_to(ex - side * 0.05 * r, by - 0.06 * r); ctx.line_to(ex + side * 0.28 * r, by + 0.08 * r); ctx.stroke()
        elif expr in ("happy", "laugh", "surprised", "curious"):
            ctx.arc(ex, by + 0.12 * r, 0.22 * r, 1.2 * math.pi, 1.8 * math.pi); ctx.stroke()
    if not mouth:
        return
    mx, my = cx, cy + 0.42 * r
    o = clamp(talk)
    if o > 0.06 or expr in ("surprised", "scared", "laugh"):
        oo = max(o, 0.5 if expr in ("surprised", "scared") else 0.0, 0.7 if expr == "laugh" else 0)
        mw, mh = 0.24 * r * (1 + 0.3 * oo), 0.05 * r + 0.24 * r * oo
        ctx.save(); ctx.translate(mx, my); ctx.scale(mw, mh); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.45, 0.06, 0.1); ctx.fill_preserve(); ctx.set_source_rgb(*OL); ctx.set_line_width(0.05 * r); ctx.stroke()
        if mh > 0.12 * r:
            ctx.save(); ctx.translate(mx, my + mh * 0.5); ctx.scale(mw * 0.55, mh * 0.35); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.95, 0.45, 0.5); ctx.fill()
    else:
        ctx.set_source_rgb(*OL); ctx.set_line_width(0.06 * r); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        if expr in ("worried", "sleep"):
            ctx.move_to(mx - 0.14 * r, my + 0.04 * r); ctx.line_to(mx + 0.14 * r, my); ctx.stroke()
        elif expr in ("angry", "evil"):
            ctx.arc(mx, my + 0.2 * r, 0.2 * r, 1.25 * math.pi, 1.75 * math.pi); ctx.stroke()
            if expr == "evil":
                ctx.arc(mx, my - 0.1 * r, 0.24 * r, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
        else:
            ctx.arc(mx, my - 0.1 * r, 0.22 * r, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()

def legs(ctx, x, y, s, t, walk=0.0, spread=30, color=OL):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*color); ctx.set_line_width(7 * s)
    for side in (-1, 1):
        ph = math.sin(t * 12 + (0 if side < 0 else math.pi)) * walk
        ctx.move_to(x + side * spread * s, y - 4 * s); ctx.line_to(x + side * spread * s + ph * 14 * s, y + 26 * s); ctx.stroke()
        ctx.save(); ctx.translate(x + side * spread * s + ph * 14 * s + side * 5 * s, y + 28 * s); ctx.scale(12 * s, 6 * s)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()

def bob(t, talk, s, k=1.0):
    return -abs(math.sin(t * 9)) * 6 * s * clamp(talk) * k

# ------------------------------------------------------------------ karakterler (x, y = ayak hizası)
def ch_zirr(ctx, x, y, s, t, talk, expr, glow, a):
    y += bob(t, talk, s) - 28 * s
    shake = math.sin(t * 70) * 5 * s if a.get("ring") else 0
    x += shake
    r = 78 * s
    for side in (-1, 1):   # çanlar
        ctx.arc(x + side * 0.62 * r, y - 0.95 * r - r, 0.42 * r, math.pi, 2 * math.pi); ctx.close_path()
        stroke_fill(ctx, (0.95, 0.75, 0.2), 4 * s, OL)
    ctx.move_to(x, y - 2 * r - 0.1 * r); ctx.line_to(x, y - 2.25 * r); ctx.set_line_width(6 * s); ctx.set_source_rgb(*OL); ctx.stroke()
    legs(ctx, x, y - 6 * s, s, t, a.get("walk", 0), 34)
    ctx.arc(x, y - r - 4 * s, r, 0, 2 * math.pi); stroke_fill(ctx, (0.88, 0.2, 0.22), 5 * s, OL)
    ctx.arc(x, y - r - 4 * s, r * 0.8, 0, 2 * math.pi); stroke_fill(ctx, (0.98, 0.97, 0.92), 3 * s, OL)
    for i in range(12):
        an = i / 12 * 2 * math.pi
        ctx.move_to(x + math.cos(an) * r * 0.72, y - r - 4 * s + math.sin(an) * r * 0.72)
        ctx.line_to(x + math.cos(an) * r * 0.78, y - r - 4 * s + math.sin(an) * r * 0.78)
        ctx.set_line_width(3 * s); ctx.set_source_rgb(0.4, 0.4, 0.45); ctx.stroke()
    face(ctx, x, y - r - 4 * s, r * 0.62, t, talk, expr, glow, seed=1)
    if a.get("ring"):
        for k in range(3):
            rr = r * (1.3 + 0.25 * k + (t * 2 % 0.25))
            ctx.arc(x, y - r, rr, -2.4, -0.7); ctx.set_source_rgba(1, 0.85, 0.2, 0.7 - 0.2 * k); ctx.set_line_width(5 * s); ctx.stroke()

def ch_tiki(ctx, x, y, s, t, talk, expr, glow, a):
    y += bob(t, talk, s, 1.4)
    w, h = 74 * s, 230 * s
    tilt = math.sin(t * 6) * 0.06 * clamp(talk)
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt + a.get("rot", 0)); ctx.translate(-x, -y)
    legs(ctx, x, y - 10 * s, s, t, a.get("walk", 0), 20)
    rrect(ctx, x - w / 2, y - h - 10 * s, w, h, 28 * s); stroke_fill(ctx, (0.17, 0.17, 0.2), 5 * s, OL)
    ctx.arc(x, y - h + 26 * s, 11 * s, 0, 2 * math.pi); ctx.set_source_rgb(0.9, 0.15, 0.15); ctx.fill()
    cols = [(0.3, 0.75, 0.35), (0.95, 0.8, 0.2), (0.25, 0.55, 0.95)]
    for i in range(3):
        for j in range(3):
            ctx.arc(x + (j - 1) * 20 * s, y - 95 * s + i * 24 * s, 7.5 * s, 0, 2 * math.pi)
            ctx.set_source_rgb(*cols[(i + j) % 3]) if (i, j) == (0, 1) else ctx.set_source_rgb(0.55, 0.56, 0.62); ctx.fill()
    face(ctx, x, y - h + 90 * s, 34 * s, t, talk, expr, glow, seed=2)
    ctx.restore()

def ch_demli(ctx, x, y, s, t, talk, expr, glow, a):
    y += bob(t, talk, s, 0.6)
    r = 120 * s
    steel = (0.78, 0.8, 0.84)
    legs(ctx, x, y - 4 * s, s * 1.2, t, a.get("walk", 0), 40)
    # alt demlik (büyük)
    ctx.move_to(x - r, y - 0.2 * r); ctx.curve_to(x - 1.15 * r, y - 1.2 * r, x + 1.15 * r, y - 1.2 * r, x + r, y - 0.2 * r)
    ctx.curve_to(x + 0.9 * r, y + 0.05 * r, x - 0.9 * r, y + 0.05 * r, x - r, y - 0.2 * r); ctx.close_path()
    g = cairo.LinearGradient(x - r, 0, x + r, 0)
    g.add_color_stop_rgb(0, 0.62, 0.64, 0.7); g.add_color_stop_rgb(0.4, 0.92, 0.93, 0.96); g.add_color_stop_rgb(1, 0.6, 0.62, 0.68)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*OL); ctx.set_line_width(5 * s); ctx.stroke()
    # emzik
    ctx.move_to(x + 0.85 * r, y - 0.45 * r); ctx.curve_to(x + 1.35 * r, y - 0.55 * r, x + 1.4 * r, y - 0.95 * r, x + 1.55 * r, y - 1.0 * r)
    ctx.set_line_width(22 * s); ctx.set_source_rgb(*OL); ctx.stroke_preserve(); ctx.set_line_width(14 * s); ctx.set_source_rgb(*steel); ctx.stroke()
    # üst demlik (küçük, desenli)
    ux, uy, ur = x, y - 0.95 * r, 0.58 * r
    ctx.move_to(ux - ur, uy); ctx.curve_to(ux - 1.1 * ur, uy - 1.25 * ur, ux + 1.1 * ur, uy - 1.25 * ur, ux + ur, uy); ctx.close_path()
    stroke_fill(ctx, (0.96, 0.95, 0.92), 4 * s, OL)
    for k in range(3):
        ctx.arc(ux + (k - 1) * 0.5 * ur, uy - 0.45 * ur, 0.13 * ur, 0, 2 * math.pi); ctx.set_source_rgb(0.8, 0.2, 0.25); ctx.fill()
    ctx.arc(ux, uy - 1.0 * ur, 0.14 * ur, 0, 2 * math.pi); stroke_fill(ctx, (0.2, 0.2, 0.22), 3 * s, OL)
    # sap
    ctx.arc(x - 0.95 * r, y - 0.55 * r, 0.35 * r, 0.6 * math.pi, 1.4 * math.pi); ctx.set_line_width(12 * s); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.stroke()
    fx, fy = x, y - 0.48 * r
    face(ctx, fx, fy, 0.42 * r, t, talk, expr, glow, seed=3)
    # bıyık
    ctx.set_source_rgb(0.25, 0.22, 0.22)
    for side in (-1, 1):
        ctx.save(); ctx.translate(fx + side * 0.13 * r, fy + 0.1 * r - 0.04 * r * clamp(talk)); ctx.rotate(side * 0.25)
        ctx.scale(0.16 * r, 0.06 * r); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    if talk > 0.1 or a.get("steam"):
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            sx, sy = x + 1.55 * r + math.sin(ph * 6 + k) * 10 * s, y - 1.05 * r - ph * 120 * s
            ctx.arc(sx, sy, (8 + ph * 16) * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - ph)); ctx.fill()

def ch_bekir(ctx, x, y, s, t, talk, expr, glow, a):
    y += bob(t, talk, s, 0.4)
    w, h = 260 * s, 560 * s
    legs(ctx, x, y - 8 * s, s * 1.3, t, a.get("walk", 0), 70)
    rrect(ctx, x - w / 2, y - h - 8 * s, w, h, 26 * s); stroke_fill(ctx, (0.93, 0.95, 0.97), 6 * s, OL)
    ctx.move_to(x - w / 2, y - h * 0.62); ctx.line_to(x + w / 2, y - h * 0.62); ctx.set_line_width(5 * s); ctx.set_source_rgb(*OL); ctx.stroke()
    for yy in (y - h * 0.8, y - h * 0.4):
        rrect(ctx, x + w / 2 - 34 * s, yy - 40 * s, 14 * s, 80 * s, 7 * s); stroke_fill(ctx, (0.7, 0.72, 0.76), 3 * s, OL)
    for k, c in enumerate([(0.95, 0.3, 0.3), (0.3, 0.6, 0.95), (0.98, 0.8, 0.2)]):   # mıknatıslar
        ctx.arc(x - w * 0.3 + k * 34 * s, y - h * 0.3 + (k % 2) * 30 * s, 12 * s, 0, 2 * math.pi); ctx.set_source_rgb(*c); ctx.fill()
    face(ctx, x - 10 * s, y - h * 0.82, 70 * s, t, talk, expr, glow, seed=4)
    if a.get("cold"):
        for k in range(6):
            ph = (t * 0.5 + k / 6) % 1
            ctx.arc(x + (k - 2.5) * 30 * s, y - h * 0.62 + ph * 120 * s, 6 * s, 0, 2 * math.pi); ctx.set_source_rgba(0.8, 0.95, 1, 0.8 * (1 - ph)); ctx.fill()

def ch_lutfi(ctx, x, y, s, t, talk, expr, glow, a):
    y += bob(t, talk, s, 0.5)
    on = a.get("on", True)
    ctx.move_to(x - 60 * s, y); ctx.line_to(x + 60 * s, y); ctx.set_line_width(14 * s); ctx.set_source_rgb(0.25, 0.22, 0.2); ctx.stroke()
    ctx.move_to(x, y); ctx.line_to(x, y - 430 * s); ctx.set_line_width(10 * s); ctx.stroke()
    if on:
        g = cairo.RadialGradient(x, y - 420 * s, 10 * s, x, y - 380 * s, 420 * s)
        g.add_color_stop_rgba(0, 1, 0.9, 0.55, 0.45); g.add_color_stop_rgba(1, 1, 0.9, 0.55, 0)
        ctx.arc(x, y - 380 * s, 420 * s, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    ctx.move_to(x - 70 * s, y - 420 * s); ctx.line_to(x + 70 * s, y - 420 * s); ctx.line_to(x + 45 * s, y - 560 * s); ctx.line_to(x - 45 * s, y - 560 * s); ctx.close_path()
    stroke_fill(ctx, (1.0, 0.86, 0.55) if on else (0.75, 0.68, 0.5), 5 * s, OL)
    face(ctx, x, y - 490 * s, 44 * s, t, talk, expr, glow, seed=5)

def ch_mahmut(ctx, x, y, s, t, talk, expr, glow, a):
    y += bob(t, talk, s)
    w, h = 220 * s, 120 * s
    for side in (-1, 1):
        ctx.move_to(x + side * 70 * s, y - h); ctx.line_to(x + side * 95 * s, y - h - 120 * s); ctx.set_line_width(9 * s); ctx.set_source_rgb(*OL); ctx.stroke()
    rrect(ctx, x - w / 2, y - h, w, h, 20 * s); stroke_fill(ctx, (0.92, 0.93, 0.95), 5 * s, OL)
    for k in range(5):
        on = int(t * 6 + k * 1.7) % 3 != 0 or a.get("signal")
        ctx.arc(x - 70 * s + k * 35 * s, y - 22 * s, 7 * s, 0, 2 * math.pi)
        ctx.set_source_rgb(0.2, 0.95, 0.4) if on else ctx.set_source_rgb(0.2, 0.35, 0.25); ctx.fill()
    face(ctx, x, y - 75 * s, 34 * s, t, talk, expr, glow, seed=6)
    if a.get("signal"):
        for k in range(4):
            ph = (t * 1.2 + k / 4) % 1
            ctx.arc(x, y - h - 120 * s, (40 + ph * 520) * s, -2.6, -0.55); ctx.set_source_rgba(*a.get("color", (1, 0.3, 0.2)), 0.9 * (1 - ph)); ctx.set_line_width(10 * s); ctx.stroke()

def ch_ayakkabi(ctx, x, y, s, t, talk, expr, glow, a):
    for k, side in enumerate((-1, 1)):
        bx = x + side * 70 * s
        by = y + bob(t + k, talk, s)
        ctx.move_to(bx - 70 * s, by); ctx.line_to(bx + 80 * s, by); ctx.curve_to(bx + 90 * s, by - 40 * s, bx + 30 * s, by - 50 * s, bx, by - 55 * s)
        ctx.line_to(bx - 60 * s, by - 80 * s); ctx.line_to(bx - 70 * s, by); ctx.close_path(); stroke_fill(ctx, (0.97, 0.97, 0.97), 4 * s, OL)
        ctx.move_to(bx - 72 * s, by - 6 * s); ctx.line_to(bx + 84 * s, by - 6 * s); ctx.set_line_width(10 * s); ctx.set_source_rgb(0.85, 0.85, 0.88); ctx.stroke()
        ctx.set_source_rgb(0.25, 0.25, 0.3); ctx.set_line_width(6 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(3):   # kalın bağcıklar
            lx = bx - 40 * s + j * 16 * s; ly = by - 62 * s + j * 6 * s
            ctx.move_to(lx - 8 * s, ly); ctx.line_to(lx + 14 * s, ly + 8 * s); ctx.stroke()
        ctx.move_to(bx - 8 * s, by - 52 * s); ctx.curve_to(bx + 10 * s, by - 80 * s, bx + 30 * s, by - 60 * s, bx + 4 * s, by - 50 * s); ctx.stroke()
        face(ctx, bx + 25 * s, by - 32 * s, 22 * s, t, talk if k == 1 else talk * 0.6, expr, glow, seed=7 + k)

def ch_cay(ctx, x, y, s, t, talk, expr, glow, a):
    """İnce belli çay bardağı + tabak. a['heat'] 0..1 -> kızarır, parlar, erir."""
    heat = clamp(a.get("heat", 0.0))
    y += bob(t, talk, s, 0.5)
    melt = clamp((heat - 0.55) / 0.3)
    # tabak
    ctx.save(); ctx.translate(x, y - 8 * s); ctx.scale(120 * s, 22 * s); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    stroke_fill(ctx, (0.95, 0.95, 0.97), 4 * s, OL)
    ctx.save(); ctx.translate(x, y - 12 * s); ctx.scale(80 * s, 12 * s); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.75, 0.15, 0.2); ctx.set_line_width(4 * s); ctx.stroke()
    # parıltı
    if heat > 0.05:
        g = cairo.RadialGradient(x, y - 120 * s, 20 * s, x, y - 120 * s, (180 + 500 * heat) * s)
        g.add_color_stop_rgba(0, 1, 0.9 - 0.5 * heat, 0.4 - 0.3 * heat, 0.75 * heat); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
        ctx.arc(x, y - 120 * s, (180 + 500 * heat) * s, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    # bardak (ince belli) - erirken aşağı sarkar
    h = 200 * s * (1 - 0.35 * melt); top = y - 16 * s - h
    wt, wm, wb = 58 * s * (1 + 0.3 * melt), 34 * s * (1 + 0.6 * melt), 46 * s * (1 + 0.5 * melt)
    def gpath():
        ctx.new_path()
        ctx.move_to(x - wt, top)
        ctx.curve_to(x - wt, top + h * 0.35, x - wm, top + h * 0.45, x - wm, top + h * 0.55)
        ctx.curve_to(x - wm, top + h * 0.7, x - wb, top + h * 0.85, x - wb, y - 16 * s)
        ctx.line_to(x + wb, y - 16 * s)
        ctx.curve_to(x + wb, top + h * 0.85, x + wm, top + h * 0.7, x + wm, top + h * 0.55)
        ctx.curve_to(x + wm, top + h * 0.45, x + wt, top + h * 0.35, x + wt, top)
        ctx.close_path()
    tea = (0.75 - 0.1 * heat + 0.35 * heat, 0.22 + 0.25 * heat * heat, 0.08 + 0.1 * heat)
    if heat > 0.8:
        k = (heat - 0.8) / 0.2; tea = (1, 0.7 + 0.3 * k, 0.4 + 0.6 * k)
    gpath(); ctx.set_source_rgba(0.85, 0.92, 0.98, 0.55); ctx.fill()
    ctx.save(); gpath(); ctx.clip()
    ctx.rectangle(x - 120 * s, top + h * 0.14, 240 * s, h); ctx.set_source_rgb(*tea); ctx.fill()
    ctx.restore()
    gpath(); ctx.set_source_rgb(*OL); ctx.set_line_width(4 * s); ctx.stroke()
    ctx.move_to(x - wt * 0.6, top + 12 * s); ctx.line_to(x - wm * 0.7, top + h * 0.5); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(6 * s); ctx.stroke()
    face(ctx, x, top + h * 0.55, 30 * s, t, talk, expr, glow, seed=11)
    # buhar / alev
    n = 3 + int(6 * heat)
    for k in range(n):
        ph = (t * (0.8 + 1.5 * heat) + k / n) % 1
        sx = x + math.sin(ph * 6 + k) * (14 + 30 * heat) * s; sy = top - ph * (140 + 260 * heat) * s
        rr = (8 + ph * 18 + 20 * heat) * s
        col = (1, 1, 1, 0.6 * (1 - ph)) if heat < 0.3 else (1, 0.6 - 0.4 * ph, 0.1, 0.8 * (1 - ph))
        ctx.arc(sx, sy, rr, 0, 2 * math.pi); ctx.set_source_rgba(*col); ctx.fill()

def ch_telefon(ctx, x, y, s, t, talk, expr, glow, a):
    y += bob(t, talk, s, 1.0)
    w, h = 150 * s, 290 * s
    legs(ctx, x, y - 8 * s, s, t, a.get("walk", 0), 26)
    rrect(ctx, x - w / 2, y - h - 8 * s, w, h, 26 * s); stroke_fill(ctx, (0.12, 0.12, 0.14), 5 * s, OL)
    bat = a.get("battery", 0.8)
    scr = (0.25, 0.55, 0.95) if bat > 0.15 else (0.35, 0.12, 0.12)
    rrect(ctx, x - w / 2 + 10 * s, y - h + 6 * s, w - 20 * s, h - 34 * s, 16 * s)
    g = cairo.LinearGradient(0, y - h, 0, y)
    g.add_color_stop_rgb(0, *[min(1, c + 0.15) for c in scr]); g.add_color_stop_rgb(1, *scr)
    ctx.set_source(g); ctx.fill()
    rrect(ctx, x - 22 * s, y - h, 44 * s, 10 * s, 5 * s); ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.fill()
    # pil göstergesi
    bx, by = x + w / 2 - 50 * s, y - h + 16 * s
    rrect(ctx, bx, by, 30 * s, 14 * s, 3 * s); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(2 * s); ctx.stroke()
    ctx.rectangle(bx + 2 * s, by + 2 * s, 26 * s * clamp(bat), 10 * s)
    ctx.set_source_rgb(0.3, 0.9, 0.4) if bat > 0.2 else ctx.set_source_rgb(1, 0.25, 0.2); ctx.fill()
    if a.get("badge"):
        ctx.arc(x + w / 2 - 6 * s, y - h - 2 * s, 22 * s, 0, 2 * math.pi); ctx.set_source_rgb(0.95, 0.2, 0.25); ctx.fill()
        text(ctx, str(a["badge"]), x + w / 2 - 6 * s, y - h + 8 * s, 26 * s, stroke=None)
    if a.get("crack"):
        ctx.move_to(x - w / 2 + 14 * s, y - h + 40 * s); ctx.line_to(x - 20 * s, y - h + 70 * s); ctx.line_to(x - 30 * s, y - h + 110 * s)
        ctx.move_to(x - 20 * s, y - h + 70 * s); ctx.line_to(x + 10 * s, y - h + 60 * s)
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(2.5 * s); ctx.stroke()
    face(ctx, x, y - h * 0.55, 44 * s, t, talk, expr, glow, seed=12)

def ch_komur(ctx, x, y, s, t, talk, expr, glow, a):
    h = 520 * s
    if a.get("lying"):
        ctx.save(); ctx.translate(x, y); ctx.rotate(-math.pi / 2); ctx.translate(-x, -y)
        L.figure3(ctx, x, y, h, t, "idle", "sleep" if expr == "sleep" else expr)
        ctx.restore()
        if expr == "sleep":
            for k in range(3):
                ph = (t * 0.5 + k / 3) % 1
                text(ctx, "z", x + 60 * s + ph * 90 * s, y - 120 * s - ph * 150 * s - k * 10, (30 + ph * 30) * s, fill=(1, 1, 1), sw=5, alpha=1 - ph)
        return
    yy = y + bob(t, talk, s, 0.8) - (abs(math.sin(t * 10)) * 14 * s if a.get("walk") else 0)
    L.figure3(ctx, x, yy, h, t, a.get("pose", "idle"), expr)

CHARS = dict(telefon=ch_telefon, cay=ch_cay, zirr=ch_zirr, tiki=ch_tiki, demli=ch_demli, bekir=ch_bekir, lutfi=ch_lutfi, mahmut=ch_mahmut, komur=ch_komur, ayakkabi=ch_ayakkabi)
NAMES = {"tr": dict(emre="KUZEN EMRE", zombi="ZOMBİLER", telefon="TELEFON", cay="ÇAY", komur="KÖMÜR", zirr="ZIRR", tiki="TIKI", demli="DEMLİ DAYI", bekir="BUZDOLABI BEKİR", lutfi="LAMBA LÜTFİ",
                    mahmut="MODEM MAHMUT", spiker="SPİKER", ayakkabi="AYAKKABILAR", anlatici=""),
         "en": dict(emre="COUSIN JOSH", zombi="ZOMBIES", telefon="PHONE", cay="TEA", komur="INKY", zirr="BUZZ", tiki="CLICKY", demli="UNCLE BREW", bekir="FRIDGE FRED", lutfi="LAMPY",
                    mahmut="ROUTER RAY", spiker="NEWS ANCHOR", ayakkabi="THE SHOES", anlatici="")}
COLORS = dict(emre=(0.45, 0.65, 0.4), zombi=(0.4, 0.6, 0.35), telefon=(0.25, 0.55, 0.95), cay=(0.8, 0.35, 0.15), komur=(0.88, 0.16, 0.18), zirr=(0.95, 0.45, 0.2), tiki=(0.3, 0.3, 0.4), demli=(0.55, 0.6, 0.7), bekir=(0.3, 0.6, 0.9),
              lutfi=(0.95, 0.75, 0.2), mahmut=(0.2, 0.7, 0.4), spiker=(0.4, 0.4, 0.5), ayakkabi=(0.6, 0.6, 0.65))

# ------------------------------------------------------------------ sahneler (dünya koordinatı; zemin y=1500)
FLOOR = 1500
def wall(ctx, x0, x1, col, night):
    ctx.rectangle(x0, -2500, x1 - x0, FLOOR + 2500); ctx.set_source_rgb(*col); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.07)
    for k in range(int(x0) // 120 * 120, int(x1), 120):
        ctx.rectangle(k, -2500, 40, FLOOR + 2500); ctx.fill()
    ctx.rectangle(x0, FLOOR - 40, x1 - x0, 40); ctx.set_source_rgb(0.95, 0.93, 0.88); ctx.fill()
    ctx.rectangle(x0, FLOOR, x1 - x0, 1500); ctx.set_source_rgb(0.62, 0.42, 0.28); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.12)
    for k in range(int(x0) // 160 * 160, int(x1), 160):
        ctx.move_to(k, FLOOR); ctx.line_to(k - 80, FLOOR + 1500); ctx.set_line_width(4); ctx.stroke()

def window(ctx, x, y, w, h, night, t):
    rrect(ctx, x - 14, y - 14, w + 28, h + 28, 10); stroke_fill(ctx, (0.96, 0.96, 0.95), 5, OL)
    g = cairo.LinearGradient(0, y, 0, y + h)
    if night:
        g.add_color_stop_rgb(0, 0.05, 0.07, 0.2); g.add_color_stop_rgb(1, 0.12, 0.15, 0.35)
    else:
        g.add_color_stop_rgb(0, 0.45, 0.72, 0.98); g.add_color_stop_rgb(1, 0.75, 0.9, 1.0)
    ctx.rectangle(x, y, w, h); ctx.set_source(g); ctx.fill()
    if night:
        ctx.arc(x + w * 0.7, y + h * 0.3, 40, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.96, 0.85); ctx.fill()
        rng = np.random.default_rng(int(x))
        for _ in range(14):
            sx, sy = x + rng.random() * w, y + rng.random() * h * 0.8
            ctx.arc(sx, sy, 2 + (math.sin(t * 3 + sx) + 1), 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 0.9); ctx.fill()
    else:
        ctx.arc(x + w * 0.25, y + h * 0.3, 34, 0, 2 * math.pi); ctx.arc(x + w * 0.35, y + h * 0.28, 44, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h); ctx.move_to(x, y + h / 2); ctx.line_to(x + w, y + h / 2)
    ctx.set_line_width(10); ctx.set_source_rgb(0.96, 0.96, 0.95); ctx.stroke()
    ctx.rectangle(x - 40, y - 40, 60, h + 120); ctx.set_source_rgb(0.75, 0.25, 0.3); ctx.fill()
    ctx.rectangle(x + w - 20, y - 40, 60, h + 120); ctx.fill()

def scene_salon(ctx, night, t, a):
    wall(ctx, -900, 4300, (0.96, 0.86, 0.66), night)
    window(ctx, 120, 520, 420, 520, night, t)
    # halı
    ctx.save(); ctx.translate(1150, FLOOR + 120); ctx.scale(620, 90); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.7, 0.2, 0.22); ctx.fill()
    ctx.save(); ctx.translate(1150, FLOOR + 120); ctx.scale(520, 70); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.85, 0.65, 0.3); ctx.set_line_width(6); ctx.stroke()
    # koltuk
    rrect(ctx, 700, 1080, 620, 260, 60); stroke_fill(ctx, (0.25, 0.45, 0.65), 6, OL)
    rrect(ctx, 650, 1230, 720, 200, 50); stroke_fill(ctx, (0.3, 0.52, 0.72), 6, OL)
    for xx in (650, 1290):
        rrect(ctx, xx, 1170, 80, 260, 36); stroke_fill(ctx, (0.22, 0.42, 0.6), 6, OL)
    # sehpa
    for xx in (1030, 1320):
        ctx.rectangle(xx, 1400, 16, 100); ctx.set_source_rgb(0.4, 0.26, 0.16); ctx.fill()
    rrect(ctx, 990, 1385, 380, 28, 10); stroke_fill(ctx, (0.55, 0.36, 0.22), 5, OL)
    # TV ünitesi
    rrect(ctx, 1600, 1260, 520, 240, 14); stroke_fill(ctx, (0.45, 0.3, 0.2), 6, OL)
    rrect(ctx, 1620, 800, 480, 300, 16); stroke_fill(ctx, (0.1, 0.1, 0.12), 8, OL)
    scr = a.get("tv")
    ctx.rectangle(1640, 820, 440, 260)
    if scr == "news":
        ctx.set_source_rgb(0.12, 0.2, 0.5); ctx.fill()
        ctx.rectangle(1640, 1010, 440, 50); ctx.set_source_rgb(0.85, 0.1, 0.1); ctx.fill()
        tt = a.get("tv_text", "SON DAKİKA")
        tt = tt[CUR[0]] if isinstance(tt, dict) else tt
        text(ctx, tt, 1860, 1045, 30 if len(tt) < 26 else 30 * 26 / len(tt), sw=0)
    elif scr == "static":
        rng = np.random.default_rng(int(t * 30))
        ctx.set_source_rgb(0.3, 0.3, 0.32); ctx.fill()
        for _ in range(90):
            ctx.rectangle(1640 + rng.random() * 430, 820 + rng.random() * 250, 10, 4); ctx.set_source_rgb(*(rng.random(),) * 3); ctx.fill()
    elif scr == "cartoon":
        ctx.set_source_rgb(0.4, 0.8, 0.95); ctx.fill()
        ctx.arc(1860 + math.sin(t * 2) * 120, 980 - abs(math.sin(t * 5)) * 80, 40, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.2); ctx.fill()
    else:
        ctx.set_source_rgb(0.05, 0.06, 0.08); ctx.fill()
    ctx.move_to(1660, 830); ctx.line_to(1760, 830); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.set_line_width(10); ctx.stroke()
    # mutfak tezgâhı
    ctx.rectangle(2350, 1080, 700, 420); stroke_fill(ctx, (0.85, 0.82, 0.78), 6, OL)
    ctx.rectangle(2330, 1050, 740, 40); stroke_fill(ctx, (0.35, 0.35, 0.38), 6, OL)
    for k in range(3):
        rrect(ctx, 2380 + k * 225, 1130, 190, 320, 10); stroke_fill(ctx, (0.92, 0.9, 0.86), 4, OL)
    # ocak
    ctx.rectangle(2420, 1030, 300, 22); ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.fill()
    # duvar saati ve tablo
    rrect(ctx, 780, 520, 300, 220, 8); stroke_fill(ctx, (0.55, 0.4, 0.25), 8, OL)
    ctx.rectangle(800, 540, 260, 180); ctx.set_source_rgb(0.5, 0.75, 0.55); ctx.fill()
    ctx.move_to(800, 720); ctx.line_to(900, 620); ctx.line_to(980, 690); ctx.line_to(1060, 600); ctx.line_to(1060, 720); ctx.close_path()
    ctx.set_source_rgb(0.3, 0.5, 0.35); ctx.fill()
    hl = a.get("heat_room", 0)
    if hl > 0:
        ctx.rectangle(-2000, -3000, 8000, 8000); ctx.set_source_rgba(1, 0.45 - 0.25 * hl, 0.05, 0.18 + 0.4 * hl); ctx.fill()
        if hl > 0.35:
            for k in range(40):     # alevler
                fx = -400 + k * 110
                ph = (t * 2 + k * 0.37) % 1
                fh = (120 + 260 * hl) * (0.6 + 0.4 * math.sin(t * 7 + k))
                ctx.move_to(fx - 50, FLOOR + 30); ctx.curve_to(fx - 40, FLOOR - fh * 0.5, fx + 10, FLOOR - fh * 0.7, fx, FLOOR - fh)
                ctx.curve_to(fx + 20, FLOOR - fh * 0.6, fx + 50, FLOOR - fh * 0.4, fx + 50, FLOOR + 30); ctx.close_path()
                ctx.set_source_rgba(1, 0.55 + 0.3 * ph, 0.1, 0.85); ctx.fill()

def scene_yatak(ctx, night, t, a):
    wall(ctx, -900, 3000, (0.72, 0.82, 0.92), night)
    window(ctx, 1100, 480, 400, 480, night, t)
    # yatak
    rrect(ctx, 140, 900, 60, 600, 20); stroke_fill(ctx, (0.5, 0.33, 0.2), 6, OL)
    rrect(ctx, 180, 1200, 760, 160, 30); stroke_fill(ctx, (0.96, 0.96, 0.98), 6, OL)
    rrect(ctx, 200, 1150, 200, 80, 30); stroke_fill(ctx, (1, 1, 1), 5, OL)
    ctx.rectangle(180, 1350, 760, 150); stroke_fill(ctx, (0.5, 0.33, 0.2), 6, OL)
    if a.get("blanket", True):
        rrect(ctx, 330, 1170, 620, 140, 40); stroke_fill(ctx, (0.35, 0.55, 0.85), 6, OL)
    # komodin
    rrect(ctx, 960, 1240, 230, 260, 12); stroke_fill(ctx, (0.55, 0.38, 0.24), 6, OL)
    # kapı
    ctx.rectangle(1700, 760, 330, 740); stroke_fill(ctx, (0.6, 0.42, 0.28), 8, OL)
    ctx.arc(1740, 1150, 16, 0, 2 * math.pi); stroke_fill(ctx, (0.95, 0.8, 0.3), 4, OL)
    if a.get("locked"):
        ctx.arc(1740, 1200, 10, 0, 2 * math.pi); ctx.set_source_rgb(*OL); ctx.fill()

def scene_dunya(ctx, night, t, a):
    ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(0.02, 0.02, 0.08); ctx.fill()
    rng = np.random.default_rng(5)
    for _ in range(220):
        ctx.arc(rng.random() * 2600 - 800, rng.random() * 2600 - 300, rng.random() * 2.5 + 0.5, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    cx, cy, r = 540, 1000, 430
    g = cairo.RadialGradient(cx - 120, cy - 120, 50, cx, cy, r)
    g.add_color_stop_rgb(0, 0.3, 0.6, 1.0); g.add_color_stop_rgb(1, 0.08, 0.2, 0.55)
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.clip()
    rot = t * 18
    for (lx, ly, lw, lh) in ((-200, -150, 260, 200), (40, -260, 300, 160), (120, 40, 220, 300), (-280, 120, 180, 220), (260, -60, 140, 120)):
        xx = cx + ((lx + rot + 800) % 1400) - 700
        ctx.save(); ctx.translate(xx, cy + ly); ctx.scale(lw / 2, lh / 2); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.25, 0.65, 0.35); ctx.fill()
    ctx.restore()
    hs = a.get("hotspot", 0)
    if hs:
        px, py = cx + 110, cy - 150
        rad = 20 + hs * 900
        g = cairo.RadialGradient(px, py, 2, px, py, rad)
        g.add_color_stop_rgba(0, 1, 1, 0.95, 1); g.add_color_stop_rgba(0.25, 1, 0.85, 0.3, 0.9); g.add_color_stop_rgba(1, 1, 0.3, 0.05, 0)
        ctx.arc(px, py, rad, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
        if a.get("earth_red"):
            ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.3, 0.05, 0.6 * a["earth_red"]); ctx.fill()
    if a.get("sun"):
        sx_, sy_, sr_ = cx - 380, cy - 520, 150
        g = cairo.RadialGradient(sx_, sy_, 10, sx_, sy_, sr_ * 1.8)
        g.add_color_stop_rgba(0, 1, 1, 0.8, 1); g.add_color_stop_rgba(0.5, 1, 0.8, 0.2, 0.9); g.add_color_stop_rgba(1, 1, 0.5, 0, 0)
        ctx.arc(sx_, sy_, sr_ * 1.8, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    if a.get("signal"):
        for k in range(6):
            ph = (t * 0.6 + k / 6) % 1
            sc_ = a.get("signal_color", (1, 0.25, 0.15))
            ctx.arc(cx, cy, r + ph * 700, 0, 2 * math.pi); ctx.set_source_rgba(*sc_, 0.8 * (1 - ph)); ctx.set_line_width(12); ctx.stroke()
        rng = np.random.default_rng(9)
        for _ in range(40):
            an = rng.random() * 2 * math.pi; rr = r * rng.random() * 0.95
            on = (math.sin(t * 6 + an * 7) > 0)
            if on:
                ctx.arc(cx + math.cos(an) * rr, cy + math.sin(an) * rr, 6, 0, 2 * math.pi); ctx.set_source_rgb(*a.get("signal_color", (1, 0.3, 0.2))); ctx.fill()

def scene_sokak(ctx, night, t, a):
    g = cairo.LinearGradient(0, -400, 0, FLOOR)
    if a.get("war"):
        g.add_color_stop_rgb(0, 0.35, 0.2, 0.25); g.add_color_stop_rgb(1, 0.95, 0.55, 0.35)
    else:
        g.add_color_stop_rgb(0, 0.45, 0.72, 0.98); g.add_color_stop_rgb(1, 0.8, 0.92, 1.0)
    ctx.rectangle(-2000, -2000, 8000, FLOOR + 2000); ctx.set_source(g); ctx.fill()
    rng = np.random.default_rng(11)
    for k in range(9):
        bx = -400 + k * 380; bh = 500 + rng.random() * 600; bw = 300
        ctx.rectangle(bx, FLOOR - 120 - bh, bw, bh)
        stroke_fill(ctx, tuple(0.55 + 0.35 * rng.random() for _ in range(3)), 5, OL)
        for i in range(int(bh // 110)):
            for j in range(3):
                ctx.rectangle(bx + 30 + j * 90, FLOOR - 120 - bh + 40 + i * 110, 55, 60)
                ctx.set_source_rgb(1, 0.9, 0.5) if rng.random() < 0.3 else ctx.set_source_rgb(0.4, 0.6, 0.8); ctx.fill()
    ctx.rectangle(-2000, FLOOR - 120, 8000, 120); ctx.set_source_rgb(0.75, 0.75, 0.75); ctx.fill()
    ctx.rectangle(-2000, FLOOR, 8000, 2000); ctx.set_source_rgb(0.3, 0.3, 0.33); ctx.fill()
    for k in range(-10, 30):
        ctx.rectangle(k * 260, FLOOR + 160, 140, 18); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if a.get("war"):
        for k in range(10):
            ph = (t * 0.25 + k / 10) % 1
            ctx.arc(-200 + k * 330, FLOOR - 600 - ph * 500, 60 + ph * 120, 0, 2 * math.pi); ctx.set_source_rgba(0.3, 0.3, 0.32, 0.5 * (1 - ph)); ctx.fill()

def crowd(ctx, t, x0, x1, kind, n, s, dirx=1, seed=0, mood="angry"):
    """Savaş sahnesi kalabalıkları: 'insan' (gri çöp adamlar) ya da 'esya' (küçük ev eşyaları)."""
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + rng.random() * 0.6) / n + math.sin(t * 2 + i) * 20 * dirx
        y = FLOOR + 60 + rng.random() * 120
        sc = s * (0.85 + 0.3 * (y - FLOOR) / 180)
        if kind in ("zombi", "uyanmis"):
            _zombie(ctx, x, y, sc, t + i * 0.7, cured=(kind == "uyanmis"), seed=i)
            continue
        if kind == "insan":
            R.figure(ctx, x, y, 300 * sc, t + i, "panic" if False else "run") if False else _human(ctx, x, y, sc, t + i * 0.37)
        else:
            k = i % 5
            wk = {"walk": 1 if mood == "angry" else 0}
            if k == 0: ch_tiki(ctx, x, y, sc * 0.8, t + i, 0.0, mood, False, wk)
            elif k == 1: ch_zirr(ctx, x, y, sc * 0.8, t + i, 0.0, mood, False, wk)
            elif k == 2: _toaster(ctx, x, y, sc, t + i, mood)
            elif k == 3: _washer(ctx, x, y, sc, t + i, mood)
            else: ch_demli(ctx, x, y, sc * 0.6, t + i, 0.0, mood, False, wk)

def _human(ctx, x, y, s, t):
    """Panik halinde koşan gri insan (kalabalık için)."""
    h = 320 * s
    col = (0.32, 0.34, 0.4)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*col); ctx.set_line_width(14 * s)
    sw = math.sin(t * 12)
    hip, sh = y - h * 0.42, y - h * 0.72
    ctx.move_to(x, hip); ctx.line_to(x + sw * 34 * s, y); ctx.move_to(x, hip); ctx.line_to(x - sw * 34 * s, y)
    ctx.move_to(x, hip); ctx.line_to(x, sh)
    ctx.move_to(x, sh); ctx.line_to(x - 42 * s, sh - 60 * s - sw * 12 * s); ctx.move_to(x, sh); ctx.line_to(x + 42 * s, sh - 60 * s + sw * 12 * s)
    ctx.stroke()
    hy = y - h * 0.86
    ctx.arc(x, hy, 0.12 * h, 0, 2 * math.pi); stroke_fill(ctx, (0.7, 0.72, 0.78), 5 * s, col)
    for side in (-1, 1):
        ctx.arc(x + side * 0.045 * h, hy - 0.01 * h, 0.022 * h, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.arc(x + side * 0.045 * h, hy - 0.01 * h, 0.01 * h, 0, 2 * math.pi); ctx.set_source_rgb(0.1, 0.1, 0.1); ctx.fill()
    ctx.save(); ctx.translate(x, hy + 0.06 * h); ctx.scale(0.03 * h, 0.035 * h); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(0.35, 0.05, 0.1); ctx.fill()

def _zombie(ctx, x, y, s, t, cured=False, talk=0.0, expr=None, seed=0, phone=True):
    """Çizgi film telefon zombisi: yeşilimsi, kollar önde, elinde parlayan telefon. Korkutucu değil, komik."""
    h = 320 * s
    skin = (0.62, 0.8, 0.55) if not cured else (0.98, 0.82, 0.68)
    shirt = [(0.35, 0.45, 0.7), (0.7, 0.4, 0.35), (0.45, 0.6, 0.4), (0.6, 0.5, 0.7)][seed % 4]
    sw = math.sin(t * (3 if not cured else 8) + seed) * (1 if not cured else 0.4)
    yy = y + (abs(math.sin(t * 3 + seed)) * 6 * s if not cured else 0)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    hip, sh = yy - h * 0.42, yy - h * 0.72
    ctx.set_source_rgb(0.25, 0.25, 0.3); ctx.set_line_width(16 * s)
    ctx.move_to(x, hip); ctx.line_to(x + sw * 22 * s, yy); ctx.move_to(x, hip); ctx.line_to(x - sw * 22 * s, yy); ctx.stroke()
    ctx.set_source_rgb(*shirt); ctx.set_line_width(34 * s)
    ctx.move_to(x, hip); ctx.line_to(x, sh); ctx.stroke()
    ctx.set_source_rgb(*skin); ctx.set_line_width(11 * s)
    if not cured:   # kollar önde, telefon tutuyor
        ctx.move_to(x, sh + 10 * s); ctx.line_to(x + 70 * s, sh + 18 * s + sw * 6 * s); ctx.stroke()
        ctx.move_to(x, sh + 10 * s); ctx.line_to(x + 64 * s, sh + 32 * s - sw * 6 * s); ctx.stroke()
        if phone:
            px, py = x + 74 * s, sh + 6 * s
            rrect(ctx, px - 12 * s, py - 20 * s, 24 * s, 40 * s, 5 * s); ctx.set_source_rgb(0.1, 0.1, 0.12); ctx.fill()
            g = cairo.RadialGradient(px, py, 2, px - 40 * s, py - 20 * s, 90 * s)
            g.add_color_stop_rgba(0, 0.6, 0.9, 1, 0.55); g.add_color_stop_rgba(1, 0.6, 0.9, 1, 0)
            ctx.arc(px - 30 * s, py - 20 * s, 90 * s, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    else:
        ctx.move_to(x, sh + 10 * s); ctx.line_to(x - 40 * s, sh - 30 * s); ctx.stroke()
        ctx.move_to(x, sh + 10 * s); ctx.line_to(x + 40 * s, sh - 30 * s); ctx.stroke()
    hx, hy = x + (8 * s if not cured else 0), yy - h * 0.86 + (10 * s if not cured else 0)
    ctx.arc(hx, hy, 0.13 * h, 0, 2 * math.pi); stroke_fill(ctx, skin, 4 * s, OL)
    ctx.save(); ctx.translate(hx, hy - 0.09 * h); ctx.scale(0.13 * h, 0.06 * h); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*[(0.3, 0.2, 0.1), (0.1, 0.1, 0.1), (0.6, 0.4, 0.2), (0.85, 0.7, 0.3)][seed % 4]); ctx.fill()
    e = expr or ("sleep" if not cured else "happy")
    face(ctx, hx, hy + 0.01 * h, 0.075 * h, t, talk, "worried" if (not cured and e == "sleep") else e, False, look=0.5 if not cured else 0, seed=seed)
    if not cured:   # baygın bakış: göz altı halkaları
        for side in (-1, 1):
            ctx.arc(hx + side * 0.032 * h, hy + 0.025 * h, 0.022 * h, 0.1 * math.pi, 0.9 * math.pi); ctx.set_source_rgba(0.3, 0.4, 0.3, 0.8); ctx.set_line_width(2 * s); ctx.stroke()

def ch_emre(ctx, x, y, s, t, talk, expr, glow, a):
    _zombie(ctx, x, y, s * 1.6, t, cured=a.get("cured", False), talk=talk, expr=expr if a.get("cured") else None, seed=3, phone=not a.get("cured"))

CHARS["emre"] = ch_emre

def scene_kule(ctx, night, t, a):
    scene_sokak(ctx, night, t, a)
    tx = a.get("tower_x", 1500)
    ctx.rectangle(tx - 160, FLOOR - 2200, 320, 2200); stroke_fill(ctx, (0.15, 0.16, 0.22), 6, OL)
    for i in range(18):
        for j in range(3):
            on = math.sin(t * 2 + i * 1.7 + j) > 0.3
            ctx.rectangle(tx - 120 + j * 85, FLOOR - 2100 + i * 110, 50, 60)
            ctx.set_source_rgb(0.5, 0.2, 0.7) if on else ctx.set_source_rgb(0.22, 0.2, 0.3); ctx.fill()
    ctx.move_to(tx, FLOOR - 2200); ctx.line_to(tx, FLOOR - 2600); ctx.set_line_width(14); ctx.set_source_rgb(*OL); ctx.stroke()
    rr = 280 + 30 * math.sin(t * 3)
    for k in range(4):
        ph = (t * 0.7 + k / 4) % 1
        ctx.arc(tx, FLOOR - 2600, 60 + ph * rr * 3, -2.8, -0.35); ctx.set_source_rgba(0.75, 0.3, 1, 0.8 * (1 - ph)); ctx.set_line_width(14); ctx.stroke()
    # dev ekran: sonsuz kaydırma oku
    rrect(ctx, tx - 260, FLOOR - 1900, 520, 360, 30); stroke_fill(ctx, (0.08, 0.08, 0.12), 8, OL)
    off = (t * 120) % 120
    for k in range(4):
        yy = FLOOR - 1880 + k * 120 - off + 120
        if FLOOR - 1890 < yy < FLOOR - 1560:
            rrect(ctx, tx - 220, yy, 440, 90, 14); ctx.set_source_rgb(0.55, 0.25, 0.85); ctx.fill()
    text(ctx, a.get("app", "SONSUZ KAYDIR"), tx, FLOOR - 1960, 50, fill=(0.85, 0.6, 1), sw=8)
    if a.get("off"):
        ctx.rectangle(tx - 260, FLOOR - 1900, 520, 360); ctx.set_source_rgb(0.02, 0.02, 0.03); ctx.fill()

def _toaster(ctx, x, y, s, t, mood="angry"):
    rrect(ctx, x - 70 * s, y - 130 * s, 140 * s, 110 * s, 24 * s); stroke_fill(ctx, (0.8, 0.82, 0.86), 4 * s, OL)
    face(ctx, x, y - 75 * s, 28 * s, t, 0.3, mood, False)
    ph = (t * 1.5) % 1 if mood == "angry" else 0.08
    rrect(ctx, x - 25 * s, y - 150 * s - ph * 260 * s, 50 * s, 50 * s, 10 * s); stroke_fill(ctx, (0.85, 0.6, 0.3), 3 * s, OL)
    legs(ctx, x, y - 20 * s, s * 0.8, t, 1, 30)

def _washer(ctx, x, y, s, t, mood="angry"):
    yy = y - abs(math.sin(t * 8)) * 12 * s
    rrect(ctx, x - 85 * s, yy - 200 * s, 170 * s, 180 * s, 16 * s); stroke_fill(ctx, (0.96, 0.96, 0.98), 4 * s, OL)
    ctx.arc(x, yy - 100 * s, 52 * s, 0, 2 * math.pi); stroke_fill(ctx, (0.5, 0.7, 0.95), 4 * s, OL)
    face(ctx, x, yy - 100 * s, 34 * s, t, 0.4, mood, False)
    legs(ctx, x, yy - 20 * s, s * 0.9, t, 1, 40)

SCENES = dict(salon=scene_salon, yatak=scene_yatak, dunya=scene_dunya, sokak=scene_sokak, kule=scene_kule)

# ------------------------------------------------------------------ zaman çizelgesi
def build(ep, lang):
    beats = ep["beats"]
    segs, t = [], 0.0
    for b in beats:
        txt = b.get(lang)
        who = b.get("who")
        audio = None
        if txt and who and who != "anlatici":
            audio = SV.speak(txt, who, lang)
        elif txt and who == "anlatici":
            audio = SV.speak(txt, "komur", lang)
        dur = (len(audio) / SR if audio is not None else 0) + b.get("pad", 0.45 if lang == "tr" else 0.32) + b.get("hold", 0)
        if audio is None:
            dur = max(dur, b.get("dur", 1.5))
        env = None
        if audio is not None:
            hop = SR // FPS
            n = len(audio) // hop + 1
            env = np.array([np.sqrt(np.mean(audio[i * hop:(i + 1) * hop] ** 2) + 1e-9) for i in range(n)])
            env = np.clip(env / (np.percentile(env, 90) + 1e-6), 0, 1.2)
        segs.append(dict(b=b, t0=t, dur=dur, audio=audio, env=env, vstart=b.get("delay", 0.12)))
        t += dur
    return segs, t

def seg_at(segs, t):
    for i, s in enumerate(segs):
        if t < s["t0"] + s["dur"] or i == len(segs) - 1:
            return i, s, t - s["t0"]

def state(segs, i, key, default):
    """Sahne durumu (scene, night, pos, expr...) önceki beat'lerden miras alınır."""
    for k in range(i, -1, -1):
        if key in segs[k]["b"]:
            return segs[k]["b"][key]
    return default

def merged(segs, i, key):
    d = {}
    for k in range(0, i + 1):
        if key in segs[k]["b"]:
            if segs[k]["b"].get("reset_" + key):
                d = {}
            d.update(segs[k]["b"][key])
    return d

def cam_of(segs, i):
    return state(segs, i, "cam", [540, 1000, 1.0])

# ------------------------------------------------------------------ kare
def render_frame(ctx, ep, lang, segs, t):
    CUR[0] = lang
    i, sg, lt = seg_at(segs, t)
    b = sg["b"]
    scene = state(segs, i, "scene", "salon")
    night = state(segs, i, "night", False)
    sa = merged(segs, i, "sa")
    # kamera (önceki beat'ten yumuşak geçiş; sahne değişiminde ani)
    c1 = cam_of(segs, i)
    c0 = cam_of(segs, i - 1) if i > 0 and state(segs, i - 1, "scene", "salon") == scene else c1
    e = ease(lt / b.get("cam_t", 0.7))
    cx, cy, z = [c0[k] + (c1[k] - c0[k]) * e for k in range(3)]
    if b.get("zoom_in"):
        z *= 1 + 0.06 * clamp(lt / sg["dur"])
    shake = b.get("shake", 0)
    sx = math.sin(t * 60) * shake * 12; sy = math.cos(t * 53) * shake * 9
    ctx.save()
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgb(0, 0, 0); ctx.fill()
    ctx.translate(W / 2 + sx, FEET + sy); ctx.scale(z, z); ctx.translate(-cx, -cy)
    SCENES[scene](ctx, night, t, sa)
    pos = merged(segs, i, "pos")
    expr = merged(segs, i, "expr")
    acts = merged(segs, i, "act")
    prev_pos = merged(segs, i - 1, "pos") if i > 0 else pos
    who = b.get("who")
    k_env = 0
    if sg["env"] is not None:
        fi = int((lt - sg["vstart"]) * FPS)
        if 0 <= fi < len(sg["env"]):
            k_env = float(sg["env"][fi])
    if sa.get("zombies"):
        z = sa["zombies"]
        crowd(ctx, t * 0.6, z[0], z[1], "zombi", z[2], z[3] if len(z) > 3 else 1.3, 1, 7)
    if sa.get("cured_crowd"):
        z = sa["cured_crowd"]
        crowd(ctx, t, z[0], z[1], "uyanmis", z[2], z[3] if len(z) > 3 else 1.3, 1, 8)
    if scene == "sokak" and sa.get("peace"):
        crowd(ctx, t, -500, 2700, "insan", 8, 1.5, 1, 3)
        crowd(ctx, t, -400, 2600, "esya", 9, 1.5, 1, 4, mood="happy")
    if scene == "sokak" and sa.get("war"):
        crowd(ctx, t, -500, 650, "insan", 8, 1.5, 1, 1)
        crowd(ctx, t, 1250, 2700, "esya", 10, 1.5, -1, 2)
        for k in range(7):     # uçan ekmekler
            ph = (t * 0.7 + k / 7) % 1
            bx = 2300 - ph * 2300; by = FLOOR - 250 - math.sin(ph * math.pi) * 420 - k * 25
            ctx.save(); ctx.translate(bx, by); ctx.rotate(t * 6 + k)
            rrect(ctx, -28, -24, 56, 48, 12); stroke_fill(ctx, (0.88, 0.62, 0.3), 3, OL); ctx.restore()
    order = sorted([kv for kv in pos.items() if kv[1]], key=lambda kv: kv[1][1])
    for name, p in order:
        if name not in CHARS or p is None:
            continue
        pp = prev_pos.get(name) or p
        mv = ease(lt / b.get("move_t", 0.9)) if pp != p else 1
        x = pp[0] + (p[0] - pp[0]) * mv; y = pp[1] + (p[1] - pp[1]) * mv
        s = p[2] if len(p) > 2 else 1.0
        a = dict(acts.get(name, {}))
        if pp != p and mv < 1:
            a["walk"] = 1
        talk = k_env if (name == who or (who == "anlatici" and False)) else 0
        CHARS[name](ctx, x, y, s, t, talk, expr.get(name, "happy"), False, a)
    ctx.restore()
    # gece karartması + parlayan gözler
    if night:
        dark = sa.get("dark", 0.5)
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.03, 0.14, dark); ctx.fill()
    if b.get("flash") and lt < 0.25:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - lt / 0.25)); ctx.fill()
    fade_in = b.get("fade_in")
    if fade_in and lt < fade_in:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 1 - lt / fade_in); ctx.fill()
    fade_out = b.get("fade_out")
    if fade_out and lt > sg["dur"] - fade_out:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, clamp((lt - (sg["dur"] - fade_out)) / fade_out)); ctx.fill()
    draw_ui(ctx, ep, lang, segs, i, sg, lt, t)

def draw_ui(ctx, ep, lang, segs, i, sg, lt, t):
    b = sg["b"]
    # üst bant: seri adı + bölüm
    g = cairo.LinearGradient(0, 0, 0, 300)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.55); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.rectangle(0, 0, W, 300); ctx.set_source(g); ctx.fill()
    st_ = ep["series"][lang]
    ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(58)
    w_ = ctx.text_extents(st_).x_advance
    text(ctx, st_, W / 2, 150, 58 if w_ < 980 else 58 * 980 / w_, fill=(1, 0.84, 0.1), sw=10)
    if ep["episode"][lang]:
        text(ctx, ep["episode"][lang], W / 2, 222, 40, fill=(1, 1, 1), sw=8)
    hud = state(segs, i, "hud", None)
    if hud:
        rrect(ctx, 140, 262, W - 280, 168, 30); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
        sc_ = 1 + 0.12 * (1 - clamp(lt / 0.3)) if "hud" in b else 1
        ctx.save(); ctx.translate(W / 2, 330); ctx.scale(sc_, sc_)
        text(ctx, hud["label"][lang], 0, 0, 44, fill=(1, 0.84, 0.1), sw=8)
        v = hud["value"][lang]
        text(ctx, v, 0, 80, 72 if len(v) < 14 else 72 * 14 / len(v), fill=hud.get("color", (1, 1, 1)), sw=12)
        ctx.restore()
    soc = []
    for it in b.get("social", []):
        it = dict(it)
        for k_, v_ in list(it.items()):
            if isinstance(v_, dict) and set(v_) == {"tr", "en"}:
                it[k_] = v_[lang]
        it.setdefault("dur", sg["dur"] - it.get("t0", 0.3))
        soc.append(it)
    social.draw(ctx, soc, lt, lang)
    if b.get("title"):
        a = clamp(lt / 0.3) * clamp((sg["dur"] - lt) / 0.3)
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.55 * a); ctx.fill()
        ttl = b["title"][lang]
        lines = ttl.split("\n")
        for k, ln in enumerate(lines):
            text(ctx, ln, W / 2, 860 + k * 120 - (len(lines) - 1) * 60, 96 if len(ln) < 14 else 96 * 14 / len(ln), fill=(1, 0.84, 0.1) if k == 0 else (1, 1, 1), sw=14, alpha=a)
    if b.get("card"):
        a = clamp(lt / 0.4)
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.7 * a); ctx.fill()
        cd = b["card"]
        text(ctx, cd["big"][lang], W / 2, 760, 92 if len(cd["big"][lang]) < 16 else 92 * 16 / len(cd["big"][lang]), fill=(1, 0.84, 0.1), sw=13, alpha=a)
        sub = cd["sub"][lang]
        ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(50)
        sw_ = ctx.text_extents(sub).x_advance
        text(ctx, sub, W / 2, 860, 50 if sw_ < 960 else 50 * 960 / sw_, alpha=a, sw=8)
        a3 = clamp((lt - 0.8) / 0.3)
        if a3 > 0:
            pulse = 1 + 0.04 * math.sin(lt * 8)
            ctx.save(); ctx.translate(W / 2, 1060); ctx.scale(pulse, pulse)
            rrect(ctx, -330, -62, 660, 110, 55); ctx.set_source_rgba(0.9, 0.1, 0.12, a3); ctx.fill()
            text(ctx, cd["cta"][lang], 0, 12, 54, stroke=None, alpha=a3)
            ctx.restore()
    if b.get("pact"):
        a = clamp(lt / 0.4)
        rrect(ctx, 70, 330, W - 140, 1020, 40); ctx.set_source_rgba(0.98, 0.95, 0.86, 0.96 * a); ctx.fill_preserve()
        ctx.set_source_rgba(0.55, 0.35, 0.2, a); ctx.set_line_width(8); ctx.stroke()
        pk = b["pact"]
        text(ctx, pk["title"][lang], W / 2, 450, 56 if len(pk["title"][lang]) < 24 else 56 * 24 / len(pk["title"][lang]), fill=(0.75, 0.15, 0.15), stroke=None, alpha=a)
        n_show = len(pk["items"][lang])
        for k, it in enumerate(pk["items"][lang]):
            ak = clamp((lt - 0.5 - k * pk.get("step", 1.6)) / 0.4)
            if ak <= 0:
                continue
            ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            lines = wrap(ctx, it, 44, 820)
            y = 560 + k * 175
            ctx.move_to(122, y - 12); ctx.line_to(140, y + 6); ctx.line_to(170, y - 30)
            ctx.set_source_rgba(0.2, 0.6, 0.3, ak); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            for li, ln in enumerate(lines):
                text(ctx, ln, 190, y + li * 56, 44, fill=(0.15, 0.15, 0.18), stroke=None, align="left", alpha=ak)
    txt = b.get(lang)
    who = b.get("who")
    if txt and not b.get("nocap"):
        draw_caption(ctx, lang, who, txt, sg, lt)

def draw_caption(ctx, lang, who, txt, sg, lt):
    words = txt.split()
    size = 62
    ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    # 2 satırlık parçalara böl
    lines = wrap(ctx, txt, size, 900)
    chunks = [lines[k:k + 2] for k in range(0, len(lines), 2)]
    vdur = (len(sg["audio"]) / SR) if sg["audio"] is not None else sg["dur"]
    p = clamp((lt - sg["vstart"]) / max(0.1, vdur))
    nw = len(words)
    cur_w = int(p * nw)
    # hangi parça
    cnt = 0; ci = 0
    for k, ch in enumerate(chunks):
        n = sum(len(l.split()) for l in ch)
        if cur_w < cnt + n or k == len(chunks) - 1:
            ci = k; break
        cnt += n
    y0 = 1560
    name = NAMES[lang].get(who, "")
    if name:
        ctx.set_font_size(36); tw = ctx.text_extents(name).x_advance
        rrect(ctx, W / 2 - tw / 2 - 26, y0 - 118, tw + 52, 62, 31); ctx.set_source_rgb(*COLORS.get(who, (0.3, 0.3, 0.3))); ctx.fill()
        text(ctx, name, W / 2, y0 - 74, 36, sw=6)
    wi = cnt
    for li, ln in enumerate(chunks[ci]):
        ws = ln.split()
        ctx.set_font_size(size)
        widths = [ctx.text_extents(w_ + " ").x_advance for w_ in ws]
        x = W / 2 - sum(widths) / 2
        for w_, ww in zip(ws, widths):
            hl = wi == cur_w
            text(ctx, w_, x, y0 + li * 80, size, fill=(1, 0.84, 0.1) if hl else (1, 1, 1), sw=11, align="left")
            x += ww; wi += 1

# ------------------------------------------------------------------ ses
def sfx_alarm():
    n = int(1.6 * SR); tt = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * 1900 * tt)) * (np.sin(2 * np.pi * 14 * tt) > 0) * 0.12
    return x * np.exp(-tt * 0.3)

def sfx_click():
    n = int(0.08 * SR); tt = np.arange(n) / SR
    return np.random.default_rng(1).standard_normal(n) * np.exp(-tt * 80) * 0.5

def sfx_lock():
    return np.concatenate([sfx_click(), np.zeros(int(0.07 * SR)), sfx_click() * 0.8])

def sfx_boom():
    n = int(1.4 * SR); tt = np.arange(n) / SR
    x = np.random.default_rng(2).standard_normal(n)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR); X[f > 180] *= 0.05
    return np.fft.irfft(X, n) * np.exp(-tt * 3) * 1.4

def sfx_zap():
    n = int(0.9 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * (300 + 1200 * tt) * tt) * np.exp(-tt * 2.5) * 0.25

def build_audio(ep, segs, dur, path):
    rng = np.random.default_rng(3)
    N = int((dur + 0.5) * SR)
    mus = np.zeros((N, 2))
    # müzik bölümleri: beat'te "music" anahtarı değişince geçiş
    cur, start = None, 0.0
    parts = []
    for s in segs:
        m = s["b"].get("music")
        if m is not None and m != cur:
            if cur:
                parts.append((cur, start, s["t0"]))
            cur, start = m, s["t0"]
    if cur:
        parts.append((cur, start, dur))
    for m, a, bnd in parts:
        if m == "none":
            continue
        clip = R.load_music(os.path.join(ROOT, "music", m), bnd - a + 0.5).astype(np.float64)
        n = min(len(clip), int((bnd - a) * SR) + int(0.4 * SR))
        clip = clip[:n]
        fi, fo = int(0.4 * SR), int(0.8 * SR)
        clip[:fi] *= np.linspace(0, 1, fi)[:, None]; clip[-fo:] *= np.linspace(1, 0, fo)[:, None]
        i0 = int(a * SR); j = min(N, i0 + n)
        mus[i0:j] += clip[: j - i0]
    vo = np.zeros(N); sfx = np.zeros(N)
    def add(buf, clip, t, g=1.0):
        clip = np.asarray(clip, np.float64)
        if clip.ndim == 2:
            clip = clip.mean(axis=1)
        i = int(t * SR); j = min(len(buf), i + len(clip))
        if 0 <= i < len(buf):
            buf[i:j] += clip[: j - i] * g
    S = dict(alarm=sfx_alarm, click=sfx_click, lock=sfx_lock, boom=sfx_boom, zap=sfx_zap, whoosh=lambda: R.sfx_whoosh(rng),
             pop=R.sfx_pop, ding=R.sfx_ding)
    for s in segs:
        if s["audio"] is not None:
            add(vo, s["audio"], s["t0"] + s["vstart"])
        for nm in (s["b"].get("sfx") or []):
            add(sfx, S[nm](), s["t0"] + 0.02, 0.9)
    env = np.convolve(np.abs(vo), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same")
    duck = 1 - 0.7 * np.clip(env / 0.04, 0, 1)
    out = mus * (0.3 * duck)[:, None] + sfx[:, None] + vo[:, None]
    out /= max(1.0, np.abs(out).max() / 0.97)
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# ------------------------------------------------------------------ ana
def main():
    ep_path, lang, out = sys.argv[1], sys.argv[2], sys.argv[3]
    preview = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    if ":" in ep_path:
        pth, idx = ep_path.rsplit(":", 1)
        ep = runpy.run_path(pth)["EPS"][int(idx)]
    else:
        ep = runpy.run_path(ep_path)["EP"]
    segs, dur = build(ep, lang)
    print("süre", round(dur, 1))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    if preview:
        os.makedirs(preview, exist_ok=True)
        for f in os.listdir(preview):
            os.remove(os.path.join(preview, f))
        for k, sg in enumerate(segs):
            render_frame(ctx, ep, lang, segs, sg["t0"] + min(sg["dur"] - 0.05, sg["vstart"] + 0.5 * (len(sg["audio"]) / SR if sg["audio"] is not None else 0.5)))
            surf.write_to_png(os.path.join(preview, f"f{k:02d}.png"))
        return
    wav = out + ".wav"
    build_audio(ep, segs, dur, wav)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                          "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(int(round(dur * FPS))):
        render_frame(ctx, ep, lang, segs, f / FPS); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait(); os.remove(wav); print("ok", out, round(dur, 1))

if __name__ == "__main__":
    main()
