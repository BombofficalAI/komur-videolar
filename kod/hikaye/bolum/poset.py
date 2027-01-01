from motor import *
MUZIK = "komiku_action_epic"
RK = [(.95, .95, .97), (.9, .25, .2), (.25, .55, .85), (.95, .75, .2), (.35, .7, .4), (.6, .4, .75)]
def yagan(g, ad, n=12, hiz=700, s=170, tur="torba"):
    r = random.Random(6)
    for i in range(n):
        x = r.choice([r.uniform(60, 300), r.uniform(780, 1030)]); y = 2150 - (r.uniform(0, 2500) + g.t * hiz * r.uniform(.8, 1.3)) % 2500; a = g.t * r.uniform(-2, 2) + i; k = s * r.uniform(.8, 1.3)
        if tur == "torba": E.torba(g.c, x, y, k, RK[i % 6], ad[i % len(ad)], a, (.8, .1, .1) if i % 6 == 0 else (1, 1, 1))
        elif i % 3 == 0: E.torba(g.c, x, y, k, (.72, .54, .35), "", a)
        elif i % 3 == 1:
            with E.yer(g.c, x, y, a): E.kutu(g.c, -k * .45, -k * .6, k * .9, k * 1.2, k * .28, (.66, .55, .38), 5); E.cizgi(g.c, [(-k * .32, -k * .38), (k * .32, -k * .38)], 9, (.4, .28, .16))
        else:
            with E.yer(g.c, x, y, a): [E.kutu(g.c, -k * .75 + d * k * .8, -k * .35, k * .7, k * .8, k * .12, (.65, .2, .2), 5) or E.cizgi(g.c, [(-k * .65 + d * k * .8, k * .05), (-k * .15 + d * k * .8, k * .05)], 10, (.95, .8, .4)) for d in (0, 1)]
def s1(g):
    X, Y = 640, 1330; r = random.Random(2); u = yum(g.t / 1.4); c = g.c
    c.save(); c.rectangle(0, 0, 1080, Y - 330); c.clip(); g.k(px=(X, Y - 250 + 520 * u, 620), poz="dus", yuz="korku", don=PI + SIN(g.t * 9) * .08) if 0 else g.k(px=(X, Y - 120 + 430 * u, 640), poz="dus", yuz="korku"); c.restore()
    for i in range(9): E.torba(c, X - 230 + i * 57, Y - 330 + 22 * SIN(i * 2 + g.t * 6), 130, RK[(i * 2) % 6], "", r.uniform(-.5, .5))
    E.torba(c, X, Y, 620, (.92, .92, .95), g.L("POŞET", "BAGS"), SIN(g.t * 9) * .025, (.8, .1, .1), 640)
def dusen(g, yuz="korku", h=760): g.grup(lambda: g.k(px=(540 + 30 * SIN(g.t * 3), 1500 + 30 * SIN(g.t * 2), h), poz="dus", yuz=yuz, don=SIN(g.t * 2.4) * .25))
def s2(g): dusen(g); yagan(g, g.L(["MARKET", "FIRSAT", "UCUZ"], ["MART", "SALE", "SHOP"]), 13, 1100)
def s3(g): dusen(g, "saskin"); yagan(g, g.L(["1998", "BAKKAL", "2001"], ["1998", "VIDEO", "2001"]), 13, 900)
def s4(g):
    yagan(g, g.L(["1998", "BAKKAL", "2001"], ["1998", "VIDEO", "2001"]), 7, 300); q = [0]; g.grup(lambda: q.__setitem__(0, g.k(-.05, 0, poz="yukari", yuz="guler", bak=(.4, .8)))); x, y = q[0]["sag"]; g.isik(x + 10, y - 70, 320, (1, .9, .5), .6); E.makas(g.c, x + 10, y - 70, 230, .3 + SIN(g.t * 4) * .1, .15 + .15 * abs(SIN(g.t * 6)))
