from motor import *
MUZIK = "holizna_make_funk"
def kab(g, x, y, s, rot=0, kuy=((0, 60), (-120, 140), (40, 260), (-60, 360)), etiket=None, col=(.24, .24, .28)):
    c = g.c; ca, sa = COS(rot), SIN(rot); T = lambda a, b: (x + a * ca - b * sa, y + a * sa + b * ca)
    k = s / 130; E.kablo(c, [T(0, s * .45)] + [T(a * k, b * k + s * .3) for a, b in kuy], 15 * k ** .5 + 2, col); E.fis(c, x, y, s, rot, col)
    if etiket: p = T(-10 * k, 150 * k + s * .3); E.cizgi(c, [T(-60 * k, 100 * k + s * .3), (p[0] + 70 * k, p[1] + 70 * k)], 4, (.3, .25, .2)); E.kagit(c, p[0] + 130 * k, p[1] + 130 * k, 250 * k, 130 * k, etiket, .1, (1, .92, .55), 38 * k, (.75, .1, .1))
KB = (.75, .12, .14)
def iz(g, pts, w=20): E.kablo(g.c, pts, w, KB); u = (g.t * .8) % 1
def s1(g):
    c = g.c
    for i, (x, y, a) in enumerate([(250, 1220, .4), (800, 1000, 2), (300, 860, 1.2), (790, 1350, 3)]): (E.anahtar(c, x, y, 170, a) if i == 0 else E.makas(c, x, y, 190, a) if i == 1 else E.kutu(c, x - 50, y - 90, 100, 180, 14, (.2, .55, .35), 6) if i == 2 else E.para(c, x, y, 170, g.L("5", "$5"), .5))
    d = 30 * SIN(g.t * 6) * (g.t > 1.4); iz(g, [(540, 1060), (430 + d, 1180), (640, 1290 + d), (480, 1390), (560, 1560), (540, 1980)], 24); E.fis(c, 540, 1000, 190, .15 + .06 * SIN(g.t * 3), KB); g.isik(540, 1000, 420, (1, .3, .2), .18 + .08 * SIN(g.t * 6))
def s2(g): X, Y = g.P(.02, 1.4, .25); q = [0]; g.grup(lambda: q.__setitem__(0, g.k(-.45, .05, poz="cek", yuz="supheli", bak=(.7, 0)))); x, y = q[0]["sag"]; iz(g, [(x - 120, y + 40), (x, y), (x + 160, y + 130), (X + 260, Y + 60), (1000, Y - 120), (1120, Y - 420)], 18); E.dai(g.c, 1040, Y - 260, 1, KB, 0)
def s3(g):
    X = [g.P(-1.2 + i * .42, 1.2 - i * .18) for i in range(7)]; q = [0]; g.grup(lambda: q.__setitem__(0, g.k(-.6 + g.t * .3, .1, poz="yuru", yuz="supheli", bak=(.8, -.4)))); iz(g, [(p[0], p[1] + 30 * SIN(i * 2)) for i, p in enumerate(X)], 18)
def prz(g, x, y, s): E.kutu(g.c, x - s / 2, y - s / 2, s, s, s * .12, (.85, .87, .92), s * .04); E.dai(g.c, x, y, s * .38, (.75, .78, .85), s * .03); [E.dai(g.c, x + d * s * .15, y, s * .05, (.1, .1, .12), 0) for d in (-1, 1)]
def s4(g):
    X, Y = 735, 1330; g.isik(X, Y, 260 + 30 * SIN(g.t * 5), (.8, .9, 1), .5); prz(g, X, Y, 105); iz(g, [(-40, 1760), (200, 1690), (420, 1740), (600, 1640), (650, 1520)], 16); E.fis(g.c, 655, 1490, 70, .3, KB); g.grup(lambda: g.k(-.55 + min(.22, g.t * .15), 0, poz="yuru" if g.t < 1.6 else "goster", yuz="supheli" if g.t < 1.6 else "saskin", bak=(.8, 0)))
def s5(g):
    u = yum((g.t - .15) / .4); kab(g, 620, 1560 - 560 * u + 250, 400, 0, ((0, 60), (-120, 200), (40, 360), (-60, 520)), col=KB); 
    if g.t > .55: k = max(0, 1 - (g.t - .55) / .7); g.isik(620, 960, 900, (.8, .9, 1), k); [E.simsek(g.c, 620 + 330 * COS(i * 1.3), 760 + 260 * SIN(i * 1.3), 120 * k + 1) for i in range(5)] if k > .1 else 0
def yildizlar(g, u, n=46):
    r = random.Random(8)
    for i in range(n):
        x, y, s, a = r.uniform(30, 1050), r.uniform(60, 1050), r.uniform(9, 26), r.random()
        if u > a: k = geri((u - a) * 5); g.isik(x, y, s * 4.5, (.8, .85, 1), .3); E.yildiz(g.c, x, y, s * k * (1 + .15 * SIN(g.t * 5 + i)), (1, 1, .88))
