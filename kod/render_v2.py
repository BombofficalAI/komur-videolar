#!/usr/bin/env python3
"""v2: kıyafetli çöp adam + Türkçe seslendirme + altyazı + geçiş efektleri.
Kullanım: python3 render_v2.py episodes/ep001_boy.json out/ep001_v2.mp4 [--preview DIR]
"""
import json, math, os, subprocess, sys, wave
import numpy as np
import cairo
import render_scale as R
from render_scale import W, H, FPS, GROUND_Y, FIG_X, FIG_PX, clamp, ease, back_out, text, rrect, stroke_fill

SR = 44100
RED, RED_D = (0.86, 0.12, 0.16), (0.62, 0.06, 0.1)
JEAN, JEAN_L = (0.17, 0.35, 0.72), (0.38, 0.58, 0.92)

# ------------------------------------------------------------ kıyafetli çöp adam
def limb(ctx, pts, width, color, ol):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, w in (((1, 1, 1), width + ol * 4.2), ((0, 0, 0), width + ol * 2), (color, width)):
        ctx.set_source_rgb(*col); ctx.set_line_width(w)
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.stroke()

def shoe(ctx, ax, gy, h, d, ol):
    # yan profilden beyaz spor ayakkabı, burnu dışa bakar
    u = h
    heel, toe = ax - d * 0.045 * u, ax + d * 0.115 * u
    top = gy - 0.075 * u
    ctx.new_path()
    ctx.move_to(heel, gy)
    ctx.line_to(toe - d * 0.02 * u, gy)
    ctx.curve_to(toe + d * 0.012 * u, gy, toe + d * 0.012 * u, gy - 0.04 * u, toe - d * 0.02 * u, gy - 0.042 * u)
    ctx.curve_to(ax + d * 0.04 * u, gy - 0.05 * u, ax + d * 0.02 * u, top, ax - d * 0.005 * u, top)
    ctx.line_to(heel + d * 0.004 * u, top + 0.004 * u)
    ctx.curve_to(heel - d * 0.008 * u, gy - 0.05 * u, heel - d * 0.006 * u, gy - 0.01 * u, heel, gy)
    ctx.close_path()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(ol * 4.2); ctx.stroke_preserve()
    stroke_fill(ctx, (1, 1, 1), ol * 1.6)
    # taban
    ctx.rectangle(min(heel, toe) + ol, gy - 0.016 * u, abs(toe - heel) - ol, 0.016 * u - ol * 0.8)
    ctx.set_source_rgb(0.8, 0.82, 0.87); ctx.fill()
    # kalın bağcıklar
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(0.04, 0.04, 0.04)
    ctx.set_line_width(max(1.6, 0.012 * u))
    for i in range(3):
        bx = ax + d * (0.012 * u + i * 0.02 * u)
        by = gy - 0.062 * u + i * 0.007 * u
        ctx.move_to(bx - d * 0.006 * u, by - 0.006 * u); ctx.line_to(bx + d * 0.012 * u, by + 0.008 * u); ctx.stroke()
    # fiyonk
    ctx.set_line_width(max(1.2, 0.008 * u))
    bx, by = ax + d * 0.005 * u, gy - 0.072 * u
    for s in (-1, 1):
        ctx.save(); ctx.translate(bx + s * 0.011 * u, by - 0.004 * u); ctx.scale(1, 0.6)
        ctx.arc(0, 0, 0.009 * u, 0, 2 * math.pi); ctx.restore(); ctx.stroke()

