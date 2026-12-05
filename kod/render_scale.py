#!/usr/bin/env python3
"""Çöp adam 'Her saniye X artsaydı' Shorts üreticisi (ölçek / boy şablonu).
Kullanım: python3 render_scale.py episodes/ep001_boy.json out/ep001.mp4 [--preview PNG_DIR]
"""
import json, math, os, random, subprocess, sys, wave
import numpy as np
import cairo

W, H, FPS = 1080, 1920, 30
GROUND_Y = 1500
FIG_X = 300
FIG_PX = 860           # çöp adamın ekrandaki sabit boyu
FONT = "Poppins"
SR = 44100
EARTH_R = 6_371_000

# ---------------------------------------------------------------- yardımcılar
def clamp(v, a=0.0, b=1.0):
    return max(a, min(b, v))

def ease(t):
    t = clamp(t)
    return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2

def back_out(t):
    t = clamp(t)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

def tr_num(v, dec):
    s = f"{v:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

def fmt_len(m):
    if m < 1000:
        return tr_num(m, 2) + " m"
    km = m / 1000
    return tr_num(km, 2 if km < 100 else 1) + " km"

def lerp_col(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))

SKY = [(0, (0.56, 0.83, 1.0)), (3000, (0.42, 0.72, 0.97)), (12000, (0.22, 0.47, 0.86)),
       (30000, (0.09, 0.21, 0.56)), (60000, (0.03, 0.06, 0.22)), (100000, (0.0, 0.0, 0.03))]

def sky_color(alt):
    if alt <= SKY[0][0]:
        return SKY[0][1]
    for (a0, c0), (a1, c1) in zip(SKY, SKY[1:]):
        if alt <= a1:
            return lerp_col(c0, c1, (alt - a0) / (a1 - a0))
    return SKY[-1][1]

def text(ctx, s, cx, y, size, fill=(1, 1, 1), stroke=(0, 0, 0), sw=None, align="center", alpha=1.0):
    ctx.save()
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    x = cx - ext.x_advance / 2 if align == "center" else (cx - ext.x_advance if align == "right" else cx)
    ctx.move_to(x, y)
    ctx.text_path(s)
    if stroke is not None:
        ctx.set_source_rgba(*stroke, alpha)
        ctx.set_line_width(sw if sw else size * 0.16)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    ctx.set_source_rgba(*fill, alpha)
    ctx.fill()
    ctx.restore()
    return ext.x_advance

def wrap(ctx, s, size, maxw):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if ctx.text_extents(t).x_advance <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

def stroke_fill(ctx, fill, lw, outline=(0, 0, 0)):
    ctx.set_source_rgb(*fill)
    ctx.fill_preserve()
    ctx.set_source_rgb(*outline)
    ctx.set_line_width(lw)
    ctx.stroke()

