from motor import *
MUZIK = "holizna_make_funk"
def etk(g, x, y, s, a, b=None, t0=9, col=(.95, .8, .2)):      # fiyat etiketi: a üstü çizilir, b gelir
    c = g.c
    if g.t < t0 or b is None: E.rozet(c, x, y, s, a, (.15, .17, .22))
    else: E.rozet(c, x, y - s * 1.7, s * .8, a, (.35, .36, .4)); E.cizgi(c, [(x - s * 1.3, y - s * 1.35), (x + s * 1.3, y - s * 2.05)], 12, (.95, .15, .12)); E.rozet(c, x, y, s, b, (.1, .55, .25), geri((g.t - t0) / .22))
def s1(g):
    g.k(.5, .3, tip="pazarci", poz="omuz" if g.t < 1.4 else "salla", yuz="guler" if g.t > 2 else "normal", ayna=False, bak=(-.6, 0)); q = g.k(-.4, 0, poz="tek", yuz="supheli" if g.t < 2 else "mutlu"); x, y = q["sag"]; E.domates(g.c, x + 20, y - 40, 52); etk(g, 540, 800, 74, g.L("40 TL", "$4"), g.L("30 TL", "$3"), 2.0)
def s2(g): g.k(.45, .1, tip="ogretmen", poz="tut", yuz="supheli" if g.t < 1.7 else "mutlu", bak=(-.6, 0)); g.k(-.45, 0, poz="goster", yuz="mutlu"); etk(g, 540, 830, 84, g.L("45", "D"), g.L("70", "B"), 1.7)
def gunes(g, x, y, r): g.isik(x, y, r * 3.4, (1, .6, .2), .7); [E.cizgi(g.c, [(x + COS(a) * r * 1.2, y + SIN(a) * r * 1.2), (x + COS(a) * r * 1.5, y + SIN(a) * r * 1.5)], 16, (1, .8, .3)) for a in [i * PI / 6 + g.t * .4 for i in range(12)]]; E.dai(g.c, x, y, r, (1, .8, .25), 0)
def s3(g): u = yum((g.t - .9) / .8); gunes(g, 540, 1010 - 190 * u, 130); g.grup(lambda: g.k(-.35, 0, poz="yukari", yuz="supheli" if u < .5 else "guler", bak=(.6, .8))); etk(g, 820, 1240, 58, g.L("18:00", "6 PM"), g.L("19:00", "7 PM"), 1.2)
def s4(g): g.k(-.35, 0, poz="zipla" if g.t > 1.1 else "dur", yuz="guler" if g.t > 1.1 else "uyku"); etk(g, 740, 900, 74, g.L("8 saat", "8 hours"), g.L("3 saat", "3 hours"), 1.1)
def s5(g): q = g.k(-.3, 0, poz="bel" if g.t < 1.6 else "goster", yuz="supheli", bak=(.2, -1) if g.t < 1.4 else (0, 0)); E.pano(g.c, 760, 1050, 430, 250, [g.L("YER ÇEKİMİ", "GRAVITY"), "9.8"], s=None); E.domates(g.c, 330 if 0 else 760, 1330 + abs(SIN(g.t * 4)) * -90, 40)
def s6(g):
    for i, (tp, x, y) in enumerate([("anne", -.95, 1.8), ("takim", .95, 1.7), ("dede", -.4, 2.6), ("kiz", .45, 2.6), ("teyze", .75, .5)]): g.k(x, y, abs(SIN(g.t * 2.6 + i)) * 1.3, tip=tp, poz="uc", yuz="guler", faz=i)
    g.k(-.35, 0, abs(SIN(g.t * 2.6 + .5)) * .7, poz="zipla", yuz="guler"); E.rozet(g.c, 540, 640, 80, "7.0", (.1, .55, .25), geri(g.t / .25))
