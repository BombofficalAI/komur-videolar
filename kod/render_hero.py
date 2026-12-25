#!/usr/bin/env python3
"""Dikey Shorts, büyüyen 'kahraman' ile (kedi / ağaç / apartman / beyin). Kömür yanında normal boyda durur.
python3 render_hero.py episodes/shortS02_tr.json out/x.mp4 [--preview DIR]
Sahne değerleri: stage["value"] (metre, kahramanın boyu). Gösterilen sayı: ep["fmt"] = len | iq | floors."""
import json, math, os, subprocess, sys
import numpy as np, cairo
import render_short as S          # dikey ayarlar + ses üretimi
import render_scale as R
import render_long as L
import render_v2 as V
import social
from render_scale import clamp, ease, back_out, text, rrect, stroke_fill

W, H, GY = 1080, 1920, 1500
HX = 560                          # kahramanın dünya x=0 noktası
R.FIG_X = HX
FPX = 860
OL = (1, 1, 1)

# ------------------------------------------------------------ kahramanlar
def draw_cat(ctx, x, gy, h, t, expr):
    """Sağa bakan gri kedi. x = ön ayak hizası, gövde sola uzanır. h = kulak ucuna kadar boy."""
    if h < 2:
        return
    lw = max(1.0, 0.012 * h)
    body = (0.42, 0.44, 0.5); dark = (0.3, 0.31, 0.36); belly = (0.78, 0.79, 0.84)
    bx0, bx1 = x - 1.25 * h, x - 0.05 * h
    by = gy - 0.42 * h
    # kuyruk
    sw = math.sin(t * 2.6) * 0.12 * h
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(bx0 + 0.08 * h, by - 0.05 * h)
    ctx.curve_to(bx0 - 0.35 * h, by - 0.1 * h, bx0 - 0.3 * h + sw, by - 0.6 * h, bx0 - 0.12 * h + sw, by - 0.78 * h)
    ctx.set_source_rgb(*OL); ctx.set_line_width(0.11 * h + 2 * lw); ctx.stroke_preserve()
    ctx.set_source_rgb(*dark); ctx.set_line_width(0.11 * h); ctx.stroke()
    # bacaklar
    for lx, ph in ((bx0 + 0.18 * h, 0), (bx0 + 0.36 * h, 1.4), (bx1 - 0.3 * h, 2.1), (bx1 - 0.12 * h, 0.7)):
        ctx.move_to(lx, by); ctx.line_to(lx, gy - 0.04 * h)
        ctx.set_source_rgb(*OL); ctx.set_line_width(0.12 * h + 2 * lw); ctx.stroke_preserve()
        ctx.set_source_rgb(*body); ctx.set_line_width(0.12 * h); ctx.stroke()
        ctx.save(); ctx.translate(lx + 0.02 * h, gy - 0.035 * h); ctx.scale(0.09 * h, 0.045 * h); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        stroke_fill(ctx, belly, lw, OL)
    # gövde
    ctx.save(); ctx.translate((bx0 + bx1) / 2, by); ctx.scale((bx1 - bx0) / 2, 0.24 * h); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    stroke_fill(ctx, body, lw * 1.4, OL)
    ctx.save(); ctx.translate((bx0 + bx1) / 2 + 0.05 * h, by + 0.1 * h); ctx.scale((bx1 - bx0) * 0.33, 0.1 * h); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*belly); ctx.fill()
    for i in range(3):                      # çizgiler
        sx = bx0 + (0.3 + 0.17 * i) * h
        ctx.move_to(sx, by - 0.23 * h); ctx.line_to(sx + 0.05 * h, by - 0.1 * h)
        ctx.set_source_rgb(*dark); ctx.set_line_width(0.035 * h); ctx.stroke()
    # kafa
    hx, hy, hr = x - 0.02 * h, gy - 0.72 * h, 0.21 * h
    for d in (-1, 1):                       # kulaklar
        ctx.move_to(hx + d * 0.17 * h, hy - 0.08 * h); ctx.line_to(hx + d * 0.15 * h, hy - 0.28 * h); ctx.line_to(hx + d * 0.03 * h, hy - 0.17 * h); ctx.close_path()
        stroke_fill(ctx, body, lw * 1.4, OL)
        ctx.move_to(hx + d * 0.14 * h, hy - 0.12 * h); ctx.line_to(hx + d * 0.135 * h, hy - 0.22 * h); ctx.line_to(hx + d * 0.07 * h, hy - 0.16 * h); ctx.close_path()
        ctx.set_source_rgb(0.95, 0.6, 0.65); ctx.fill()
    ctx.save(); ctx.translate(hx, hy); ctx.scale(hr * 1.08, hr); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    stroke_fill(ctx, body, lw * 1.4, OL)
    if h > 14:
        blink = (t % 3.1) < 0.12
        big = 1.25 if expr in ("surprised", "scared") else 1.0
        for d in (-1, 1):
            ex, ey = hx + d * 0.085 * h, hy - 0.02 * h
            if blink:
                ctx.move_to(ex - 0.04 * h, ey); ctx.line_to(ex + 0.04 * h, ey)
                ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.set_line_width(0.012 * h); ctx.stroke(); continue
            ctx.save(); ctx.translate(ex, ey); ctx.scale(0.05 * h * big, 0.06 * h * big); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.75, 0.92, 0.3); ctx.fill()
            ctx.save(); ctx.translate(ex + 0.01 * h, ey); ctx.scale(0.018 * h * big, 0.05 * h * big); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.fill()
            ctx.arc(ex + 0.022 * h, ey - 0.025 * h, 0.012 * h, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.move_to(hx - 0.025 * h, hy + 0.06 * h); ctx.line_to(hx + 0.025 * h, hy + 0.06 * h); ctx.line_to(hx, hy + 0.09 * h); ctx.close_path()
        ctx.set_source_rgb(0.95, 0.55, 0.62); ctx.fill()
        ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.set_line_width(0.01 * h)
        ctx.move_to(hx, hy + 0.09 * h); ctx.curve_to(hx - 0.01 * h, hy + 0.12 * h, hx - 0.05 * h, hy + 0.12 * h, hx - 0.06 * h, hy + 0.1 * h); ctx.stroke()
        ctx.move_to(hx, hy + 0.09 * h); ctx.curve_to(hx + 0.01 * h, hy + 0.12 * h, hx + 0.05 * h, hy + 0.12 * h, hx + 0.06 * h, hy + 0.1 * h); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(max(1, 0.006 * h))
        for d in (-1, 1):
            for k in (-1, 0, 1):
                ctx.move_to(hx + d * 0.08 * h, hy + 0.08 * h); ctx.line_to(hx + d * 0.28 * h, hy + 0.07 * h + k * 0.04 * h); ctx.stroke()

def draw_tree(ctx, x, gy, h, t, expr):
    if h < 2:
        return
    lw = max(1.0, 0.008 * h)
    tw = max(2, 0.07 * h)
    ctx.move_to(x - tw, gy); ctx.line_to(x - tw * 0.55, gy - 0.55 * h); ctx.line_to(x + tw * 0.55, gy - 0.55 * h); ctx.line_to(x + tw, gy); ctx.close_path()
    stroke_fill(ctx, (0.5, 0.32, 0.18), lw, OL)
    sw = math.sin(t * 1.4) * 0.01 * h
    for dx, dy, rr, c in ((-0.17, 0.62, 0.2, (0.18, 0.55, 0.22)), (0.17, 0.62, 0.2, (0.18, 0.55, 0.22)),
                          (0, 0.72, 0.24, (0.22, 0.62, 0.25)), (-0.11, 0.84, 0.17, (0.26, 0.68, 0.28)), (0.11, 0.84, 0.17, (0.26, 0.68, 0.28)),
                          (0, 0.86, 0.14, (0.3, 0.72, 0.3))):
        ctx.arc(x + dx * h + sw, gy - dy * h, rr * h, 0, 2 * math.pi); stroke_fill(ctx, c, lw, OL)
    if h > 40:
        for dx, dy in ((-0.12, 0.66), (0.14, 0.75), (0.02, 0.82), (-0.06, 0.6)):
            ctx.arc(x + dx * h + sw, gy - dy * h, 0.022 * h, 0, 2 * math.pi); ctx.set_source_rgb(0.9, 0.15, 0.15); ctx.fill()

def draw_xmas(ctx, x, gy, h, t):
    """Yılbaşı (çam) ağacı: gövde, 3 kat yeşil, süsler, ışıklar, yıldız."""
    if h < 2:
        return
    lw = max(1.0, 0.006 * h)
    tw = max(2, 0.05 * h)
    ctx.rectangle(x - tw, gy - 0.12 * h, 2 * tw, 0.12 * h); stroke_fill(ctx, (0.45, 0.28, 0.15), lw, OL)
    layers = [(0.08, 0.45, 0.36), (0.32, 0.68, 0.29), (0.55, 0.92, 0.2)]
    for i, (yb, yt, hw) in enumerate(layers):
        ctx.move_to(x - hw * h, gy - yb * h); ctx.line_to(x, gy - yt * h); ctx.line_to(x + hw * h, gy - yb * h); ctx.close_path()
        stroke_fill(ctx, (0.1 + 0.03 * i, 0.5 + 0.05 * i, 0.25), lw, OL)
    if h > 30:
        cols = [(0.95, 0.2, 0.25), (0.95, 0.8, 0.2), (0.3, 0.6, 0.95), (0.9, 0.4, 0.9)]
        for i, (yb, yt, hw) in enumerate(layers):
            for k in range(5):
                fy = yb + (yt - yb) * (0.15 + 0.15 * (k % 3))
                fx = (k / 4 - 0.5) * 2 * hw * (1 - (fy - yb) / (yt - yb)) * 0.8
                ctx.arc(x + fx * h, gy - fy * h, 0.018 * h, 0, 2 * math.pi); stroke_fill(ctx, cols[(i + k) % 4], lw * 0.6, OL)
        for k in range(22):   # yanıp sönen ışıklar
            ang = k * 2.4
            fy = 0.12 + (k / 22) * 0.76
            hw_ = 0.36 * (1 - fy) * 1.15
            fx = math.sin(ang) * hw_
            on = math.sin(t * 6 + k * 1.3) > 0
            ctx.arc(x + fx * h, gy - fy * h, 0.008 * h, 0, 2 * math.pi)
            ctx.set_source_rgb(1, 0.95, 0.5) if on else ctx.set_source_rgb(0.5, 0.45, 0.2); ctx.fill()
    # yıldız
    sr = 0.06 * h; sx, sy = x, gy - 0.93 * h
    ctx.new_path()
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = sr if k % 2 == 0 else sr * 0.45
        ctx.line_to(sx + math.cos(a) * rr, sy + math.sin(a) * rr)
    ctx.close_path(); stroke_fill(ctx, (1, 0.85, 0.15), lw, OL)

def draw_apartment(ctx, x, gy, h, t, expr, floors=1, s=1.0):
    wpx = 14 * s
    lw = max(1.0, min(4, 0.02 * wpx))
    x0 = x - wpx / 2
    ctx.rectangle(x0, gy - h, wpx, h); stroke_fill(ctx, (0.93, 0.82, 0.62), lw, (0.35, 0.25, 0.2))
    fh = h / max(1, floors)
    if fh > 6:
        n = int(floors)
        y_top = max(0, gy - h)
        k0 = max(0, int((gy - H) / fh) - 1)
        for k in range(k0, n):
            yb = gy - (k + 1) * fh
            if yb > gy or yb + fh < -20:
                continue
            for j in range(3):
                wx = x0 + wpx * (0.12 + 0.3 * j)
                ctx.rectangle(wx, yb + fh * 0.25, wpx * 0.18, fh * 0.45)
                lit = ((k * 7 + j * 3) % 5) == 0
                ctx.set_source_rgb(*((1.0, 0.86, 0.4) if lit else (0.45, 0.65, 0.85))); ctx.fill()
    elif h > 30:
        g = cairo.LinearGradient(x0, 0, x0 + wpx, 0)
        g.add_color_stop_rgba(0, 0.45, 0.65, 0.85, 0.5); g.add_color_stop_rgba(1, 0.3, 0.5, 0.7, 0.5)
        ctx.rectangle(x0 + wpx * 0.1, gy - h * 0.98, wpx * 0.8, h * 0.96); ctx.set_source(g); ctx.fill()
    if floors <= 2:
        ctx.rectangle(x - wpx * 0.08, gy - min(h, 2.2 * s), wpx * 0.16, min(h, 2.2 * s)); stroke_fill(ctx, (0.5, 0.3, 0.15), lw)

def draw_brain_komur(ctx, x, gy, h, t, pose, expr, s):
    """Kömür (1,75 m gövde ölçeği) + kafasından fışkıran dev beyin. h = toplam boy px."""
    body = 1.75 * s
    head = L.figure3(ctx, x, gy, body, t, pose, expr)
    extra = h - body
    if extra <= 0.5:
        return
    bw = extra * 1.25
    cx, cy = x, gy - body * 0.93 - extra / 2
    lw = max(1.2, 0.01 * bw)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(bw / 2, extra / 2)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(lw * 3); ctx.stroke_preserve()
    pulse = 0.04 * math.sin(t * 5)
    ctx.set_source_rgb(0.98, 0.6 + pulse, 0.72); ctx.fill()
    if bw > 30:
        ctx.set_source_rgb(0.85, 0.38, 0.52); ctx.set_line_width(max(1, 0.018 * bw)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(cx, cy - extra * 0.48); ctx.line_to(cx, cy + extra * 0.45); ctx.stroke()
        for i in range(10):
            a = i / 10 * 2 * math.pi
            r1 = 0.18 + 0.12 * ((i * 7) % 3)
            px, py = cx + math.cos(a) * bw * 0.5 * r1 * 1.6, cy + math.sin(a) * extra * 0.5 * r1 * 1.6
            ctx.move_to(px, py)
            ctx.curve_to(px + bw * 0.08, py - extra * 0.1, px + bw * 0.14, py + extra * 0.08, px + bw * 0.2 * math.cos(a + 1), py + extra * 0.18 * math.sin(a + 1))
            ctx.stroke()
        if bw > 120:     # parıltı
            for i in range(4):
                a = t * 1.5 + i * 1.57
                ctx.arc(cx + math.cos(a) * bw * 0.56, cy + math.sin(a) * extra * 0.56, max(3, bw * 0.012), 0, 2 * math.pi)
                ctx.set_source_rgba(1, 0.95, 0.4, 0.9); ctx.fill()

def draw_money(ctx, x, gy, h, t, s, col=(0.72, 0.5, 0.78), sym="₺"):
    """Banknot yığını. h = yığın yüksekliği px. Genişlik gerçek (0,16 m) ama en az 26 px."""
    if h < 0.3:
        return
    w = max(26.0, 0.16 * s)
    x0 = x - w / 2
    lw = max(1.0, min(3.0, w * 0.02))
    top = gy - h
    ctx.rectangle(x0, top, w, h); stroke_fill(ctx, col, lw, (0.15, 0.12, 0.18))
    # banknot çizgileri: her ~0,7 mm bir şerit, çok sıksa sabit aralık
    gap = max(5.0, 0.0007 * s * 10)
    if h > 8:
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(max(1, lw * 0.6))
        y = gy - gap
        k0 = max(0, int((gy - H) / gap))
        y = gy - (k0 + 1) * gap
        while y > top and y > -10:
            if y < H:
                ctx.move_to(x0 + 2, y); ctx.line_to(x0 + w - 2, y)
            y -= gap
        ctx.stroke()
    # tepe: üstteki banknot + sembol + parıltı
    if top > -60:
        ctx.rectangle(x0 - w * 0.08, top - max(3, w * 0.04), w * 1.16, max(6, w * 0.08)); stroke_fill(ctx, col, lw, (0.15, 0.12, 0.18))
        if w > 40:
            text(ctx, sym, x, top + min(h, w) * 0.55, max(16, w * 0.35), fill=(1, 1, 1), sw=4)
        for i in range(3):
            a = t * 3 + i * 2.1
            ctx.arc(x + math.cos(a) * w * 0.7, top - 10 + math.sin(a * 1.3) * 12, 4 + 2 * math.sin(t * 8 + i), 0, 2 * math.pi)
            ctx.set_source_rgba(1, 0.95, 0.4, 0.9); ctx.fill()
    # yağan banknotlar
    for i in range(6):
        ph = (t * 0.9 + i * 0.37) % 1.0
        fx = x + math.sin(i * 2.3 + t) * w * 1.4
        fy = top - 220 + ph * 220
        if fy < top - 4:
            ctx.save(); ctx.translate(fx, fy); ctx.rotate(math.sin(t * 4 + i) * 0.6)
            ctx.rectangle(-22, -10, 44, 20); stroke_fill(ctx, col, 1.5, (0.15, 0.12, 0.18)); ctx.restore()

def draw_sound(ctx, x, cy, r, t):
    """Alkıştan çıkan ses halkaları. r = ses dalgasının ulaştığı yarıçap (px)."""
    if r < 4:
        return
    for k in range(5):
        ph = ((t * 0.8) + k / 5) % 1.0
        rr = r * (0.15 + 0.85 * ph)
        a = (1 - ph) * 0.85
        ctx.arc(x, cy, rr, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, a * 0.9); ctx.set_line_width(max(3, r * 0.025)); ctx.stroke_preserve()
        ctx.set_source_rgba(1.0, 0.82, 0.1, a); ctx.set_line_width(max(2, r * 0.014)); ctx.stroke()
    ctx.arc(x, cy, r, 0, 2 * math.pi)
    ctx.set_source_rgba(1.0, 0.82, 0.1, 0.12); ctx.fill()
    ctx.arc(x, cy, r, 0, 2 * math.pi)
    ctx.set_dash([18, 14]); ctx.set_source_rgba(1, 0.3, 0.2, 0.9); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])

