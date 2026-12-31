"""Nesne çizimleri (pycairo), karakterlerle aynı koyu dış çizgi. Yüzü olan nesne YOK. x, y piksel; çoğunda s = genişlik ya da yükseklik."""
import math, random, cairo
SIN, COS, PI = math.sin, math.cos, math.pi; KOYU = (.09, .07, .08)
def dol(c, col, ol=5, kc=KOYU):
    if len(col) == 4: c.set_source_rgba(*col)
    else: c.set_source_rgb(*col)
    if ol: c.fill_preserve(); c.set_source_rgb(*kc); c.set_line_width(ol); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    else: c.fill()
def yol(c, pts, col, ol=5, kapa=True):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; kapa and c.close_path(); dol(c, col, ol)
def yuvar(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_path(); c.arc(x + w - r, y + r, r, -PI / 2, 0); c.arc(x + w - r, y + h - r, r, 0, PI / 2); c.arc(x + r, y + h - r, r, PI / 2, PI); c.arc(x + r, y + r, r, PI, 1.5 * PI); c.close_path()
def kutu(c, x, y, w, h, r, col, ol=5): yuvar(c, x, y, w, h, r); dol(c, col, ol)
def dai(c, x, y, r, col, ol=5): c.new_path(); c.arc(x, y, r, 0, 2 * PI); dol(c, col, ol)
def elp(c, x, y, rx, ry, col, ol=5, rot=0): c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 2 * PI); c.restore(); dol(c, col, ol)
def cizgi(c, pts, w, col, uc=True):
    c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_line_cap(cairo.LINE_CAP_ROUND if uc else cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_width(w); c.set_source_rgba(*col, *([1] if len(col) == 3 else [])); c.stroke()
def yazi(c, x, y, s, t, col=(0, 0, 0), kal=True, ort=True, ol=0, rot=0, w=None):
    c.save(); c.translate(x, y); c.rotate(rot); c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if kal else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(s); ex = c.text_extents(t)
    if w and ex.width > w: c.scale(w / ex.width, w / ex.width)
    c.new_path(); c.move_to(-ex.width / 2 - ex.x_bearing if ort else 0, 0); c.text_path(t)
    if ol: c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(0, 0, 0); c.set_line_width(ol); c.stroke_preserve()
    c.set_source_rgba(*col, *([1] if len(col) == 3 else [])); c.fill(); c.restore()
class yer:
    """with yer(c, x, y, rot, olcek): yerel eksen"""
    def __init__(s, c, x, y, rot=0, k=1, ky=None): s.c, s.a = c, (x, y, rot, k, ky or k)
    def __enter__(s): x, y, r, k, ky = s.a; s.c.save(); s.c.translate(x, y); s.c.rotate(r); s.c.scale(k, ky); return s.c
    def __exit__(s, *a): s.c.restore()

def misket(c, x, y, r, rot=0, col=(.2, .6, .95)):
    dai(c, x, y, r, tuple(v * .55 + .4 for v in col), max(2, r * .09)); c.save(); c.arc(x, y, r * .93, 0, 2 * PI); c.clip(); c.translate(x, y); c.rotate(rot)
    for k, q in ((0, col), (1, (1, .8, .2))): c.new_path(); c.move_to(-r, (.35 - k * .5) * r); c.curve_to(-.3 * r, (-.8 + k * .3) * r, .3 * r, (.9 - k * .2) * r, r, (-.3 + k * .4) * r); c.set_source_rgb(*q); c.set_line_width(r * .36); c.stroke()
    c.restore(); elp(c, x - r * .35, y - r * .42, r * .26, r * .16, (1, 1, 1, .85), 0, -.6)
def kagit(c, x, y, w, h, satir=(), rot=0, col=(1, .99, .94), s=None, yc=(.12, .12, .2), ol=5):
    with yer(c, x, y, rot):
        kutu(c, -w / 2, -h / 2, w, h, w * .02, col, ol); n = len(satir)
        for i, t in enumerate(satir): yazi(c, 0, -h / 2 + h * (i + .5) / n + (s or h / n * .5) * .36, s or h / n * .55, t, yc, w=w * .88)
def cizgiler(c, x, y, w, h, n, col=(.6, .6, .66), rot=0):
    with yer(c, x, y, rot):
        r = random.Random(3)
        for i in range(n): yy = -h / 2 + h * (i + .5) / n; cizgi(c, [(-w / 2, yy), (-w / 2 + w * r.uniform(.6, 1), yy)], h / n * .3, col)
def para(c, x, y, w, t="200", rot=0, col=(.88, .66, .86)):
    h = w * .48
    with yer(c, x, y, rot): kutu(c, -w / 2, -h / 2, w, h, w * .03, col, max(2, w * .02)); k = tuple(v * .72 for v in col); yuvar(c, -w * .45, -h * .4, w * .9, h * .8, w * .02); c.set_source_rgb(*k); c.set_line_width(w * .012); c.stroke(); elp(c, w * .2, 0, w * .13, h * .3, k, 0); yazi(c, -w * .16, h * .16, h * .46, t, (.3, .1, .3) if col[0] > .7 else (.08, .3, .14))
def ekmek(c, x, y, w, rot=0):
    with yer(c, x, y, rot):
        elp(c, 0, 0, w / 2, w * .2, (.88, .6, .28), w * .025); [cizgi(c, [(i * w * .15 - w * .04, w * .06), (i * w * .15 + w * .04, -w * .1)], w * .035, (.98, .84, .56)) for i in (-2, -1, 0, 1, 2)]
def simit(c, x, y, r, rot=0):
    with yer(c, x, y, rot):
        for lw, k in ((r * .62, KOYU), (r * .52, (.76, .43, .14))): c.new_path(); c.arc(0, 0, r * .72, 0, 2 * PI); c.set_source_rgb(*k); c.set_line_width(lw); c.stroke()
        q = random.Random(4)
        for i in range(46): a, d = q.uniform(0, 6.28), r * q.uniform(.52, .92); elp(c, COS(a) * d, SIN(a) * d, r * .045, r * .025, (.99, .9, .66), 0, a * 3)
def domates(c, x, y, r):
    elp(c, x, y, r * 1.08, r, (.9, .17, .12), r * .08); elp(c, x - r * .4, y - r * .4, r * .22, r * .13, (1, .7, .65), 0, -.6)
    for i in range(5): a = -PI / 2 + (i - 2) * .55; yol(c, [(x, y - r * .98), (x + COS(a) * r * .55, y - r * .8 + SIN(a) * r * .2), (x + COS(a + .3) * r * .2, y - r * .8)], (.2, .55, .2), r * .04)
def yumurta(c, x, y, h, catlak=0, rot=0):
    with yer(c, x, y, rot):
        c.new_path(); c.move_to(0, -h * .55); c.curve_to(h * .34, -h * .5, h * .46, h * .42, 0, h * .45); c.curve_to(-h * .46, h * .42, -h * .34, -h * .5, 0, -h * .55); c.close_path(); dol(c, (.93, .95, .82), h * .02)
        for a, b, r in ((-.12, -.2, .06), (.13, .02, .075), (-.15, .15, .055), (.05, -.36, .04), (.07, .27, .05)): elp(c, a * h, b * h, r * h, r * h * .8, (.45, .66, .42), 0)
        if catlak:
            pts = [(-.3, -.05), (-.2, .05), (-.12, -.07), (0, .06), (.1, -.06), (.2, .05), (.31, -.04)]; n = max(2, int(catlak * 7)); cizgi(c, [(a * h, b * h) for a, b in pts[:n]], h * .022, KOYU)
def sepet(c, x, y, w, ic=None):
    h = w * .55; c.new_path(); c.arc(x, y - h * .1, w * .42, PI, 0); c.set_source_rgb(*KOYU); c.set_line_width(w * .075); c.stroke_preserve(); c.set_source_rgb(.66, .42, .2); c.set_line_width(w * .045); c.stroke()
    if ic: ic()
    yol(c, [(x - w * .5, y - h * .15), (x + w * .5, y - h * .15), (x + w * .38, y + h * .8), (x - w * .38, y + h * .8)], (.78, .53, .27), w * .025)
    for i in range(3): cizgi(c, [(x - w * (.46 - i * .035), y + h * (.08 + i * .22)), (x + w * (.46 - i * .035), y + h * (.08 + i * .22))], w * .02, (.55, .34, .14))
    for i in range(-3, 4): cizgi(c, [(x + i * w * .13, y - h * .12), (x + i * w * .1, y + h * .76)], w * .012, (.55, .34, .14))
def ip(c, a, b, w=9, sark=0):
    m = ((a[0] + b[0]) / 2 + sark, (a[1] + b[1]) / 2)
    for lw, k in ((w + 5, KOYU), (w, (.86, .74, .5))): c.new_path(); c.move_to(*a); c.curve_to(*m, *m, *b); c.set_source_rgb(*k); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def takvim(c, x, y, w, t, no="", rot=0, col=(.86, .14, .15), h=None):
    h = h or w * 1.1
    with yer(c, x, y, rot): kutu(c, -w / 2, -h / 2, w, h, w * .05, (1, 1, .98), w * .02); yuvar(c, -w / 2, -h / 2, w, h * .3, w * .05); dol(c, col, w * .02); yazi(c, 0, -h * .29, w * .17, t, (1, 1, 1), w=w * .88); no and yazi(c, 0, h * .33, w * .55, no, (.1, .1, .14), w=w * .8)
def fis(c, x, y, s, rot=0, col=(.24, .24, .28)):
    with yer(c, x, y, rot):
        for d in (-1, 1): kutu(c, d * s * .2 - s * .05, -s * .78, s * .1, s * .4, s * .03, (.85, .8, .6), s * .03)
        c.new_path(); c.move_to(-s * .4, -s * .4); c.line_to(s * .4, -s * .4); c.curve_to(s * .42, s * .1, s * .18, s * .2, s * .12, s * .5); c.line_to(-s * .12, s * .5); c.curve_to(-s * .18, s * .2, -s * .42, s * .1, -s * .4, -s * .4); c.close_path(); dol(c, col, s * .045); cizgi(c, [(-s * .28, -s * .22), (s * .28, -s * .22)], s * .035, tuple(v + .2 for v in col))
def kablo(c, pts, w=16, col=(.24, .24, .28)):
    for lw, k in ((w + 7, KOYU), (w, col)):
        c.new_path(); c.move_to(*pts[0])
        for i in range(1, len(pts) - 1, 1): m = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2) if i < len(pts) - 2 else pts[i + 1]; c.curve_to(*pts[i], *pts[i], *m)
        c.set_source_rgb(*k); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def bulut(c, x, y, w, koyu=0., t=0, ol=None):
    k = tuple(1 - koyu * v for v in (.62, .58, .5)); g = tuple(v * .86 for v in k); P = [(-.34, .05, .19), (-.16, -.1, .23), (.08, -.15, .26), (.29, -.02, .21), (.12, .08, .2), (-.12, .08, .2)]
    P = [(a, b + .008 * SIN(t * 2 + i), r * (1 + .02 * SIN(t * 2.6 + i * 2))) for i, (a, b, r) in enumerate(P)]; ol = ol or max(3, w * .012)
    for a, b, r in P: dai(c, x + a * w, y + b * w, r * w + ol, KOYU, 0)
    for a, b, r in P: dai(c, x + a * w, y + b * w, r * w, g, 0)
    for a, b, r in P: dai(c, x + (a - .015) * w, y + (b - .03) * w, r * w * .9, k, 0)
