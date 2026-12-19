#!/usr/bin/env python3
"""Uzun (16:9) 'Her saniye X artsaydı' videosu — siyah çöp adam, sesli anlatım, zaman sayacı, geri sayım.
Kullanım: python3 render_long.py episodes/long001_boy.json tr out/long001_tr.mp4 [--preview DIR]
"""
import json, math, os, random, subprocess, sys, wave
import numpy as np
import cairo
import render_scale as R
from render_scale import clamp, ease, back_out, text, rrect, stroke_fill, wrap
from render_v2 import limb, shoe, RED, RED_D, JEAN, JEAN_L
import voices

W, H, FPS = 1920, 1080, 30
GY = 930
FX_ = 560
FPX = 600
SR = 44100
R.W, R.H, R.GROUND_Y, R.FIG_X, R.FIG_PX = W, H, GY, FX_, FPX
random.seed(11)
R.STARS = [(random.random() * W, random.random() * GY, random.random() * 2.4 + 0.7, random.random() * 6) for _ in range(320)]

def _label_obj(ctx, s, cx, top_y, alpha=1.0):
    if s:
        text(ctx, s, clamp(cx, 200, W - 200), clamp(top_y - 16, 360, GY - 10), 30, alpha=alpha)
R.label_obj = _label_obj