def s7(g): g.k(0, -.2, poz="goster" if g.t > .5 else "dusun", yuz="supheli"); E.rozet(g.c, 540, 640 if 0 else 720, 84, g.L("SON FİYAT?", "BEST PRICE?"), (.75, .12, .14), geri((g.t - .3) / .25))
def s8(g):
    c = g.c; v = g.t ** 1.5; r = random.Random(4)
    for i, (x, y, w, k) in enumerate([(200, 1300, 330, (.9, .7, .2)), (880, 1200, 380, (.3, .6, .85)), (540, 1000, 240, (.4, .7, .45))]):
        with E.yer(c, x, y - v * (260 + i * 60), SIN(g.t * .9 + i) * .35): E.araba(c, 0, 0, w, k)
    for i, (tp, x) in enumerate([("dede", 180), ("anne", 860), ("takim", 640)]): g.k(px=(x, 1560 - v * (180 + 70 * i), 430), tip=tp, poz="dus", yuz="korku", don=SIN(g.t * 1.5 + i * 2) * .8, faz=i)
    g.k(px=(430, 1740 - v * 150, 780), poz="dus", yuz="korku", don=SIN(g.t * 1.3) * .3); [E.domates(c, r.uniform(80, 1000), r.uniform(1000, 1900) - v * r.uniform(200, 500), 34) for i in range(8)]; E.rozet(c, 540, 640, 80, "0.0", (.75, .12, .14), geri(g.t / .25))
def s9(g):
    c = g.c; k = .5 + .5 * abs(SIN(g.t * 6)) if g.kn == "evren" else .3; g.isik(540, 760, 700, (.6, .5, 1), .5 * k); [E.yildiz(c, 540 + COS(i * .7 + g.t * .3) * (260 + i * 16), 760 + SIN(i * .7 + g.t * .3) * (170 + i * 12), 16 + 8 * SIN(g.t * 4 + i), (1, .95, .8)) for i in range(18)]
    g.k(px=(540, 1650 + 20 * SIN(g.t * 1.4), 560), poz="uc", yuz="korku", bak=(0, 1), don=SIN(g.t) * .12)
def s10(g):
    q = g.k(px=(500, 1500 + 20 * SIN(g.t * 1.4), 760), poz="omuz", yuz="korku", don=SIN(g.t) * .1); a, b = q["sol"], q["sag"]; E.domates(g.c, a[0] - 10, a[1] - 60, 48); E.para(g.c, b[0] + 30, b[1] - 60, 150, g.L("30", "$3"), .2)
SAHNELER = [
    S("pazar", [("pazarci", "Kırk lira!"), ("komur", "Otuz olsun?"), ("pazarci", "Tamam, otuz!")], [("pazarci", "Four bucks!"), ("komur", "How about three?"), ("pazarci", "Okay, three!")], s1, [(0, .55, .55, 1.1, 1.14), (.68, .5, .5, 1.25, 1.35)], "pop kasa@2.0", alt=.17),
    S("sinif", "Öğretmenle de pazarlık yaptım. Kırk beş, yetmiş oldu!", "So I haggled with my teacher. My D became a B!", s2, (.5, .55, 1.05, 1.2), "kasa@1.7", alt=.17),
    S("sokak_aksam", "Güneşe bir saat daha kal, dedim. Kaldı!", "I asked the sun for one more hour. It stayed!", s3, (.5, .58, 1.05, 1.2), "yukari@1.0 ding@1.2"),
    S("yatak_gun", "Uykumu sekiz saatten üçe indirdim.", "I got sleep down from eight hours to three.", s4, (.5, .57, 1.1, 1.22), "kasa@1.1", alt=.2),
    S("sokak", "Sonra yer çekimine baktım. Bu çok pahalı!", "Then I looked at gravity. Way too expensive!", s5, (.52, .62, 1.12, 1.28), "tak@.4 tak@1.2"),
    S("sokak", "Biraz indirdi. Herkes zıplamaya başladı!", "It gave me a discount. Everybody started bouncing!", s6, (.5, .6, 1.0, 1.12), "kasa yaylan@.6 yaylan@1.3 yaylan@2.0", alt=.17),
    S("sokak", "Son fiyatın ne, dedim.", "Then I asked: what's your best price?", s7, (.5, .62, 1.2, 1.4), "pop@.3 dram*.6@.6", alt=.17),
    S("sokak", "Bir anda her şey havalandı!", "And everything just lifted off!", s8, (.5, .55, 1.05, 1.0), "asagi*.3 yukari ruzgar", alt=.17, sars=lambda u: 8 * math.exp(-u)),
    S("uzay", [("komur", "Evren geri aradı."), ("evren", "Karşılığında ne veriyorsun?")], [("komur", "Then the universe called back."), ("evren", "And what will you give me?")], s9, (.5, .55, 1.15, 1.0), "telsiz dram@1.2"),
    S("uzay", "Sen olsan ne verirdin?", "What would you give?", s10, (.5, .55, 1.15, 1.02), "ruzgar*.5", son=True, ek=1.3),
]
