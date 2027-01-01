from motor import *
from bolum_ortak import golge_kisi, bozuk
MUZIK = "bartmann_tick_tick_boom"
def pr(g, x, y, w, rot=0): E.para(g.c, x, y, w, g.L("200", "$20"), rot, (.88, .66, .86) if g.d == "tr" else (.62, .8, .62))
def oturan(g, y0=1.4):
    if g.d == "tr": g.kal([(-.12, 3.2), (-.3, 2.2), (.35, 1.5)], "dur", ["normal", "yorgun", "normal"], 3)
    else: g.kal([(-.75, .55), (-.25, .7), (.3, .7), (.8, .55)], "otur", ["guler", "mutlu", "saskin", "guler"], 3)
def s1(g):
    oturan(g); u = g.t > g.T * .56; q = g.k(0, -.1, poz="tek" if u else "goster", yuz="yorgun" if u else "mutlu"); u or pr(g, q["sag"][0] + 40, q["sag"][1] - 20, 190, -.25); u and [E.yazi(g.c, 760 + i * 70, 800 - i * 30, 90 * geri((g.t - g.T * .56 - i * .15) / .2), "?", (1, .86, .1), ol=16) for i in range(3) if g.t > g.T * .56 + i * .15]
def s2(g):
    X = [-.85, -.3, .28, .85]; tp = ["teyze", "genc", "baba", "kiz"]; n = min(3, int(g.p * 4)); u = (g.p * 4) % 1; el = []
    for i, x in enumerate(X): el.append(g.k(x, .35 + .15 * (i % 2), tip=tp[i], poz="uzat" if i == n else "tek" if i == n - 1 else "dur", yuz="normal" if i != n else "saskin", bak=(.8, .2)))
    a = el[n]["sol"] if u < .5 else el[n]["sag"]; pr(g, a[0] + 20, a[1] - 25 - 60 * SIN(u * PI), 170, SIN(u * 6) * .3); g.k(-1.0 + g.p * 1.1, -.55, poz="yuru", yuz="supheli", bak=(.8, .3))
def s4b(g):
    c = g.c; x = 480 + g.t * 170; y = 1700; E.kutu(c, x - 560, y - 560, 1120, 480, 50, (.9, .3, .2), 10); [E.dai(c, x + d * 330, y - 80, 85, (.14, .14, .16), 10) or E.dai(c, x + d * 330, y - 80, 34, (.75, .75, .8), 0) for d in (-1, 1)]; tp = ["teyze", "genc", "takim", "kiz"]
    for i in range(4):
        X = x - 390 + i * 260; c.save(); E.yuvar(c, X - 105, y - 500, 210, 210, 20); c.set_source_rgb(.72, .88, .95); c.fill_preserve(); c.clip(); g.k(px=(X, y + 30, 470), tip=tp[i], poz="tek", yuz="normal"); c.restore(); E.yuvar(c, X - 105, y - 500, 210, 210, 20); c.set_source_rgb(*E.KOYU); c.set_line_width(9); c.stroke()
    u = min(3, g.t / g.T * 3.4); pr(g, x - 390 + u * 260, y - 330 - 50 * abs(SIN(u * PI)), 150, SIN(g.t * 8) * .2); g.k(px=(x - 620, 1760, 520), poz="kos", yuz="kizgin")
def s4(g):
    c = g.c; E.vapur(c, 400 + g.t * 90, 1130, 900, g.t); q = g.k(px=(500 + g.t * 90, 915, 360), tip="dede", poz="goster", yuz="mutlu"); pr(g, q["sag"][0] + 45, q["sag"][1] - 18, 150, SIN(g.t * 7) * .15); E.dalga(c, 1110, g.t, 90); X = 170 + g.t * 110; g.k(px=(X, 1560 + 14 * SIN(g.t * 6), 480), poz="kos", yuz="kizgin"); E.dalga(c, 1330, g.t + 2, 110, (.1, .4, .65), hiz=3.2)
    for i in range(3): a, b = 200 + i * 300 + g.t * 40, 560 + 60 * SIN(i * 2 + g.t); E.cizgi(c, [(a - 45, b - 18 * abs(SIN(g.t * 7 + i))), (a, b), (a + 45, b - 18 * abs(SIN(g.t * 7 + i)))], 9, (1, 1, 1))
def s5(g):
    X, Y = g.P(.0, 1.75); u = yum((g.t - .7) / .6); golge_kisi(g, lambda: g.k(.55, .9, tip="adam", poz="comel", ayna=True), .94); pr(g, X + 190 - 190 * u, Y - 4 - 6 * u, 150 * (1 - .75 * u) + 1, -.1) if u < 1 else None; g.grup(lambda: g.k(-.72, -.2, poz="bas" if g.t < 1.4 else "goster", yuz="saskin", bak=(.9, .1)))
