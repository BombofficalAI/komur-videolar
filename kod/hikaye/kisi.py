"""2D karakter iskeleti (pycairo): Kömür ve diğer insanlar. Birim: boy (h). y yukarı artar, ayak hizası 0.
kisi(c, x, gy, h, t, poz="dur", yuz="normal", tip="komur", yon=1, bak=(0,0), konus=False, el=None, don=0)
Dönüş: dict(bas=(x,y,r), sol=(x,y), sag=(x,y)) piksel cinsinden (eline nesne koymak için)."""
import math, cairo
SIN, COS, PI = math.sin, math.cos, math.pi
SIYAH = (.05, .05, .06); KIRMIZI = (.86, .13, .15); KIRMIZI_K = (.62, .07, .1); KOT = (.2, .42, .78); BEYAZ = (1, 1, 1)
TEN = [(.96, .8, .66), (.88, .68, .52), (.74, .53, .38), (.99, .86, .75)]

# tip: boy çarpanı, ten, üst, alt, saç stili/rengi, ek
TIP = {
    "komur": dict(k=1, komur=True, ust=KIRMIZI, alt=KOT),
    "komsu": dict(k=1.12, ten=TEN[1], ust=(.55, .62, .85), alt=(.55, .62, .85), sac="kel", sc=(.3, .22, .16), biyik=1, cizgi=1),
    "teyze": dict(k=.98, ten=TEN[0], ust=(.55, .3, .5), alt=(.32, .24, .36), etek=1, sac="topuz", sc=(.72, .7, .68), gozluk=1),
    "anne": dict(k=1.05, ten=TEN[0], ust=(.2, .6, .55), alt=(.25, .28, .4), sac="uzun", sc=(.32, .18, .1)),
    "baba": dict(k=1.15, ten=TEN[1], ust=(.36, .5, .34), alt=(.36, .32, .28), sac="kisa", sc=(.2, .15, .12), biyik=1),
    "adam": dict(k=1.12, ten=TEN[2], ust=(.95, .7, .2), alt=(.22, .25, .32), sac="kisa", sc=(.1, .08, .07)),
    "kiz": dict(k=.95, ten=TEN[0], ust=(.95, .55, .6), alt=(.3, .4, .65), sac="kuyruk", sc=(.45, .25, .12)),
    "genc": dict(k=1.05, ten=TEN[1], ust=(.3, .7, .85), alt=(.2, .22, .28), sac="kivir", sc=(.15, .1, .08)),
    "dede": dict(k=1.0, ten=TEN[3], ust=(.5, .42, .34), alt=(.3, .28, .28), sac="kel", sc=(.88, .88, .88), biyik=1, gozluk=1),
    "takim": dict(k=1.12, ten=TEN[0], ust=(.2, .23, .33), alt=(.2, .23, .33), sac="kisa", sc=(.25, .18, .12), kravat=(.8, .2, .2)),
    "patron": dict(k=1.12, ten=TEN[1], ust=(.45, .12, .15), alt=(.18, .18, .22), sac="kel", sc=(.35, .3, .28), kravat=(.95, .8, .3)),
    "sofor": dict(k=1.1, ten=TEN[1], ust=(.3, .45, .6), alt=(.25, .25, .3), sac="kisa", sc=(.15, .12, .1), biyik=1, sapka=(.2, .25, .35)),
    "kurye": dict(k=1.08, ten=TEN[2], ust=(.98, .55, .1), alt=(.2, .2, .25), sac="kisa", sc=(.1, .08, .07), sapka=(.98, .55, .1)),
    "pazarci": dict(k=1.12, ten=TEN[1], ust=(.92, .92, .88), alt=(.3, .35, .45), sac="kisa", sc=(.2, .15, .1), biyik=1, onluk=(.2, .55, .35)),
    "ogretmen": dict(k=1.1, ten=TEN[0], ust=(.45, .35, .6), alt=(.25, .22, .3), sac="topuz", sc=(.35, .2, .12), gozluk=1),
    "bakkal75": dict(k=1.12, ten=TEN[1], ust=(.82, .62, .35), alt=(.4, .3, .25), sac="kisa", sc=(.15, .1, .08), biyik=1, onluk=(.9, .9, .85)),
    "esnaf": dict(k=1.12, ten=TEN[1], ust=(.45, .2, .3), alt=(.3, .3, .2), sac="yok", sc=(.1, .08, .07), biyik=1, fes=1),
    "astronot": dict(k=1.12, ten=TEN[0], ust=(.93, .94, .97), alt=(.93, .94, .97), sac="kisa", sc=(.2, .15, .1), kask=1),
    "mumya": dict(k=1.1, ten=(.92, .88, .76), ust=(.9, .86, .74), alt=(.86, .81, .68), sac="yok", sc=(.7, .65, .5), cizgi=1, sargi=1),
    "babaay": dict(k=1.15, ten=TEN[1], ust=(.93, .94, .97), alt=(.93, .94, .97), sac="kisa", sc=(.2, .15, .12), biyik=1, kask=1),
    "dedeay": dict(k=1.0, ten=TEN[3], ust=(.9, .88, .8), alt=(.9, .88, .8), sac="kel", sc=(.88, .88, .88), biyik=1, gozluk=1, kask=1),
    "eski": dict(k=1.1, ten=TEN[1], ust=(.5, .45, .7), alt=(.35, .33, .3), sac="uzun", sc=(.45, .4, .36), sakal=1),
}