def yagmur(c, x, y, w, h, t, n=40, col=(.55, .8, 1, .85)):
    r = random.Random(5)
    for i in range(n): a, b, v = r.uniform(-.5, .5), r.random(), r.uniform(.9, 1.4); q = (b + t * v * 1.6) % 1; cizgi(c, [(x + a * w, y + q * h), (x + a * w - 4, y + q * h + 34)], 6, col)
def simsek(c, x, y, h):
    yol(c, [(x + .12 * h, y), (x - .16 * h, y + .52 * h), (x, y + .5 * h), (x - .1 * h, y + h), (x + .2 * h, y + .38 * h), (x + .03 * h, y + .4 * h)], (1, .9, .25), 6)
def torba(c, x, y, w, col, t="", rot=0, yc=(1, 1, 1), h=None):
    h = h or w * 1.2
    with yer(c, x, y, rot):
        for d in (-1, 1): c.new_path(); c.arc(d * w * .2, -h * .5, w * .13, PI, 0); c.set_source_rgb(*KOYU); c.set_line_width(w * .1); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(w * .055); c.stroke()
        c.new_path(); c.move_to(-w * .42, -h * .5); c.line_to(w * .42, -h * .5); c.curve_to(w * .4, 0, w * .56, h * .3, w * .46, h * .5); c.line_to(-w * .46, h * .5); c.curve_to(-w * .56, h * .3, -w * .4, 0, -w * .42, -h * .5); c.close_path(); dol(c, col, w * .025); yazi(c, 0, h * .1, w * .2, t, yc, w=w * .75)
        cizgi(c, [(-w * .25, -h * .4), (-w * .3, h * .35)], w * .02, tuple(min(1, v + .15) for v in col))
