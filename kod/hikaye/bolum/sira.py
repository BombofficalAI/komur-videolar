from motor import *
MUZIK = "holizna_make_funk"
D = lambda g: -g.t      # donmuş kişi
def kasa(g, y=.9): pass
def s1(g):
    g.k(.72, .9, tip="ogretmen", yuz="yorgun", faz=D(g))
    for i, (tp, x, y) in enumerate([("adam", .1, .75), ("teyze", -.18, .5), ("genc", -.45, .2)]): g.k(x, y, tip=tp, poz="tut" if i else "uzat", yuz=["normal", "supheli", "yorgun"][i], faz=D(g) + 1)
    g.k(-.72, -.15, poz="dur", yuz="yorgun" if g.t < 1.4 else "kizgin")
def s2(g):
    for i in range(6):
        x = -1.6 + ((g.t * 2.6 + i * .62) % 3.7); g.k(x, .75, tip=["adam", "kiz", "teyze", "genc", "dede", "anne"][i], poz="kos", yuz="guler", faz=i * .3)
    g.k(.45, .1, tip="takim", yuz="yorgun", faz=D(g)); g.k(-.25, -.1, poz="bas" if g.t > 1 else "omuz", yuz="saskin")
def s3(g):
    c = g.c
    for i, (x, y, w, k) in enumerate([(-.9, 6, 0, (.9, .7, .2)), (.9, 5, 0, (.3, .6, .85)), (-.75, 2.6, 0, (.4, .7, .45)), (.95, 2.2, 0, (.9, .9, .92))]):
        X, Y = g.P(x, y); arka(c, X, Y, g.m(x, y) * 1.75, k)
    X, Y = g.P(0, .4); s = g.m(0, .4); arka(c, X, Y, s * 2.0, (.86, .13, .15), lambda: g.k(px=(X, Y + s * .28, s * 1.7), yuz="saskin" if g.t < 1.3 else "korku", poz="dur"))
def arka(c, x, y, w, col, ic=None):      # arabanın arkadan görünüşü
    [E.kutu(c, x + d * w * .34 - w * .08, y - w * .16, w * .16, w * .17, w * .03, (.12, .12, .14), 3) for d in (-1, 1)]
    if ic: c.save(); E.yuvar(c, x - w * .36, y - w * .78, w * .72, w * .42, w * .08); c.set_source_rgb(.55, .7, .8); c.fill_preserve(); c.clip(); ic(); c.restore()
    c.new_path(); c.move_to(x - w * .5, y - w * .42); c.line_to(x - w * .38, y - w * .8); c.line_to(x + w * .38, y - w * .8); c.line_to(x + w * .5, y - w * .42)
    if not ic: c.close_path(); E.dol(c, (.55, .7, .8), w * .02)
    else: c.set_source_rgb(*E.KOYU); c.set_line_width(w * .07); c.stroke_preserve(); c.set_source_rgb(*col); c.set_line_width(w * .045); c.stroke()
    E.kutu(c, x - w * .5, y - w * .44, w, w * .32, w * .06, col, w * .02); [E.kutu(c, x + d * w * .4 - w * .06, y - w * .38, w * .12, w * .09, w * .02, (1, .25, .15), 2) for d in (-1, 1)]; E.kutu(c, x - w * .13, y - w * .26, w * .26, w * .08, w * .01, (1, 1, 1), 2)
