#!/usr/bin/env python3
"""Bağımsız dikey Shorts (ölçek şablonu), siyah Kömür + sevimli ses. python3 render_short.py episodes/short001_tr.json out/x.mp4 [--preview D]"""
import json, os, random, subprocess, sys
import numpy as np, cairo
import render_scale as R
_orig_label = R.label_obj
import render_long as L
import render_v2 as V
import voices
R.W, R.H, R.GROUND_Y, R.FIG_X, R.FIG_PX = 1080, 1920, 1500, 300, 860
R.label_obj = _orig_label
random.seed(7)
R.STARS = [(random.random() * 1080, random.random() * 1500, random.random() * 2.5 + 0.8, random.random() * 6) for _ in range(220)]
V.figure2 = L.figure3
SR = 44100

def make_voices(ep, cache):
    os.makedirs(cache, exist_ok=True)
    out = []
    for i, ln in enumerate([ep["hook"]] + ep["stages"] + [ep["end"]]):
        p = os.path.join(cache, f"{i:02d}.npy")
        key = "v2|" + ln["say"]          # v2 = EN: am_michael; TR v3 = Supertonic (super_ses.py)
        if ep["lang"] == "tr":
            import super_ses; key = f"v3-{super_ses.SID}-{super_ses.HIZ}|" + ln["say"]
        if os.path.exists(p) and open(p + ".txt", encoding="utf-8").read() == key:
            out.append(np.load(p)); continue
        import story_voice
        a = story_voice.speak(ln["say"], "komur", ep["lang"])
        np.save(p, a); open(p + ".txt", "w", encoding="utf-8").write(key); out.append(a)
    return out

def main():
    ep_path, out = sys.argv[1], sys.argv[2]
    preview = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    root = os.path.dirname(os.path.abspath(__file__))
    ep = json.load(open(ep_path, encoding="utf-8"))
    if ep["lang"] == "en":
        R.fmt_len = lambda m: L.fmt_len(m, "en")
    vo = make_voices(ep, os.path.join(root, "cache", ep["id"]))
    segs, dur = V.build_timeline(ep, vo)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); ctx = cairo.Context(surf)
    if preview:
        os.makedirs(preview, exist_ok=True)
        for k, s in enumerate(segs):
            V.render_frame(ctx, ep, segs, s["t0"] + min(s["dur"] - 0.05, s["vstart"] + s["vdur"] * 0.5))
            surf.write_to_png(os.path.join(preview, f"f{k:02d}.png"))
        print("preview", round(dur, 1)); return
    wav = out + ".wav"
    V.build_audio(ep, segs, dur, vo, wav, root)
    nfr = int(round(dur * 30))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", wav,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                          "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for f in range(nfr):
        V.render_frame(ctx, ep, segs, f / 30); surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait(); os.remove(wav); print("ok", out, round(dur, 1))

if __name__ == "__main__":
    main()
