#!/usr/bin/env python3
"""Küçük resim (1280x720) üretir: python3 thumb.py tr out/thumb_tr.png"""
import math, sys
import cairo
import render_long as L
import render_scale as R
from render_scale import text, rrect, stroke_fill

lang, out = sys.argv[1], sys.argv[2]
W, H = 1920, 1080
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surf)
hf = 315361.75
cam = R.Cam(L.FPX / hf)
R.draw_world(ctx, cam, 1.0)
# büyük karakter
ctx.save(); ctx.translate(-120, 330); ctx.scale(1.55, 1.55); ctx.translate(-L.FX_ + 520, -L.GY + 600)
L.figure3(ctx, L.FX_, L.GY, L.FPX, 0.4, "hands_head", "scared")
ctx.restore()
# küçük Burj + insan karşılaştırma kutusu
rrect(ctx, 1310, 640, 520, 300, 30); ctx.set_source_rgba(0.55, 0.83, 1.0, 1); ctx.fill_preserve()
ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(8); ctx.stroke()
ctx.rectangle(1310, 880, 520, 60); ctx.set_source_rgb(0.3, 0.62, 0.3); ctx.fill()
L.figure3(ctx, 1420, 880, 190, 0.1, "idle", "neutral")
text(ctx, "1. SANİYE" if lang == "tr" else "SECOND 1", 1650, 760, 54, fill=(1, 0.84, 0.1), sw=9)
text(ctx, "1,76 m" if lang == "tr" else "1.76 m", 1650, 830, 54, sw=9)
# başlık
t1, t2 = ("HER SANİYE +1 CM", "1 YIL SONRA?") if lang == "tr" else ("+1 CM EVERY SECOND", "AFTER 1 YEAR?")
def fit(s, size, maxw):
    ctx.select_font_face(R.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    return size if w <= maxw else size * maxw / w
f1, f2 = fit(t1, 120, 1060), fit(t2, 140, 1060)
text(ctx, t1, 1340, 200, f1, fill=(1, 0.84, 0.1), sw=f1 * 0.18)
text(ctx, t2, 1340, 360, f2, fill=(1, 1, 1), sw=f2 * 0.17)
# kırmızı ok
ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
for col, w in (((1, 1, 1), 34), ((0.9, 0.08, 0.1), 22)):
    ctx.set_source_rgb(*col); ctx.set_line_width(w)
    ctx.move_to(1130, 560); ctx.curve_to(1060, 520, 1000, 500, 900, 480); ctx.stroke()
    ctx.move_to(950, 440); ctx.line_to(895, 480); ctx.line_to(955, 525); ctx.stroke()
text(ctx, "315 km!", 1180, 650, 110, fill=(1, 1, 1), sw=20)
out_s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1280, 720)
c2 = cairo.Context(out_s); c2.scale(1280 / W, 720 / H); c2.set_source_surface(surf); c2.paint()
out_s.write_to_png(out)
print("ok", out)
