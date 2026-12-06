#!/usr/bin/env python3
"""16:9 uzun video: tüyleri uzayan kedi Duman (pofuduk tüy topu) + yanında Kömür.
python3 render_fur.py episodes/long003_tuy.json tr out/long003_tr.mp4 [--preview DIR]"""
import math, sys
import cairo
import render_long as L
import render_scale as R
from render_scale import clamp, stroke_fill, text

_fig = L.figure3
_cam = {"s": 1.0}
_Cam = R.Cam

class Cam(_Cam):
    def __init__(self, s):
        s = min(s, L.FPX / 2.1)
        super().__init__(s); _cam["s"] = s
R.Cam = Cam

CAT_H = 0.3   # tüysüz kedinin boyu (m)

def furball(ctx, x, gy, h, t, expr):
    s = _cam["s"]
    cat = CAT_H * s
    f = max(0.0, h - cat)                  # tüy uzunluğu (px)
    hw = 0.75 * cat + 0.62 * f            # yarım genişlik
    hh = h / 2
    cx, cy = x - hw * 0.6, gy - hh
    if h < 2:
        return
    body, dark, light = (0.55, 0.57, 0.63), (0.4, 0.42, 0.48), (0.72, 0.74, 0.8)
    lw = max(1.2, min(6, 0.006 * h))
    # tüy kenarı: çok sayıda küçük yay
    n = 46
    pts = []
    for i in range(n):
        a = i / n * 2 * math.pi
        wob = 1 + 0.05 * math.sin(a * 7 + t * 1.3) + 0.03 * math.sin(a * 13 - t)
        pts.append((cx + math.cos(a) * hw * wob, min(gy, cy + math.sin(a) * hh * wob)))
    ctx.new_path()
    for i, (px, py) in enumerate(pts):
        qx, qy = pts[(i + 1) % n]
        mx, my = (px + qx) / 2, (py + qy) / 2
        ox, oy = mx - cx, my - cy
        ln = math.hypot(ox, oy) or 1
        bx, by = mx + ox / ln * hw * 0.06, my + oy / ln * hh * 0.06
        if i == 0:
            ctx.move_to(px, py)
        ctx.curve_to(bx, by, bx, by, qx, qy)
    ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(lw * 3); ctx.stroke_preserve()
    g = cairo.RadialGradient(cx - hw * 0.2, cy - hh * 0.3, hh * 0.1, cx, cy, max(hw, hh))
    g.add_color_stop_rgb(0, *light); g.add_color_stop_rgb(1, *body)
    ctx.set_source(g); ctx.fill()
    # tüy telleri
    if h > 25:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(max(1, h * 0.004))
        for i in range(28):
            a = i / 28 * 2 * math.pi + 0.1
            r0, r1 = 0.55, 0.9
            ctx.move_to(cx + math.cos(a) * hw * r0, cy + math.sin(a) * hh * r0)
            ctx.line_to(cx + math.cos(a + 0.06) * hw * r1, cy + math.sin(a + 0.06) * hh * r1)
            ctx.set_source_rgba(*dark, 0.55); ctx.stroke()
    # kulaklar (topun üstünde)
    ex_s = min(hh, hw) * 0.4
    for d in (-1, 1):
        bx = cx + d * hw * 0.36 + hw * 0.1
        by = cy - hh * 0.8
        ctx.move_to(bx - d * ex_s * 0.35, by + ex_s * 0.15); ctx.line_to(bx + d * ex_s * 0.05, by - ex_s * 0.55); ctx.line_to(bx + d * ex_s * 0.4, by + ex_s * 0.12)
        ctx.close_path(); stroke_fill(ctx, body, lw, (1, 1, 1))
        ctx.move_to(bx - d * ex_s * 0.2, by + ex_s * 0.05); ctx.line_to(bx + d * ex_s * 0.05, by - ex_s * 0.35); ctx.line_to(bx + d * ex_s * 0.25, by + ex_s * 0.04)
        ctx.close_path(); ctx.set_source_rgb(0.95, 0.6, 0.65); ctx.fill()
    # yüz (topun ön-sağ tarafında)
    fx, fy, fs = cx + hw * 0.12, cy + hh * 0.08, min(hw, hh) * 0.36
    if fs > 6:
        blink = (t % 3.3) < 0.12
        big = 1.25 if expr in ("surprised", "scared") else 1.0
        for d in (-1, 1):
            ex, ey = fx + d * fs * 0.42, fy - fs * 0.12
            if blink:
                ctx.move_to(ex - fs * 0.18, ey); ctx.line_to(ex + fs * 0.18, ey)
                ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.set_line_width(max(1, fs * 0.05)); ctx.stroke(); continue
            ctx.save(); ctx.translate(ex, ey); ctx.scale(fs * 0.24 * big, fs * 0.28 * big); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.75, 0.92, 0.3); ctx.fill()
            ctx.save(); ctx.translate(ex + fs * 0.04, ey); ctx.scale(fs * 0.08 * big, fs * 0.23 * big); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.fill()
            ctx.arc(ex + fs * 0.1, ey - fs * 0.12, fs * 0.05, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.move_to(fx - fs * 0.11, fy + fs * 0.22); ctx.line_to(fx + fs * 0.11, fy + fs * 0.22); ctx.line_to(fx, fy + fs * 0.34); ctx.close_path()
        ctx.set_source_rgb(0.95, 0.55, 0.62); ctx.fill()
        ctx.set_source_rgb(0.15, 0.15, 0.17); ctx.set_line_width(max(1, fs * 0.04))
        for d in (-1, 1):
            ctx.move_to(fx, fy + fs * 0.34)
            ctx.curve_to(fx + d * fs * 0.04, fy + fs * 0.46, fx + d * fs * 0.2, fy + fs * 0.46, fx + d * fs * 0.24, fy + fs * 0.38); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(max(1, fs * 0.025))
        for d in (-1, 1):
            for k in (-1, 0, 1):
                ctx.move_to(fx + d * fs * 0.3, fy + fs * 0.3); ctx.line_to(fx + d * fs * 1.0, fy + fs * 0.26 + k * fs * 0.14); ctx.stroke()

def hero(ctx, x, gy, h, t, pose="idle", expr="happy"):
    s = _cam["s"]
    hm = h / s                                   # metre
    kx = x + max(0.55, 0.32 * hm + 0.35) * s     # Kömür kedinin önünde
    kpx = 1.75 * s
    furball(ctx, x, gy, h, t, expr)
    if kpx >= 3:
        _fig(ctx, kx, gy, kpx, t, pose, L.KEXPR.get("e", "happy"))
        if kpx < 36 and kx < L.W - 40:
            y = max(330, gy - kpx)
            ctx.move_to(kx, y - 80); ctx.line_to(kx, y - 14); ctx.set_source_rgb(1, 0.84, 0.1); ctx.set_line_width(6); ctx.stroke()
            ctx.move_to(kx - 14, y - 30); ctx.line_to(kx + 14, y - 30); ctx.line_to(kx, y - 8); ctx.close_path(); ctx.fill()
            text(ctx, L.KEXPR.get("me", "BEN"), kx, y - 96, 40, fill=(1, 0.84, 0.1), sw=8)

L.KEXPR = {}
_orig_rf = L.render_frame
def render_frame(ctx, ep, lang, segs, objs, t):
    seg, lt = L.state_at(segs, t)
    L.KEXPR["e"] = seg.get("kexpr", seg["expr"])
    L.KEXPR["me"] = "BEN" if lang == "tr" else "ME"
    _orig_rf(ctx, ep, lang, segs, objs, t)
L.render_frame = render_frame
L.figure3 = hero

_orig_build = L.build
def build(ep, lang, cache):
    segs, t = _orig_build(ep, lang, cache)
    k = 0
    for sg in segs:
        if sg["kind"] == "stage":
            sg["kexpr"] = ep["stages"][sg["idx"]].get("kexpr", sg["expr"])
        elif sg["kind"] == "hook":
            sg["kexpr"] = ep["hook"].get("kexpr", sg["expr"])
    return segs, t
L.build = build

_orig_load = L.json.load
def _load(f, **kw):
    ep = _orig_load(f, **kw)
    ep["vfmt"] = lambda v, lang: "0 cm" if v - CAT_H < 0.004 else L.fmt_len(v - CAT_H, lang)
    return ep
L.json.load = _load

if __name__ == "__main__":
    L.main()