def s5(g): dusen(g, "saskin", 700); yagan(g, [""], 13, 1000, 200, "eski")
def s6(g): g.grup(lambda: (g.k(.38, .3, tip="eski", poz="kavus", yuz="yorgun", bak=(-.5, 0)), g.k(-.5, -.15, poz="kollar", yuz="saskin", bak=(.8, .2)))); [E.torba(g.c, 80 + i * 180, 1790 + (i % 2) * 40, 210, [(.72, .54, .35), (.6, .48, .33)][i % 2], "", (i - 3) * .1) for i in range(7)]
def s7(g): g.grup(lambda: (g.k(.2, .3, tip="eski", poz="omuz" if g.t < 1.9 else "tek", yuz="yorgun" if g.t < 1.9 else "saskin", bak=(-.5, 0)), g.k(-.6, -.15, poz="dur", yuz="saskin", bak=(.8, .2))))
def s8(g): g.grup(lambda: (g.k(.35, .3, tip="eski", poz=dict(KS.poz_al("goster", g.t), R=(.22, .35)), yuz="normal", bak=(0, -.8)), g.k(-.5, -.15, poz="omuz", yuz="korku", bak=(.3, -1)))); X = 640; [E.yol(g.c, [(X - 50, 1690 + i * 60 + 20 * SIN(g.t * 6)), (X + 50, 1690 + i * 60 + 20 * SIN(g.t * 6)), (X, 1745 + i * 60 + 20 * SIN(g.t * 6))], (1, .85, .2), 7) for i in range(2)]
def katli(g, x, y, s, rot=0):
    with E.yer(g.c, x, y, rot) as c: E.yol(c, [(-s * .55, s * .42), (s * .55, s * .42), (0, -s * .5)], (.95, .95, .98), 8); E.yol(c, [(-s * .55, s * .42), (0, s * .42), (0, -s * .5)], (.86, .86, .92), 5); E.yazi(c, 0, s * .3, s * .19, g.L("KÖMÜR", "INKY"), (.8, .1, .1))
def s9(g): X, Y = g.P(.35, -.1, .55); g.isik(X, Y, 520, (1, .9, .6), .7); katli(g, X, Y + 12 * SIN(g.t * 3), 300, .05 * SIN(g.t * 2)); g.grup(lambda: g.k(-.5, 0, poz="kollar", yuz="saskin", bak=(.8, -.2)))
def s10(g):
    q = [0]; g.isik(540, 1130, 520, (1, .9, .6), .5); g.grup(lambda: q.__setitem__(0, g.k(-.0, 0, poz="tut", yuz="korku", bak=(0, -.8)))); x, y = (q[0]["sol"][0] + q[0]["sag"][0]) / 2, q[0]["sag"][1]; katli(g, x, y - 10 + SIN(g.t * 22) * 5 * (g.t > .9), 260, SIN(g.t * 25) * .04 * (g.t > .9))
def buyukPoset(g, X, Y): E.torba(g.c, X, Y, 560, (.92, .92, .95), g.L("POŞET", "BAGS"), SIN(g.t * 9) * .02, (.8, .1, .1), 580)
def s10(g):
    X, Y = 540, 1400; u = geri(g.t / .5); g.isik(X, Y - 300, 520, (1, .9, .6), .4); g.c.save(); g.c.rectangle(0, 0, 1080, Y - 270); g.c.clip(); q = g.k(px=(X, Y + 360 - 470 * u, 720), poz="yukari", yuz="guler"); g.c.restore(); E.makas(g.c, q["sag"][0], q["sag"][1] - 60, 170, .3); buyukPoset(g, X, Y)
def s11(g): q = g.k(-.45, 0, poz="tek", yuz="guler", bak=(.7, 0)); E.makas(g.c, q["sag"][0] + 20, q["sag"][1] - 60, 190, .3); g.k(.45, .1, tip="anne", poz="kollar", yuz="saskin", bak=(-.6, 0))
def s12(g):
    X, Y = 330, 1480; u = geri((g.t - .2) / .5); g.c.save(); g.c.rectangle(0, 0, 1080, Y - 270); g.c.clip(); g.k(px=(X, Y + 380 - 470 * u, 760), tip="eski", poz="kollar", yuz="saskin", bak=(.7, 0)) if g.t > .2 else 0; g.c.restore(); buyukPoset(g, X, Y); g.k(.62, .1, tip="anne", poz="bas" if g.t > .9 else "tek", yuz="saskin", bak=(-.8, 0))
