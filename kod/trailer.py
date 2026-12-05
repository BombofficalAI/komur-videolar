#!/usr/bin/env python3
"""Uzun videodan dikey Shorts fragmanı: kanca + 100. gün + geri sayım, sonuç gösterilmeden 'TAM VİDEO' kartı.
python3 trailer.py episodes/long001_boy.json tr out/long001_tr.mp4 out/short001_tr.mp4"""
import json, os, subprocess, sys
import cairo
import render_long as L
from render_scale import text, rrect

ep_path, lang, src, out = sys.argv[1:5]
root = os.path.dirname(os.path.abspath(__file__))
ep = json.load(open(ep_path, encoding="utf-8"))
B = L
if ep.get("type") == "weight":
    import render_weight as B
segs, dur = B.build(ep, lang, os.path.join(root, "cache", ep["id"]))
picks = ep.get("trailer", {}).get("pick", [0, "meteor", "countdown"])
cuts = []
for p in picks:
    if p == 0:
        s = segs[0]; cuts.append((0, s["dur"] - 0.3))
    elif p == "countdown":
        s = [x for x in segs if x["kind"] == "countdown"][0]; cuts.append((s["t0"], s["t0"] + s["dur"]))
    else:
        i = int(p)
        s = [x for x in segs if x["kind"] == "stage"][i]; cuts.append((s["t0"], s["t0"] + s["dur"] - 0.2))
T = ep["trailer"]
# kaplama (overlay) görselleri
def card(path, lines_top, bottom, endcard=False):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(sf)
    if endcard:
        c.set_source_rgba(0, 0, 0, 0.78); c.paint()
    y = 300 if not endcard else 700
    for i, (s, col, size) in enumerate(lines_top):
        text(c, s, 540, y, size, fill=col, sw=size * 0.17); y += size * 1.15
    if bottom:
        rrect(c, 140, 1370, 800, 130, 65); c.set_source_rgb(0.9, 0.08, 0.1); c.fill()
        text(c, bottom, 540, 1458, 64, stroke=None)
        c.set_source_rgb(1, 1, 1); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.move_to(540, 1530); c.line_to(540, 1640); c.stroke(); c.move_to(480, 1585); c.line_to(540, 1645); c.line_to(600, 1585); c.stroke()
    sf.write_to_png(path)
tmp = os.path.join(root, "cache", f"trailer_{ep['id']}_{lang}")
os.makedirs(tmp, exist_ok=True)
Y = (1.0, 0.84, 0.1); Wt = (1, 1, 1)
card(f"{tmp}/ov.png", [(T["top1"][lang], Y, 92), (T["top2"][lang], Wt, 92)], T["btn"][lang])
card(f"{tmp}/end.png", [(T["end1"][lang], Y, 100), (T["end2"][lang], Wt, 80)], T["btn"][lang], endcard=True)
# kesitleri birleştir
parts = []
for k, (a, b) in enumerate(cuts):
    pth = f"{tmp}/p{k}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", src, "-t", f"{b - a:.3f}", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "18", "-c:a", "aac", "-ar", "44100", pth], check=True)
    parts.append(pth)
open(f"{tmp}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy", f"{tmp}/cat.mp4"], check=True)
catdur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{tmp}/cat.mp4"],
                              capture_output=True, text=True).stdout)
END = 3.2
fc = ("[0:v]split=2[a][b];"
      "[a]scale=-2:1920,crop=1080:1920,boxblur=24:2,eq=brightness=-0.18[bg];"
      "[b]crop=1500:1080:60:0,scale=1080:-2[fg];"
      "[bg][fg]overlay=0:490[v1];"
      "[v1][1:v]overlay=0:0[v2];"
      f"[v2]tpad=stop_mode=clone:stop_duration={END}[v3];"
      f"[v3][2:v]overlay=0:0:enable='gte(t,{catdur:.3f})'[v];"
      f"[0:a]apad=pad_dur={END}[a0];[a0][3:a]amix=inputs=2:duration=first:normalize=0[aout]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/cat.mp4", "-loop", "1", "-i", f"{tmp}/ov.png", "-loop", "1", "-i", f"{tmp}/end.png",
                "-f", "lavfi", "-i", f"sine=frequency=1320:duration=0.6,volume=0.25,adelay={int(catdur * 1000)}|{int(catdur * 1000)},aformat=channel_layouts=stereo",
                "-filter_complex", fc, "-map", "[v]", "-map", "[aout]", "-t", f"{catdur + END:.3f}", "-r", "30",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                "-movflags", "+faststart", out], check=True)
print("ok", out, round(catdur + END, 1))