# ------------------------------------------------------------ siyah çöp adam
def eyes(ctx, x, cy, r, t, expr, look=0.07):
    if expr == "sleep":
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(0.08 * r)
        for side in (-1, 1):
            ctx.arc(x + side * 0.37 * r, cy - 0.02 * r, 0.16 * r, 0.15 * math.pi, 0.85 * math.pi); ctx.stroke()
        return
    blink = (t % 3.6) < 0.11 and expr not in ("laugh",)
    big = {"surprised": 1.22, "scared": 1.3}.get(expr, 1.0)
    ew, eh = 0.25 * r * big, 0.33 * r * big
    pr = {"surprised": 0.1, "scared": 0.07}.get(expr, 0.13) * r
    for side in (-1, 1):
        ex, ey = x + side * 0.37 * r + look * r, cy - 0.06 * r
        if expr == "laugh":
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(0.1 * r)
            ctx.arc(ex, ey + 0.08 * r, 0.17 * r, math.pi * 1.1, math.pi * 1.9); ctx.stroke()
            continue
        hh = eh * (0.1 if blink else 1)
        ctx.save(); ctx.translate(ex, ey); ctx.scale(ew, hh); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
        if blink:
            continue
        py = -0.08 * r if expr == "curious" else 0.02 * r
        ctx.arc(ex + look * 0.6 * r, ey + py, pr, 0, 2 * math.pi); ctx.set_source_rgb(0, 0, 0); ctx.fill()
        ctx.arc(ex + look * 0.6 * r + pr * 0.4, ey + py - pr * 0.4, pr * 0.32, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        # göz kapakları (duygu)
        ctx.set_source_rgb(0.05, 0.05, 0.06)
        inner = -side  # merkeze doğru yön
        def lid(y_in, y_out):
            ctx.move_to(ex + inner * ew * 1.3, ey + y_in); ctx.line_to(ex - inner * ew * 1.3, ey + y_out)
            ctx.line_to(ex - inner * ew * 1.3, ey - eh * 1.5); ctx.line_to(ex + inner * ew * 1.3, ey - eh * 1.5)
            ctx.close_path(); ctx.fill()
        if expr == "angry":
            lid(-eh * 0.05, -eh * 0.95)
        elif expr == "worried":
            lid(-eh * 1.05, -eh * 0.25)
        elif expr == "cold":
            lid(-eh * 0.15, -eh * 0.15)
        elif expr == "curious" and side < 0:
            lid(-eh * 0.05, -eh * 0.05)
        if expr == "happy":
            ctx.save(); ctx.translate(ex, ey + eh * 1.0); ctx.scale(ew * 1.4, eh * 0.62)
            ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()

def mouth(ctx, x, cy, r, t, expr):
    mx, my = x + 0.06 * r, cy + 0.45 * r
    if expr == "laugh":
        ctx.new_path(); ctx.move_to(mx - 0.32 * r, my - 0.05 * r)
        ctx.curve_to(mx - 0.3 * r, my + 0.42 * r, mx + 0.3 * r, my + 0.42 * r, mx + 0.32 * r, my - 0.05 * r)
        ctx.close_path()
        ctx.set_source_rgb(0.55, 0.05, 0.1); ctx.fill_preserve()
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(0.035 * r); ctx.stroke()
        ctx.rectangle(mx - 0.26 * r, my - 0.04 * r, 0.52 * r, 0.08 * r); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.save(); ctx.translate(mx, my + 0.22 * r); ctx.scale(0.15 * r, 0.07 * r); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(0.95, 0.45, 0.5); ctx.fill()
    elif expr == "angry":
        w_, h_ = 0.5 * r, 0.17 * r
        rrect(ctx, mx - w_ / 2, my - h_ / 2 + 0.05 * r, w_, h_, 0.05 * r)
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
        ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(0.025 * r); ctx.stroke()
        for i in range(1, 5):
            xx = mx - w_ / 2 + w_ * i / 5
            ctx.move_to(xx, my - h_ / 2 + 0.05 * r); ctx.line_to(xx, my + h_ / 2 + 0.05 * r); ctx.stroke()
        ctx.move_to(mx - w_ / 2, my + 0.05 * r); ctx.line_to(mx + w_ / 2, my + 0.05 * r); ctx.stroke()

def figure3(ctx, x, gy, h, t, pose="idle", expr="neutral"):
    if h < 3:
        return None
    if expr in ("scared", "cold"):
        x += math.sin(t * 47) * 0.004 * h
    ol = max(1.0, 0.0065 * h)
    r = 0.125 * h
    cy = gy - h + r
    neck = cy + r * 0.95
    sh = neck + 0.03 * h
    hip = gy - 0.43 * h
    ankle = gy - 0.05 * h
    jw = 0.078 * h
    for d in (-1, 1):
        limb(ctx, [(x + d * 0.035 * h, hip), (x + d * 0.115 * h, ankle)], jw, JEAN, ol)
        ctx.set_source_rgb(*JEAN_L); ctx.set_line_width(max(1, 0.006 * h))
        ctx.move_to(x + d * 0.045 * h, hip + 0.03 * h); ctx.line_to(x + d * 0.118 * h, ankle - 0.01 * h); ctx.stroke()
    for d in (-1, 1):
        shoe(ctx, x + d * 0.115 * h, gy, h, d, ol)
    tw_top, tw_bot = 0.085 * h, 0.08 * h
    ctx.new_path()
    ctx.move_to(x - tw_top, sh + 0.02 * h)
    ctx.curve_to(x - tw_top, sh - 0.01 * h, x - tw_top * 0.6, sh - 0.015 * h, x, sh - 0.015 * h)
    ctx.curve_to(x + tw_top * 0.6, sh - 0.015 * h, x + tw_top, sh - 0.01 * h, x + tw_top, sh + 0.02 * h)
    ctx.line_to(x + tw_bot, hip + 0.035 * h); ctx.line_to(x - tw_bot, hip + 0.035 * h); ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(ol * 4.2); ctx.stroke_preserve()
    stroke_fill(ctx, RED, ol * 2)
    rrect(ctx, x - tw_bot + ol, hip + 0.008 * h, 2 * tw_bot - 2 * ol, 0.026 * h, 0.006 * h)
    ctx.set_source_rgb(*RED_D); ctx.fill()
    sway = math.sin(t * 2.2) * 0.012 * h
    L, Rr = (x - 0.07 * h, sh + 0.02 * h), (x + 0.07 * h, sh + 0.02 * h)
    if pose == "arms_up":
        bob = math.sin(t * 6) * 0.02 * h
        arms = [[L, (x - 0.16 * h, sh - 0.06 * h), (x - 0.22 * h, sh - 0.19 * h + bob)],
                [Rr, (x + 0.16 * h, sh - 0.06 * h), (x + 0.22 * h, sh - 0.19 * h - bob)]]
    elif pose == "wave":
        a = -1.3 + math.sin(t * 9) * 0.35
        ex, ey = x + 0.18 * h, sh - 0.01 * h
        arms = [[L, (x - 0.13 * h, sh + 0.13 * h), (x - 0.15 * h, sh + 0.25 * h + sway)],
                [Rr, (ex, ey), (ex + math.cos(a) * 0.14 * h, ey + math.sin(a) * 0.14 * h)]]
    elif pose == "hands_head":
        arms = [[L, (x - 0.21 * h, sh + 0.01 * h), (x - r * 1.02, cy + 0.25 * r)],
                [Rr, (x + 0.21 * h, sh + 0.01 * h), (x + r * 1.02, cy + 0.25 * r)]]
    elif pose == "point":
        arms = [[L, (x - 0.13 * h, sh + 0.13 * h), (x - 0.15 * h, sh + 0.25 * h + sway)],
                [Rr, (x + 0.17 * h, sh + 0.06 * h), (x + 0.31 * h, sh + 0.0 * h)]]
    elif pose == "clap":       # alkış: eller göğüs önünde birleşip ayrılır
        g = 0.012 * h + abs(math.sin(t * 7)) * 0.09 * h
        arms = [[L, (x - 0.17 * h, sh + 0.12 * h), (x - g, sh + 0.06 * h)],
                [Rr, (x + 0.17 * h, sh + 0.12 * h), (x + g, sh + 0.06 * h)]]
    else:
        arms = [[L, (x - 0.13 * h, sh + 0.13 * h), (x - 0.15 * h, sh + 0.25 * h + sway)],
                [Rr, (x + 0.13 * h, sh + 0.13 * h), (x + 0.15 * h, sh + 0.25 * h - sway)]]
    for a in arms:
        limb(ctx, a, 0.052 * h, RED, ol)
        (x1, y1), (x2, y2) = a[-2], a[-1]
        ln = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        ctx.move_to(x2 - ux * 0.035 * h, y2 - uy * 0.035 * h); ctx.line_to(x2 - ux * 0.012 * h, y2 - uy * 0.012 * h)
        ctx.set_source_rgb(*RED_D); ctx.set_line_width(0.052 * h); ctx.stroke()
        ctx.arc(x2 + ux * 0.012 * h, y2 + uy * 0.012 * h, 0.03 * h, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(ol * 3.4); ctx.stroke_preserve()
        ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.fill()
    ctx.arc(x, neck + 0.004 * h, 0.04 * h, 0, math.pi); ctx.set_source_rgb(*RED_D); ctx.fill()
    # kafa: siyah, beyaz hale
    ctx.arc(x, cy, r + ol * 1.8, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.arc(x, cy, r, 0, 2 * math.pi); ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.fill()
    if h > 20:
        eyes(ctx, x, cy, r, t, expr)
        mouth(ctx, x, cy, r, t, expr)
    return (x, cy, r)

# ------------------------------------------------------------ yeni nesneler
def draw_extra(ctx, o, cam, t):
    k, s = o["kind"], cam.s
    if k == "meteors":
        ymid = cam.Y(o["alt"])
        spread = 14000 * s
        if spread < 25 or ymid < -spread or ymid > GY + spread:
            return
        for i in range(9):
            rnd = random.Random(i * 97)
            period = 1.4 + rnd.random() * 1.2
            ph = ((t + rnd.random() * period) % period) / period
            x0 = FX_ - 300 + rnd.random() * 900
            y0 = ymid + (rnd.random() - 0.5) * 2 * spread
            dx, dy = -260 * ph, 170 * ph
            L = 120
            g = cairo.LinearGradient(x0 + dx, y0 + dy, x0 + dx + L, y0 + dy - L * 0.65)
            a = math.sin(ph * math.pi)
            g.add_color_stop_rgba(0, 1, 1, 0.9, a); g.add_color_stop_rgba(0.3, 1, 0.6, 0.2, 0.8 * a); g.add_color_stop_rgba(1, 1, 0.3, 0.1, 0)
            ctx.set_source(g); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(x0 + dx, y0 + dy); ctx.line_to(x0 + dx + L, y0 + dy - L * 0.65); ctx.stroke()
            ctx.arc(x0 + dx, y0 + dy, 5, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.85, a); ctx.fill()
        return
    if k == "line":
        y = cam.Y(o["alt"])
        if -10 < y < GY:
            ctx.save(); ctx.set_dash([26, 16]); ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.75)
            ctx.move_to(0, y); ctx.line_to(W, y); ctx.stroke(); ctx.restore()
            text(ctx, o["label"], W - 40, y - 14 if y > 360 else y + 44, 30, align="right")
        return
    x0, wpx, hpx = cam.X(o["x"]), o["w"] * s, o["h"] * s
    if hpx < 1 or x0 - wpx > W or x0 + wpx < -50 or hpx > 1.25 * H:
        return
    lw = clamp(min(wpx, hpx) * 0.03, 1.2, 5)
    if k == "giraffe":
        u = hpx / 5.2
        cx = x0
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        col = (0.97, 0.78, 0.33)
        for lx in (-0.9, -0.55, 0.55, 0.9):
            limb(ctx, [(cx + lx * u, GY - 2.4 * u), (cx + lx * u * 1.05, GY)], 0.16 * u, col, lw * 0.5)
        ctx.save(); ctx.translate(cx, GY - 2.75 * u); ctx.scale(1.25 * u, 0.55 * u); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        stroke_fill(ctx, col, lw)
        limb(ctx, [(cx + 0.9 * u, GY - 2.9 * u), (cx + 1.35 * u, GY - 4.75 * u)], 0.32 * u, col, lw * 0.5)
        ctx.save(); ctx.translate(cx + 1.55 * u, GY - 4.85 * u); ctx.rotate(0.35); ctx.scale(0.45 * u, 0.2 * u)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); stroke_fill(ctx, col, lw)
        for dx_ in (-0.05, 0.12):
            ctx.move_to(cx + (1.4 + dx_) * u, GY - 5.0 * u); ctx.line_to(cx + (1.38 + dx_) * u, GY - 5.25 * u)
            ctx.set_source_rgb(0.4, 0.25, 0.1); ctx.set_line_width(0.06 * u); ctx.stroke()
        ctx.arc(cx + 1.62 * u, GY - 4.92 * u, 0.05 * u, 0, 2 * math.pi); ctx.set_source_rgb(0, 0, 0); ctx.fill()
        rnd = random.Random(5)
        for _ in range(9):
            ctx.arc(cx + (rnd.random() - 0.5) * 2 * u, GY - 2.75 * u + (rnd.random() - 0.5) * 0.7 * u, 0.13 * u, 0, 2 * math.pi)
            ctx.set_source_rgb(0.65, 0.4, 0.15); ctx.fill()
        if 70 < hpx < 1000 and o.get("label") and x0 > FX_ + 190:
            _label_obj(ctx, o["label"], cx + 0.5 * u, GY - hpx - 10)
    elif k == "eiffel":
        cx = x0
        col = (0.5, 0.38, 0.28)
        pts = [(-0.5, 0), (-0.3, 0.17), (-0.13, 0.36), (-0.04, 0.75), (-0.012, 0.95), (0, 1.0),
               (0.012, 0.95), (0.04, 0.75), (0.13, 0.36), (0.3, 0.17), (0.5, 0)]
        ctx.move_to(cx + pts[0][0] * wpx, GY)
        for px, py in pts[1:]:
            ctx.line_to(cx + px * wpx, GY - py * hpx)
        ctx.close_path(); stroke_fill(ctx, col, lw)
        ctx.save(); ctx.translate(cx, GY); ctx.scale(0.27 * wpx, 0.11 * hpx); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*R.sky_color(0)); ctx.fill()
        for py, hw in ((0.17, 0.33), (0.36, 0.15), (0.75, 0.05)):
            ctx.rectangle(cx - hw * wpx, GY - py * hpx - 0.012 * hpx, 2 * hw * wpx, 0.024 * hpx); stroke_fill(ctx, (0.42, 0.3, 0.22), lw * 0.6)
        if 70 < hpx < 1000 and cx > FX_ + 190:
            _label_obj(ctx, o["label"], cx, GY - hpx)
    elif k == "statue":
        cx = x0
        ctx.rectangle(cx - wpx / 2, GY - 0.5 * hpx, wpx, 0.5 * hpx); stroke_fill(ctx, (0.62, 0.58, 0.52), lw)
        ctx.rectangle(cx - wpx * 0.35, GY - 0.55 * hpx, wpx * 0.7, 0.05 * hpx); stroke_fill(ctx, (0.7, 0.66, 0.6), lw)
        g = (0.42, 0.72, 0.62)
        ctx.move_to(cx - wpx * 0.22, GY - 0.55 * hpx); ctx.line_to(cx - wpx * 0.12, GY - 0.85 * hpx)
        ctx.line_to(cx + wpx * 0.12, GY - 0.85 * hpx); ctx.line_to(cx + wpx * 0.22, GY - 0.55 * hpx); ctx.close_path()
        stroke_fill(ctx, g, lw)
        ctx.arc(cx, GY - 0.885 * hpx, 0.045 * hpx, 0, 2 * math.pi); stroke_fill(ctx, g, lw)
        limb(ctx, [(cx + wpx * 0.1, GY - 0.83 * hpx), (cx + wpx * 0.2, GY - 0.97 * hpx)], 0.025 * hpx, g, lw * 0.4)
        ctx.arc(cx + wpx * 0.2, GY - 0.99 * hpx, 0.022 * hpx, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.8, 0.15); ctx.fill()
        if 70 < hpx < 1000 and cx > FX_ + 190:
            _label_obj(ctx, o["label"], cx, GY - hpx)