def draw_glow(ctx, x, cy, r, t):
    """Radyoaktif yeşil parıltı. r = parıltı yarıçapı (px)."""
    if r < 3:
        return
    pulse = 1 + 0.06 * math.sin(t * 6)
    g = cairo.RadialGradient(x, cy, 0, x, cy, r * pulse)
    g.add_color_stop_rgba(0, 0.75, 1.0, 0.3, 0.85)
    g.add_color_stop_rgba(0.45, 0.45, 1.0, 0.2, 0.45)
    g.add_color_stop_rgba(1, 0.3, 0.95, 0.15, 0.0)
    ctx.arc(x, cy, r * pulse, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    rng = (int(t * 12) * 7919) % 1000
    for i in range(14):      # tıkırtı parçacıkları
        a = (i * 2.399 + rng * 0.01) % (2 * math.pi)
        d = r * (0.2 + ((i * 37 + rng) % 70) / 100)
        ctx.arc(x + math.cos(a) * d, cy + math.sin(a) * d, max(2.5, r * 0.012), 0, 2 * math.pi)
        ctx.set_source_rgba(0.85, 1, 0.5, 0.9); ctx.fill()

def draw_sun(ctx, m, t, cx=730, cy=1010, r0=60):
    """Yaklaşan Güneş. m = görünür büyüklük katı (1/d). Işık şiddeti m^2 -> gökyüzü sıcak renge döner."""
    inten = m * m
    heat = clamp(math.log(inten) / math.log(25))
    ctx.rectangle(0, 0, W, GY); ctx.set_source_rgba(1.0, 0.55 - 0.2 * heat, 0.1, 0.55 * heat); ctx.fill()
    r = r0 * m
    halo = cairo.RadialGradient(cx, cy, r * 0.8, cx, cy, r * (2.4 + heat))
    halo.add_color_stop_rgba(0, 1.0, 0.95, 0.6, 0.75)
    halo.add_color_stop_rgba(1, 1.0, 0.7, 0.2, 0.0)
    ctx.arc(cx, cy, r * (2.4 + heat), 0, 2 * math.pi); ctx.set_source(halo); ctx.fill()
    n = 16
    for i in range(n):
        a = i * 2 * math.pi / n + t * 0.25
        l = r * (1.25 + 0.12 * math.sin(t * 4 + i))
        ctx.move_to(cx + math.cos(a - 0.08) * r * 1.02, cy + math.sin(a - 0.08) * r * 1.02)
        ctx.line_to(cx + math.cos(a) * l, cy + math.sin(a) * l)
        ctx.line_to(cx + math.cos(a + 0.08) * r * 1.02, cy + math.sin(a + 0.08) * r * 1.02)
        ctx.close_path(); ctx.set_source_rgba(1.0, 0.85, 0.2, 0.85); ctx.fill()
    core = cairo.RadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r)
    core.add_color_stop_rgb(0, 1.0, 1.0, 0.85)
    core.add_color_stop_rgb(1, 1.0, 0.78, 0.12)
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source(core); ctx.fill_preserve()
    ctx.set_source_rgb(1.0, 0.6, 0.05); ctx.set_line_width(max(3, r * 0.04)); ctx.stroke()
    return heat