def _ik(a, b, l1, l2, yon):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1e-6; d2 = min(d, (l1 + l2) * .999)
    if d > d2: b = (a[0] + dx * d2 / d, a[1] + dy * d2 / d); dx, dy, d = b[0] - a[0], b[1] - a[1], d2
    ca = max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))); an = math.atan2(dy, dx) + yon * math.acos(ca)
    return (a[0] + COS(an) * l1, a[1] + SIN(an) * l1), b

# poz: sol el, sağ el, sol ayak, sağ ayak, kalça y, gövde eğimi, baş (dx, dy)
def poz_al(ad, t, yon=1):
    P = dict(bl=1, L=(-.155, .45), R=(.155, .45), a=(-.09, 0), b=(.09, 0), k=.43, e=0., bas=(0, 0), dl=1, dr=-1)
    s = SIN(t * 2.2) * .008; P["L"] = (-.155, .45 + s); P["R"] = (.155, .45 - s)
    g = lambda **k: P.update(k)
    if ad == "yuru" or ad == "kos":
        w = 7.5 if ad == "yuru" else 13; g_ = .13 if ad == "yuru" else .2; u = t * w; al = .05 if ad == "yuru" else .12
        g(a=(g_ * SIN(u), max(0, COS(u)) * al), b=(-g_ * SIN(u), max(0, -COS(u)) * al), k=.42 + abs(SIN(u)) * .012,
          L=(-.1 - .13 * SIN(u), .5 + (.05 if ad == "kos" else 0)), R=(.1 + .13 * SIN(u), .5 + (.05 if ad == "kos" else 0)), e=.05 * yon if ad == "yuru" else .16 * yon)
    elif ad == "salla": g(R=(.24 + .05 * SIN(t * 9), .86), dr=1)
    elif ad == "goster": g(R=(.32, .72) , dr=-1)
    elif ad == "yukari": g(R=(.2, .98), dr=1, bas=(0, .01))
    elif ad == "kollar": b = SIN(t * 6) * .02; g(L=(-.22, .93 + b), R=(.22, .93 - b), dl=-1, dr=1)
    elif ad == "bas": g(L=(-.125, .86), R=(.125, .86), dl=-1, dr=1)
    elif ad == "tut": g(L=(-.075, .6), R=(.075, .6), dl=1, dr=-1)
    elif ad == "uzat": g(L=(.2, .62), R=(.3, .64), dl=1, dr=-1)
    elif ad == "tek": g(R=(.24, .63), dr=-1)
    elif ad == "tasi": g(L=(-.13, 1.02), R=(.13, 1.02), dl=-1, dr=1)
    elif ad == "dusun": g(R=(.045, .755), L=(-.03, .56), dr=-1, dl=1)
    elif ad == "kulak": g(R=(.13, .88), dr=1, e=.06 * yon)
    elif ad == "bel": g(L=(-.09, .47), R=(.09, .47), dl=1, dr=-1); P["L"] = (-.085, .475); P["R"] = (.085, .475)
    elif ad == "omuz": g(L=(-.22, .62), R=(.22, .62), dl=-1, dr=1, bas=(0, -.012))
    elif ad == "kavus": g(L=(.07, .585), R=(-.07, .56), dl=1, dr=-1)
    elif ad == "cek": u = SIN(t * 5) * .04; g(L=(.17 + u, .58), R=(.23 + u, .62), e=-.2 - u, a=(-.16, 0), b=(.13, 0), k=.39)
    elif ad == "it": g(L=(.22, .64), R=(.25, .7), e=.2, a=(-.18, 0), b=(.08, 0), k=.4)
    elif ad == "otur": g(alcak=1, k=.24, bl=.66, a=(-.12, 0), b=(.12, 0), L=(-.115, .3), R=(.115, .3))
    elif ad == "yatak": g(alcak=1, k=.2, a=(.34, .15), b=(.38, .15), L=(-.13, .24), R=(.15, .25))
    elif ad == "comel": g(alcak=1, k=.24, bl=.86, a=(-.13, 0), b=(.12, 0), L=(.02, .2), R=(.24, .16), e=.22)
    elif ad == "zipla": u = abs(SIN(t * 5.5)); g(a=(-.1, u * .14), b=(.1, u * .14), k=.42 + u * .15, L=(-.22, .95 + u * .13), R=(.22, .95 + u * .13), dl=-1, dr=1)
    elif ad == "uc": g(L=(-.26, .8 + .03 * SIN(t * 5)), R=(.26, .8 - .03 * SIN(t * 5)), a=(-.14, .03 + .03 * SIN(t * 6)), b=(.14, .03 - .03 * SIN(t * 6)), dl=-1, dr=1)
    elif ad == "dus": g(L=(-.24, 1.0 + .03 * SIN(t * 15)), R=(.24, 1.0 - .03 * SIN(t * 15)), a=(-.16, .1 + .03 * SIN(t * 13)), b=(.16, .1 - .03 * SIN(t * 13)), dl=-1, dr=1)
    elif ad == "tirman": u = t * 5; g(L=(-.12, .92 + .07 * SIN(u)), R=(.12, .92 - .07 * SIN(u)), a=(-.09, .06 - .06 * SIN(u)), b=(.09, .06 + .06 * SIN(u)), dl=-1, dr=1)
    elif ad == "kaz": u = abs(SIN(t * 4)); g(L=(.1, .42 + .16 * u), R=(.2, .3 + .2 * u), e=.22, a=(-.14, 0), b=(.12, 0), k=.4)
    elif ad == "silk": u = SIN(t * 14) * .05; g(L=(-.16, .66 + u), R=(.16, .66 + u), dl=1, dr=-1)
    elif ad == "mirilda": g(R=(.07, .72), dr=-1)
    elif ad == "yirt": u = min(1, t * 1.6); g(L=(-.05 - .17 * u, .78), R=(.05 + .17 * u, .8 + .06 * u), dl=-1, dr=1)
    return P