EXTRA = {"meteors", "line", "giraffe", "eiffel", "statue"}

# ------------------------------------------------------------ zaman
def fmt_elapsed(sec, lang):
    sec = int(round(sec))
    d, rem = divmod(sec, 86400)
    hh, rem = divmod(rem, 3600)
    mm, ss = divmod(rem, 60)
    if d >= 365 and hh == 0:
        return "1 YIL" if lang == "tr" else "1 YEAR"
    if d == 0:
        return f"{hh:02d}:{mm:02d}:{ss:02d}"
    return (f"{d} GÜN {hh:02d}:{mm:02d}" if lang == "tr" else f"DAY {d} · {hh:02d}:{mm:02d}")

def fmt_len(m, lang):
    if lang == "tr":
        return R.fmt_len(m)
    if m < 1000:
        return f"{m:,.2f} m"
    km = m / 1000
    return f"{km:,.2f} km" if km < 100 else f"{km:,.1f} km"

# ------------------------------------------------------------ zaman çizelgesi
LEAD = 0.4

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
    base, rate = ep["base_value"], ep["rate_per_second"]
    segs = []
    hk = ep["hook"]
    v = vo("hook", hk["say"][lang])
    segs.append(dict(kind="hook", frm=base, to=base, s0=0, s1=0, label=hk["label"][lang], say=hk["say"][lang],
                     pose=hk["pose"], expr=hk["expr"], idx=-1, vstart=0.3, voice=v, dur=len(v) / SR + 0.9))
    prev, prev_s = base, 0
    for i, st in enumerate(ep["stages"]):
        val = base + rate * st["seconds"]
        if st.get("countdown"):
            v = vo(f"cd{i}", st["cd"][lang])
            segs.append(dict(kind="countdown", frm=prev, to=prev, s0=prev_s, s1=prev_s, label=segs[-1]["label"], say="",
                             pose="hands_head", expr="surprised", idx=i - 1, vstart=0.2, voice=v, dur=len(v) / SR + 0.5))
        v = vo(f"st{i}", st["say"][lang])
        segs.append(dict(kind="stage", frm=prev, to=val, s0=prev_s, s1=st["seconds"], label=st["label"][lang],
                         say=st["say"][lang], pose=st["pose"], expr=st["expr"], idx=i, vstart=LEAD, voice=v,
                         dur=max(3.2, len(v) / SR + LEAD + 0.7)))
        prev, prev_s = val, st["seconds"]
    e = ep["end"]
    v = vo("end", e["say"][lang])
    segs.append(dict(kind="end", frm=prev, to=prev, s0=prev_s, s1=prev_s, label=segs[-1]["label"], say=e["say"][lang],
                     pose="wave", expr="laugh", idx=len(ep["stages"]) - 1, vstart=0.6, voice=v, dur=len(v) / SR + 1.6))
    t = 0
    for s in segs:
        s["t0"] = t; s["vdur"] = len(s["voice"]) / SR
        t += s["dur"]
    return segs, t