def draw_heat(ctx, heat, t):
    """Yerde sıcak hava dalgalanması + turuncu ton."""
    if heat <= 0.02:
        return
    ctx.rectangle(0, GY, W, H - GY); ctx.set_source_rgba(0.85, 0.45, 0.1, 0.6 * heat); ctx.fill()
    for k in range(6):
        y = GY - 40 - k * 70 + 12 * math.sin(t * 3 + k)
        ctx.move_to(0, y)
        for x in range(0, W + 40, 40):
            ctx.line_to(x, y + 8 * math.sin(x / 60 + t * 5 + k))
        ctx.set_source_rgba(1, 0.9, 0.7, 0.18 * heat); ctx.set_line_width(4); ctx.stroke()

def draw_bag(ctx, x, gy, h, t, s):
    """Okul çantası (sırt çantası). h = çanta boyu px. Ağırlaştıkça zemine gömülür, çatlak çıkar."""
    if h < 2:
        return
    w = h * 0.78
    lw = max(1.2, min(5, 0.02 * w))
    x0, top = x - w / 2, gy - h
    if h > 60:      # zeminde çatlaklar
        ctx.set_source_rgba(0.15, 0.1, 0.08, 0.8); ctx.set_line_width(max(2, 0.01 * w))
        for k in range(6):
            a = math.pi * (0.1 + 0.16 * k)
            ctx.move_to(x + math.cos(a) * w * 0.45, gy + 4)
            ctx.line_to(x + math.cos(a) * w * 0.8, gy + 10 + abs(math.sin(a)) * 40)
        ctx.stroke()
    rrect(ctx, x0, top, w, h, w * 0.22); stroke_fill(ctx, (0.18, 0.42, 0.78), lw, OL)
    rrect(ctx, x0 + w * 0.15, top + h * 0.5, w * 0.7, h * 0.38, w * 0.1); stroke_fill(ctx, (0.13, 0.33, 0.64), lw, OL)
    ctx.move_to(x0 + w * 0.2, top + h * 0.62); ctx.line_to(x0 + w * 0.8, top + h * 0.62)
    ctx.set_source_rgb(0.95, 0.8, 0.2); ctx.set_line_width(max(1, 0.02 * w)); ctx.stroke()
    ctx.move_to(x - w * 0.18, top + 2); ctx.curve_to(x - w * 0.18, top - h * 0.18, x + w * 0.18, top - h * 0.18, x + w * 0.18, top + 2)
    ctx.set_source_rgb(*OL); ctx.set_line_width(max(3, 0.07 * w) + 2 * lw); ctx.stroke_preserve()
    ctx.set_source_rgb(0.12, 0.28, 0.55); ctx.set_line_width(max(3, 0.07 * w)); ctx.stroke()
    if h > 30:
        for k in range(3):    # ağırlık titreşimi çizgileri
            yy = top + h * (0.25 + 0.2 * k)
            ph = math.sin(t * 9 + k)
            ctx.move_to(x0 - 12 - 6 * ph, yy); ctx.line_to(x0 - 30 - 6 * ph, yy)
            ctx.move_to(x0 + w + 12 + 6 * ph, yy); ctx.line_to(x0 + w + 30 + 6 * ph, yy)
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(3); ctx.stroke()