# ---------------------------------------------------------------- çöp adam
def figure(ctx, x, gy, h, t, pose="idle", expr="happy", cap=True, color=(0, 0, 0), wave_dir=1):
    if h < 2:
        return None
    lw = max(2.0, 0.036 * h)
    r = 0.095 * h
    cy = gy - h + r
    neck = cy + r
    sh = neck + 0.06 * h
    hip = gy - 0.47 * h
    sway = math.sin(t * 2.2) * 0.015 * h
    segs = [[(x, neck), (x, hip)],
            [(x, hip), (x - 0.13 * h, gy)],
            [(x, hip), (x + 0.13 * h, gy)]]
    L_idle = [(x, sh), (x - 0.17 * h, sh + 0.27 * h + sway)]
    R_idle = [(x, sh), (x + 0.17 * h, sh + 0.27 * h - sway)]
    if pose == "arms_up":
        bob = math.sin(t * 6) * 0.02 * h
        segs += [[(x, sh), (x - 0.13 * h, sh - 0.08 * h), (x - 0.2 * h, sh - 0.24 * h + bob)],
                 [(x, sh), (x + 0.13 * h, sh - 0.08 * h), (x + 0.2 * h, sh - 0.24 * h - bob)]]
    elif pose == "wave":
        a = -1.25 + math.sin(t * 9) * 0.35
        ex, ey = x + 0.15 * h, sh - 0.02 * h
        segs += [L_idle, [(x, sh), (ex, ey), (ex + math.cos(a) * 0.16 * h, ey + math.sin(a) * 0.16 * h)]]
    elif pose == "hands_head":
        segs += [[(x, sh), (x - 0.2 * h, sh + 0.03 * h), (x - r * 1.1, cy)],
                 [(x, sh), (x + 0.2 * h, sh + 0.03 * h), (x + r * 1.1, cy)]]
    else:
        segs += [L_idle, R_idle]
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, w in (((1, 1, 1), lw * 1.9), (color, lw)):
        ctx.set_source_rgb(*col)
        ctx.set_line_width(w)
        for s in segs:
            ctx.move_to(*s[0])
            for p in s[1:]:
                ctx.line_to(*p)
            ctx.stroke()
    # kafa
    ctx.arc(x, cy, r + lw * 0.45, 0, 2 * math.pi)
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()
    ctx.arc(x, cy, r, 0, 2 * math.pi)
    stroke_fill(ctx, (1, 1, 1), lw, color)
    if h > 25:
        # gözler
        blink = (t % 3.4) < 0.12
        er = r * (0.15 if expr == "surprised" else 0.11)
        for dx in (-0.2, 0.42):
            ex, ey = x + dx * r, cy + 0.02 * r
            if blink:
                ctx.set_line_width(lw * 0.5)
                ctx.move_to(ex - er, ey); ctx.line_to(ex + er, ey)
                ctx.set_source_rgb(*color); ctx.stroke()
            else:
                ctx.arc(ex, ey, er, 0, 2 * math.pi)
                ctx.set_source_rgb(*color); ctx.fill()
        # ağız
        mx, my = x + 0.12 * r, cy + 0.42 * r
        ctx.set_line_width(lw * 0.55)
        ctx.set_source_rgb(*color)
        if expr == "surprised":
            ctx.arc(mx, my + 0.05 * r, 0.16 * r, 0, 2 * math.pi); ctx.fill()
        elif expr == "worried":
            ctx.arc(mx, my + 0.3 * r, 0.3 * r, 1.25 * math.pi, 1.75 * math.pi); ctx.stroke()
        elif expr == "curious":
            ctx.move_to(mx - 0.2 * r, my); ctx.line_to(mx + 0.25 * r, my - 0.06 * r); ctx.stroke()
        else:
            ctx.arc(mx, my - 0.15 * r, 0.3 * r, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
    if cap:
        a = 0.36
        ctx.new_path()
        ctx.arc(x, cy, r, math.pi + a, 2 * math.pi - a)
        ctx.close_path()
        stroke_fill(ctx, (0.9, 0.12, 0.15), lw * 0.7, color)
        by = cy - r * math.sin(a)
        rrect(ctx, x + r * 0.2, by - 0.09 * r, r * 1.25, 0.2 * r, 0.08 * r)
        stroke_fill(ctx, (0.9, 0.12, 0.15), lw * 0.6, color)
    return (x, cy, r)

# ---------------------------------------------------------------- dünya nesneleri
class Cam:
    def __init__(self, s):
        self.s = s
    def X(self, xw):
        return FIG_X + xw * self.s
    def Y(self, alt):
        return GROUND_Y - alt * self.s

def label_obj(ctx, s, cx, top_y, alpha=1.0):
    if s:
        text(ctx, s, clamp(cx, 170, W - 170), clamp(top_y - 18, 620, GROUND_Y - 10), 30, alpha=alpha)

def draw_object(ctx, o, cam, t):
    s = cam.s
    k = o["kind"]
    lw_of = lambda px: clamp(px * 0.03, 1.2, 6)
    if k == "line":
        y = cam.Y(o["alt"])
        if -10 < y < GROUND_Y:
            ctx.save()
            ctx.set_dash([24, 16])
            ctx.set_line_width(4)
            ctx.set_source_rgba(1, 1, 1, 0.75)
            ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke()
            ctx.restore()
            if y > 560:
                text(ctx, o["label"], W - 30, y - 14, 30, align="right")
        return
    if k in ("cloud", "plane", "iss"):
        wpx = max(o["w"] * s, o.get("minpx", 40))
        cx, cy = cam.X(o["x"]), cam.Y(o["alt"])
        if not (-wpx < cx < W + wpx and -wpx < cy < GROUND_Y + wpx):
            return
        if k == "cloud":
            ctx.set_source_rgba(1, 1, 1, 0.93)
            for dx, dy, rr in ((-0.3, 0.05, 0.22), (0, -0.08, 0.3), (0.3, 0.05, 0.22), (0.12, 0.1, 0.2), (-0.12, 0.1, 0.2)):
                ctx.arc(cx + dx * wpx, cy + dy * wpx, rr * wpx, 0, 2 * math.pi)
                ctx.fill()
        elif k == "plane":
            u = wpx
            ctx.save(); ctx.translate(cx + math.sin(t) * 4, cy)
            ctx.move_to(-0.5 * u, 0); ctx.line_to(0.45 * u, -0.06 * u); ctx.line_to(0.5 * u, 0)
            ctx.line_to(0.45 * u, 0.06 * u); ctx.close_path()
            stroke_fill(ctx, (0.95, 0.95, 0.97), 2)
            ctx.move_to(0.05 * u, 0); ctx.line_to(-0.15 * u, 0.35 * u); ctx.line_to(-0.05 * u, 0); ctx.close_path()
            stroke_fill(ctx, (0.8, 0.82, 0.9), 2)
            ctx.move_to(-0.38 * u, 0); ctx.line_to(-0.48 * u, -0.22 * u); ctx.line_to(-0.3 * u, -0.03 * u); ctx.close_path()
            stroke_fill(ctx, (0.85, 0.15, 0.2), 2)
            ctx.restore()
            if o.get("label") and 0.01 < s < 0.1 and cx > FIG_X + 150:
                text(ctx, o["label"], clamp(cx, 200, W - 200), cy - 0.4 * u, 28)
        else:
            u = wpx
            ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.sin(t * 0.7) * 0.08)
            ctx.rectangle(-0.12 * u, -0.08 * u, 0.24 * u, 0.16 * u); stroke_fill(ctx, (0.85, 0.85, 0.85), 2)
            for sx in (-1, 1):
                ctx.rectangle(sx * 0.14 * u - (0.36 * u if sx < 0 else 0), -0.13 * u, 0.36 * u, 0.26 * u)
                stroke_fill(ctx, (0.15, 0.3, 0.75), 2, (0.9, 0.9, 0.9))
            ctx.restore()
            if o.get("label"):
                text(ctx, o["label"], W - 25, cy + 0.35 * u + 34, 28, align="right")
        return
    x0 = cam.X(o["x"])
    wpx = o.get("w", 1) * s
    hpx = o["h"] * s
    gy = GROUND_Y
    if hpx < 1.0 or x0 - wpx > W or x0 + wpx < -50 or (k == "mountain" and hpx > 1300):
        return
    lw = lw_of(min(wpx, hpx))
    if k == "person":
        figure(ctx, x0, gy, hpx, t + 1.3, "idle", "happy", cap=False, color=(0.35, 0.35, 0.4))
    elif k == "door":
        ctx.rectangle(x0, gy - hpx, wpx, hpx); stroke_fill(ctx, (0.55, 0.33, 0.18), lw)
        ctx.arc(x0 + wpx * 0.8, gy - hpx * 0.48, max(1, wpx * 0.06), 0, 2 * math.pi)
        ctx.set_source_rgb(0.95, 0.8, 0.2); ctx.fill()
    elif k == "house":
        bh = hpx * 0.6
        ctx.rectangle(x0, gy - bh, wpx, bh); stroke_fill(ctx, (0.97, 0.87, 0.65), lw)
        ctx.move_to(x0 - wpx * 0.08, gy - bh); ctx.line_to(x0 + wpx / 2, gy - hpx); ctx.line_to(x0 + wpx * 1.08, gy - bh)
        ctx.close_path(); stroke_fill(ctx, (0.75, 0.25, 0.18), lw)
        ctx.rectangle(x0 + wpx * 0.4, gy - bh * 0.55, wpx * 0.2, bh * 0.55); stroke_fill(ctx, (0.5, 0.3, 0.15), lw)
    elif k == "building":
        ctx.rectangle(x0, gy - hpx, wpx, hpx); stroke_fill(ctx, (0.62, 0.68, 0.78), lw)
        if hpx > 90:
            floors, cols = 10, 4
            fh = hpx / floors
            for f in range(floors):
                for c in range(cols):
                    ctx.rectangle(x0 + wpx * (0.1 + c * 0.215), gy - hpx + f * fh + fh * 0.25, wpx * 0.13, fh * 0.45)
                    ctx.set_source_rgb(1.0, 0.92, 0.55) if (f * 7 + c * 3) % 5 else ctx.set_source_rgb(0.3, 0.38, 0.5)
                    ctx.fill()
    elif k == "tower":
        body = hpx * 0.72
        ctx.rectangle(x0, gy - body, wpx, body); stroke_fill(ctx, (0.86, 0.8, 0.68), lw)
        ctx.rectangle(x0 - wpx * 0.06, gy - body - hpx * 0.04, wpx * 1.12, hpx * 0.05); stroke_fill(ctx, (0.78, 0.72, 0.6), lw)
        ctx.move_to(x0 - wpx * 0.02, gy - body - hpx * 0.04); ctx.line_to(x0 + wpx / 2, gy - hpx); ctx.line_to(x0 + wpx * 1.02, gy - body - hpx * 0.04)
        ctx.close_path(); stroke_fill(ctx, (0.25, 0.32, 0.45), lw)
        if hpx > 120:
            for i in range(4):
                ctx.rectangle(x0 + wpx * 0.4, gy - body * (0.2 + i * 0.2), wpx * 0.2, body * 0.07)
                ctx.set_source_rgb(0.25, 0.22, 0.2); ctx.fill()
    elif k == "skyscraper":
        tiers = [(1.0, 0.28), (0.78, 0.2), (0.58, 0.16), (0.42, 0.12), (0.28, 0.09), (0.16, 0.07)]
        y = gy
        cx = x0 + wpx / 2
        for fw, fh in tiers:
            th = fh * hpx
            ctx.rectangle(cx - fw * wpx / 2, y - th, fw * wpx, th)
            stroke_fill(ctx, (0.74, 0.82, 0.92), lw)
            y -= th
        ctx.move_to(cx - wpx * 0.04, y); ctx.line_to(cx, gy - hpx); ctx.line_to(cx + wpx * 0.04, y); ctx.close_path()
        stroke_fill(ctx, (0.74, 0.82, 0.92), lw)
    elif k == "mountain":
        half = wpx / 2
        ctx.move_to(x0 - half, gy); ctx.line_to(x0, gy - hpx); ctx.line_to(x0 + half, gy); ctx.close_path()
        stroke_fill(ctx, (0.47, 0.43, 0.42), lw)
        f = 0.28
        ctx.move_to(x0 - half * f, gy - hpx * (1 - f)); ctx.line_to(x0, gy - hpx); ctx.line_to(x0 + half * f, gy - hpx * (1 - f))
        ctx.line_to(x0 + half * f * 0.4, gy - hpx * (1 - f * 0.7)); ctx.line_to(x0, gy - hpx * (1 - f * 1.05))
        ctx.line_to(x0 - half * f * 0.5, gy - hpx * (1 - f * 0.65)); ctx.close_path()
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
    lx = x0 if k == "mountain" else x0 + wpx / 2
    if 70 < hpx < 1250 and o.get("label") and lx > FIG_X + 190:
        label_obj(ctx, o["label"], lx, gy - hpx)