def s4(g): g.k(.5, 0, poz="dusun", yuz="supheli", ayna=True); g.k(-.4, .1, tip="patron", poz="uzat" if g.t > 1 else "salla", yuz="mutlu")
def s5(g):
    x = min(1, g.t / 1.1); y = g.sh.yer; Y = g.P(0, 0)[1]; c = g.c
    on = 1920 * (.60 + .0) if x >= 1 else 0
    c.save(); X = -900 + 1150 * yum(x); c.translate(X - 200, 0); c.new_path(); c.move_to(-900, 2000); c.line_to(-900, 900); c.curve_to(-300, 760, 150, 820, 330, 1010); c.curve_to(430, 1120, 360, 1200, 290, 1180); c.curve_to(330, 1330, 280, 1600, 420, 2000); c.close_path(); c.set_source_rgb(.16, .5, .76); c.fill_preserve(); c.set_source_rgb(.92, .97, 1); c.set_line_width(22); c.stroke()
    for i in range(4): E.cizgi(c, [(-300 + i * 60, 1050 + i * 180), (60 + i * 60, 1010 + i * 180), (240 + i * 20, 1090 + i * 180)], 12, (.6, .82, .95))
    c.restore(); g.k(.5, -.2, poz="dur" if g.t > 1.2 else "kavus", yuz="yorgun" if g.t > 1.4 else "korku", yon=-1)
    if g.t > 1.2: E.rozet(c, 760, 760, 54, g.L("SIRADA: SEL", "NEXT: FLOOD"), (.16, .5, .76), geri((g.t - 1.2) / .25))
def s6(g):
    c = g.c; u = yum(g.t / 1.0); Y = g.P(0, 1.2)[1]
    def lav(k, col, d): c.new_path(); c.move_to(540 - 60 * k, 620); c.curve_to(480 - 60 * k, 900, 200, Y - 160, 540 - 520 * k * u, Y + d); c.curve_to(400, Y + 60 + d, 700, Y + 60 + d, 540 + 520 * k * u, Y + d); c.curve_to(880, Y - 160, 600 + 60 * k, 900, 540 + 60 * k, 620); c.close_path(); c.set_source_rgb(*col); c.fill()
    lav(1, (.75, .12, .04), 20); lav(.86, (1, .42, .05), 0); lav(.5, (1, .8, .25), -30); g.isik(540, Y, 600, (1, .4, .1), .3)
    g.k(0, -.25, poz="kavus" if g.t > .9 else "kollar", yuz="yorgun" if g.t > .9 else "korku", bak=(.6, 0))
    if g.t > 1.3: E.rozet(c, 300, Y - 210, 50, g.L("BEKLİYOR", "WAITING"), (.75, .12, .04), geri((g.t - 1.3) / .25))
def s7(g):
    g.kal([(-.95, 2.4), (-.3, 2.6), (.4, 2.5), (1.0, 2.3), (-.8, 1.3), (.85, 1.3)], "zipla", "guler"); X, Y = g.P(0, 0); h = g.m() * 1.42; E.pelerin(g.c, X, Y, h, g.t); g.k(0, 0, poz="bel", yuz="mutlu"); E.konfeti(g.c, g.t)
def sayi(g, t): E.pano(g.c, 540, 760, 430, 330, [t], (.06, .06, .14), (1, .85, .2), 40, 250)
def s8(g): sayi(g, "10"); g.grup(lambda: (g.kal([(-1.0, 2.2), (-.35, 2.4), (.35, 2.4), (1.0, 2.2), (-.75, 1.0), (.8, 1.0)], ["kollar", "salla"], "guler", 2), g.k(0, -.1, poz="kollar", yuz="guler")))
def s9(g):
    n = 3 - min(2, int(g.t / (g.T / 3))); sayi(g, str(n)); g.grup(lambda: (g.kal([(-1.0, 2.2), (-.35, 2.4), (.35, 2.4), (1.0, 2.2), (-.75, 1.0), (.8, 1.0)], "zipla", "guler", 2), g.k(0, -.1, poz="zipla", yuz="guler")))