def s6(g): yildizlar(g, .1 + g.t / .9)
def s7(g): yildizlar(g, 2); g.grup(lambda: g.k(-.3, 0, poz="kollar" if g.t < 1.5 else "yukari", yuz="saskin" if g.t < 2 else "supheli", bak=(.4, 1)))
def s8(g):
    X, Y = 735, 1330; prz(g, X, Y, 150); E.fis(g.c, X, Y + 20, 130, 0, KB); iz(g, [(X, Y + 80), (X - 90, Y + 220), (X - 260, Y + 300), (-40, Y + 380)], 18); u = yum((g.t - .5) / .7); g.isik(X, Y, 360, (.8, .9, 1), .35); g.el(1240 - 360 * u, Y + 40, 100, PI, (.5, .38, .3), (.1, .14, .1)); g.grup(lambda: g.k(-.62, -.1, poz="kollar" if g.t > 1 else "dur", yuz="korku" if g.t > .8 else "supheli", bak=(.9, 0)))
def s9(g): yildizlar(g, 2, 20); k = g.kn == "baba"; g.grup(lambda: (g.k(.42, .1, tip="baba", poz="yukari" if g.t < 2 else "bel", yuz="kizgin", bak=(-.6, 0)), g.k(-.45, 0, poz="kollar" if g.t < 1 else "omuz", yuz="saskin", bak=(.8, 0))))
def s10(g): yildizlar(g, 2); g.grup(lambda: (g.k(.3, .1, tip="baba", poz="yukari" if g.t > 1 else "bel", yuz="guler", bak=(.1, 1)), g.k(-.35, 0, poz="bel", yuz="guler", bak=(.2, 1)))); u = (g.t * .9) % 2.2; E.cizgi(g.c, [(200 + u * 500, 420 + u * 160), (80 + u * 500, 380 + u * 160)], 8, (1, 1, .9, .9)) if u < 1.2 else 0
SAHNELER = [
    S("cekmece", "Çekmecedeki o kırmızı kablonun sonu yoktu. Duvarın içine giriyordu!", "The mystery cable in our drawer had no end. It went into the wall!", s1, [(0, .5, .53, 1.15, 1.25), (.55, .5, .65, 1.35, 1.5)], "gicir*.6 dram*.7@1.9"),
    S("koridor_gece", "Gece olunca peşine düştüm.", "That night, I followed it.", s2, (.5, .58, 1.05, 1.2), "gicir*.5 kalp*.8@.6"),
    S("sokak_gece", "Evden çıktı, bütün mahalleyi dolaştı.", "It left the house and ran through the whole neighborhood.", s3, (.5, .62, 1.15, 1.05), "tiktik*.5 tiktik*.5@.9"),
    S("park", "Parktaki yaşlı ağaçta bitti. Ağacın gövdesinde bir priz vardı!", "It ended at an old tree in the park. And the tree had an outlet!", s4, [(0, .5, .62, 1.05, 1.1), (.5, .6, .67, 1.45, 1.6)], "ruzgar*.5 parla*.6@1.8"),
    S("priz", "Fişi taktım.", "I plugged it in.", s5, (.55, .55, 1.0, 1.2), "fis@.45 elek@.55", ek=.45),
    S("gok_yildiz", "Gökyüzündeki bütün yıldızlar yandı!", "Every star in the sky turned on!", s6, (.5, .4, 1.0, 1.12), "parla parla@.4 parla@.8", gec="beyaz"),
    S("cati_gece", "Demek şehirde bu yüzden yıldız yokmuş. Ama fişi kim çekmişti?", "So that's why cities have no stars. But who unplugged them?", s7, [(0, .45, .55, 1.0, 1.08), (.6, .4, .66, 1.4, 1.5)], "pop@.1 kalp@2.2"),
    S("park", "Tam o anda, ağacın arkasından bir el uzandı!", "Right then, a hand came out from behind the tree!", s8, (.6, .66, 1.2, 1.5), "dram@.6 kalp@1.2"),
    S("park", [("baba", "Boşuna yanmasın bunlar! Faturayı kim ödüyor?"), ("komur", "Babam!")], [("baba", "Who left all these on? Who pays the electric bill?"), ("komur", "Dad!")], s9, [(0, .6, .55, 1.2, 1.3), (.75, .32, .56, 1.4, 1.5)], "bum*.6"),
    S("cati_gece", "Sonunda anlaştık. Yıldızlar artık sadece geceleri yanıyor.", "We made a deal. Now the stars are only on at night.", s10, (.5, .55, 1.15, 1.0), "parla*.5", son=True, ek=1.2),
]