def koli(c, x, y, w, t="", rot=0, h=None):
    h = h or w * .72
    with yer(c, x, y, rot):
        kutu(c, -w / 2, -h / 2, w, h, w * .02, (.77, .56, .34), w * .022); c.rectangle(-w * .07, -h / 2, w * .14, h); c.set_source_rgb(.88, .72, .48); c.fill()
        if t: kutu(c, -w * .38, -h * .22, w * .76, h * .46, w * .02, (1, 1, 1), w * .012); yazi(c, 0, h * .07, w * .12, t, (.1, .1, .12), w=w * .68)
def gazete(c, x, y, w, bas, alt="", rot=0):
    h = w * 1.25
    with yer(c, x, y, rot):
        kutu(c, -w / 2, -h / 2, w, h, 3, (.93, .89, .76), w * .015); yazi(c, 0, -h * .33, w * .2, bas, (.1, .09, .08), w=w * .88); cizgi(c, [(-w * .44, -h * .28), (w * .44, -h * .28)], w * .01, (.1, .09, .08)); yazi(c, 0, -h * .17, w * .13, alt, (.1, .09, .08), w=w * .88)
        c.rectangle(-w * .44, -h * .1, w * .42, h * .28); c.set_source_rgb(.6, .57, .5); c.fill(); cizgiler(c, w * .23, h * .04, w * .4, h * .28, 6, (.4, .37, .32)); cizgiler(c, 0, h * .33, w * .88, h * .24, 5, (.4, .37, .32))
