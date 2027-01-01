from motor import *
from bolum_ortak import golge_kisi, sira_kisiler
MUZIK = "holizna_tension_in_the_air"
def s1(g):
    g.k(.78, .95, tip="ogretmen", yuz="yorgun", faz=-g.t)
    for i, (tp, x, y) in enumerate([("adam", .2, .8), ("teyze", -.1, .5), ("genc", -.38, .2)]): g.k(x, y, tip=tp, poz="tut" if i else "uzat", yuz=["normal", "supheli", "yorgun"][i], faz=-g.t + 1)
    g.k(-.72, -.15, poz="dur" if g.t < 1.6 else "goster", yuz="yorgun" if g.t < 1.6 else "kizgin")
def s2(g): sira_kisiler(g, 9, x0=.72, x1=-.1, y0=.5, y1=7.5); g.k(-.5 + g.t * .07, 0, poz="yuru", yuz="supheli", bak=(.8, .2))
def s3(g): sira_kisiler(g, 8, ("uyku", "yorgun"), tohum=5, x0=.8, x1=-.5, y0=.5, y1=6); g.k(-.6 + g.t * .16, -.1, poz="yuru", yuz="yorgun", bak=(.7, .2))
def s4(g):
    q = g.k(.3, .25, tip="eski", poz="omuz" if g.kn == "eski" else "kavus", yuz="yorgun", bak=(-.6, .1)); x, y, r = q["bas"]; Y = g.P(.3, .25)[1]; c = g.c
    c.new_path(); c.move_to(x - r * .9, y + r * .3); c.curve_to(x - r * 1.3, y + r * 2.5, x - r * .9 + 12 * SIN(g.t * 2), Y - 160, x - r * .4, Y + 8); c.curve_to(x, Y + 26, x + r * .2, Y + 26, x + r * .5, Y + 8); c.curve_to(x + r * 1.0 + 12 * SIN(g.t * 2), Y - 160, x + r * 1.3, y + r * 2.5, x + r * .9, y + r * .3); c.curve_to(x + r * .5, y + r * .95, x - r * .5, y + r * .95, x - r * .9, y + r * .3); c.close_path(); E.dol(c, (.78, .76, .72), 6)
    [E.cizgi(c, [(x + d * r * .35, y + r * 1.4), (x + d * r * .25, Y - 60)], 5, (.6, .58, .54)) for d in (-1, 0, 1)]; g.k(-.5, -.1, poz="kollar" if g.t < 1.8 else "dur", yuz="saskin", bak=(.8, -.2 if g.t < 1.6 else .2))
def gise(g, no=None, kisi=None, isikli=1.):
    c = g.c; g.isik(540, 1080, 720, (1, .85, .5), .45 * isikli); E.kutu(c, 230, 760, 620, 840, 16, (.34, .22, .16), 10); E.kutu(c, 280, 860, 520, 420, 8, (.95, .82, .5) if isikli > .3 else (.1, .09, .1), 8)
    if kisi: c.save(); c.rectangle(284, 864, 512, 412); c.clip(); kisi(); c.restore()
    [E.cizgi(c, [(x, 862), (x, 1278)], 8, (.25, .16, .12), False) for x in (410, 670)]; E.kutu(c, 200, 1280, 680, 56, 8, (.5, .33, .22), 8)
    if no: E.pano(c, 540, 690, 260, 170, [no], (.05, .05, .07), (1, .25, .15), 18, 140)
def s5(g):
    X, Y = g.P(0, 1.2); g.isik(X, Y - 250, 420, (1, .8, .4), .4)
    golge_kisi(g, lambda: [g.k(x, y, tip=t, poz="dur", faz=i) for i, (t, x, y) in enumerate([("adam", -.35, 1.5), ("teyze", -.5, 1.1), ("baba", -.66, .7), ("anne", -.85, .3)])], .93); g.grup(lambda: g.k(.25 - .12 * g.t, -.1, poz="yuru", yuz="korku", bak=(-.3, .3)))
def s6(g): gise(g, "7" if (g.t % .9) < .62 else " "); g.grup(lambda: g.k(-.05, -.5, poz="dur", yuz="saskin", bak=(.2, .9)), (.1, .05, .02, .3))
def fisi(g, x, y, s, t, rot=0): E.kagit(g.c, x, y, s, s * 1.25, [t], rot, (.93, .88, .74), s * .7, (.5, .1, .1)); E.yazi(g.c, x, y - s * .42, s * .13, g.L("SIRA NO", "NUMBER"), (.3, .2, .15))
def s7(g):
    c = g.c; u = yum((g.t - .4) / .8); g.isik(540, 1000, 700, (1, .7, .3), .25); E.kutu(c, -60, 1180, 1200, 900, 120, (.86, .13, .15), 14); E.cizgi(c, [(230, 1250), (850, 1250)], 26, (.5, .05, .08)); c.save(); c.rectangle(0, 0, 1080, 1252); c.clip(); E.kagit(c, 540, 1420 - 430 * u, 300, 380, [""], .05 + .02 * SIN(g.t * 5), (.93, .88, .74)); c.restore(); g.el(820 - 60 * u, 1290 - 420 * u, 100, PI - .35, (.05, .05, .06), (.86, .13, .15))