# ---------------------------------------------------------------- sahne
random.seed(7)
STARS = [(random.random() * W, random.random() * GROUND_Y, random.random() * 2.5 + 0.8, random.random() * 6) for _ in range(220)]

def draw_world(ctx, cam, t):
    s = cam.s
    vis = GROUND_Y / s
    g = cairo.LinearGradient(0, GROUND_Y, 0, 0)
    for i in range(32):
        off = i / 31
        g.add_color_stop_rgb(off, *sky_color(off * vis))
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()
    for sx, sy, sr, ph in STARS:
        alt = (GROUND_Y - sy) / s
        a = clamp((alt - 45000) / 50000) * (0.6 + 0.4 * math.sin(t * 2 + ph))
        if a > 0.02:
            ctx.arc(sx, sy, sr, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
    # yer / dünya
    R = EARTH_R * s
    if R < 1.5e6:
        cx, cy = FIG_X, GROUND_Y + R
        ctx.arc(cx, cy, R + clamp(R * 0.012, 2, 40), 0, 2 * math.pi)
        ctx.set_source_rgba(0.5, 0.8, 1.0, 0.55); ctx.fill()
        ctx.arc(cx, cy, R, 0, 2 * math.pi); ctx.set_source_rgb(0.3, 0.62, 0.3); ctx.fill()
    else:
        ctx.rectangle(0, GROUND_Y, W, H - GROUND_Y); ctx.set_source_rgb(0.3, 0.62, 0.3); ctx.fill()
        ctx.rectangle(0, GROUND_Y, W, 14); ctx.set_source_rgb(0.22, 0.5, 0.22); ctx.fill()

def draw_bubble(ctx, head, msg, prog):
    if prog <= 0 or head is None:
        return
    hx, hy, r = head
    left = hx + r + 46
    width = min(985 - left, 560)
    size = 44
    lines = wrap(ctx, msg, size, width - 56)
    bh = len(lines) * 56 + 44
    top = clamp(hy - bh / 2 - 70, 545, 1300)
    sc = back_out(prog)
    ctx.save()
    ox, oy = left, top + bh
    ctx.translate(ox, oy); ctx.scale(sc, sc); ctx.translate(-ox, -oy)
    ctx.move_to(left + 30, top + bh - 4); ctx.line_to(hx + r * 0.9, hy + r * 0.2); ctx.line_to(left + 80, top + bh - 4); ctx.close_path()
    stroke_fill(ctx, (1, 1, 1), 6)
    rrect(ctx, left, top, width, bh, 30); stroke_fill(ctx, (1, 1, 1), 6)
    ctx.move_to(left + 26, top + bh - 7); ctx.line_to(left + 84, top + bh - 7)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(10); ctx.stroke()
    for i, ln in enumerate(lines):
        text(ctx, ln, left + 28, top + 62 + i * 56, size, fill=(0.08, 0.08, 0.1), stroke=None, align="left")
    ctx.restore()

def draw_ui(ctx, ep, label, label_t, value, stage_idx, n_stages, prog_frac):
    text(ctx, ep["title"], W / 2, 178, 54, fill=(1, 1, 1), sw=9)
    # ilerleme çubuğu
    x0, x1, y = 90, W - 90, 236
    rrect(ctx, x0, y - 7, x1 - x0, 14, 7); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    if prog_frac > 0:
        rrect(ctx, x0, y - 7, max(14, (x1 - x0) * prog_frac), 14, 7); ctx.set_source_rgb(1.0, 0.82, 0.1); ctx.fill()
    for i, st in enumerate(ep["stages"]):
        px = x0 + (x1 - x0) * i / (n_stages - 1)
        done = i <= stage_idx
        ctx.arc(px, y, 13 if i == stage_idx else 9, 0, 2 * math.pi)
        stroke_fill(ctx, (1.0, 0.82, 0.1) if done else (0.75, 0.75, 0.75), 3)
        text(ctx, st["short"], px, y + 44, 25, fill=(1, 1, 1) if done else (0.8, 0.8, 0.8), sw=5)
    sc = back_out(clamp(label_t / 0.3))
    ctx.save(); ctx.translate(W / 2, 360); ctx.scale(sc, sc)
    text(ctx, label, 0, 0, 92, fill=(1.0, 0.84, 0.1), sw=13)
    ctx.restore()
    text(ctx, fmt_len(value), W / 2, 478, 104, fill=(1, 1, 1), sw=14)

def draw_end(ctx, e, p):
    a = clamp(p / 0.35)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.62 * a); ctx.fill()
    text(ctx, e["big"], W / 2, 760, 88, fill=(1.0, 0.84, 0.1), sw=12, alpha=a)
    text(ctx, e["sub"], W / 2, 850, 48, alpha=a, sw=8)
    a2 = clamp((p - 0.5) / 0.35)
    text(ctx, e["next_label"], W / 2, 1020, 56, fill=(1.0, 0.84, 0.1), sw=9, alpha=a2)
    text(ctx, e["next"], W / 2, 1095, 54, alpha=a2, sw=9)
    a3 = clamp((p - 1.0) / 0.3)
    if a3 > 0:
        pulse = 1 + 0.04 * math.sin(p * 8)
        ctx.save(); ctx.translate(W / 2, 1245); ctx.scale(pulse, pulse)
        rrect(ctx, -330, -62, 660, 110, 55); ctx.set_source_rgba(0.9, 0.1, 0.12, a3); ctx.fill()
        text(ctx, e["cta"], 0, 12, 54, stroke=None, alpha=a3)
        ctx.restore()