def s13(g): k = g.kn == "anne"; g.k(.48, .1, tip="anne", poz="tut" if k else "kollar", yuz="saskin" if k else "guler", bak=(-.7, 0)); q = g.k(-.42, .1, tip="eski", poz="tek" if k else "yukari", yuz="mutlu" if k else "guler", bak=(.6, 0)); E.torba(g.c, q["sag"][0] + 10, q["sag"][1] + 70 if k else q["sag"][1] - 60, 150, (.15, .15, .18))
def s14(g): g.k(-.42, .35, tip="eski", poz="kollar", yuz="guler"); g.k(.45, .35, tip="anne", poz="kollar", yuz="guler"); g.k(0, -.15, poz="omuz" if g.t < 1.6 else "zipla", yuz="saskin" if g.t < 1.6 else "guler"); E.konfeti(g.c, g.t, 40)
SAHNELER = [
    S("mutfak", "Poşet dolu poşetin içine düştüm!", "I fell into the bag full of bags!", s1, (.55, .55, 1.1, 1.3), "kagit*.7 asagi@.4"),
    S("poset1", "Önce market poşetleri vardı.", "First, there were grocery bags.", s2, (.5, .55, 1.0, 1.15), "ruzgar kagit@.4"),
    S("poset2", "Sonra, yıllar önce kapanan bakkalların poşetleri.", "Then bags from stores that closed years ago.", s3, (.5, .55, 1.0, 1.12), "ruzgar kagit@.6 kagit@1.3"),
    S("poset2", "Annemin yirmi yıldır aradığı makası buldum!", "I found the scissors Mom lost twenty years ago!", s4, (.5, .55, 1.05, 1.25), "parla tak@1.2"),
    S("poset3", "Daha derinde kese kâğıtları, çuvallar, heybeler.", "Even deeper: paper bags, sacks, saddlebags.", s5, (.5, .55, 1.0, 1.15), "asagi*.7 ruzgar*.7@.6"),
    S("poset3", "Ve dipte bir adam yaşıyordu!", "And at the bottom, a man was living there!", s6, (.5, .6, 1.05, 1.2), "dram"),
    S("poset3", [("eski", "Ben çöp poşeti almaya girmiştim. Hangi yıldayız?")], [("eski", "I just came in for a trash bag. What year is it?")], s7, (.5, .55, 1.12, 1.25), "kagit*.5"),
    S("poset3", "Çıkış aşağıda, dedi.", "The way out is down, he said.", s8, (.5, .62, 1.0, 1.12), "gurul*.6"),
    S("poset1", "En sonda tek bir poşet vardı. Üstünde benim adım yazıyordu!", "At the very end was one single bag. It had my name on it!", s9, [(0, .5, .58, 1.0, 1.08), (.5, .62, .66, 1.4, 1.6)], "parla*.7 dram*.7@1.9"),
    S("mutfak", "Açtım. Bizim mutfağa çıktım!", "I opened it, and climbed out into our own kitchen!", s10, (.5, .6, 1.08, 1.02), "kagit pop@.2 parla*.5@.5", alt=.15),
    S("mutfak", [("anne", "Aa! Benim makasım!")], [("anne", "Hey! My scissors!")], s11, (.5, .55, 1.15, 1.25), "ding*.5"),
    S("mutfak", "Arkamdan o adam da çıktı. Annem donup kaldı.", "Then the man climbed out after me. Mom froze.", s12, [(0, .4, .6, 1.2, 1.25), (.55, .72, .52, 1.5, 1.62)], "kagit@.2 dram*.8@1.5"),
    S("mutfak", [("anne", "Baba?"), ("eski", "Çöp poşetini buldum kızım!")], [("anne", "Dad?"), ("eski", "I found the trash bag, sweetheart!")], s13, [(0, .62, .52, 1.4, 1.45), (.34, .4, .55, 1.25, 1.35)], "parla*.5@.8"),
    S("mutfak", "Kırk yıl önce çöp poşeti almaya giden dedemmiş!", "It was my grandpa. He went to get a trash bag forty years ago!", s14, (.5, .58, 1.15, 1.0), "tezahurat*.6@1.4", son=True, ek=1.1),
]
