from motor import *
MUZIK = "bartmann_tick_tick_boom"
def korkuluk(g, y0=.0):
    c = g.c; Y = g.P(0, -.35, .95)[1]; Y2 = 2000; [E.cizgi(c, [(x, Y), (x, Y2)], 16, (.2, .22, .28), False) for x in range(-20, 1130, 95)]; E.kutu(c, -40, Y - 22, 1160, 44, 14, (.26, .28, .35), 6); return Y
def s1(g): q = g.k(-.15, .2, poz="cek", yuz="mutlu"); Y = korkuluk(g); E.ip(g.c, (q["sag"][0], q["sag"][1]), (q["sag"][0] + 90, Y - 30), 9, 20); E.ip(g.c, (q["sag"][0] + 90, Y - 30), (q["sag"][0] + 90, Y + 160 + g.t * 90), 9); E.sepet(g.c, q["sag"][0] + 90, Y + 250 + g.t * 90, 230)
def s2(g):
    u = yum(g.t / g.T); x = 540 + 25 * SIN(g.t * 3); y = 1250 - 500 * u; w = 420 * (1 - .75 * u); g.golge(x + 60 * (1 - u), y + 170 * (1 - u) + 30, w * .6, .4); E.ip(g.c, (540, 1990), (x, y - w * .2), 12 - 5 * u, 60 * SIN(g.t * 2)); E.sepet(g.c, x, y, w)
def s3(g):
    q = g.k(-.35, .2, poz="tasi", yuz="saskin", bak=(.2, .6)); Y = korkuluk(g); x, y = (q["sol"][0] + q["sag"][0]) / 2, q["sol"][1]; E.gazete(g.c, x + 420, y + 180, 330 * geri((g.t - .5) / .3) + 1, "1975", g.L("GÜNLÜK HABER", "DAILY NEWS"), .06) if g.t > .5 else None; E.sepet(g.c, x, y - 105, 230, lambda: (E.ekmek(g.c, x - 20, y - 145, 220, -.5), E.ekmek(g.c, x + 30, y - 155, 200, .4)))
def s4(g): q = g.k(.35, .1, tip="bakkal75", poz="salla", yuz="mutlu"); g.k(-.5, -.1, tip="kiz", poz="kollar", yuz="saskin", bak=(.2, 1)); X, Y = g.P(-.02, .1, 1.0); E.ip(g.c, (X, -40), (X, Y - 50), 10, 14 * SIN(g.t * 2)); E.sepet(g.c, X, Y, 230, lambda: E.ekmek(g.c, X, Y - 40, 220, -.4)); E.rozet(g.c, 540, 655, 66, "1975", (.35, .22, .12))
def s5(g): q = g.k(.4, .1, tip="esnaf", poz="tek", yuz="guler", ayna=True); x, y = q["sag"]; E.simit(g.c, x - 30, y - 40, 78, g.t); E.buhari(g.c, x - 30, y - 130, 130, g.t); X, Y = g.P(-.3, .1, .75); E.ip(g.c, (X, -40), (X, Y - 60), 10, 14 * SIN(g.t * 2)); E.sepet(g.c, X, Y, 260, lambda: (E.simit(g.c, X - 40, Y - 40, 55), E.simit(g.c, X + 40, Y - 55, 55), E.yol(g.c, [(X - 30, Y - 80), (X - 22, Y - 150), (X + 32, Y - 150), (X + 42, Y - 80)], (.72, .1, .12), 5)))
def s6(g):
    c = g.c; u = g.t > g.T * .45; E.kagit(c, 640, 640, 560, 250, g.L(["GELECEKTEN", "SELAM!"], ["HELLO FROM", "THE FUTURE!"]), -.06, s=72, yc=(.1, .2, .6)); 
    if u: z = geri((g.t - g.T * .45) / .25); E.kagit(c, 700, 960, 600 * z, 280 * z, g.L(["Kira kaç", "olmuş?"], ["How much is", "rent now?"]), .05, (.93, .85, .66), 78 * z, (.35, .2, .1))
    g.k(-.55, -.25, poz="dusun" if u else "goster", yuz="saskin" if u else "mutlu", bak=(.5, .7))
