import sys, cairo, math
import render_weight as RW, render_long as L, render_scale as R
from render_scale import text
lang, out = sys.argv[1], sys.argv[2]
W,H=1920,1080
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
c.save(); c.translate(-180,40); c.scale(1.15,1.15)
RW.scene_blackhole(c, {"eat":"sun","expr":"laugh","lang":lang}, 4.0, None, 1.2)
c.restore()
t1,t2=("HER SAAT KİLOM x2","83. SAAT: KARA DELİK!") if lang=="tr" else ("WEIGHT x2 EVERY HOUR","HOUR 83: BLACK HOLE!")
def fit(st,size,maxw):
    c.select_font_face(R.FONT,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    w=c.text_extents(st).x_advance; return size if w<=maxw else size*maxw/w
f1=fit(t1,120,1000); f2=fit(t2,120,1000)
text(c,t1,1390,190,f1,fill=(1,0.84,0.1),sw=f1*0.18); text(c,t2,1390,330,f2,sw=f2*0.18)
c.save(); c.translate(1480,980)
L.figure3(c,0,0,330,0.2,"hands_head","scared"); c.restore()
text(c,"70 kg",1700,860,90,sw=16)
o=cairo.ImageSurface(cairo.FORMAT_ARGB32,1280,720); c2=cairo.Context(o); c2.scale(1280/W,720/H); c2.set_source_surface(s); c2.paint(); o.write_to_png(out)