def figure2(ctx, x, gy, h, t, pose="idle", expr="happy"):
    if h < 3:
        return None
    ol = max(1.0, 0.0065 * h)
    r = 0.1 * h
    cy = gy - h + r
    neck = cy + r * 0.92
    sh = neck + 0.035 * h
    hip = gy - 0.45 * h
    ankle = gy - 0.05 * h
    jw = 0.078 * h
    # bacaklar (kot)
    for d in (-1, 1):
        pts = [(x + d * 0.035 * h, hip), (x + d * 0.115 * h, ankle)]
        limb(ctx, pts, jw, JEAN, ol)
        ctx.set_source_rgb(*JEAN_L); ctx.set_line_width(max(1, 0.006 * h))
        ctx.move_to(x + d * 0.045 * h, hip + 0.03 * h); ctx.line_to(x + d * 0.118 * h, ankle - 0.01 * h); ctx.stroke()
    for d in (-1, 1):
        shoe(ctx, x + d * 0.115 * h, gy, h, d, ol)
    # gövde (kırmızı kazak)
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
    for i in range(1, 6):
        xx = x - tw_bot + 2 * tw_bot * i / 6
        ctx.move_to(xx, hip + 0.01 * h); ctx.line_to(xx, hip + 0.032 * h)
        ctx.set_source_rgb(*RED); ctx.set_line_width(max(1, 0.004 * h)); ctx.stroke()
    # kollar
    sway = math.sin(t * 2.2) * 0.012 * h
    L, Rr = (x - 0.07 * h, sh + 0.02 * h), (x + 0.07 * h, sh + 0.02 * h)
    if pose == "arms_up":
        bob = math.sin(t * 6) * 0.02 * h
        arms = [[L, (x - 0.16 * h, sh - 0.06 * h), (x - 0.21 * h, sh - 0.2 * h + bob)],
                [Rr, (x + 0.16 * h, sh - 0.06 * h), (x + 0.21 * h, sh - 0.2 * h - bob)]]
    elif pose == "wave":
        a = -1.3 + math.sin(t * 9) * 0.35
        ex, ey = x + 0.17 * h, sh - 0.01 * h
        arms = [[L, (x - 0.13 * h, sh + 0.13 * h), (x - 0.15 * h, sh + 0.25 * h + sway)],
                [Rr, (ex, ey), (ex + math.cos(a) * 0.14 * h, ey + math.sin(a) * 0.14 * h)]]
    elif pose == "hands_head":
        arms = [[L, (x - 0.2 * h, sh + 0.02 * h), (x - r * 1.05, cy + 0.2 * r)],
                [Rr, (x + 0.2 * h, sh + 0.02 * h), (x + r * 1.05, cy + 0.2 * r)]]
    elif pose == "point":
        arms = [[L, (x - 0.13 * h, sh + 0.13 * h), (x - 0.15 * h, sh + 0.25 * h + sway)],
                [Rr, (x + 0.17 * h, sh + 0.06 * h), (x + 0.3 * h, sh + 0.02 * h)]]
    else:
        arms = [[L, (x - 0.13 * h, sh + 0.13 * h), (x - 0.15 * h, sh + 0.25 * h + sway)],
                [Rr, (x + 0.13 * h, sh + 0.13 * h), (x + 0.15 * h, sh + 0.25 * h - sway)]]
    for a in arms:
        limb(ctx, a, 0.052 * h, RED, ol)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        (x1, y1), (x2, y2) = a[-2], a[-1]
        ln = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
        ctx.move_to(x2 - ux * 0.035 * h, y2 - uy * 0.035 * h); ctx.line_to(x2 - ux * 0.012 * h, y2 - uy * 0.012 * h)
        ctx.set_source_rgb(*RED_D); ctx.set_line_width(0.052 * h); ctx.stroke()
        ctx.arc(x2 + ux * 0.012 * h, y2 + uy * 0.012 * h, 0.028 * h, 0, 2 * math.pi)
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(ol * 4.2); ctx.stroke_preserve()
        stroke_fill(ctx, (1, 1, 1), ol * 2)
    # yaka
    ctx.arc(x, neck + 0.004 * h, 0.04 * h, 0, math.pi); ctx.set_source_rgb(*RED_D); ctx.fill()
    # kafa
    ctx.arc(x, cy, r, 0, 2 * math.pi)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(ol * 4.5); ctx.stroke_preserve()
    stroke_fill(ctx, (1, 1, 1), ol * 2.4)
    if h > 25:
        blink = (t % 3.4) < 0.12
        er = r * (0.15 if expr == "surprised" else 0.11)
        for dx in (-0.22, 0.38):
            ex, ey = x + dx * r, cy - 0.05 * r
            if blink:
                ctx.set_line_width(ol * 1.6); ctx.move_to(ex - er, ey); ctx.line_to(ex + er, ey)
                ctx.set_source_rgb(0, 0, 0); ctx.stroke()
            else:
                ctx.arc(ex, ey, er, 0, 2 * math.pi); ctx.set_source_rgb(0, 0, 0); ctx.fill()
                ctx.arc(ex + er * 0.35, ey - er * 0.35, er * 0.3, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        # kaşlar
        ctx.set_line_width(ol * 1.6); ctx.set_source_rgb(0, 0, 0)
        for dx in (-0.22, 0.38):
            lift = 0.12 * r if expr == "surprised" else 0
            tilt = 0.06 * r if expr == "worried" else 0
            ctx.move_to(x + dx * r - 0.14 * r, cy - 0.33 * r - lift + (tilt if dx > 0 else -tilt))
            ctx.line_to(x + dx * r + 0.14 * r, cy - 0.33 * r - lift - (tilt if dx > 0 else -tilt)); ctx.stroke()
        mx, my = x + 0.08 * r, cy + 0.4 * r
        ctx.set_line_width(ol * 2)
        if expr == "surprised":
            ctx.save(); ctx.translate(mx, my + 0.04 * r); ctx.scale(1, 1.3)
            ctx.arc(0, 0, 0.14 * r, 0, 2 * math.pi); ctx.restore(); ctx.fill()
        elif expr == "worried":
            ctx.arc(mx, my + 0.28 * r, 0.26 * r, 1.25 * math.pi, 1.75 * math.pi); ctx.stroke()
        elif expr == "curious":
            ctx.move_to(mx - 0.2 * r, my); ctx.line_to(mx + 0.22 * r, my - 0.07 * r); ctx.stroke()
        else:
            ctx.new_path(); ctx.arc(mx, my - 0.12 * r, 0.3 * r, 0.12 * math.pi, 0.88 * math.pi); ctx.close_path()
            ctx.fill()
    return (x, cy, r)

# ------------------------------------------------------------ seslendirme
def make_voices(ep, cache_dir):
    from tts import TTS, SR as TSR
    os.makedirs(cache_dir, exist_ok=True)
    tts = None
    lines = [ep["hook"]] + ep["stages"] + [ep["end"]]
    out = []
    for i, ln in enumerate(lines):
        txt = ln["say"]
        p = os.path.join(cache_dir, f"{i:02d}.npy")
        meta = p + ".txt"
        if os.path.exists(p) and open(meta, encoding="utf-8").read() == txt:
            a = np.load(p)
        else:
            tts = tts or TTS()
            a = tts.speak(txt, voice=ep.get("voice", 0), speed=ep.get("speed", 1.05))
            # 24k -> 44.1k
            n = int(len(a) * SR / TSR)
            a = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
            np.save(p, a); open(meta, "w", encoding="utf-8").write(txt)
        out.append(a)
    return out

# ------------------------------------------------------------ zaman çizelgesi
LEAD = 0.35

def build_timeline(ep, voices):
    base, rate = ep["base_value"], ep["rate_per_second"]
    segs = []
    hk = ep["hook"]
    vd = [len(v) / SR for v in voices]
    segs.append(dict(kind="hook", dur=vd[0] + 0.5, frm=base, to=base, label=hk["label"], cap=hk["cap"],
                     pose=hk["pose"], expr=hk["expr"], idx=-1, vstart=0.15, vdur=vd[0]))
    prev = base
    for i, st in enumerate(ep["stages"]):
        val = base + rate * st["seconds"]
        segs.append(dict(kind="stage", dur=max(3.0, vd[i + 1] + LEAD + 0.45), frm=prev, to=val, label=st["label"],
                         cap=st["cap"], pose=st["pose"], expr=st["expr"], idx=i, vstart=LEAD, vdur=vd[i + 1]))
        prev = val
    e = ep["end"]
    segs.append(dict(kind="end", dur=vd[-1] + 0.9, frm=prev, to=prev, label=ep["stages"][-1]["label"], cap=e["cap"],
                     pose="wave", expr="happy", idx=len(ep["stages"]) - 1, vstart=0.2, vdur=vd[-1]))
    t = 0
    for s in segs:
        s["t0"] = t
        t += s["dur"]
    return segs, t

# ------------------------------------------------------------ altyazı
def caption_chunks(cap, vdur):
    words = cap.split()
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(" ".join(cur)) >= 13 or w[-1] in ".!?,:" :
            chunks.append(" ".join(cur)); cur = []
    if cur:
        chunks.append(" ".join(cur))
    total = sum(len(c) + 3 for c in chunks)
    out, t = [], 0
    for c in chunks:
        d = vdur * (len(c) + 3) / total
        out.append((t, t + d, c))
        t += d
    return out

def draw_caption(ctx, seg, lt):
    vt = lt - seg["vstart"]
    if vt < 0 or vt > seg["vdur"] + 0.25:
        return
    for a, b, c in caption_chunks(seg["cap"], seg["vdur"]):
        if a <= vt < b or (vt >= seg["vdur"] and b >= seg["vdur"] - 1e-6):
            sc = back_out(clamp((vt - a) / 0.14)) if vt < seg["vdur"] else 1
            ctx.save(); ctx.translate(W / 2, 1310); ctx.scale(sc, sc)
            words = c.split()
            ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(78)
            total = ctx.text_extents(c).x_advance
            fs = 78 if total < 960 else 78 * 960 / total
            ctx.set_font_size(fs)
            sp = ctx.text_extents(" ").x_advance
            widths = [ctx.text_extents(w).x_advance for w in words]
            x = -(sum(widths) + sp * (len(words) - 1)) / 2
            frac = clamp((vt - a) / max(0.01, b - a))
            hi = min(len(words) - 1, int(frac * len(words)))
            for k, (w, wd) in enumerate(zip(words, widths)):
                col = (1.0, 0.86, 0.1) if k == hi else (1, 1, 1)
                text(ctx, w, x, 0, fs, fill=col, sw=fs * 0.2, align="left")
                x += wd + sp
            ctx.restore()
            return

# ------------------------------------------------------------ kare çizimi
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
    hc = max(math.exp(a + (b - a) * e2), hf / 1.35)
    cam = R.Cam(FIG_PX / hc)
    punch = 1 + 0.05 * (1 - clamp(lt / 0.3)) if seg["kind"] == "stage" else 1
    shake = (math.sin(lt * 90) * 7 * (1 - clamp(lt / 0.35))) if seg["kind"] == "stage" else 0
    ctx.save()
    ctx.translate(W / 2 + shake, H / 2); ctx.scale(punch, punch); ctx.translate(-W / 2, -H / 2)
    R.draw_world(ctx, cam, t)
    for o in ep["objects"]:
        if o["kind"] == "mountain":
            R.draw_object(ctx, o, cam, t)
    for o in ep["objects"]:
        if o["kind"] != "mountain":
            R.draw_object(ctx, o, cam, t)
    figure2(ctx, FIG_X, GROUND_Y, hf * cam.s, t, seg["pose"], seg["expr"])
    ctx.restore()
    n = len(ep["stages"])
    idx = seg["idx"]
    prog = clamp(0 if idx < 0 else (idx + (e1 if seg["kind"] == "stage" else 1)) / n)
    R.draw_ui(ctx, ep, seg["label"], lt if seg["kind"] != "end" else 1, hf, idx, n, prog)
    if seg["kind"] == "end":
        R.draw_end(ctx, ep["end"], lt)
    else:
        draw_caption(ctx, seg, lt)
    if seg["kind"] == "stage" and lt < 0.14:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 0.45 * (1 - lt / 0.14)); ctx.fill()