def state_at(segs, t):
    for s in segs:
        if t < s["t0"] + s["dur"]:
            return s, t - s["t0"]
    return segs[-1], segs[-1]["dur"]

# ------------------------------------------------------------ altyazı
def chunks(say, vdur, maxc=30):
    words = say.split()
    out, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > maxc:
            out.append(" ".join(cur)); cur = []
        cur.append(w)
        if w[-1] in ".!?:":
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    tot = sum(len(c) + 4 for c in out)
    res, t = [], 0
    for c in out:
        d = vdur * (len(c) + 4) / tot
        res.append((t, t + d, c)); t += d
    return res

def draw_caption(ctx, seg, lt):
    vt = lt - seg["vstart"]
    if not seg["say"] or vt < 0 or vt > seg["vdur"] + 0.3:
        return
    for a, b, c in chunks(seg["say"], seg["vdur"]):
        if a <= vt < b or (vt >= seg["vdur"] and b >= seg["vdur"] - 1e-6):
            sc = back_out(clamp((vt - a) / 0.12)) if vt < seg["vdur"] else 1
            ctx.save(); ctx.translate(W / 2, 1036); ctx.scale(sc, sc)
            fs = 60
            ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(fs)
            words = c.split(); sp = ctx.text_extents(" ").x_advance
            ws = [ctx.text_extents(w).x_advance for w in words]
            x = -(sum(ws) + sp * (len(words) - 1)) / 2
            hi = min(len(words) - 1, int(clamp((vt - a) / max(0.01, b - a)) * len(words)))
            for k, (w, wd) in enumerate(zip(words, ws)):
                text(ctx, w, x, 0, fs, fill=(1.0, 0.86, 0.1) if k == hi else (1, 1, 1), sw=12, align="left")
                x += wd + sp
            ctx.restore()
            return