# ---------------------------------------------------------------- zaman çizelgesi
def build_timeline(ep):
    base, rate = ep["base_value"], ep["rate_per_second"]
    segs = []
    hk = ep["hook"]
    segs.append(dict(kind="hook", dur=hk["duration"], frm=base, to=base, **{k: hk[k] for k in ("label", "bubble", "pose", "expr")}, idx=-1))
    prev = base
    for i, st in enumerate(ep["stages"]):
        val = base + rate * st["seconds"]
        segs.append(dict(kind="stage", dur=st.get("duration", 4.2), frm=prev, to=val, label=st["label"], bubble=st["bubble"],
                         pose=st["pose"], expr=st["expr"], idx=i))
        prev = val
    segs.append(dict(kind="end", dur=ep["end"]["duration"], frm=prev, to=prev, label=ep["stages"][-1]["label"],
                     bubble="", pose="wave", expr="happy", idx=len(ep["stages"]) - 1))
    t = 0
    for s in segs:
        s["t0"] = t
        t += s["dur"]
    return segs, t

def state_at(segs, t):
    for s in segs:
        if t < s["t0"] + s["dur"]:
            return s, t - s["t0"]
    return segs[-1], segs[-1]["dur"]

def render_frame(ctx, ep, segs, t):
    seg, lt = state_at(segs, t)
    a, b = math.log(seg["frm"]), math.log(seg["to"])
    e1 = ease(lt / 0.7)
    e2 = ease((lt - 0.15) / 0.8)
    hf = math.exp(a + (b - a) * e1)
    hc = math.exp(a + (b - a) * e2)
    hc = max(hc, hf / 1.35)
    cam = Cam(FIG_PX / hc)
    draw_world(ctx, cam, t)
    for o in ep["objects"]:
        if o["kind"] in ("mountain",):
            draw_object(ctx, o, cam, t)
    for o in ep["objects"]:
        if o["kind"] not in ("mountain",):
            draw_object(ctx, o, cam, t)
    head = figure(ctx, FIG_X, GROUND_Y, hf * cam.s, t, seg["pose"], seg["expr"])
    n = len(ep["stages"])
    idx = seg["idx"]
    prog = 0 if idx < 0 else (idx + (e1 if seg["kind"] == "stage" else 1)) / n
    prog = clamp(prog)
    draw_ui(ctx, ep, seg["label"], lt if seg["kind"] != "end" else 1, hf, idx, n, prog)
    if seg["kind"] != "end":
        bt = 0.0 if seg["kind"] == "hook" else 0.8
        draw_bubble(ctx, head, seg["bubble"], clamp((lt - bt) / 0.22))
    else:
        draw_end(ctx, ep["end"], lt)

