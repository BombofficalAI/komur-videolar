from motor import *
MUZIK = "holizna_tension_in_the_air"
def s1(g): X, Y = g.P(.02, .75, 1.35); E.kagit(g.c, X, Y, 230, 130, g.L(["GİRMEK", "YASAK"], ["KEEP", "OUT"]), 0, (.98, .95, .85), 44, (.75, .1, .1)); g.k(-.5, 0, poz="tek", yuz="supheli", bak=(.7, .3))
def s2(g): g.k(-.6, 0, poz="kollar", yuz="korku", bak=(.6, 0)); q = g.k(.32, .15, tip="teyze", poz="yukari", yuz="kizgin", yon=-1, bak=(-.6, 0), ayna=False)
def s3(g):
    for i, (tp, x, y) in enumerate([("adam", -.8, .5), ("anne", -.27, .6), ("takim", .27, .6), ("dede", .8, .5), ("genc", -.55, .05), ("ogretmen", .55, .05)]): q = g.k(x, y, tip=tp, poz="kavus" if i % 2 else "tut", yuz=["yorgun", "normal", "supheli"][i % 3], faz=i * .4); i % 2 == 0 and E.bardak(g.c, q["sag"][0] - 12, q["sag"][1] - 40, 70, g.t + i)
def s4(g):
    q = [0]; g.grup(lambda: q.__setitem__(0, g.k(-.55, 0, poz="tek", yuz="mutlu", bak=(.8, 0)))); x, y = q[0]["sag"]; g.isik(x + 30, y - 10, 260, (1, .8, .3), .6); E.anahtar(g.c, x + 45, y - 15, 150, SIN(g.t * 3) * .15)
def s5(g): [E.yildiz(g.c, x, y, 26 * max(0, SIN(g.t * 5 + i * 1.7)), (1, 1, .9)) for i, (x, y) in enumerate([(300, 1330), (640, 1320), (900, 1100), (190, 900), (760, 700), (480, 480)])]; g.grup(lambda: g.k(-.3 , -.05, poz="yuru" if g.t < .8 else "kollar", yuz="saskin", bak=(.4, .4)))
def s6(g):
    c = g.c; E.bardak(c, 800, 1090, 250, g.t); g.isik(800, 1000, 380, (1, .8, .4), .25); E.kagit(c, 330, 1000 if 0 else 1010, 420, 260, g.L(["HOŞ", "GELDİN"], ["WELCOME"]), -.08, (1, .98, .9), 84, (.55, .1, .15)); g.t > 1.3 and g.el(1000 - 60 * yum((g.t - 1.3) / .3), 1190, 85, PI + .2, (.05, .05, .06), (.86, .13, .15))
def s7(g):
    q = [0]; u = yum(g.t / .5); g.grup(lambda: (g.k(-.55 - .5 * (1 - u) * 0, .35, tip="teyze", poz="kavus" if g.t < 1.8 else "tek", yuz="mutlu", bak=(.5, .1)), g.k(.35, 0, poz="kollar", yuz="korku", bak=(-1, 0))))
def s8(g): g.k(-.5, .1, tip="teyze", poz="kulak", yuz="guler"); g.k(.55, 0, poz="kollar", yuz="saskin", bak=(-.6, .2)); X, Y = g.P(.0, .8, 1.9); g.t < 1.0 and [E.cizgi(g.c, [(X + COS(a) * 120, Y + SIN(a) * 120), (X + COS(a) * (150 + 20 * SIN(g.t * 40)), Y + SIN(a) * (150 + 20 * SIN(g.t * 40)))], 10, (1, .9, .4)) for a in [i * PI / 6 for i in range(12)]]; E.zil(g.c, X, Y, 48)
def golge_kapi(g): [E.kutu(g.c, 540 + d * 62 - 40, 1385, 80, 66, 8, (.05, .02, .01, .92), 0) or E.yol(g.c, [(540 + d * 62 - 38, 1450), (540 + d * 62 + 38, 1450), (540 + d * 78 + 48, 1530), (540 + d * 78 - 48, 1530)], (.03, .01, .01, .6), 0) for d in (-1, 1)]
def s9(g): golge_kapi(g); g.grup(lambda: (g.k(-.58, .1, tip="teyze", poz="tek", yuz="guler", bak=(.6, 0)), g.k(.6, -.1, poz="bas", yuz="korku", bak=(-.8, 0))))
def misafirDede(g, *a, **k): return g.k(*a, tip="dede", **k)
def s9(g):
    X, Y = g.P(0, 1.3); u = yum((g.t - .3) / .5); g.isik(X, Y - 300, 620 * u + 1, (.6, .75, 1), .55); g.grup(lambda: (misafirDede(g, 0, .9, poz="tek" if g.t > 1.2 else "dur", yuz="guler" if g.t > 1.0 else "normal"), g.k(-.66, .05, tip="teyze", poz="kavus", yuz="guler", bak=(.6, 0)), g.k(.68, -.1, poz="kollar" if g.t < 1.6 else "omuz", yuz="saskin", bak=(-.8, 0)))); E.yagmur(g.c, 540, 700, 330, 620, g.t, 18)