# ------------------------------------------------------------ arayüz
def panel(ctx, x, y, w, h):
    rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
    rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(3); ctx.stroke()

def draw_ui(ctx, ep, lang, seg, lt, hf, el, prog):
    text(ctx, ep["title"][lang], W / 2, 70, 50, sw=9)
    x0, x1, y = 460, 1460, 104
    rrect(ctx, x0, y - 6, x1 - x0, 12, 6); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
    rrect(ctx, x0, y - 6, max(12, (x1 - x0) * prog), 12, 6); ctx.set_source_rgb(1.0, 0.82, 0.1); ctx.fill()
    # zaman sayacı
    panel(ctx, 36, 140, 470, 160)
    cx, cy, cr = 116, 220, 52
    ctx.arc(cx, cy, cr, 0, 2 * math.pi); stroke_fill(ctx, (1, 1, 1), 6)
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(cx + math.cos(a) * cr * 0.78, cy + math.sin(a) * cr * 0.78); ctx.line_to(cx + math.cos(a) * cr * 0.9, cy + math.sin(a) * cr * 0.9)
        ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(3); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for frac, ln, lw_, col in ((el / 43200, 0.5, 7, (0, 0, 0)), (el / 3600, 0.75, 5, (0, 0, 0)), (el / 60, 0.85, 3, (0.85, 0.1, 0.1))):
        a = frac * 2 * math.pi - math.pi / 2
        ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a) * cr * ln, cy + math.sin(a) * cr * ln)
        ctx.set_source_rgb(*col); ctx.set_line_width(lw_); ctx.stroke()
    text(ctx, "GEÇEN SÜRE" if lang == "tr" else "TIME PASSED", 190, 198, 28, fill=(1.0, 0.84, 0.1), sw=5, align="left")
    text(ctx, fmt_elapsed(el, lang), 190, 262, 52, sw=8, align="left")
    # aşama + boy
    panel(ctx, W - 520, 140, 484, 175)
    sc = back_out(clamp(lt / 0.3)) if seg["kind"] == "stage" else 1
    ctx.save(); ctx.translate(W - 278, 212); ctx.scale(sc, sc)
    text(ctx, seg["label"], 0, 0, 62, fill=(1.0, 0.84, 0.1), sw=10)
    ctx.restore()
    vl = ep.get("vlabel", {"tr": "BOYUM: ", "en": "HEIGHT: "})[lang]
    vv = ep["vfmt"](hf, lang) if "vfmt" in ep else fmt_len(hf, lang)
    text(ctx, vl + vv, W - 278, 285, 50 if len(vl + vv) < 16 else 50 * 16 / len(vl + vv), sw=8)