# ---------------------------------------------------------------- ses
def load_music(path, dur):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-t", str(dur + 1), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    m = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()
    n = int(dur * SR)
    if len(m) < n:
        m = np.concatenate([m, np.zeros((n - len(m), 2), np.float32)])
    return m[:n]

def sfx_whoosh(rng):
    n = int(0.55 * SR)
    x = rng.standard_normal(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    X *= np.exp(-((np.log(f + 1) - np.log(1400)) ** 2) / 0.8)
    x = np.fft.irfft(X, n)
    tt = np.linspace(0, 1, n)
    env = np.where(tt < 0.4, (tt / 0.4) ** 2, np.exp(-(tt - 0.4) * 7))
    x = x / (np.abs(x).max() + 1e-9) * env * 0.55
    return np.stack([x, x], 1)

def sfx_pop():
    n = int(0.12 * SR)
    tt = np.arange(n) / SR
    fr = 950 * np.exp(-tt * 18) + 280
    ph = 2 * np.pi * np.cumsum(fr) / SR
    x = np.sin(ph) * np.exp(-tt * 38) * 0.5
    return np.stack([x, x], 1)

def sfx_ding():
    n = int(1.0 * SR)
    tt = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 1318.5 * tt) + 0.6 * np.sin(2 * np.pi * 1760 * tt)) * np.exp(-tt * 4.5) * 0.3
    return np.stack([x, x], 1)