def s8(g): z = geri(g.t / .3); g.isik(540, 1000, 800, (1, .5, .2), .5); fisi(g, 540, 1020, 620 * z, "7", .04 * SIN(g.t * 7))
def s9(g): gise(g, "7", lambda: g.k(px=(540, 1560, 640), tip="ogretmen", poz="goster" if g.t > .8 else "kollar", yuz="kizgin" if g.t > 1.2 else "saskin")); g.k(-.48, -.45, poz="omuz", yuz="korku", bak=(.6, .7)); fisi(g, 300, 1230, 110, "7", -.1)
def s10(g):
    for i in range(11): x = -2.2 + ((g.t * 1.9 + i * .47) % 4.6); g.k(x, [.9, 2.0, 3.2][i % 3], tip=["adam", "kiz", "teyze", "genc", "dede", "anne", "takim", "baba"][i % 8], poz="kos", yuz="guler", faz=i * .3)
    g.k(0, -.2, poz="zipla", yuz="guler"); E.konfeti(g.c, g.t, 50)
def s11(g): g.k(.62, .9, tip="ogretmen", poz="salla", yuz="mutlu", bak=(-.5, 0)); q = g.k(-.25, .05, poz="uzat", yuz="guler", bak=(.6, 0)); E.ekmek(g.c, q["sag"][0] + 20, q["sag"][1] - 30, 210, -.3)
def s12(g):
    g.k(.62, .9, tip="ogretmen", poz="kavus", yuz="normal", bak=(-.5, 0)); g.k(-.25, .05, poz="omuz" if g.t > .7 else "uzat", yuz="yorgun" if g.t > .7 else "saskin", bak=(.6, 0) if g.t < 1.3 else (0, 0)); E.pano(g.c, 700, 700, 400, 150, [g.L("KAPALI", "CLOSED")], (.7, .1, .12), (1, 1, 1), 18, 84)
SAHNELER = [
    S("market", "Girdiğim her sıra duruyor. Bu sefer nedenini bulacağım!", "Every line I join stops moving. This time, I'm finding out why!", s1, [(0, .5, .6, 1.0, 1.05), (.5, .25, .55, 1.4, 1.5)], "asagi*.6 tak@1.7"),
    S("sokak", "Öne doğru yürüdüm. Sıra marketten çıkıp sokağa uzanıyordu.", "I walked to the front. The line went out the door and down the street.", s2, (.5, .58, 1.2, 1.0), "tiktik*.5 tiktik*.5@.8 tiktik*.5@1.6"),
    S("orman", "Ormanı geçti, dağı geçti!", "Through the woods. Over the hills!", s3, (.5, .55, 1.0, 1.12), "ruzgar*.7"),
    S("osmanli", [("komur", "Bir adamın sakalı yere değiyordu."), ("eski", "Girdiğimde çocuktum.")], [("komur", "One man's beard touched the floor."), ("eski", "I was a kid when I got in.")], s4, [(0, .58, .72, 1.3, 1.2), (.55, .6, .5, 1.45, 1.55)], "dram*.5@.4"),
    S("koridor_gece", "Sıranın başı, karanlık bir koridordaydı.", "The front of the line was in a dark hallway.", s5, (.5, .55, 1.0, 1.2), "gicir*.7 kalp@.8"),
    S("koridor_gece", "Tek bir gişe. Tek bir numara: Yedi.", "One window. One number: Seven.", s6, (.5, .46, 1.0, 1.3), "elek*.3 elek*.3@.9 elek*.3@1.8"),
    S("#2a1c1c-#0c0808", "Cebimden eski bir fiş çıktı.", "I found an old ticket in my pocket.", s7, (.5, .55, 1.0, 1.15), "kagit@.5 kalp*.8@1.0"),
    S("#2a1c1c-#0c0808", "Yedi!", "Seven!", s8, (.5, .52, 1.0, 1.15), "dram", mn=1.3, ek=.4),
    S("koridor_gece", [("ogretmen", "Yıllardır sizi bekliyoruz!")], [("ogretmen", "We've been waiting for you for years!")], s9, (.5, .52, 1.2, 1.35), "bum*.7", alt=0.15),
    S("sokak", "Fişi verdim. Dünyadaki bütün sıralar aynı anda yürüdü!", "I handed it over. Every line on Earth started moving!", s10, (.5, .6, 1.0, 1.12), "kasa tezahurat@.5 whoosh@1.0 whoosh@1.6"),
    S("market", "Markete koştum. Sıra nihayet bana geldi!", "I ran back to the store. It was finally my turn!", s11, (.5, .56, 1.1, 1.2), "ding*.6@1.0"),
    S("market", [("ogretmen", "Kasa kapandı.")], [("ogretmen", "Register's closed.")], s12, (.5, .54, 1.25, 1.05), "asagi*.7@.7", son=True, ek=1.5, alt=0.15),
]