def cay(g, x, y): E.bardak(g.c, x, y, 120, g.t)
def s10(g):
    g.grup(lambda: (g.k(-.5, .3, tip="teyze", poz="dur", yuz="mutlu", bak=(.6, 0)), misafirDede(g, .5, .3, poz="kavus", yuz="mutlu", bak=(-.6, 0)))); E.takvim(g.c, 540, 760, 250, g.L("YIL", "YEAR"), str(1997 + min(30, int(g.p * 46))), .0, (.55, .3, .5))
def s11(g): q = [0]; g.grup(lambda: (g.k(.45, .3, tip="dede", poz="tut", yuz="guler", bak=(-.5, 0)), q.__setitem__(0, g.k(-.4, .2, tip="teyze", poz="uzat", yuz="guler", bak=(.6, 0))))); cay(g, q[0]["sag"][0] + 30, q[0]["sag"][1] - 60)
def s12(g):
    q = [0]; g.grup(lambda: (g.k(-.68, .5, tip="teyze", poz="bel", yuz="guler", bak=(.6, 0)), g.k(.68, .5, tip="dede", poz="salla", yuz="guler", bak=(-.5, 0)), q.__setitem__(0, g.k(0, -.15, poz="tut", yuz="guler")))); x, y = (q[0]["sol"][0] + q[0]["sag"][0]) / 2, q[0]["sag"][1]; E.elp(g.c, x, y - 6, 120, 24, (.97, .97, 1), 5); E.yol(g.c, [(x - 70, y - 14), (x + 70, y - 14), (x + 70, y - 80), (x - 40, y - 100)], (.55, .3, .16), 6); E.cizgi(g.c, [(x - 64, y - 48), (x + 68, y - 44)], 14, (.97, .9, .8)); E.dai(g.c, x + 20, y - 104, 18, (.85, .1, .15), 4)
SAHNELER = [
    S("koridor", "Anneannemin misafir odasına girmek yasaktı.", "Nobody was allowed in Grandma's good living room.", s1, [(0, .5, .42, 1.45, 1.35), (.5, .45, .55, 1.1, 1.18)], "tak*.6"),
    S("koridor", [("teyze", "Orası misafire! Ayıp olur!")], [("teyze", "That room is for guests!")], s2, (.52, .55, 1.15, 1.28), "pop"),
    S("mutfak", "Otuz yılda tek bir misafir bile içeri giremedi.", "In thirty years, not one guest ever made it in.", s3, (.5, .58, 1.0, 1.15), "tik@.5 tik@1.0 tik@1.5"),
    S("koridor_gece", "Bir gece anahtarı buldum.", "One night, I found the key.", s4, (.45, .55, 1.1, 1.3), "ding*.7@.3 gicir*.7@1.0"),
    S("misafir", "İçerisi pırıl pırıldı.", "Everything was spotless.", s5, (.5, .55, 1.0, 1.12), "parla", mn=1.7),
    S("misafir_yakin", "Masada bir kart vardı: Hoş geldin. Çay hâlâ sıcaktı!", "There was a card: Welcome. And the tea was still warm!", s6, [(0, .38, .55, 1.2, 1.25), (.55, .56, .55, 1.12, 1.2)], "kagit dram*.7@1.6"),
    S("misafir", [("komur", "Arkamı döndüm, anneannem!"), ("teyze", "İyi ki geldin. Birazdan burada olur.")], [("komur", "Grandma was behind me."), ("teyze", "Good, you're here. Any minute now.")], s7, [(0, .5, .55, 1.1, 1.15), (.45, .35, .5, 1.45, 1.6)], "bum*.8"),
    S("koridor", "Otuz yıldır ilk kez kapı çaldı.", "For the first time in thirty years, the doorbell rang.", s8, (.5, .5, 1.0, 1.15), "zil"),
    S("koridor_gece", [("komur", "Kapıyı açtım."), ("dede", "Kusura bakma, biraz geç kaldım!")], [("komur", "I opened it."), ("dede", "Sorry, I'm a little late!")], s9, [(0, .5, .52, 1.25, 1.35), (.35, .5, .5, 1.5, 1.62)], "gicir yagmur*.5@.4"),
    S("misafir", "Otuz yıl önce, çaya gelirim demiş. Anneannem çayı hep sıcak tutmuş!", "Thirty years ago, he said he'd come for tea. She kept it warm the whole time!", s10, (.5, .56, 1.05, 1.2), "tik@.3 tik@.7 tik@1.1 tik@1.5 tik@1.9 parla*.5@2.6", alt=.185),
    S("misafir", [("teyze", "Otur, çayın soğumasın.")], [("teyze", "Sit down, before your tea gets cold.")], s11, (.45, .58, 1.25, 1.35), "ding*.4"),
    S("misafir", "Meğer o oda yasak değilmiş. Hep onu bekliyormuş!", "That room was never forbidden. It was just waiting for him.", s12, (.5, .58, 1.2, 1.02), "parla*.5", son=True, ek=1.1),
]