def build_audio(ep, segs, dur, path, root):
    mus = load_music(os.path.join(root, ep["music"]), dur) * 0.42
    fi, fo = int(0.25 * SR), int(1.6 * SR)
    mus[:fi] *= np.linspace(0, 1, fi)[:, None]
    mus[-fo:] *= np.linspace(1, 0, fo)[:, None]
    out = mus.astype(np.float64)
    rng = np.random.default_rng(3)
    def add(clip, t):
        i = int(t * SR)
        j = min(len(out), i + len(clip))
        if i < len(out):
            out[i:j] += clip[: j - i]
    for s in segs:
        if s["kind"] == "stage":
            add(sfx_whoosh(rng), s["t0"])
            add(sfx_pop(), s["t0"] + 0.8)
        elif s["kind"] == "hook":
            add(sfx_pop(), 0.05)
        else:
            add(sfx_ding(), s["t0"] + 0.05)
    out /= max(1.0, np.abs(out).max() / 0.95)
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())

# ---------------------------------------------------------------- ana
def main():
    ep_path, out = sys.argv[1], sys.argv[2]
    preview = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    root = os.path.dirname(os.path.abspath(__file__))
    ep = json.load(open(ep_path, encoding="utf-8"))
    segs, dur = build_timeline(ep)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    if preview:
        os.makedirs(preview, exist_ok=True)
        times = [0.5] + [s["t0"] + s["dur"] - 0.3 for s in segs[1:]] + [segs[3]["t0"] + 0.45]
        for k, t in enumerate(times):
            render_frame(ctx, ep, segs, t)
            surf.write_to_png(os.path.join(preview, f"f{k:02d}_{t:05.2f}.png"))
        print("preview ok", dur)
        return
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    wav = out + ".wav"
    build_audio(ep, segs, dur, wav, root)
    nfr = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(nfr):
        render_frame(ctx, ep, segs, f / FPS)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    p.wait()
    os.remove(wav)
    print("ok", out, f"{dur:.1f}s", nfr, "frames")

if __name__ == "__main__":
    main()
