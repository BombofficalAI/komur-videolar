from motor import *
MUZIK = "holizna_make_funk"
def kab(g, x, y, s, rot=0, kuy=((0, 60), (-120, 140), (40, 260), (-60, 360)), etiket=None, col=(.24, .24, .28)):
    c = g.c; ca, sa = COS(rot), SIN(rot); T = lambda a, b: (x + a * ca - b * sa, y + a * sa + b * ca)
    k = s / 130; E.kablo(c, [T(0, s * .45)] + [T(a * k, b * k + s * .3) for a, b in kuy], 15 * k ** .5 + 2, col); E.fis(c, x, y, s, rot, col)
    if etiket: p = T(-10 * k, 150 * k + s * .3); E.cizgi(c, [T(-60 * k, 100 * k + s * .3), (p[0] + 70 * k, p[1] + 70 * k)], 4, (.3, .25, .2)); E.kagit(c, p[0] + 130 * k, p[1] + 130 * k, 250 * k, 130 * k, etiket, .1, (1, .92, .55), 38 * k, (.75, .1, .1))
def s1(g):
    c = g.c; r = random.Random(4)
    for i, (x, y, a) in enumerate([(250, 1220, .4), (800, 1000, 2), (300, 860, 1.2), (790, 1350, 3)]): (E.anahtar(c, x, y, 170, a) if i == 0 else E.makas(c, x, y, 190, a) if i == 1 else E.kutu(c, x - 50, y - 90, 100, 180, 14, (.2, .55, .35), 6) if i == 2 else E.para(c, x, y, 170, g.L("5", "$5"), .5))
    kab(g, 540, 1010 - 20 * SIN(g.t * 2), 190, .25 + .08 * SIN(g.t * 3), etiket=None); g.t > 1.6 and [E.yazi(c, 540 + 260 * COS(i * 2.1 + .6), 1000 + 230 * SIN(i * 2.1 + .6), 130 * geri((g.t - 1.6 - i * .12) / .2), "?", (1, .86, .1), ol=16) for i in range(3) if g.t > 1.6 + i * .12]
def s2(g): q = g.k(.35, 0, poz="tek", yuz="supheli", ayna=True); kab(g, q["sag"][0] - 20, q["sag"][1] - 20, 90, .2); g.k(-.45, .1, tip="baba", poz="yukari", yuz="kizgin")
def s3(g):
    c = g.c; n = min(2, int(g.p * 3)); q = g.k(-.35, 0, poz="uzat", yuz=["supheli", "yorgun", "kizgin"][n]); x, y = q["sag"]; kab(g, x + 40, y - 20, 90, 1.2, ((0, 60), (-120, 140), (-160, 260))); X = 800
    if n == 0: E.telefon(c, X, 1080, 330)
    elif n == 1: E.kutu(c, X - 190, 900, 380, 250, 16, (.1, .1, .12), 8); E.kutu(c, X - 170, 920, 340, 200, 8, (.25, .45, .65), 0); E.kutu(c, X - 60, 1150, 120, 40, 6, (.15, .15, .18), 6)
    else: E.supurge(c, X, 1560, 640, .12)
    u = (g.p * 3) % 1
    if u > .45: z = geri((u - .45) / .2); [E.cizgi(c, [(X - 90 * z, 1070 - 90 * z * d), (X + 90 * z, 1070 + 90 * z * d)], 34, (.9, .1, .1)) for d in (-1, 1)]
def prz(g, x, y, s): E.kutu(g.c, x - s / 2, y - s / 2, s, s, s * .12, (.85, .87, .92), s * .04); E.dai(g.c, x, y, s * .38, (.75, .78, .85), s * .03); [E.dai(g.c, x + d * s * .15, y, s * .05, (.1, .1, .12), 0) for d in (-1, 1)]
def s4(g):
    X, Y = 735, 1330; g.isik(X, Y, 260 + 30 * SIN(g.t * 5), (.8, .9, 1), .5); prz(g, X, Y, 105); q = [None]; g.grup(lambda: q.__setitem__(0, g.k(-.55 + min(.22, g.t * .15), 0, poz="yuru" if g.t < 1.4 else "goster", yuz="supheli" if g.t < 1.4 else "saskin", bak=(.8, 0))))
def s5(g):
    u = yum((g.t - .15) / .4); kab(g, 620, 1560 - 560 * u + 250, 400, 0, ((0, 60), (-120, 200), (40, 360), (-60, 520))); 
    if g.t > .55: k = max(0, 1 - (g.t - .55) / .7); g.isik(620, 960, 900, (.8, .9, 1), k); [E.simsek(g.c, 620 + 330 * COS(i * 1.3), 760 + 260 * SIN(i * 1.3), 120 * k + 1) for i in range(5)] if k > .1 else 0