def s7(g):
    X = 470; Y = 1330 + 0 * g.t; E.dino(g.c, 640, 1790, 900, g.t, True); E.ip(g.c, (X - 210, -40), (X - 210, Y - 70), 11, 16 * SIN(g.t * 2)); E.sepet(g.c, X - 210, Y, 300, lambda: E.simit(g.c, X - 210, Y - 60, 70))
def s8(g):
    c = g.c; x = 540; q = g.k(px=(x - 6, 700, 170), poz="dus", yuz="korku"); E.ip(c, (x + 10, 640), (x + 30 + 12 * SIN(g.t * 25), 2000), 12); g.t > .4 and [E.cizgi(c, [(x + a, 1560), (x + a * 1.2, 1660 + 60 * SIN(g.t * 9))], 10, (1, 1, 1, .8)) for a in (-120, -70, 130, 180)]
def s9(g):
    g.k(.82, .6, tip="anne", poz="yukari", yuz="guler", yon=-1, bak=(-.3, .1)); g.k(-.68, -.05, poz="omuz", yuz="saskin", bak=(.7, 0)); X, Y = g.P(.08, -.1); g.golge(X, Y, 260, .4); E.yumurta(g.c, X, Y - 290, 640, 0, .03 * SIN(g.t * 4))
def s10(g):
    k = min(1, g.t / 1.0); X, Y = g.P(.25, -.1); g.golge(X, Y, 260, .4); s = SIN(g.t * 40) * .03 * (g.t < 1.3); E.yumurta(g.c, X, Y - 290, 640, k, s); g.isik(X, Y - 330, 330, (.7, 1, .5), .35 * k); g.k(-.6, -.05, poz="kollar" if g.t > .8 else "dur", yuz="korku", bak=(.8, 0))
def cekis(g, y0): t = (g.t - .3) % 99; return sum(70 * math.exp(-((t - k * .55) * 9) ** 2) for k in range(3))
def s11(g):
    d = cekis(g, 0); q = g.k(-.15, .2, poz="cek", yuz="korku", bak=(.6, -.9)); Y = korkuluk(g); X = q["sag"][0] + 90; E.ip(g.c, (q["sag"][0], q["sag"][1] + d * .4), (X, Y - 30), 11, 20); E.ip(g.c, (X, Y - 30), (X, 2000), 11 + d * .05, 6 * SIN(g.t * 60) * (d > 8))
def s12(g):
    q = g.k(-.15, .2, poz="dusun", yuz="korku", bak=(.6, -.9)); Y = korkuluk(g); X = q["sag"][0] + 230; E.ip(g.c, (X, Y - 30), (X, 2000), 11, 10 * SIN(g.t * 5)); E.cizgi(g.c, [(X - 16, Y - 26), (X + 16, Y + 22)], 14, (.86, .74, .5))
def yavru(g, x, y, h, ayna=False): E.dino(g.c, x, y, h, g.t * 1.6, ayna, (.5, .75, .4))
def s10b(g):
    X, Y = g.P(.25, -.1); z = geri(g.t / .35); g.golge(X, Y, 220, .4); yavru(g, X + 30, Y - 20, 430 * z, True); [E.yol(g.c, [(X + d * 150 - 60, Y + 20), (X + d * 150 - 30, Y - 90), (X + d * 150, Y - 40), (X + d * 150 + 35, Y - 100), (X + d * 150 + 60, Y + 20)], (.93, .95, .82), 6) for d in (-1, 1)]; g.k(-.62, -.05, poz="kollar", yuz="saskin", bak=(.8, 0))
def s12b(g):
    q = g.k(-.25, .2, poz="cek", yuz="mutlu", bak=(.6, -.9)); Y = korkuluk(g); X = q["sag"][0] + 210; y = Y + 260 + g.t * 90; E.ip(g.c, q["sag"], (X, Y - 30), 11, 20); E.ip(g.c, (X, Y - 30), (X, y - 60), 11); yavru(g, X + 10, y + 40, 260); E.sepet(g.c, X, y, 300)