def s6(g): X, Y = g.P(0, 1.3); u = yum((g.t - .5) / 1.0); g.isik(X, Y - 250, 200 + 620 * u, (1, .8, .3), .3 + .5 * u); g.grup(lambda: g.k(-.3, .2, poz="it", yuz="korku", bak=(.5, .2)))
def oda(g, n=420): bozuk(g, 540, 1660, 1560, 1080, n); g.isik(540, 1000, 800, (1, .8, .3), .25 + .05 * SIN(g.t * 3))
def s7(g): oda(g); g.k(px=(250, 1860, 620), poz="kollar", yuz="saskin", bak=(.6, .8)); [E.elp(g.c, 300 + i * 120, 560 + ((g.t * .8 + i * .23) % 1) * 900, 30, 20, (.95, .78, .3), 3, g.t * 6 + i) for i in range(6)]
def s8(g): oda(g); k = g.kn == "sofor"; q = g.k(px=(690, 1560, 760), tip="sofor", poz="tek", yuz="yorgun", bak=(-.4, 0)); E.elp(g.c, q["sag"][0] + 10, q["sag"][1] - 34 - 60 * abs(SIN(g.t * 4)), 34, 24 * abs(COS(g.t * 9)) + 4, (.95, .78, .3), 4); g.k(px=(220, 1860, 660), poz="dur", yuz="saskin", bak=(.7, .3))
def s9(g): oda(g); g.k(px=(760, 1600, 700), tip="sofor", poz="omuz", yuz="uzgun", bak=(-.5, 0)); g.k(px=(330, 1860, 800), poz="goster" if g.t > 1.2 else "dusun", yuz="saskin", bak=(.5, .6))
def s10(g):
    r = random.Random(2)
    for i in range(34): x = r.uniform(0, 1080); y = (r.uniform(-1900, 0) + g.t * r.uniform(700, 1100)) % 2000; E.elp(g.c, x, y, 26, 26 * abs(COS(g.t * 7 + i)) + 4, [(.95, .78, .3), (.82, .84, .88)][i % 2], 3, .2)
    P = [(-.95, 2.2), (-.35, 2.5), (.35, 2.4), (1.0, 2.2), (-.8, .9), (.85, .9)]; g.kal(P, ["kollar", "zipla"], "guler", 6); g.k(.38, .15, tip="sofor", poz="kollar", yuz="guler"); g.k(-.3, -.1, poz="zipla", yuz="guler")
def s11(g):
    oturan(g); q = g.k(0, -.1, poz="tek", yuz="guler" if g.t < g.T * .4 else "supheli", bak=(.6, -.4)); x, y = q["sag"]; [E.elp(g.c, x + (i - 1) * 34, y - 40 - (i % 2) * 22, 30, 20, [(.95, .78, .3), (.82, .84, .88), (.85, .55, .3)][i], 4) for i in range(3)]; g.t > g.T * .35 and E.rozet(g.c, min(x + 20, g.L(790, 2000)), y - g.L(310, 190), g.L(54, 74), g.L("−5 KURUŞ", "−1¢"), (.75, .12, .14), geri((g.t - g.T * .35) / .25))
Y_ = ("dolmus", "stadyum"); KASA = "#5a4630-#1c140c"
SAHNELER = [
    S(Y_, "Dolmuşta iki yüz lira uzattım. Para üstü hiç gelmedi!", "I passed twenty bucks down the row for a hot dog. My change never came!", s1, [(0, .5, .62, 1.1, 1.15), (.55, .6, .52, 1.4, 1.5)], "kagit asagi*.6@1.9"),
    S(Y_, "Bu sefer peşine düştüm. Elden ele gidiyordu.", "So this time, I followed it. Hand to hand to hand.", s2, (.5, .6, 1.05, 1.15), "kagit kagit@.5 kagit@1.0 kagit@1.5"),
    S("sokak_aksam", "Otobüse bindi.", "Onto a bus.", s4b, (.5, .65, 1.0, 1.12), "korna*.5 kagit@.6", mn=1.4),
    S("gok_gun", "Vapura geçti. Ben de arkasından!", "Onto a ferry. And I went right after it!", s4, (.5, .58, 1.0, 1.1), "su ruzgar*.5"),
    S("koridor_gece", "Gece yarısı, biri onu bir kapının altından itti.", "At midnight, somebody slid it under a door.", s5, [(0, .55, .55, 1.05, 1.15), (.5, .5, .72, 1.5, 1.65)], "kalp kagit@.9 dram*.6@1.3"),
    S("koridor_gece", "Kapıyı yavaşça açtım.", "I opened it. Slowly.", s6, (.5, .5, 1.15, 1.4), "gicir", ek=.3),
    S(KASA, "İçerisi tavana kadar bozuk paraydı!", "The room was full of coins. Up to the ceiling!", s7, (.45, .7, 1.4, 1.0), "para para*.7@.5 parla*.6@.3"),
    S(KASA, [("sofor", "Elli yıldır sayıyorum. Bitmiyor evladım!")], [("sofor", "I've been counting for fifty years, kid. It never ends!")], s8, (.6, .6, 1.15, 1.3), "para*.5", alt=0.15),
    S(KASA, "Kimsenin alamadığı bütün para üstleri buradaymış!", "All the change nobody ever got back. It was right here!", s9, (.45, .65, 1.2, 1.05), "dram*.6@.9"),
    S("sokak", "Hepsini geri dağıttık!", "We gave it all back!", s10, (.5, .6, 1.0, 1.12), "tezahurat para@.2 para*.7@.8", mn=1.9),
    S(Y_, "Benimki de geldi. Beş kuruş eksik!", "Mine came too. One penny short!", s11, (.52, .56, 1.15, 1.25), "ding*.6 asagi*.7@1.2", son=True, ek=1.3),
]