def anahtar(c, x, y, s, rot=0):
    with yer(c, x, y, rot):
        for lw, k in ((s * .2, KOYU), (s * .12, (.92, .74, .25))): c.new_path(); c.arc(-s * .3, 0, s * .17, 0, 2 * PI); c.move_to(-s * .13, 0); c.line_to(s * .45, 0); c.move_to(s * .28, 0); c.line_to(s * .28, s * .16); c.move_to(s * .42, 0); c.line_to(s * .42, s * .16); c.set_source_rgb(*k); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def bardak(c, x, y, h, t=0, buhar=True):
    elp(c, x, y + h * .5, h * .5, h * .1, (.95, .95, .97), h * .03); c.new_path(); c.move_to(x - h * .27, y - h * .5); c.curve_to(x - h * .1, y - h * .1, x - h * .34, y + h * .2, x - h * .2, y + h * .48); c.line_to(x + h * .2, y + h * .48); c.curve_to(x + h * .34, y + h * .2, x + h * .1, y - h * .1, x + h * .27, y - h * .5); c.close_path(); dol(c, (.72, .2, .07), h * .03)
    c.rectangle(x - h * .27, y - h * .5, h * .54, h * .11); c.set_source_rgba(1, 1, 1, .75); c.fill()
    if buhar: buhari(c, x, y - h * .55, h, t)