def karistir(p, q, u):
    m = lambda a, b: tuple(i + (j - i) * u for i, j in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * u
    return {k: (q[k] if k in ("dl", "dr", "alcak") or k not in p else m(p[k], q[k])) for k in q}

def _uzuv(c, pts, w, col, ol, hale):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, k in ((w + ol * hale, BEYAZ), (w + ol * 2, SIYAH), (w, col)):
        if lw == w + ol * hale and hale <= 2: continue
        c.move_to(*pts[0]); c.line_to(*pts[1]); c.line_to(*pts[2]); c.set_line_width(lw); c.set_source_rgb(*k); c.stroke()

def _elips(c, x, y, rx, ry):
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * PI); c.restore()

def kisi(c, x, gy, h, t, poz="dur", yuz="normal", tip="komur", yon=1, bak=(0, 0), konus=False, don=0, faz=0, poz2=None, gec=0, ayna=False):
    T = TIP[tip]; h = h * T["k"]; t = t + faz; K = T.get("komur"); ol = max(1.2, .0065 * h); hale = 6.4 if K else 2
    P = poz if isinstance(poz, dict) else poz_al(poz, t, yon); bl = P.get("bl", 1)
    if poz2: P = karistir(P, poz_al(poz2, t, yon), gec)
    c.save(); c.translate(x, gy)
    if don: c.translate(0, -.5 * h); c.rotate(don); c.translate(0, .5 * h)
    if ayna: c.scale(-1, 1)
    kx, ky = 0, P["k"]; e = P["e"]; up = lambda px, py: (px * COS(e) + (py - ky) * SIN(e), ky + (py - ky) * COS(e) - px * SIN(e))
    X = lambda p: (p[0] * h, -p[1] * h); dk = (ky - .43) if P.get("alcak") else 0; omuz_y = .72 + dk
    # bacaklar
    for s_, ay in ((-1, P["a"]), (1, P["b"])):
        kal = (s_ * .036, ky); diz, ay2 = _ik(kal, (ay[0], ay[1] + .045), .197 * bl, .197 * bl, s_ if poz not in ("yuru", "kos") else yon)
        if not T.get("etek"): _uzuv(c, [X(kal), X(diz), X(ay2)], .078 * h, T["alt"], ol, hale)
        else: _uzuv(c, [X(kal), X(diz), X(ay2)], .05 * h, T["ten"], ol, 2)
        ax, ayy = X((ay2[0], ay2[1] - .045)); d = yon if poz in ("yuru", "kos") else s_
        c.save(); c.translate(ax, ayy); c.scale(d, 1); ax = ayy = 0; d = 1
        c.new_path(); c.move_to(ax - .035 * h, ayy); c.curve_to(ax - .045 * h, ayy - .06 * h, ax + .03 * h, ayy - .065 * h, ax + .04 * h * d, ayy - .045 * h)
        c.curve_to(ax + (.09 * d) * h, ayy - .04 * h, ax + .1 * d * h, ayy - .012 * h, ax + .085 * d * h, ayy); c.close_path()
        c.set_source_rgb(*BEYAZ) if K else c.set_source_rgb(*SIYAH); c.set_line_width(ol * (4 if K else 2)); c.stroke_preserve()
        c.set_source_rgb(*((.97, .97, .98) if K or tip == "astronot" else (.2, .17, .16))); c.fill_preserve(); c.set_source_rgb(*SIYAH); c.set_line_width(ol); c.stroke()
        if K:
            for q in (0, 1): c.move_to(ax + d * (.012 + q * .018) * h, ayy - (.05 - q * .006) * h); c.line_to(ax + d * (.03 + q * .018) * h, ayy - (.04 - q * .004) * h)
            c.set_line_width(ol * .9); c.set_source_rgb(.6, .62, .68); c.stroke()
        c.restore()
    # gövde
    def govde():
        c.new_path(); w1, w2 = .088, (.13 if T.get("etek") else .08); alt_ = -.12 if T.get("etek") else -.035
        a = X(up(-w1, omuz_y - .02)); b = X(up(w1, omuz_y - .02)); m1 = X(up(-w1 * .6, omuz_y + .017)); m2 = X(up(w1 * .6, omuz_y + .017)); q1 = X(up(w2, ky + alt_)); q2 = X(up(-w2, ky + alt_))
        c.move_to(*a); c.curve_to(*X(up(-w1, omuz_y + .012)), *m1, *X(up(0, omuz_y + .017))); c.curve_to(*m2, *X(up(w1, omuz_y + .012)), *b); c.line_to(*q1); c.line_to(*q2); c.close_path()
    govde(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if K: c.set_source_rgb(*BEYAZ); c.set_line_width(ol * 6.2); c.stroke_preserve()
    c.set_source_rgb(*SIYAH); c.set_line_width(ol * 2.2); c.stroke_preserve(); c.set_source_rgb(*T["ust"]); c.fill()
    koyu = tuple(v * .72 for v in T["ust"]); c.save(); govde(); c.clip()
    c.move_to(*X(up(-.2, ky - .02))); c.line_to(*X(up(.2, ky - .02))); c.set_source_rgb(*koyu); c.set_line_width(.03 * h); c.stroke()
    if T.get("cizgi"):
        for i in range(-3, 4): c.move_to(*X(up(i * .028, ky - .1))); c.line_to(*X(up(i * .028, .8))); c.set_source_rgba(1, 1, 1, .45); c.set_line_width(.007 * h); c.stroke()
    if T.get("onluk"): c.set_source_rgb(*T["onluk"]); a, b = X(up(-.055, .64)), X(up(.075, ky - .1)); c.rectangle(a[0], a[1], b[0] - a[0] - .02 * h, b[1] - a[1]); c.fill()
    if T.get("kravat"):
        c.move_to(*X(up(-.03, .74))); c.line_to(*X(up(.03, .74))); c.line_to(*X(up(0, .62))); c.close_path(); c.set_source_rgb(*BEYAZ); c.fill()
        c.move_to(*X(up(-.01, .73))); c.line_to(*X(up(.01, .73))); c.line_to(*X(up(.017, .56))); c.line_to(*X(up(0, .53))); c.line_to(*X(up(-.017, .56))); c.close_path(); c.set_source_rgb(*T["kravat"]); c.fill()
    c.restore()
    # baş
    r = .125 * h / (1 if K else 1.06); bx, by = X(up(P["bas"][0], .875 + dk + P["bas"][1])); by += SIN(t * 2.2) * .002 * h; bak_ = (yon * .1 + bak[0] * .16, -bak[1] * .16)
    c.save(); c.translate(bx, by); c.rotate(e * .5)
    if not K:
        c.rectangle(-.032 * h, r * .6, .064 * h, r * .7); c.set_source_rgb(*T["ten"]); c.fill()
        _sac(c, T, r, ol, arka=True)
    if K: c.arc(0, 0, r + ol * 1.9, 0, 2 * PI); c.set_source_rgb(*BEYAZ); c.fill()
    c.arc(0, 0, r, 0, 2 * PI); c.set_source_rgb(*(SIYAH if K else T["ten"])); c.fill_preserve()
    if not K: c.set_source_rgb(*SIYAH); c.set_line_width(ol * 2); c.stroke()
    else: c.new_path()
    if poz != "arka": _yuz(c, r, t, yuz, K, T, bak_, konus)
    if not K: _sac(c, T, r, ol, arka=False)
    c.restore()
    # kollar
    eller = {}
    for ad_, s_, el, dd in (("sol", -1, P["L"], P["dl"]), ("sag", 1, P["R"], P["dr"])):
        o = up(s_ * .072, omuz_y - .022); hedef = up(*el); dir_, el2 = _ik(o, hedef, .15, .15, -dd)
        _uzuv(c, [X(o), X(dir_), X(el2)], .052 * h, T["ust"], ol, hale if K else 2)
        ex, ey = X(el2); c.arc(ex, ey, .031 * h, 0, 2 * PI)
        if K: c.set_source_rgb(*BEYAZ); c.set_line_width(ol * 3.4); c.stroke_preserve(); c.set_source_rgb(*SIYAH); c.fill()
        else: c.set_source_rgb(*SIYAH); c.set_line_width(ol * 1.8); c.stroke_preserve(); c.set_source_rgb(*T["ten"]); c.fill()
        eller[ad_] = c.user_to_device(ex, ey)
    bd = c.user_to_device(bx, by); c.restore()
    inv = lambda p: c.device_to_user(*p)
    return dict(bas=(*inv(bd), r), sol=inv(eller["sol"]), sag=inv(eller["sag"]), h=h)

def _sac(c, T, r, ol, arka):
    s, k = T.get("sac"), T.get("sc", (0, 0, 0)); c.set_source_rgb(*k); kn = lambda: (c.set_source_rgb(*SIYAH), c.set_line_width(ol * 1.8), c.stroke_preserve(), c.set_source_rgb(*k), c.fill())
    if arka:
        if s == "uzun": c.new_path(); c.arc(0, -.05 * r, 1.13 * r, PI, 0); c.line_to(1.12 * r, 1.25 * r); c.line_to(-1.12 * r, 1.25 * r); c.close_path(); kn()
        if s == "topuz": c.arc(0, -1.2 * r, .42 * r, 0, 2 * PI); kn()
        if s == "kuyruk": c.new_path(); c.move_to(-.6 * r, -.6 * r); c.curve_to(-2 * r, -.9 * r, -1.9 * r, .5 * r, -1.45 * r, .9 * r); c.curve_to(-1.5 * r, .2 * r, -1.1 * r, .1 * r, -.8 * r, .1 * r); c.close_path(); kn()
        if T.get("kask"): c.arc(0, 0, 1.38 * r, 0, 2 * PI); c.set_source_rgb(*SIYAH); c.set_line_width(ol * 2); c.stroke_preserve(); c.set_source_rgb(.93, .94, .97); c.fill()
        return
    if s in ("kisa", "uzun", "topuz", "kuyruk"):
        c.new_path(); c.arc(0, 0, 1.03 * r, PI * 1.02, PI * 1.98); c.curve_to(.6 * r, -.42 * r, .25 * r, -.62 * r, 0, -.55 * r) if s != "kisa" else c.curve_to(.8 * r, -.45 * r, .3 * r, -.6 * r, -.1 * r, -.5 * r); c.curve_to(-.4 * r, -.5 * r, -.8 * r, -.35 * r, -1.03 * r, -.06 * r); c.close_path(); kn()
    if s == "kivir":
        for i in range(8): a = PI * (1.0 + i / 7); c.arc(COS(a) * .92 * r, SIN(a) * .92 * r - .1 * r, .33 * r, 0, 2 * PI); c.set_source_rgb(*k); c.fill()
    if s == "kel":
        for d in (-1, 1): _elips(c, d * .95 * r, -.02 * r, .16 * r, .34 * r); c.set_source_rgb(*k); c.fill()
    if T.get("biyik"): c.new_path(); c.move_to(.06 * r, .24 * r); c.curve_to(.3 * r, .16 * r, .5 * r, .3 * r, .56 * r, .46 * r); c.curve_to(.3 * r, .42 * r, .2 * r, .42 * r, .06 * r, .36 * r); c.curve_to(-.08 * r, .42 * r, -.2 * r, .42 * r, -.44 * r, .46 * r); c.curve_to(-.38 * r, .3 * r, -.18 * r, .16 * r, .06 * r, .24 * r); c.set_source_rgb(*(k if T["sac"] != "yok" else (.1, .08, .07))); c.fill()
    if T.get("sakal"): c.new_path(); c.arc(0, 0, 1.0 * r, PI * .05, PI * .95); c.curve_to(-.6 * r, 1.9 * r, .6 * r, 1.9 * r, .99 * r, .16 * r); c.close_path(); c.set_source_rgb(*k); c.fill(); _elips(c, .05 * r, .5 * r, .2 * r, .08 * r); c.set_source_rgb(.4, .12, .12); c.fill()
    if T.get("sargi"):
        c.set_source_rgb(.62, .57, .44); c.set_line_width(.05 * r)
        for q in (-.82, -.6, -.42, .3, .72): w_ = math.sqrt(max(0, 1 - q * q)) * r; c.move_to(-w_, q * r); c.line_to(w_, (q - .1) * r)
        c.stroke()
    if T.get("gozluk"):
        c.set_source_rgb(.12, .1, .1); c.set_line_width(.055 * r)
        for d in (-1, 1): c.new_sub_path(); c.arc(d * .37 * r + .08 * r, -.05 * r, .31 * r, 0, 2 * PI)
        c.stroke()
    if T.get("sapka"):
        c.new_path(); c.arc(0, -.32 * r, 1.0 * r, PI, 0); c.close_path(); c.set_source_rgb(*SIYAH); c.set_line_width(ol * 2); c.stroke_preserve(); c.set_source_rgb(*T["sapka"]); c.fill(); _elips(c, .45 * r, -.33 * r, .85 * r, .13 * r); c.set_source_rgb(*[v * .7 for v in T["sapka"]]); c.fill()
    if T.get("fes"):
        c.new_path(); c.move_to(-.72 * r, -.5 * r); c.line_to(-.55 * r, -1.5 * r); c.line_to(.55 * r, -1.5 * r); c.line_to(.72 * r, -.5 * r); c.close_path(); c.set_source_rgb(*SIYAH); c.set_line_width(ol * 2); c.stroke_preserve(); c.set_source_rgb(.72, .1, .12); c.fill()
        c.move_to(0, -1.5 * r); c.line_to(.62 * r, -1.35 * r); c.line_to(.66 * r, -.9 * r); c.set_source_rgb(.1, .1, .1); c.set_line_width(.07 * r); c.stroke()
    if T.get("kask"): c.arc(0, 0, 1.2 * r, 0, 2 * PI); c.set_source_rgba(.6, .8, 1, .25); c.fill(); c.arc(-.35 * r, -.35 * r, .7 * r, PI * 1.05, PI * 1.45); c.set_source_rgba(1, 1, 1, .8); c.set_line_width(.09 * r); c.stroke()

def _yuz(c, r, t, y, K, T, bak, konus):
    """y: normal mutlu guler saskin korku kizgin uzgun uyku supheli yorgun"""
    kapak = SIYAH if K else T["ten"]; ciz = BEYAZ if K else (.14, .08, .08); gx, gy = bak[0] * r, bak[1] * r; c.set_line_cap(cairo.LINE_CAP_ROUND)
    buyuk = {"saskin": 1.22, "korku": 1.28}.get(y, 1.0) * (1 if K else .86); ew, eh = .25 * r * buyuk, .33 * r * buyuk; pr = {"saskin": .11, "korku": .075}.get(y, .135) * r; kirp = (t % 3.7) < .11
    for s in (-1, 1):
        ex, ey = s * .37 * r + gx, -.06 * r + gy * .5
        if y == "uyku" or (kirp and y not in ("guler",)):
            c.new_path(); c.arc(ex, ey - .06 * r, .19 * r, .15 * PI, .85 * PI); c.set_source_rgb(*ciz); c.set_line_width(.085 * r); c.stroke(); continue
        if y == "guler": c.new_path(); c.arc(ex, ey + .1 * r, .19 * r, PI * 1.1, PI * 1.9); c.set_source_rgb(*ciz); c.set_line_width(.1 * r); c.stroke(); continue
        _elips(c, ex, ey, ew, eh); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.save(); c.clip()
        px, py = ex + bak[0] * .75 * r, ey + bak[1] * .9 * r + .02 * r
        c.arc(px, py, pr, 0, 2 * PI); c.set_source_rgb(0, 0, 0); c.fill(); c.arc(px + pr * .4, py - pr * .4, pr * .32, 0, 2 * PI); c.set_source_rgb(1, 1, 1); c.fill()
        ic = -s
        def lid(a, b):
            c.move_to(ex + ic * ew * 1.3, ey + a); c.line_to(ex - ic * ew * 1.3, ey + b); c.line_to(ex - ic * ew * 1.3, ey - eh * 1.6); c.line_to(ex + ic * ew * 1.3, ey - eh * 1.6); c.close_path(); c.set_source_rgb(*kapak); c.fill()
        if y == "kizgin": lid(-.05 * eh, -.95 * eh)
        elif y == "uzgun": lid(-1.05 * eh, -.2 * eh)
        elif y == "yorgun": lid(-.05 * eh, -.05 * eh)
        elif y == "supheli": lid(*((-.1 * eh, -.1 * eh) if s < 0 else (-.75 * eh, -.95 * eh)))
        elif y == "mutlu": _elips(c, ex, ey + eh * 1.05, ew * 1.5, eh * .6); c.set_source_rgb(*kapak); c.fill()
        c.restore()
        if not K:
            _elips(c, ex, ey, ew, eh); c.set_source_rgb(.1, .08, .08); c.set_line_width(.035 * r); c.stroke()
            ky = ey - eh * 1.35; k1, k2 = {"kizgin": (.16, -.1), "uzgun": (-.14, .1), "saskin": (-.12, -.12), "korku": (-.2, 0), "supheli": (.06, -.06) if s < 0 else (-.12, -.16)}.get(y, (0, 0))
            c.move_to(ex + ic * .24 * r, ky + k1 * r); c.line_to(ex - ic * .24 * r, ky + k2 * r); c.set_source_rgb(*[v * .8 for v in T.get("sc", (.1, .1, .1))] if T.get("sc", (0,))[0] < .6 else (.6, .6, .6)); c.set_line_width(.09 * r); c.stroke()
    mx, my = gx * .8 + .02 * r, .47 * r + gy * .4
    if konus and y != "uyku":
        a = (.35 + .65 * abs(SIN(t * 11) * SIN(t * 7.3 + 1))); _elips(c, mx, my + .05 * r, .19 * r, .03 * r + .17 * r * a); c.set_source_rgb(.45, .05, .09); c.fill_preserve(); c.set_source_rgb(*ciz); c.set_line_width(.045 * r); c.stroke(); return
    c.set_source_rgb(*ciz); c.set_line_width(.075 * r); c.new_path()
    if y == "guler": c.move_to(mx - .32 * r, my - .05 * r); c.curve_to(mx - .3 * r, my + .42 * r, mx + .3 * r, my + .42 * r, mx + .32 * r, my - .05 * r); c.close_path(); c.set_source_rgb(.55, .05, .1); c.fill_preserve(); c.set_source_rgb(*ciz); c.set_line_width(.05 * r); c.stroke()
    elif y == "mutlu": c.arc(mx, my - .1 * r, .26 * r, .15 * PI, .85 * PI); c.stroke()
    elif y in ("saskin",): _elips(c, mx, my + .08 * r, .11 * r, .15 * r); c.stroke()
    elif y == "korku":
        for i in range(7): (c.move_to if i == 0 else c.line_to)(mx + (i - 3) * .09 * r, my + (.05 if i % 2 else -.03) * r)
        c.stroke()
    elif y in ("uzgun", "kizgin"): c.arc(mx, my + .25 * r, .22 * r, PI * 1.2, PI * 1.8); c.stroke()
    elif y == "supheli": c.move_to(mx - .16 * r, my + .05 * r); c.line_to(mx + .18 * r, my - .03 * r); c.stroke()
    elif y == "uyku": _elips(c, mx, my, .07 * r, .06 * r + .02 * r * SIN(t * 2)); c.stroke()
    else: c.move_to(mx - .14 * r, my); c.line_to(mx + .14 * r, my); c.stroke()

if __name__ == "__main__":
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 2000, 1500); c = cairo.Context(s); c.set_source_rgb(.45, .55, .62); c.paint()
    pz = "dur yuru kos salla goster yukari kollar bas tut uzat tek tasi dusun kulak bel omuz kavus cek it otur yatak comel zipla uc dus tirman kaz silk yirt".split(); yz = "normal mutlu guler saskin korku kizgin uzgun uyku supheli yorgun".split()
    for i, p in enumerate(pz): kisi(c, 70 + (i % 15) * 130, 320 + (i // 15) * 330, 230, .37, p, yz[i % 10]); c.move_to(40 + (i % 15) * 130, 345 + (i // 15) * 330); c.set_source_rgb(1, 1, 1); c.set_font_size(18); c.show_text(p)
    for i, k in enumerate(TIP): kisi(c, 60 + i * 101, 1080, 230, 1.0, "dur" if i % 2 else "goster", yz[i % 10], k, konus=i % 3 == 0); c.move_to(20 + i * 101, 1110); c.set_source_rgb(1, 1, 1); c.show_text(k)
    kisi(c, 300, 1460, 330, 1, "tut", "mutlu"); kisi(c, 600, 1460, 330, 1, "dur", "supheli", bak=(1, 1)); kisi(c, 900, 1460, 330, 1, "dur", "korku", "teyze", yon=-1); kisi(c, 1300, 1460, 330, .5, "yatak", "uyku", don=0)
    s.write_to_png("/tmp/kisi.png")
