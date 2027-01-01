import math, random, esya as E, cairo
SIN, COS, PI = math.sin, math.cos, math.pi
def korkuluk(g):
    c = g.c; Y = g.P(0, -.35, .95)[1]; [E.cizgi(c, [(x, Y), (x, 2000)], 16, (.2, .22, .28), False) for x in range(-20, 1130, 95)]; E.kutu(c, -40, Y - 22, 1160, 44, 14, (.26, .28, .35), 6); return Y
def golge_kisi(g, f, a=.96, col=(.01, .01, .03)):
    """f() ile çizilenleri kapkara siluet yapar."""
    c = g.c; c.push_group(); f(); c.set_operator(cairo.OPERATOR_IN); c.identity_matrix(); c.set_source_rgb(*col); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint_with_alpha(a)
def raf(g, kat=6, n=5, kay=0., s=170):
    """Koli rafları (kargo deposu duvarı)."""
    c = g.c; r = random.Random(3)
    for j in range(kat):
        y = 560 + j * 190
        for i in range(-1, n + 2): x = (i * 232 + kay * (1 if j % 2 else -1) * 60 + (j % 2) * 90); E.koli(c, x, y - s * .36, s * r.uniform(.8, 1.05), "")
        E.kutu(c, -20, y, 1120, 20, 2, (.32, .38, .46), 4)
def bozuk(g, cx, cy, w, h, n=150, tohum=5, s=34):
    """Bozuk para dağı."""
    r = random.Random(tohum); L = [(r.random() ** .55, r.uniform(-.97, .97), r.uniform(.8, 1.2), r.randrange(3)) for _ in range(n)]
    E.yol(g.c, [(cx - w / 2, cy + 60), (cx - w * .36, cy - h * .28), (cx - w * .16, cy - h * .68), (cx, cy - h), (cx + w * .17, cy - h * .66), (cx + w * .35, cy - h * .3), (cx + w / 2, cy + 60)], (.72, .5, .16), 8)
    for v, q, k, t in sorted(L): x, y = cx + q * w / 2 * v, cy - h * (1 - v); E.elp(g.c, x, y, s * k, s * k * .62, [(.95, .78, .3), (.8, .82, .86), (.85, .55, .3)][t], 3, q); E.elp(g.c, x, y, s * k * .6, s * k * .34, [(1, .88, .5), (.92, .93, .96), (.95, .7, .45)][t], 0, q)
def sira_kisiler(g, n, yon=1, yuz=("yorgun", "uyku", "normal"), tohum=3, x0=-1.1, x1=1.1, y0=.3, y1=2.6, kay=0):
    """Arkaya doğru uzanan kuyruk."""
    tp = ["adam", "teyze", "genc", "dede", "anne", "takim", "kiz", "baba", "sofor", "ogretmen"]; r = random.Random(tohum); r.shuffle(tp)
    for i in range(n - 1, -1, -1): u = i / max(1, n - 1); g.k(x0 + (x1 - x0) * u + kay, y0 + (y1 - y0) * u, tip=tp[i % len(tp)], poz=["dur", "kavus", "tut", "bel"][i % 4], yuz=yuz[i % len(yuz)], faz=i * .7)