def draw_countdown(ctx, seg, lt):
    vt = lt - seg["vstart"]
    if vt < 0:
        return
    n = 3 - min(2, int(vt / (seg["vdur"] / 3)))
    p = (vt % (seg["vdur"] / 3)) / (seg["vdur"] / 3)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    sc = 1.6 - 0.6 * back_out(clamp(p / 0.4))
    ctx.save(); ctx.translate(W / 2 + 200, H / 2 + 110); ctx.scale(sc, sc)
    text(ctx, str(n), 0, 0, 300, fill=(1.0, 0.84, 0.1), sw=30, alpha=clamp(1.3 - p))
    ctx.restore()

def draw_end(ctx, e, lang, lt):
    a = clamp(lt / 0.5)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.55 * a); ctx.fill()
    text(ctx, e["big"][lang], W / 2 + 230, 430, 96, fill=(1.0, 0.84, 0.1), sw=14, alpha=a)
    text(ctx, e["sub"][lang], W / 2 + 230, 520, 54, sw=9, alpha=a)
    a3 = clamp((lt - 1.2) / 0.4)
    if a3 > 0:
        pulse = 1 + 0.05 * math.sin(lt * 7)
        ctx.save(); ctx.translate(W / 2 + 230, 680); ctx.scale(pulse, pulse)
        rrect(ctx, -250, -70, 500, 120, 60); ctx.set_source_rgba(0.9, 0.08, 0.1, a3); ctx.fill()
        text(ctx, e["cta"][lang], 0, 15, 62, stroke=None, alpha=a3)
        ctx.restore()