def draw_breath(ctx, x, cy, r, t):
    """Tek nefeste doldurulan hava: açık mavi balon küre. r = yarıçap px."""
    if r < 3:
        return
    pulse = 1 + 0.03 * math.sin(t * 3)
    g = cairo.RadialGradient(x - r * 0.35, cy - r * 0.35, r * 0.05, x, cy, r * pulse)
    g.add_color_stop_rgba(0, 0.95, 0.98, 1.0, 0.75)
    g.add_color_stop_rgba(1, 0.45, 0.75, 1.0, 0.35)
    ctx.arc(x, cy, r * pulse, 0, 2 * math.pi); ctx.set_source(g); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(max(2, r * 0.02)); ctx.stroke()
    for i in range(8):      # hava akımı çizgileri
        a = t * 0.8 + i * 0.785
        d = r * (0.35 + 0.25 * math.sin(t * 2 + i))
        ctx.arc(x + math.cos(a) * d, cy + math.sin(a) * d, max(2, r * 0.03), a, a + 1.2)
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(max(2, r * 0.012)); ctx.stroke()

def draw_smart_person(ctx, x, gy, body, brain, t, expr):
    """'Herkes'i temsil eden gri insan + kafasında büyüyen beyin. body/brain = px."""
    if body < 3:
        return
    R.figure(ctx, x, gy, body, t + 1.3, "point", expr, cap=False, color=(0.35, 0.35, 0.42))
    if brain <= 1:
        return
    bw = brain * 1.25
    cx, cy = x, gy - body * 0.9 - brain / 2
    ctx.save(); ctx.translate(cx, cy); ctx.scale(bw / 2, brain / 2); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(max(2, 0.03 * bw)); ctx.stroke_preserve()
    ctx.set_source_rgb(0.98, 0.62 + 0.04 * math.sin(t * 5), 0.74); ctx.fill()
    if bw > 30:
        ctx.set_source_rgb(0.85, 0.38, 0.52); ctx.set_line_width(max(1, 0.018 * bw)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(cx, cy - brain * 0.48); ctx.line_to(cx, cy + brain * 0.45); ctx.stroke()
        for i in range(8):
            a = i / 8 * 2 * math.pi
            px, py = cx + math.cos(a) * bw * 0.3, cy + math.sin(a) * brain * 0.3
            ctx.move_to(px, py); ctx.curve_to(px + bw * 0.08, py - brain * 0.1, px + bw * 0.12, py + brain * 0.08, px + bw * 0.16 * math.cos(a + 1), py + brain * 0.16 * math.sin(a + 1))
            ctx.stroke()
    for i in range(4):
        a = t * 1.5 + i * 1.57
        ctx.arc(cx + math.cos(a) * bw * 0.6, cy + math.sin(a) * brain * 0.6, max(3, bw * 0.015), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 0.95, 0.4, 0.9); ctx.fill()

def draw_evo(ctx, head, level, t):
    """Evrim katmanları: 1 sivri kulak, 2 parlayan gözler, 3 solungaç, 4 üçüncü göz, 5 anten."""
    if not head or level <= 0:
        return
    hx, hy, r = head
    lw = max(1.5, r * 0.06)
    if level >= 1:
        for d in (-1, 1):
            ctx.move_to(hx + d * r * 0.8, hy - r * 0.2); ctx.line_to(hx + d * r * 1.35, hy - r * 1.0); ctx.line_to(hx + d * r * 0.5, hy - r * 0.7); ctx.close_path()
            stroke_fill(ctx, (0.12, 0.12, 0.14), lw, OL)
    if level >= 2:
        for d in (-1, 1):
            g = cairo.RadialGradient(hx + d * r * 0.35, hy - r * 0.05, 0, hx + d * r * 0.35, hy - r * 0.05, r * 0.4)
            g.add_color_stop_rgba(0, 0.6, 1, 0.9, 0.8); g.add_color_stop_rgba(1, 0.6, 1, 0.9, 0)
            ctx.arc(hx + d * r * 0.35, hy - r * 0.05, r * 0.4, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    if level >= 3:
        ctx.set_source_rgb(0.95, 0.45, 0.5); ctx.set_line_width(max(1.5, r * 0.05))
        for d in (-1, 1):
            for k in range(3):
                ctx.move_to(hx + d * r * 0.55, hy + r * (0.35 + 0.15 * k)); ctx.line_to(hx + d * r * 0.85, hy + r * (0.3 + 0.15 * k))
        ctx.stroke()
    if level >= 4:
        ctx.save(); ctx.translate(hx, hy - r * 0.55); ctx.scale(r * 0.16, r * 0.2); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        stroke_fill(ctx, (1, 1, 1), lw, OL)
        ctx.arc(hx, hy - r * 0.55, r * 0.08, 0, 2 * math.pi); ctx.set_source_rgb(0.4, 0.2, 0.8); ctx.fill()
    if level >= 5:
        for d in (-1, 1):
            ctx.move_to(hx + d * r * 0.2, hy - r * 0.95); ctx.curve_to(hx + d * r * 0.3, hy - r * 1.6, hx + d * r * 0.7, hy - r * 1.7, hx + d * r * 0.8, hy - r * 1.9)
            ctx.set_source_rgb(*OL); ctx.set_line_width(lw * 1.4); ctx.stroke()
            ctx.arc(hx + d * r * 0.8, hy - r * 1.9, r * 0.12 * (1 + 0.2 * math.sin(t * 6)), 0, 2 * math.pi); ctx.set_source_rgb(0.5, 1, 0.5); ctx.fill()

def big_num(n, lang):
    """Büyük sayıyı okunur yaz: 86,4 MİLYON / 86.4 MILLION."""
    names = [(1e18, "KENTİLYON", "QUINTILLION"), (1e15, "KATRİLYON", "QUADRILLION"), (1e12, "TRİLYON", "TRILLION"),
             (1e9, "MİLYAR", "BILLION"), (1e6, "MİLYON", "MILLION")]
    for v, trn, enn in names:
        if n >= v:
            x = n / v
            sx = (f"{x:.1f}" if x < 100 else f"{x:.0f}")
            if sx.endswith(".0"):
                sx = sx[:-2]
            return (sx.replace(".", ",") + " " + trn) if lang == "tr" else (sx + " " + enn)
    if n >= 10:
        v = int(round(n))
        return f"{v:,}".replace(",", "." if lang == "tr" else ",")
    if abs(n - round(n)) < 0.05:
        return str(int(round(n)))
    sx = f"{n:.1f}"
    return sx.replace(".", ",") if lang == "tr" else sx

# ------------------------------------------------------------ zaman çizelgesi
def build_timeline(ep, vo):
    SR = 44100
    vd = [len(v) / SR for v in vo]
    base = ep["base_value"]
    segs = []
    hk = ep["hook"]
    segs.append(dict(kind="hook", dur=vd[0] + 0.5, frm=base, to=base, label=hk["label"], cap=hk["cap"], pose=hk["pose"],
                     expr=hk["expr"], kexpr=hk.get("kexpr", hk["expr"]), idx=-1, vstart=0.15, vdur=vd[0], floors=hk.get("floors", 1),
                     amount=hk.get("amount", 0), pamount=hk.get("amount", 0)))
    prev = base
    for i, st in enumerate(ep["stages"]):
        segs.append(dict(kind="stage", dur=max(3.0, vd[i + 1] + 0.35 + 0.45), frm=prev, to=st["value"], label=st["label"], cap=st["cap"],
                         pose=st["pose"], expr=st["expr"], kexpr=st.get("kexpr", st["expr"]), idx=i, vstart=0.35, vdur=vd[i + 1],
                         floors=st.get("floors", 1), pfloors=segs[-1]["floors"], likes=st.get("likes", 0),
                         amount=st.get("amount", 0), pamount=segs[-1]["amount"], evo=st.get("evo", 0)))
        prev = st["value"]
    e = ep["end"]
    segs.append(dict(kind="end", dur=vd[-1] + 1.4, frm=prev, to=prev, label=ep["stages"][-1]["label"], cap=e["cap"], pose="wave",
                     expr=ep["stages"][-1]["expr"], kexpr="happy", idx=len(ep["stages"]) - 1, vstart=0.2, vdur=vd[-1],
                     floors=segs[-1]["floors"], amount=segs[-1]["amount"], pamount=segs[-1]["amount"], evo=segs[-1].get("evo", 0)))
    t = 0
    for sg in segs:
        sg["t0"] = t; t += sg["dur"]
    return segs, t

def fmt_value(ep, v, seg, e1):
    f = ep.get("fmt", "len")
    lang = ep["lang"]
    if f == "iq":
        iq = int(round(100 * ((v - 1.75) / 0.2 + 1)))
        n = f"{iq:,}".replace(",", "." if lang == "tr" else ",")
        return f"IQ {n}"
    if f == "likes":
        lk = seg.get("likes", 0)
        n = f"{lk:,}".replace(",", "." if lang == "tr" else ",")
        hh = R.fmt_len(v) if lang == "tr" else L.fmt_len(v, "en")
        return hh
    if f == "amount":
        a0, a1 = seg.get("pamount", 0), seg.get("amount", 0)
        if ep.get("amount_lin") or a0 <= 0 or a1 <= 0:
            a = a0 + (a1 - a0) * e1
        else:
            a = math.exp(math.log(a0) + (math.log(a1) - math.log(a0)) * e1)
        u = ep.get("unit", {})
        pre, suf = u.get("pre", ""), u.get("suf", "")
        return pre + big_num(a, lang) + suf
    if f == "alt":      # yükseklik (metre) -> TR cm/m/km, EN ft/mi
        a0, a1 = seg.get("pamount", 0), seg.get("amount", 0)
        a = math.exp(math.log(max(a0, 1e-4)) + (math.log(max(a1, 1e-4)) - math.log(max(a0, 1e-4))) * e1)
        if lang == "tr":
            return R.fmt_len(a)
        ft = a * 3.28084
        if ft < 1:
            return f"{ft * 12:.1f} IN" if ft * 12 < 10 else f"{ft * 12:.0f} IN"
        if ft < 5280:
            return f"{ft:,.0f} FT"
        mi = ft / 5280
        return f"{mi:,.1f} MILES"
    if f == "floors":
        fl = seg.get("pfloors", seg["floors"]) + (seg["floors"] - seg.get("pfloors", seg["floors"])) * e1
        fl = int(round(fl))
        n = f"{fl:,}".replace(",", "." if lang == "tr" else ",")
        return (f"{n} KAT" if lang == "tr" else f"{n} FLOORS" if fl != 1 else "1 FLOOR")
    return R.fmt_len(v) if lang == "tr" else L.fmt_len(v, "en")

# ------------------------------------------------------------ kare
def render_frame(ctx, ep, segs, t):
    seg, lt = V.state_at(segs, t)
    a, b = math.log(seg["frm"]), math.log(seg["to"])
    e1 = ease(lt / 0.7)
    e2 = ease((lt - 0.15) / 0.8)
    hf = math.exp(a + (b - a) * e1)
    hc = max(math.exp(a + (b - a) * e2), hf / 1.35)
    cmin = ep.get("cam_min", 0)
    cam = R.Cam(FPX / max(hc * ep.get("cam_k", 1.0), cmin))
    s = cam.s
    st = seg["kind"] == "stage"
    punch = 1 + 0.05 * (1 - clamp(lt / 0.3)) if st else 1
    shake = (math.sin(lt * 90) * 7 * (1 - clamp(lt / 0.35))) if st else 0
    ctx.save()
    ctx.translate(W / 2 + shake, H / 2); ctx.scale(punch, punch); ctx.translate(-W / 2, -H / 2)
    if ep.get("bg3d"):          # 3D kare dizisi (film3d/evrim3d.py): dünya + karakter görüntüden, yazılar üstte
        draw_bg3d(ctx, ep, segs.index(seg), lt)
        ctx.restore()
        return _overlays(ctx, ep, segs, seg, lt, hf, e1, st)
    R.draw_world(ctx, cam, t)
    heat = draw_sun(ctx, hf, t) if ep["hero"] == "sun" else 0
    objs = ep["objects"]
    for o in objs:
        if o["kind"] == "mountain":
            R.draw_object(ctx, o, cam, t)
    for o in objs:
        if o["kind"] == "mountain":
            continue
        if o["kind"] in ("giraffe", "eiffel", "statue", "meteors"):
            L.draw_extra(ctx, o, cam, t)
        else:
            R.draw_object(ctx, o, cam, t)
    hero = ep["hero"]
    hpx = hf * s
    kpx = 1.75 * s
    if hero == "cat":
        kx = cam.X(max(ep.get("komur_x", 0.5), hf * 0.32 + 0.3))
        if kpx >= 3:
            L.figure3(ctx, kx, GY, kpx, t, seg["pose"], seg["kexpr"])
            if kpx < 40 and kx < W - 20:
                arrow_label(ctx, kx, GY - kpx, "BEN" if ep["lang"] == "tr" else "ME")
        draw_cat(ctx, HX, GY, hpx, t, seg["expr"])
    elif hero == "tree":
        kx = cam.X(max(ep.get("komur_x", 0.9), hf * 0.3 + 0.6))
        draw_tree(ctx, HX, GY, hpx, t, seg["expr"])
        if kpx >= 3:
            L.figure3(ctx, kx, GY, kpx, t, seg["pose"], seg["kexpr"])
            if kpx < 40 and kx < W - 20:
                arrow_label(ctx, kx, GY - kpx, "BEN" if ep["lang"] == "tr" else "ME")
    elif hero == "apartment":
        fl = seg.get("pfloors", seg["floors"]) + (seg["floors"] - seg.get("pfloors", seg["floors"])) * e1
        draw_apartment(ctx, HX, GY, hpx, t, seg["expr"], fl, s)
        top = GY - hpx
        if kpx >= 3:
            L.figure3(ctx, HX + 2 * s, top, kpx, t, seg["pose"], seg["kexpr"])
        if kpx < 40:
            arrow_label(ctx, HX + 2 * s, top - max(kpx, 2), "BEN" if ep["lang"] == "tr" else "ME")
    elif hero == "xmas":
        kx = cam.X(max(ep.get("komur_x", 0.9), hf * 0.38 + 0.5))
        draw_xmas(ctx, HX, GY, hpx, t)
        if kpx >= 3:
            L.figure3(ctx, kx, GY, kpx, t, seg["pose"], seg["kexpr"])
            if kpx < 40 and kx < W - 20:
                arrow_label(ctx, kx, GY - kpx, "BEN" if ep["lang"] == "tr" else "ME")
    elif hero == "komur":
        L.figure3(ctx, HX, GY, hpx, t, seg["pose"], seg["expr"])
        if hpx < 40:
            arrow_label(ctx, HX, GY - hpx, "BEN" if ep["lang"] == "tr" else "ME")
    elif hero == "money":
        kx = cam.X(ep.get("komur_x", 0.6))
        if kpx >= 3:
            L.figure3(ctx, kx, GY, kpx, t, seg["pose"], seg["kexpr"])
            if kpx < 40 and kx < W - 20:
                arrow_label(ctx, kx, GY - kpx, "BEN" if ep["lang"] == "tr" else "ME")
        draw_money(ctx, HX, GY, hpx, t, s, tuple(ep.get("note_col", (0.72, 0.5, 0.78))), ep.get("sym", "₺"))
    elif hero in ("sound", "glow"):
        cy = GY - max(kpx * 0.62, 0)
        if hero == "sound":
            draw_sound(ctx, HX, cy, hpx, t)
        else:
            draw_glow(ctx, HX, cy, hpx, t)
        if kpx >= 3:
            L.figure3(ctx, HX, GY, kpx, t, seg["pose"], seg["kexpr"])
        if kpx < 40:
            arrow_label(ctx, HX, GY - max(kpx, 2), "BEN" if ep["lang"] == "tr" else "ME")
    elif hero == "bag":
        kx = cam.X(ep.get("komur_x", -0.6))
        bpx = hf * s
        draw_bag(ctx, HX, GY + min(bpx * 0.04, 30), bpx, t, s)
        if kpx >= 3:
            L.figure3(ctx, kx, GY, kpx, t, seg["pose"], seg["kexpr"])
            if kpx < 40 and kx > 20:
                arrow_label(ctx, kx, GY - kpx, "BEN" if ep["lang"] == "tr" else "ME")
    elif hero == "breath":
        kx = cam.X(ep.get("komur_x", -0.5))
        r = hf * s
        cy = GY - max(r, kpx * 0.85)
        draw_breath(ctx, HX, cy, r, t)
        if kpx >= 3:
            L.figure3(ctx, kx, GY, kpx, t, seg["pose"], seg["kexpr"])
            if kpx < 40:
                arrow_label(ctx, kx, GY - kpx, "BEN" if ep["lang"] == "tr" else "ME")
    elif hero == "crowd":
        kx = cam.X(ep.get("komur_x", 0.8))
        body = 1.75 * s
        draw_smart_person(ctx, HX, GY, body, max(0, hf - 1.75) * s, t, seg["expr"])
        if kpx >= 3:
            L.figure3(ctx, kx, GY, kpx, t, seg["pose"], seg["kexpr"])
            if kpx < 40:
                arrow_label(ctx, kx, GY - kpx, "BEN" if ep["lang"] == "tr" else "ME")
    elif hero == "fly":
        alt = max(0.0, hf - 1.75)
        fy = cam.Y(alt)
        if alt > 0.05 and kpx > 6:      # uçuş izi
            ctx.move_to(HX, GY); ctx.line_to(HX, fy)
            ctx.set_dash([10, 12]); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
        if kpx >= 3:
            L.figure3(ctx, HX, fy, kpx, t, seg["pose"], seg["kexpr"])
        if kpx < 40:
            arrow_label(ctx, HX, fy - max(kpx, 2), "BEN" if ep["lang"] == "tr" else "ME")
    elif hero == "evo":
        head = L.figure3(ctx, HX, GY, kpx, t, seg["pose"], seg["kexpr"])
        draw_evo(ctx, head, seg.get("evo", 0), t)
    elif hero == "sun":
        draw_heat(ctx, heat, t)
        kx = cam.X(ep.get("komur_x", 1.6))
        L.figure3(ctx, kx, GY, kpx, t, seg["pose"], seg["kexpr"])
    elif hero == "brain":
        draw_brain_komur(ctx, HX, GY, hpx, t, seg["pose"], seg["kexpr"], s)
        if kpx < 40:
            arrow_label(ctx, HX, GY - kpx, "BEN" if ep["lang"] == "tr" else "ME", side=True)
    ctx.restore()
    _overlays(ctx, ep, segs, seg, lt, hf, e1, st)

_BG = {}
def draw_bg3d(ctx, ep, k, lt):
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), ep["bg3d"]); fps = ep.get("bg3d_fps", 12)
    i = int(lt * fps)
    while i > 0 and not os.path.exists(os.path.join(d, f"s{k:02d}_{i:04d}.png")):
        i -= 1
    path = os.path.join(d, f"s{k:02d}_{i:04d}.png")
    img = _BG.get(path)
    if img is None:
        _BG.clear(); img = _BG[path] = cairo.ImageSurface.create_from_png(path)
    ctx.save(); ctx.scale(W / img.get_width(), H / img.get_height())
    ctx.set_source_surface(img, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint(); ctx.restore()

def _overlays(ctx, ep, segs, seg, lt, hf, e1, st):
    n = len(ep["stages"])
    idx = seg["idx"]
    prog = clamp(0 if idx < 0 else (idx + (e1 if st else 1)) / n)
    draw_ui(ctx, ep, seg["label"], lt if seg["kind"] != "end" else 1, fmt_value(ep, hf, seg, e1), idx, n, prog)
    if seg["kind"] == "end":
        draw_end(ctx, ep["end"], lt)
    else:
        V.draw_caption(ctx, seg, lt)
    src = ep["hook"] if seg["kind"] == "hook" else (ep["stages"][seg["idx"]] if seg["kind"] == "stage" else {})
    items = []
    for it in src.get("social", []):
        it = dict(it); it.setdefault("dur", seg["dur"] - it.get("t0", 0.3))
        it.setdefault("dy", 330); it.setdefault("base", 1150)
        if it["type"] == "chat":
            it["y"] = 560; it.setdefault("side", "right"); it.setdefault("w", 640)
        if it["type"] in ("tweet", "trend"):
            it["y"] = max(it.get("y", 600), 600)
        if it["type"] == "likes":
            it["y"] = 1080
        items.append(it)
    social.draw(ctx, items, lt, ep["lang"])
    if st and lt < 0.14:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.45 * (1 - lt / 0.14)); ctx.fill()