def buhari(c, x, y, h, t, n=3, a=.7):
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * h * .22; c.new_path()
        for k in range(12): q = k / 11; (c.move_to if k == 0 else c.line_to)(xx + SIN(q * 6 + t * 3 + i) * h * .06, y - q * h * .75)
        c.set_source_rgba(1, 1, 1, a); c.set_line_width(h * .06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def kurek(c, x, y, s, rot=0):
    with yer(c, x, y, rot): cizgi(c, [(0, -s * .55), (0, s * .2)], s * .085, KOYU); cizgi(c, [(0, -s * .55), (0, s * .2)], s * .05, (.7, .46, .24)); yol(c, [(-s * .14, s * .12), (s * .14, s * .12), (s * .13, s * .36), (0, s * .52), (-s * .13, s * .36)], (.7, .74, .8), s * .02)
def roket(c, x, y, h, t, alev=True, rot=0):
    with yer(c, x, y, rot):
        if alev:
            for k, q in ((1, (1, .5, .1)), (.6, (1, .9, .35))): f = 1 + .15 * SIN(t * 40); yol(c, [(-h * .13 * k, h * .4), (h * .13 * k, h * .4), (0, h * (.45 + .38 * k * f))], q, 0)
        for d in (-1, 1): yol(c, [(d * h * .14, h * .12), (d * h * .33, h * .45), (d * h * .12, h * .4)], (.86, .13, .15), h * .015)
        c.new_path(); c.move_to(0, -h * .55); c.curve_to(h * .2, -h * .3, h * .2, h * .2, h * .13, h * .42); c.line_to(-h * .13, h * .42); c.curve_to(-h * .2, h * .2, -h * .2, -h * .3, 0, -h * .55); c.close_path(); dol(c, (.94, .95, .98), h * .018)
        yol(c, [(-h * .115, -h * .34), (0, -h * .55), (h * .115, -h * .34)], (.86, .13, .15), h * .015); dai(c, 0, -h * .1, h * .085, (.55, .82, 1), h * .02)
def deve(c, x, y, h, t, yurur=True):
    w = h; col = (.82, .62, .36)
    for i, a in enumerate((-.3, -.18, .16, .28)): u = SIN(t * 5 + i * 1.7) * .06 * w * yurur; cizgi(c, [(x + a * w, y - h * .45), (x + a * w + u, y)], h * .085, KOYU); cizgi(c, [(x + a * w, y - h * .45), (x + a * w + u, y)], h * .055, col)
    c.new_path(); c.move_to(x - w * .4, y - h * .45); c.curve_to(x - w * .45, y - h * .75, x - w * .25, y - h * .65, x - w * .15, y - h * .72); c.curve_to(x - w * .05, y - h * 1.02, x + w * .08, y - h * 1.0, x + w * .15, y - h * .72); c.curve_to(x + w * .3, y - h * .62, x + w * .36, y - h * .6, x + w * .42, y - h * .8); c.line_to(x + w * .46, y - h * 1.08); c.curve_to(x + w * .5, y - h * 1.2, x + w * .72, y - h * 1.12, x + w * .72, y - h * 1.02); c.curve_to(x + w * .7, y - h * .95, x + w * .6, y - h * .97, x + w * .57, y - h * .97); c.curve_to(x + w * .55, y - h * .6, x + w * .4, y - h * .35, x + w * .25, y - h * .38); c.line_to(x - w * .3, y - h * .36); c.close_path(); dol(c, col, h * .016)
    dai(c, x + w * .56, y - h * 1.05, h * .018, KOYU, 0); cizgi(c, [(x - w * .4, y - h * .6), (x - w * .47, y - h * .36)], h * .02, KOYU)
def piramit(c, x, y, w, kapi=True, isik=0):
    h = w * .72; yol(c, [(x - w / 2, y), (x + w * .1, y), (x, y - h)], (.93, .77, .45), 6); yol(c, [(x + w * .1, y), (x + w / 2, y), (x, y - h)], (.76, .59, .32), 6)
    for i in range(1, 7): q = i / 7; cizgi(c, [(x - w / 2 * (1 - q), y - h * q), (x + w * .1 * (1 - q), y - h * q), (x + w / 2 * (1 - q), y - h * q)], 3, (.6, .45, .22))
    if kapi: k = w * .13; yuvar(c, x - w * .2 - k / 2, y - k * 1.75, k, k * 1.75, k * .5); dol(c, (.2 + .8 * isik, .13 + .65 * isik, .08 + .3 * isik), 6)
def dino(c, x, y, h, t, ayna=False, col=(.35, .6, .35)):
    c.save(); c.translate(x, y); c.scale(-1 if ayna else 1, 1); s = SIN(t * 4) * .03 * h
    for a in (-.16, .06): cizgi(c, [(a * h, -h * .3), (a * h + s * (1 if a < 0 else -1), 0), (a * h + .08 * h, 0)], h * .12, KOYU); cizgi(c, [(a * h, -h * .3), (a * h + s * (1 if a < 0 else -1), 0), (a * h + .08 * h, 0)], h * .09, col)
    c.new_path(); c.move_to(-h * .95, -h * .22); c.curve_to(-h * .5, -h * .3, -h * .35, -h * .62, 0, -h * .62); c.curve_to(h * .1, -h * .7, h * .08, -h * .98, h * .2, -h); c.line_to(h * .5, -h * .96); c.curve_to(h * .58, -h * .9, h * .56, -h * .82, h * .5, -h * .8); c.line_to(h * .3, -h * .76); c.curve_to(h * .28, -h * .5, h * .24, -h * .2, 0, -h * .2); c.curve_to(-h * .4, -h * .1, -h * .5, -h * .2, -h * .95, -h * .22); c.close_path(); dol(c, col, h * .018)
    dai(c, h * .29, -h * .91, h * .032, (1, 1, 1), h * .008); dai(c, h * .3, -h * .91, h * .015, KOYU, 0); [yol(c, [(h * (.34 + i * .045), -h * .79), (h * (.365 + i * .045), -h * .75), (h * (.385 + i * .045), -h * .795)], (1, 1, 1), 2) for i in range(4)]; cizgi(c, [(h * .2, -h * .55), (h * .33, -h * .5)], h * .04, KOYU); cizgi(c, [(h * .2, -h * .55), (h * .33, -h * .5)], h * .025, col); c.restore()
def kemik(c, x, y, s, rot=0):
    with yer(c, x, y, rot):
        for ek in (6, 0):
            k = KOYU if ek else (.96, .94, .86); cizgi(c, [(-s * .35, 0), (s * .35, 0)], s * .16 + ek * 2, k); [dai(c, a * s * .4, b * s * .1, s * .12 + ek, k, 0) for a in (-1, 1) for b in (-1, 1)]
def balon(c, x, y, w, h, uc, col=(1, 1, 1)):
    yuvar(c, x - w / 2, y - h / 2, w, h, h * .35); c.set_source_rgb(*KOYU); c.set_line_width(12); c.stroke_preserve(); c.set_source_rgb(*col); c.fill(); yol(c, [(x - 26, y + h / 2 - 4), (x + 26, y + h / 2 - 4), uc], col, 0); cizgi(c, [(x - 26, y + h / 2), uc, (x + 26, y + h / 2)], 6, KOYU)
def pano(c, x, y, w, h, satir, col=(.08, .09, .12), yc=(1, .82, .2), r=18, s=None):
    kutu(c, x - w / 2, y - h / 2, w, h, r, col, 8); n = len(satir)
    for i, t in enumerate(satir): z = s or h / n * .6; yazi(c, x, y - h / 2 + h * (i + .5) / n + z * .36, z, t, yc if i == 0 or n == 1 else (1, 1, 1), w=w * .88)
def telefon(c, x, y, h, col=(.35, .7, .95), rot=0):
    with yer(c, x, y, rot): kutu(c, -h * .25, -h / 2, h * .5, h, h * .07, (.1, .1, .12), h * .02); kutu(c, -h * .215, -h * .43, h * .43, h * .82, h * .03, col, 0)
def hali(c, x, y, w, h, t=0, dalga=.05, rot=0):
    with yer(c, x, y, rot):
        def e(q, yy): return (-w / 2 + q * w, yy + SIN(q * 7 + t * 14) * h * dalga)
        n = 24; yol(c, [e(i / n, -h / 2) for i in range(n + 1)] + [e(1 - i / n, h / 2) for i in range(n + 1)], (.68, .12, .14), 6)
        for k, q in ((.86, (.95, .8, .5)), (.72, (.18, .2, .42))): yol(c, [e(.5 + (i / n - .5) * k, -h / 2 * k) for i in range(n + 1)] + [e(.5 - (i / n - .5) * k, h / 2 * k) for i in range(n + 1)], q, 0)
        for d in (-1, 0, 1): cx = .5 + d * .22; yol(c, [e(cx - .09, 0), (e(cx, 0)[0], e(cx, 0)[1] - h * .27), e(cx + .09, 0), (e(cx, 0)[0], e(cx, 0)[1] + h * .27)], (.86, .3, .2), 3)
def kum(c, x, y, w, h, t, n=70, yon=1):
    r = random.Random(9)
    for i in range(n): a, b, v, s = r.uniform(-.5, .5), r.random(), r.uniform(.8, 1.5), r.uniform(4, 13); q = (b + t * v) % 1; dai(c, x + a * w * (1 + q * .6), y + q * h, s, (.93, .77, .45), 0)
def makas(c, x, y, s, rot=0, ac=.25):
    with yer(c, x, y, rot):
        for d in (-1, 1):
            with yer(c, 0, 0, d * ac): yol(c, [(-s * .03, 0), (s * .05, 0), (d * -s * .01, -s * .6)], (.8, .84, .9), s * .02); c.new_path(); c.arc(d * s * .1, s * .28, s * .13, 0, 2 * PI); c.set_source_rgb(*KOYU); c.set_line_width(s * .1); c.stroke_preserve(); c.set_source_rgb(.95, .45, .1); c.set_line_width(s * .06); c.stroke()
def yildiz(c, x, y, r, col=(1, .95, .7), rot=0):
    with yer(c, x, y, rot): c.new_path(); [c.line_to(COS(i * PI / 5 - PI / 2) * r * (1 if i % 2 == 0 else .42), SIN(i * PI / 5 - PI / 2) * r * (1 if i % 2 == 0 else .42)) for i in range(10)]; c.close_path(); dol(c, col, 0)
def cop(c, x, y, h, kapak=0):
    yol(c, [(x - h * .36, y - h * .8), (x + h * .36, y - h * .8), (x + h * .3, y), (x - h * .3, y)], (.42, .48, .52), h * .018); [cizgi(c, [(x + i * h * .15, y - h * .7), (x + i * h * .13, y - h * .1)], h * .025, (.3, .35, .4)) for i in (-1, 0, 1)]
    with yer(c, x - h * .38, y - h * .82, -kapak): kutu(c, -h * .02, -h * .08, h * .8, h * .1, h * .03, (.5, .56, .6), h * .018); kutu(c, h * .3, -h * .14, h * .16, h * .07, h * .02, (.5, .56, .6), h * .014)
def ay(c, x, y, r, rot=0):
    dai(c, x, y, r, (.96, .93, .82), 0); c.save(); c.arc(x, y, r, 0, 2 * PI); c.clip(); c.translate(x, y); c.rotate(rot)
    for a, b, s in ((-.4, -.3, .22), (.3, .1, .28), (-.2, .45, .16), (.45, -.5, .13), (0, -.65, .1), (-.65, .2, .1), (.2, .7, .12)): elp(c, a * r, b * r, s * r, s * r * .9, (.84, .8, .68), 0)
    c.restore()
def karne(c, x, y, w, d, notlar, ad="", rot=0, col=(.98, .96, .86), imza=False):
    h = w * 1.32
    with yer(c, x, y, rot):
        kutu(c, -w / 2, -h / 2, w, h, w * .03, col, w * .014); yazi(c, 0, -h * .36, w * .15, "KARNE" if d == "tr" else "REPORT CARD", (.7, .1, .12), w=w * .84); ad and yazi(c, 0, -h * .25, w * .075, ad, (.15, .15, .25), w=w * .84); n = len(notlar)
        for i, (a, b) in enumerate(notlar): yy = -h * .13 + i * h * .125; yazi(c, -w * .42, yy, w * .085, a, (.15, .15, .2), ort=False); yazi(c, w * .33, yy, w * .11, b, (.8, .1, .1) if b in "12DF" else (.1, .5, .2)); cizgi(c, [(-w * .42, yy + h * .035), (w * .42, yy + h * .035)], 2, (.75, .72, .65))
        if imza: c.new_path(); c.move_to(w * .05, h * .4); c.curve_to(w * .15, h * .28, w * .15, h * .5, w * .25, h * .36); c.curve_to(w * .3, h * .3, w * .3, h * .46, w * .42, h * .37); c.set_source_rgb(.1, .2, .7); c.set_line_width(w * .016); c.stroke()
def zil(c, x, y, s): dai(c, x, y, s, (.9, .72, .3), s * .1); dai(c, x, y, s * .45, (.98, .95, .9), s * .08)
def araba(c, x, y, w, col=(.85, .2, .18)):
    h = w * .3; [dai(c, x + d * w * .28, y - w * .07, w * .085, (.12, .12, .14), w * .012) for d in (-1, 1)]; c.new_path(); c.move_to(x - w * .5, y - w * .08); c.line_to(x - w * .48, y - h * .75); c.line_to(x - w * .28, y - h * .85); c.line_to(x - w * .16, y - h * 1.4); c.line_to(x + w * .18, y - h * 1.4); c.line_to(x + w * .32, y - h * .8); c.line_to(x + w * .5, y - h * .7); c.line_to(x + w * .5, y - w * .08); c.close_path(); dol(c, col, w * .015); yol(c, [(x - w * .23, y - h * .85), (x - w * .13, y - h * 1.28), (x + w * .15, y - h * 1.28), (x + w * .26, y - h * .85)], (.7, .87, .95), w * .01); [dai(c, x + d * w * .28, y - w * .07, w * .08, (.15, .15, .17), 0) or dai(c, x + d * w * .28, y - w * .07, w * .035, (.75, .75, .8), 0) for d in (-1, 1)]
def vapur(c, x, y, w, t=0):
    yol(c, [(x - w * .5, y - w * .12), (x + w * .5, y - w * .12), (x + w * .42, y), (x - w * .42, y)], (.95, .95, .95), 5); kutu(c, x - w * .38, y - w * .25, w * .72, w * .13, 6, (1, 1, .97), 5); [kutu(c, x - w * .33 + i * w * .11, y - w * .22, w * .06, w * .06, 4, (.4, .65, .85), 2) for i in range(6)]; kutu(c, x - w * .06, y - w * .4, w * .1, w * .15, 4, (.95, .7, .15), 5); [dai(c, x - w * (.03 + i * .07), y - w * (.46 + i * .05) + SIN(t * 2 + i) * 4, w * (.035 + i * .012), (.9, .9, .92, .8), 0) for i in range(3)]
def dalga(c, y, t, h=80, col=(.15, .5, .75), W=1080, ust=(.9, .97, 1), alt=2000, hiz=2.5):
    c.new_path(); c.move_to(-20, alt); [c.line_to(x, y + SIN(x * .012 + t * hiz) * h * .3 + SIN(x * .027 - t * hiz * 1.4) * h * .15) for x in range(-20, W + 40, 20)]; c.line_to(W + 20, alt); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*ust); c.set_line_width(10); c.stroke()