def s13(g): u = yum(g.t / .9); yavru(g, 250 + 90 * u, 1760, 330); E.dino(g.c, 740 - 30 * u, 1790, 900, g.t, True); g.t > .7 and [E.yazi(g.c, 400 + i * 90, 900 - 120 * ((g.t * .7 + i * .33) % 1), 80, "♥", (.95, .25, .3), ol=10) for i in range(3)]
def s14(g):
    q = g.k(-.5, .2, poz="kollar" if g.t > .9 else "tek", yuz="guler", bak=(.7, 0)); Y = korkuluk(g); z = geri((g.t - .9) / .35); E.sepet(g.c, 800, Y + 60, 320)
    if g.t > .9:
        E.kagit(g.c, 740, 960, 560 * z, 380 * z, g.L(["Bizde kira yok,", "buyurun gelin!", ""], ["No rent here.", "Come on down!", ""]), .05, (.93, .85, .66), 74 * z, (.35, .2, .1))
        for a, b in ((0, 0), (-34, -36), (0, -46), (34, -36)): E.elp(g.c, 930 + a * z, 1135 + b * z, (26 if b == 0 else 12) * z, (22 if b == 0 else 16) * z, (.3, .45, .2), 0)
SAHNELER = [
    S("balkon", "Balkondan sepet sarkıttım. İki ekmek lütfen!", "I lowered a basket from my balcony. Two loaves, please!", s1, (.5, .55, 1.0, 1.15), "gicir*.4"),
    S("balkon_asagi", "İpi biraz fazla saldım.", "I let out a little too much rope.", s2, (.5, .55, 1.0, 1.1), "asagi*.5"),
    S("balkon", "Ekmek geldi. Yanında da bin dokuz yüz yetmiş beş gazetesi!", "The bread came back. With a newspaper from 1975!", s3, [(0, .4, .5, 1.1, 1.15), (.45, .52, .5, 1.12, 1.18)], "pop@.5 kagit@.5"),
    S("bakkal75", "Meğer sepet geçmişe iniyormuş!", "My basket was going into the past!", s4, (.5, .55, 1.0, 1.1), "parla", alt=.17),
    S("osmanli", "İpi biraz daha saldım. Sıcak simit ve bir fes geldi.", "A little more rope. Hot simit and a fez!", s5, (.5, .6, 1.1, 1.2), "asagi*.4 pop@1.2"),
    S("balkon", "Not yazdım: Gelecekten selam! Cevap geldi: Kira kaç olmuş?", "I sent a note: Hello from the future! They wrote back: How much is rent now?", s6, (.5, .48, 1.0, 1.08), "kagit kagit@1.7", alt=.175),
    S("orman", "Sonra bütün ipi saldım.", "Then I let out all the rope.", s7, (.5, .62, 1.0, 1.15), "gurul bum*.5@.9"),
    S("cephe", "Aşağıdan bir şey çekti. Bina yerinden oynadı!", "Something pulled back. The whole building moved!", s8, (.5, .42, 1.6, 1.0), "gicir bum@.6 gurul@.5", sars=lambda u: 14 if u > .5 else 0),
    S("mutfak", "Kocaman bir yumurta çıktı. Annem, omlet yapalım dedi!", "Up came a giant egg. Mom said, let's make an omelet!", s9, (.5, .62, 1.05, 1.2), "pop yaylan*.6@1.3"),
    S("mutfak", "Sonra yumurta çatladı.", "Then the egg cracked.", s10, (.5, .62, 1.05, 1.2), "catla@.3 catla@.8 dram*.6@1.0"),
    S("mutfak", "İçinden yavru bir dinozor çıktı!", "Out came a baby dinosaur!", s10b, (.55, .6, 1.25, 1.1), "pop parla*.5"),
    S("balkon", "Aşağıdan ip üç kere çekildi. Annesi onu istiyordu!", "Something tugged the rope three times. Its mother wanted it back!", s11, (.55, .6, 1.1, 1.3), "gicir@.3 gicir@.85 gicir@1.4 dram*.7@1.8", sars=lambda u: 9 if u < 1.6 else 0),
    S("balkon", "Yavruyu sepete koydum, yavaş yavaş indirdim.", "I put the baby in the basket and lowered it, nice and slow.", s12b, (.55, .65, 1.1, 1.2), "gicir*.5 gicir*.5@1.0"),
    S("orman", "Aşağıda birbirlerine sarıldılar.", "Down there, they found each other.", s13, (.5, .62, 1.0, 1.15), "gurul*.4 parla*.7@.8"),
    S("balkon", "Sepet geri geldi. İçinde bir not: Bizde kira yok, buyurun gelin!", "The basket came back with a note: No rent here. Come on down!", s14, (.55, .55, 1.0, 1.15), "gicir*.5 kagit@.9", son=True, ek=1.0),
]