def arrow_label(ctx, x, y, s, side=False):
    y = clamp(y, 640, GY)
    if side:
        x2 = x + 150
        ctx.move_to(x2 - 20, y - 30); ctx.line_to(x + 18, y - 6)
    else:
        ctx.move_to(x, y - 80); ctx.line_to(x, y - 14)
    ctx.set_source_rgb(1, 0.84, 0.1); ctx.set_line_width(6); ctx.stroke()
    if side:
        ctx.move_to(x + 10, y - 2); ctx.line_to(x + 38, y - 4); ctx.line_to(x + 26, y - 26); ctx.close_path()
        ctx.fill(); text(ctx, s, x + 175, y - 36, 40, fill=(1, 0.84, 0.1), sw=8)
    else:
        ctx.move_to(x - 14, y - 30); ctx.line_to(x + 14, y - 30); ctx.line_to(x, y - 8); ctx.close_path(); ctx.fill()
        text(ctx, s, x, y - 96, 40, fill=(1, 0.84, 0.1), sw=8)

def draw_ui(ctx, ep, label, label_t, vtxt, stage_idx, n_stages, prog_frac):
    text(ctx, ep["title"], W / 2, 178, 54 if len(ep["title"]) < 30 else 54 * 30 / len(ep["title"]), fill=(1, 1, 1), sw=9)
    x0, x1, y = 90, W - 90, 236
    rrect(ctx, x0, y - 7, x1 - x0, 14, 7); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    if prog_frac > 0:
        rrect(ctx, x0, y - 7, max(14, (x1 - x0) * prog_frac), 14, 7); ctx.set_source_rgb(1.0, 0.82, 0.1); ctx.fill()
    for i, stg in enumerate(ep["stages"]):
        px = x0 + (x1 - x0) * i / (n_stages - 1)
        done = i <= stage_idx
        ctx.arc(px, y, 13 if i == stage_idx else 9, 0, 2 * math.pi)
        stroke_fill(ctx, (1.0, 0.82, 0.1) if done else (0.75, 0.75, 0.75), 3)
        text(ctx, stg["short"], px, y + 44, 25, fill=(1, 1, 1) if done else (0.8, 0.8, 0.8), sw=5)
    sc = back_out(clamp(label_t / 0.3))
    ctx.save(); ctx.translate(W / 2, 360); ctx.scale(sc, sc)
    text(ctx, label, 0, 0, 92 if len(label) < 14 else 92 * 14 / len(label), fill=(1.0, 0.84, 0.1), sw=13)
    ctx.restore()
    text(ctx, vtxt, W / 2, 478, 104 if len(vtxt) < 13 else 104 * 13 / len(vtxt), fill=(1, 1, 1), sw=14)