def supurge(c, x, y, h, rot=0):
    with yer(c, x, y, rot): cizgi(c, [(0, -h), (0, -h * .1)], h * .05, KOYU); cizgi(c, [(0, -h), (0, -h * .1)], h * .03, (.75, .78, .85)); kutu(c, -h * .1, -h * .72, h * .2, h * .38, h * .06, (.85, .25, .25), h * .015); kutu(c, -h * .2, -h * .1, h * .4, h * .1, h * .03, (.3, .32, .38), h * .015)
def konfeti(c, t, n=60, W=1080, H=1920):
    r = random.Random(2)
    for i in range(n):
        a, b, v = r.uniform(0, W), r.uniform(-H, 0), r.uniform(500, 900); y = (b + t * v) % (H + 100) - 50
        with yer(c, a + SIN(t * 3 + i) * 30, y, t * r.uniform(2, 7)): c.rectangle(-12, -7, 24, 14); c.set_source_rgb(*r.choice([(1, .3, .3), (1, .85, .2), (.3, .8, .4), (.3, .6, 1), (.9, .4, .9)])); c.fill()
def pelerin(c, x, y, h, t, col=(.95, .75, .1)):
    c.new_path(); c.move_to(x - h * .08, y - h * .72); c.line_to(x + h * .08, y - h * .72); c.curve_to(x + h * .3, y - h * .5, x + h * (.3 + .04 * SIN(t * 6)), y - h * .2, x + h * (.34 + .05 * SIN(t * 7)), y - h * .1); c.curve_to(x + h * .1, y - h * .05 + 10 * SIN(t * 8), x - h * .1, y - h * .14, x - h * (.3 + .04 * SIN(t * 6)), y - h * .1); c.curve_to(x - h * .28, y - h * .3, x - h * .25, y - h * .5, x - h * .08, y - h * .72); c.close_path(); dol(c, col, h * .012)