def s10(g): sayi(g, "1"); g.grup(lambda: (g.kal([(-1.0, 2.2), (-.35, 2.4), (.35, 2.4), (1.0, 2.2), (-.75, 1.0), (.8, 1.0)], ["kollar", "omuz", "yukari"], ["saskin", "supheli", "kizgin"], 2), g.k(0, -.1, poz="omuz", yuz="saskin")))
def s11(g): sayi(g, "1"); g.grup(lambda: (g.kal([(-1.0, 1.9), (-.35, 2.4), (.35, 2.4), (1.0, 1.9), (-.75, .7), (.8, .7)], ["goster", "goster", "bel"], "kizgin", 2), g.k(0, -.2, poz="kavus" if g.t < 1.2 else "bas", yuz="korku")))
def s12(g): sayi(g, "1"); g.grup(lambda: (g.kal([(-1.0, 1.9), (-.35, 2.4), (.35, 2.4), (1.0, 1.9), (-.75, .7), (.8, .7)], ["goster", "bel", "kavus"], "kizgin", 2), g.k(0, -.2, poz="omuz", yuz="korku")))
SAHNELER = [
    S("market", "Girdiğim her sıra duruyor. Hep aynısı oluyor!", "Every line I join stops moving. Every single time!", s1, [(0, .5, .6, 1.0, 1.05), (.6, .25, .55, 1.4, 1.5)], "asagi*.6"),
    S("market", "Yan kasaya geçtim. Bu durdu, öbürü uçtu!", "I switched lines. Mine froze. The other one flew!", s2, (.5, .6, 1.0, 1.1), "whoosh@.6 whoosh@1.0 whoosh@1.5"),
    S("sokak", "Arabaya bindim. Bütün şehrin trafiği durdu.", "I got in my car. The whole city stopped.", s3, [(0, .5, .75, 1.3, 1.4), (.55, .5, .55, 1.0, 1.0)], "kornalar@.9 kornalar*.6@1.9"),
    S("sokak", [("komur", "Sonra belediye başkanı aradı."), ("patron", "Senin gücün var evlat!")], [("komur", "Then the mayor called."), ("patron", "Kid, you have a gift!")], s4, [(0, .5, .6, 1.1, 1.14), (.55, .33, .58, 1.35, 1.4)], "zil*.5"),
    S("sokak", "Sel geldi, önünde sıraya girdim. Sel durdu!", "A flood came. I got in line behind it. It stopped!", s5, (.55, .65, 1.05, 1.15), "su gurul", sars=lambda u: 6 if u < 1.1 else 0),
    S("orman", "Yanardağ patladı. Lav bile sırasını bekledi.", "A volcano blew up. Even the lava waited its turn.", s6, (.5, .6, 1.0, 1.15), "bum gurul*.7", sars=lambda u: 10 * math.exp(-u * 2)),
    S("sokak", "Şehrin kahramanı oldum.", "I was the hero of the city.", s7, (.5, .65, 1.1, 1.25), "tezahurat alkis*.6"),
    S("sokak_gece", "Derken yılbaşı geldi. Herkesle geri sayıma girdim.", "Then came New Year's Eve. I joined the countdown.", s8, (.5, .55, 1.0, 1.1), alt=.2, fx="tezahurat*.8"),
    S("sokak_gece", [("kalabalik", "Üç! İki! Bir!")], [("kalabalik", "Three! Two! One!")], s9, (.5, .5, 1.05, 1.2), alt=.2, fx="ding ding@.7 ding@1.3"),
    S("sokak_gece", [("kalabalik", "Bir! Bir! Bir!")], [("kalabalik", "One! One! One!")], s10, (.5, .5, 1.22, 1.22), alt=.185, fx="ding ding@.6 ding@1.2 elek*.4@1.3"),
    S("sokak_gece", "Yeni yıl benim yüzümden gelmiyor!", "The new year isn't coming because of me!", s11, (.5, .55, 1.05, 1.2), alt=.185, fx="dram"),
    S("sokak_gece", "Sence bu sıradan nasıl çıkarım?", "How do I get out of this line?", s12, (.5, .55, 1.15, 1.05), alt=.185, fx="kalp", son=True, ek=1.3),
]