def _fit(ctx, s, size, maxw=960):
    ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    return size if w <= maxw else size * maxw / w

def draw_end(ctx, e, p):
    a = clamp(p / 0.35)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.62 * a); ctx.fill()
    text(ctx, e["big"], W / 2, 760, _fit(ctx, e["big"], 88), fill=(1.0, 0.84, 0.1), sw=12, alpha=a)
    text(ctx, e["sub"], W / 2, 850, _fit(ctx, e["sub"], 48), alpha=a, sw=8)
    a2 = clamp((p - 0.5) / 0.35)
    text(ctx, e["next_label"], W / 2, 1020, 56, fill=(1.0, 0.84, 0.1), sw=9, alpha=a2)
    text(ctx, e["next"], W / 2, 1095, _fit(ctx, e["next"], 54), alpha=a2, sw=9)
    a3 = clamp((p - 1.0) / 0.3)
    if a3 > 0:
        pulse = 1 + 0.04 * math.sin(p * 8)
        ctx.save(); ctx.translate(W / 2, 1245); ctx.scale(pulse, pulse)
        rrect(ctx, -330, -62, 660, 110, 55); ctx.set_source_rgba(0.9, 0.1, 0.12, a3); ctx.fill()
        text(ctx, e["cta"], 0, 12, 54, stroke=None, alpha=a3)
        ctx.restore()

# ------------------------------------------------------------ ana
def main():
    ep_path, out = sys.argv[1], sys.argv[2]
    preview = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    root = os.path.dirname(os.path.abspath(__file__))
    ep = json.load(open(ep_path, encoding="utf-8"))
    global HX
    HX = ep.get("hx", 560); R.FIG_X = HX
    vo = S.make_voices(ep, os.path.join(root, "cache", ep["id"]))
    segs, dur = build_timeline(ep, vo)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    if preview:
        os.makedirs(preview, exist_ok=True)
        for k, sg in enumerate(segs):
            render_frame(ctx, ep, segs, sg["t0"] + min(sg["dur"] - 0.05, sg["vstart"] + sg["vdur"] * 0.5))
            surf.write_to_png(os.path.join(preview, f"f{k:02d}.png"))
        print("preview", round(dur, 1)); return
    wav = out + ".wav"
    V.build_audio(ep, segs, dur, vo, wav, root)
    nfr = int(round(dur * 30))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", wav,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                          "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(nfr):
        render_frame(ctx, ep, segs, f / 30); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait(); os.remove(wav); print("ok", out, round(dur, 1))

if __name__ == "__main__":
    main()