def rozet(c, x, y, s, t, col=(.86, .13, .15), z=1):
    with yer(c, x, y, 0, z): c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(s); w = c.text_extents(t).x_advance; kutu(c, -w / 2 - s * .45, -s * .75, w + s * .9, s * 1.5, s * .4, col, 6); yazi(c, 0, s * .36, s, t, (1, 1, 1))
def kopek(c, x, y, h, t, ayna=False, col=(.72, .47, .25)):
    c.save(); c.translate(x, y); c.scale(-1 if ayna else 1, 1); k = h * .02
    for a in (-.42, -.28, .2, .34): cizgi(c, [(a * h, -h * .35), (a * h, -h * .03)], h * .13, KOYU); cizgi(c, [(a * h, -h * .35), (a * h, -h * .03)], h * .1, col)
    u = SIN(t * 16) * .25; cizgi(c, [(-h * .5, -h * .5), (-h * (.68 + u * .1), -h * (.75 + u * .1))], h * .09, KOYU); cizgi(c, [(-h * .5, -h * .5), (-h * (.68 + u * .1), -h * (.75 + u * .1))], h * .06, col); kutu(c, -h * .54, -h * .62, h * 1.0, h * .34, h * .16, col, k)
    dai(c, h * .5, -h * .8, h * .23, col, k); elp(c, h * .68, -h * .72, h * .15, h * .1, (.93, .8, .62), k); elp(c, h * .8, -h * .77, h * .045, h * .035, KOYU, 0); elp(c, h * .34, -h * .82, h * .08, h * .19, (.45, .27, .13), k, .25); dai(c, h * .56, -h * .87, h * .05, (1, 1, 1), 2); dai(c, h * .575, -h * .87, h * .025, KOYU, 0); c.restore()