# ------------------------------------------------------------ kare
def render_frame(ctx, ep, lang, segs, objs, t):
    seg, lt = state_at(segs, t)
    a, b = math.log(seg["frm"]), math.log(seg["to"])
    e1 = ease(lt / 0.8)
    e2 = ease((lt - 0.15) / 0.9)
    hf = math.exp(a + (b - a) * e1)
    hc = max(math.exp(a + (b - a) * e2), hf / 1.3)
    cam = R.Cam(FPX / hc)
    if seg["kind"] == "stage":
        s0 = max(seg["s0"], 0.5)
        el = math.exp(math.log(s0) + (math.log(seg["s1"]) - math.log(s0)) * ease(lt / 1.0)) if seg["s0"] > 0 else seg["s1"] * ease(lt / 1.0)
    else:
        el = seg["s1"]
    st = seg["kind"] == "stage"
    punch = 1 + 0.045 * (1 - clamp(lt / 0.35)) if st else 1
    shake = math.sin(lt * 90) * 8 * (1 - clamp(lt / 0.4)) if st else 0
    ctx.save()
    ctx.translate(W / 2 + shake, H / 2); ctx.scale(punch, punch); ctx.translate(-W / 2, -H / 2)
    R.draw_world(ctx, cam, t)
    for o in objs:
        if o["kind"] == "mountain":
            R.draw_object(ctx, o, cam, t)
    for o in objs:
        if o["kind"] == "mountain":
            continue
        if o["kind"] in EXTRA:
            draw_extra(ctx, o, cam, t)
        elif o["kind"] == "iss":
            R.draw_object(ctx, dict(o, label=""), cam, t)
            wpx = max(o["w"] * cam.s, o.get("minpx", 40))
            cx, cy = cam.X(o["x"]), cam.Y(o["alt"])
            if 0 < cx < W and 0 < cy < GY:
                text(ctx, o["label"], cx, cy + 0.3 * wpx + 34, 28)
        else:
            R.draw_object(ctx, o, cam, t)
    figure3(ctx, FX_, GY, hf * cam.s, t, seg["pose"], seg["expr"])
    ctx.restore()
    n = len(ep["stages"])
    idx = seg["idx"]
    prog = clamp(0 if idx < 0 else (idx + (e1 if st else 1)) / n)
    draw_ui(ctx, ep, lang, seg, lt, hf, el, prog)
    if seg["kind"] == "countdown":
        draw_countdown(ctx, seg, lt)
    elif seg["kind"] == "end":
        draw_end(ctx, ep["end"], lang, lt)
        draw_caption(ctx, seg, lt)
    else:
        draw_caption(ctx, seg, lt)
    if st and lt < 0.15:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - lt / 0.15)); ctx.fill()

# ------------------------------------------------------------ ses
def load_playlist(paths, dur, root):
    parts = []
    for p in paths:
        parts.append(R.load_music(os.path.join(root, p), 400)[:, :])
    xf = int(2.5 * SR)
    out = np.zeros((0, 2), np.float32)
    i = 0
    while len(out) < dur * SR + SR:
        m = parts[i % len(parts)]
        nz = np.where(np.abs(m).max(1) > 1e-4)[0]
        m = m[: nz[-1] + 1] if len(nz) else m
        if len(out) == 0:
            out = m.copy()
        else:
            fade = np.linspace(0, 1, xf)[:, None]
            out[-xf:] = out[-xf:] * (1 - fade) + m[:xf] * fade
            out = np.concatenate([out, m[xf:]])
        i += 1
    return out[: int(dur * SR)]