# ------------------------------------------------------------ ses
def build_audio(ep, segs, dur, voices, path, root):
    mus = R.load_music(os.path.join(root, ep["music"]), dur).astype(np.float64)
    fi, fo = int(0.25 * SR), int(1.6 * SR)
    mus[:fi] *= np.linspace(0, 1, fi)[:, None]
    mus[-fo:] *= np.linspace(1, 0, fo)[:, None]
    vo = np.zeros(len(mus))
    rng = np.random.default_rng(3)
    sfx = np.zeros_like(mus)
    def add(buf, clip, t):
        i = int(t * SR); j = min(len(buf), i + len(clip))
        if 0 <= i < len(buf):
            buf[i:j] += clip[: j - i]
    for s, v in zip(segs, voices):
        add(vo, v, s["t0"] + s["vstart"])
        if s["kind"] == "stage":
            add(sfx, R.sfx_whoosh(rng) * 0.8, s["t0"])
            add(sfx, R.sfx_pop() * 0.6, s["t0"] + 0.25)
        elif s["kind"] == "end":
            add(sfx, R.sfx_ding(), s["t0"] + 0.05)
    # müziği seslendirme altında kıs (ducking)
    env = np.abs(vo)
    k = int(0.25 * SR)
    c = np.concatenate([[0.0], np.cumsum(np.pad(env, (k // 2, k - 1 - k // 2)))])
    env = (c[k:] - c[:-k]) / k          # = np.convolve(env, ones(k)/k, "same"), hızlı
    duck = 1 - 0.65 * clamp_arr(env / 0.04)
    music_gain = 0.36 * duck
    out = mus * music_gain[:, None] + sfx + (vo * 1.0)[:, None]
    out /= max(1.0, np.abs(out).max() / 0.97)
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

def clamp_arr(a):
    return np.clip(a, 0, 1)

def main():
    ep_path, out = sys.argv[1], sys.argv[2]
    preview = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    root = os.path.dirname(os.path.abspath(__file__))
    ep = json.load(open(ep_path, encoding="utf-8"))
    voices = make_voices(ep, os.path.join(root, "cache", ep["id"]))
    segs, dur = build_timeline(ep, voices)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    if preview:
        os.makedirs(preview, exist_ok=True)
        for k, s in enumerate(segs):
            t = s["t0"] + min(s["dur"] - 0.05, s["vstart"] + s["vdur"] * 0.5)
            render_frame(ctx, ep, segs, t)
            surf.write_to_png(os.path.join(preview, f"f{k:02d}.png"))
        print("preview", round(dur, 1), "s")
        return
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    wav = out + ".wav"
    build_audio(ep, segs, dur, voices, wav, root)
    nfr = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(nfr):
        render_frame(ctx, ep, segs, f / FPS)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    os.remove(wav)
    print("ok", out, f"{dur:.1f}s")

if __name__ == "__main__":
    main()