def yildizlar(g, u, n=46):
    r = random.Random(8)
    for i in range(n):
        x, y, s, a = r.uniform(30, 1050), r.uniform(60, 1050), r.uniform(9, 26), r.random()
        if u > a: k = geri((u - a) * 5); g.isik(x, y, s * 4.5, (.8, .85, 1), .3); E.yildiz(g.c, x, y, s * k * (1 + .15 * SIN(g.t * 5 + i)), (1, 1, .88))
def s6(g): yildizlar(g, .1 + g.t / .9)
def s7(g): yildizlar(g, 2); g.grup(lambda: g.k(-.3, 0, poz="kollar" if g.t < 1.5 else "yukari", yuz="saskin" if g.t < 2 else "guler", bak=(.4, 1)))
def s8(g): yildizlar(g, 2, 26); g.grup(lambda: (g.kal([(-.95, 2.2), (-.35, 2.5), (.35, 2.4), (1.0, 2.2), (-.8, .9), (.85, .9)], ["yukari", "dur", "kollar"], ["saskin", "mutlu"], 6, bak=(0, 1)), g.k(0, -.1, poz="bel", yuz="mutlu", bak=(0, 1))))
def s9(g): kab(g, 540, 960, 200, -.2 + .06 * SIN(g.t * 3), etiket=g.L(["SAKIN", "TAKMA!"], ["DO NOT", "PLUG IN!"]) if g.t > .0 else None, col=(.6, .1, .12)); g.isik(540, 1000, 500, (1, .2, .15), .25 + .1 * SIN(g.t * 7))
def s10(g):
    q = [0]; g.grup(lambda: q.__setitem__(0, g.k(-.2, 0, poz="tek", yuz="supheli", bak=(.8, .2)))); x, y = q[0]["sag"]; g.isik(x + 40, y, 420, (1, .2, .15), .3 + .1 * SIN(g.t * 6)); kab(g, x + 25, y - 40, 120, .15 * SIN(g.t * 2), etiket=g.L(["SAKIN", "TAKMA!"], ["DO NOT", "PLUG IN!"]), col=(.6, .1, .12))
SAHNELER = [
    S("cekmece", "Her evde bir kablo vardır. Ne işe yaradığını kimse bilmez.", "Every house has that one cable. Nobody knows what it's for.", s1, [(0, .5, .53, 1.15, 1.25), (.55, .5, .53, 1.4, 1.5)], "gicir*.6 pop@1.6 pop@1.75 pop@1.9"),
    S("salon", [("baba", "Sakın atma! Lazım olur!")], [("baba", "Don't throw that out! We might need it!")], s2, (.45, .56, 1.1, 1.25), "pop"),
    S("salon", "Telefona olmadı. Televizyona olmadı. Süpürgeye de olmadı!", "Didn't fit the phone. Didn't fit the TV. Didn't fit the vacuum!", s3, [(0, .5, .58, 1.1, 1.15), (.333, .52, .58, 1.18, 1.22), (.667, .54, .6, 1.12, 1.18)], "elek*.5@.5 elek*.5@1.5 elek*.5@2.6"),
    S("park", "Sonra parktaki yaşlı ağaçta bir priz gördüm.", "Then I found an outlet. On an old tree in the park.", s4, [(0, .5, .62, 1.05, 1.1), (.55, .6, .67, 1.45, 1.6)], "ruzgar*.5 parla*.6@1.4"),
    S("priz", "Ve tam oturdu!", "It fit!", s5, (.55, .55, 1.0, 1.2), "fis@.45 elek@.55", ek=.35),
    S("gok_yildiz", "Bütün yıldızlar yandı!", "Every star in the sky turned on!", s6, (.5, .4, 1.0, 1.12), "parla parla@.4 parla@.8", gec="beyaz"),
    S("cati_gece", "Demek şehirde bu yüzden yıldız yokmuş. Biri fişi çekmiş!", "So that's why cities have no stars. Somebody unplugged them!", s7, [(0, .45, .55, 1.0, 1.08), (.6, .4, .66, 1.4, 1.5)], "pop@.1"),
    S("sokak_gece", "O gece herkes sokağa çıktı, gökyüzüne baktı.", "That night, everyone came out and just looked up.", s8, (.5, .6, 1.15, 1.0), "alkis*.4 parla*.4@.8"),
    S("cekmece", "Eve döndüm. Çekmecede bir kablo daha vardı.", "Back home, there was one more cable in the drawer.", s9, (.56, .55, 1.05, 1.25), "gicir*.6 dram@1.1"),
    S("yatak_gece", "Sence bu neyin kablosu?", "What do you think this one's for?", s10, (.5, .58, 1.2, 1.05), "kalp", son=True, ek=1.3),
]