def drumroll(d):
    n = int(d * SR)
    x = np.zeros(n)
    rng = np.random.default_rng(1)
    t = 0.0
    while t < d:
        i = int(t * SR)
        L = int(0.05 * SR)
        hit = rng.standard_normal(L) * np.exp(-np.arange(L) / (0.012 * SR)) * (0.25 + 0.35 * t / d)
        x[i:i + L] += hit[: max(0, min(L, n - i))]
        t += max(0.035, 0.16 - 0.12 * t / d)
    return np.stack([x, x], 1)

def boom():
    n = int(1.2 * SR); tt = np.arange(n) / SR
    x = np.sin(2 * np.pi * (55 + 40 * np.exp(-tt * 8)) * tt) * np.exp(-tt * 3.5) * 0.9
    return np.stack([x, x], 1)

def build_audio(ep, segs, dur, path, root):
    mus = load_playlist(ep["music"], dur, root).astype(np.float64)
    fo = int(3 * SR)
    mus[-fo:] *= np.linspace(1, 0, fo)[:, None]
    vo = np.zeros(len(mus)); sfx = np.zeros_like(mus)
    rng = np.random.default_rng(3)
    def add(buf, clip, t):
        i = int(t * SR); j = min(len(buf), i + len(clip))
        if 0 <= i < len(buf):
            buf[i:j] += clip[: j - i]
    for s in segs:
        add(vo, s["voice"], s["t0"] + s["vstart"])
        if s["kind"] == "stage":
            add(sfx, R.sfx_whoosh(rng) * 0.7, s["t0"])
            add(sfx, R.sfx_pop() * 0.5, s["t0"] + 0.3)
        elif s["kind"] == "countdown":
            add(sfx, drumroll(s["dur"]) * 0.8, s["t0"])
        elif s["kind"] == "end":
            add(sfx, R.sfx_ding(), s["t0"] + 0.1)
    for a_, b_ in zip(segs, segs[1:]):
        if a_["kind"] == "countdown":
            add(sfx, boom(), b_["t0"])
    env = np.convolve(np.abs(vo), np.ones(int(0.3 * SR)) / int(0.3 * SR), mode="same")
    duck = 1 - 0.7 * np.clip(env / 0.035, 0, 1)
    out = mus * (0.33 * duck)[:, None] + sfx + vo[:, None] * 0.95
    out /= max(1.0, np.abs(out).max() / 0.97)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

# ------------------------------------------------------------ ana
def main():
    ep_path, lang, out = sys.argv[1], sys.argv[2], sys.argv[3]
    preview = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    root = os.path.dirname(os.path.abspath(__file__))
    ep = json.load(open(ep_path, encoding="utf-8"))
    objs = []
    for o in ep["objects"]:
        if o.get("lang") and o["lang"] != lang:
            continue
        o = dict(o)
        if isinstance(o.get("label"), dict):
            o["label"] = o["label"].get(lang, "")
        objs.append(o)
    segs, dur = build(ep, lang, os.path.join(root, "cache", ep["id"]))
    chap = []
    for s in segs:
        if s["kind"] in ("hook", "stage"):
            m, sec = divmod(int(s["t0"]), 60)
            chap.append(f"{m}:{sec:02d} {s['label']}")
    open(out + ".chapters.txt", "w", encoding="utf-8").write("\n".join(chap))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    if preview:
        os.makedirs(preview, exist_ok=True)
        for k, s in enumerate(segs):
            t = s["t0"] + min(s["dur"] - 0.05, s["vstart"] + s["vdur"] * 0.45)
            render_frame(ctx, ep, lang, segs, objs, t)
            surf.write_to_png(os.path.join(preview, f"f{k:02d}.png"))
        print("preview", round(dur, 1)); return
    wav = out + ".wav"
    build_audio(ep, segs, dur, wav, root)
    nfr = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(nfr):
        render_frame(ctx, ep, lang, segs, objs, f / FPS)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    os.remove(wav)
    print("ok", out, f"{dur:.1f}s")

if __name__ == "__main__":
    main()
