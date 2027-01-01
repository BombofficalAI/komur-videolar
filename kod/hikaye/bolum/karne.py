from motor import *
MUZIK = "komiku_action_epic"
def krn(g, x, y, w, rot=0, imza=False): E.karne(g.c, x, y, w, g.d, g.L([("Mat", "2"), ("Türkçe", "3"), ("Beden", "5")], [("Math", "D"), ("English", "C"), ("Gym", "A")]), g.L("KÖMÜR KARA", "INKY INKWELL"), rot, imza=imza)
def s1(g):
    u = g.t > g.T * .55; q = g.k(-.5 if u else -.1, 0, poz="kollar" if u else "comel", yuz="korku" if u else "supheli", bak=(.8, 0) if u else (.5, -1)); 
    if not u: X, Y = g.P(.35, -.1); krn(g, X, Y - 30, 170, 1.2); E.yol(g.c, [(X - 190, Y + 60), (X + 220, Y + 60), (X + 190, Y - 20), (X - 30, Y - 90)], (.6, .1, .12), 6)
    else: q = g.k(.42, .1, tip="baba", poz="yukari", yuz="kizgin"); krn(g, q["sag"][0], q["sag"][1] - 60, 200, .1)
def s2(g): X, Y = g.P(.35, -.1); E.kopek(g.c, X, Y, 420, g.t, True); krn(g, X - 300, Y - 340, 190, -.2 + SIN(g.t * 9) * .1); g.k(-.62, .1, poz="bas", yuz="korku", bak=(.8, -.2))
def s3(g):
    u = g.t > g.T * .55; q = g.k(.35, .1, tip="kurye", poz="goster", yuz="mutlu", yon=-1, ayna=True) if u else None
    if u: g.k(-.5, 0, poz="kollar", yuz="korku"); krn(g, 560, 1050, 250, .06, True)
    else: X, Y = g.P(.3, 0); g.k(-.45, 0, poz="kavus", yuz="mutlu"); E.koli(g.c, X, Y - 130, 330, g.L("KUTUP", "NORTH POLE"), .04)
def s4(g): u = max(0, g.t - .9); y = 1180 - u * u * 700; E.roket(g.c, 640, y, 760, g.t, g.t > .7); [E.dai(g.c, 640 + (i - 4) * 90 * min(1.6, u * 2), 1580 + SIN(i) * 30, 80 * min(1, u * 3), (.95, .95, .95, .9), 0) for i in range(9)] if u else None; u == 0 and g.k(-.55, -.1, poz="bel", yuz="mutlu")
def s5(g): x, y = 300 + g.t * 160, 1050 - g.t * 170; E.ay(g.c, 850, 480, 170); E.roket(g.c, x, y, 430, g.t, True, .75); krn(g, x - 160, y + 270 if 0 else y + 300, 120, -.3 + SIN(g.t * 3) * .2); E.ip(g.c, (x - 120, y + 110), (x - 160, y + 225), 5)
def cukur(g, X, Y): E.elp(g.c, X, Y, 190, 42, (.18, .18, .2), 6)
def s6(g): X, Y = g.P(.42, -.1); cukur(g, X, Y); q = g.k(-.15, 0, poz="kaz", yuz="supheli"); E.kurek(g.c, q["sag"][0] + 30, q["sag"][1] + 30, 420, -.5); g.t > 1.3 and E.yazi(g.c, X, Y - 210, 100, g.L("TAK!", "CLANK!"), (1, .9, .3), ol=18, rot=.1)
def s7(g):
    X, Y = g.P(.4, -.1); cukur(g, X, Y); E.kutu(g.c, X - 150, Y - 180, 300, 180, 10, (.45, .3, .18), 8); E.kutu(g.c, X - 160, Y - 215, 320, 50, 8, (.55, .38, .22), 8) if g.t < 1.1 else None; E.kutu(g.c, X - 25, Y - 150, 50, 55, 6, (.8, .65, .25), 4)
    if g.t > 1.1: u = geri((g.t - 1.1) / .4); g.isik(X, Y - 260, 380, (1, .9, .6), .5); eski(g, X, Y - 200 - 190 * u, 210, SIN(g.t * 2) * .06)
    g.k(-.45, 0, poz="kollar" if g.t > 1.1 else "comel", yuz="saskin", bak=(.8, 0))
def eski(g, x, y, w, rot=0): E.karne(g.c, x, y, w, g.d, g.L([("Mat", "2"), ("Türkçe", "3"), ("Beden", "5")], [("Math", "D"), ("English", "C"), ("Gym", "A")]), g.L("▒▒▒ KARA", "▒▒▒ BLACK") if 0 else "", rot, (.86, .76, .55))
def buyuk(g, soyad):
    c = g.c; g.isik(540, 1000, 700, (1, .9, .6), .3); E.karne(c, 540, 1020, 700, g.d, g.L([("Matematik", "2"), ("Türkçe", "3"), ("Beden", "5")], [("Math", "D"), ("English", "C"), ("Gym", "A")]), "1989", -.03, (.86, .76, .55))
    with E.yer(c, 540, 1020, -.03):
        E.kutu(c, -290, 280, 580, 130, 12, (.8, .69, .47), 0); E.yazi(c, -200, 365, 66, g.L("SOYADI:", "LAST NAME:"), (.25, .15, .1), w=230); E.elp(c, 130, 345, 110, 34, (.45, .33, .2), 0) if not soyad else E.yazi(c, 140, 372, 92 * geri(g.t / .35), g.L("KARA", "INKWELL"), (.7, .1, .12), w=270)
def s8(g): buyuk(g, False)
def s9(g): buyuk(g, True)
def s10(g):
    q = [g.k(.1, 0, poz="dur", yuz="saskin" if g.t < .9 else "korku", bak=(-1, 0) if g.t > .9 else (0, -.6))]; x, y = q[0]["sag"]; eski(g, x + 10, y - 50, 150, .1); u = yum((g.t - .35) / .4); X, Y = g.P(.1, 0, 1.0); g.el(X - 175 - (1 - u) * 600, Y, 80, .1, (.95, .96, .98), (.93, .94, .97))
def s10(g):
    u = yum((g.t - .5) / .4); q = g.k(.1, 0, poz="dur", yuz="saskin" if g.t < .9 else "korku", bak=(-1, 0) if g.t > .9 else (0, -.6)); eski(g, q["sag"][0] + 10, q["sag"][1] - 50, 150, .1); X, Y = g.P(.1, 0, 1.0); g.el(X - 175 - (1 - u) * 600, Y, 80, .1, (.95, .96, .98), (.93, .94, .97))
def s11(g): q = g.k(-.38, .1, tip="babaay", poz="goster" if g.t < 1.1 else "omuz", yuz="saskin" if g.t < 1.1 else "mutlu", konus=g.kn == "baba", bak=(.6, 0)); z = g.k(.5, 0, poz="tek", yuz="saskin", ayna=True, bak=(.7, 0)); eski(g, z["sag"][0], z["sag"][1] - 60, 170, -.1)
def s12(g):
    X, Y = g.P(.02, -.15); cukur(g, X, Y); u = yum(g.t / 1.6); krn(g, X - 85, Y - 420 + 380 * u, 130, -.1); eski(g, X + 85, Y - 420 + 380 * u, 130, .1); g.k(-.68, 0, tip="babaay", poz="bel", yuz="supheli", bak=(.7, -.6)); g.k(.68, 0, poz="bel", yuz="supheli", bak=(-.7, -.6))
def s13(g):
    X, Y = g.P(.3, -.1); cukur(g, X, Y); u = g.t > 1.5
    if not u: q = g.k(-.25, 0, poz="kaz", yuz="supheli"); E.kurek(g.c, q["sag"][0] + 30, q["sag"][1] + 30, 420, -.5); g.t > .8 and E.yazi(g.c, X, Y - 210, 100, g.L("TAK!", "CLANK!"), (1, .9, .3), ol=18, rot=.1)
    else: z = geri((g.t - 1.5) / .35); E.kutu(g.c, X - 130, Y - 150, 260, 150, 10, (.36, .24, .15), 8); g.isik(X, Y - 250, 380, (1, .9, .6), .5); E.karne(g.c, X, Y - 130 - 190 * z, 190, g.d, [("?", "")], "1958", .05, (.76, .64, .42)); g.k(-.45, 0, poz="kollar", yuz="saskin", bak=(.8, 0))
    g.k(-.85, .5, tip="babaay", poz="omuz" if u else "dur", yuz="saskin" if u else "normal", bak=(.7, 0))
def s14(g):
    for i, (tp, x) in enumerate([("babaay", -.55), ("komur", 0), ("dedeay", .58)]):
        q = g.k(x, .15 if i != 1 else -.05, tip=tp, poz="tut", yuz="guler" if g.t > .9 else ["supheli", "saskin", "mutlu"][i]); X = (q["sol"][0] + q["sag"][0]) / 2; E.karne(g.c, X, q["sag"][1] + 20, 200, g.d, g.L([("Mat", "2")], [("Math", "D")]), ["1989", "2027", "1958"][i], [-.06, .03, .07][i], [(.86, .76, .55), (.98, .96, .86), (.76, .64, .42)][i])
SAHNELER = [
    S("salon", "Karnemi halının altına sakladım. Babam buldu!", "I hid my report card under the rug. Dad found it!", s1, [(0, .5, .68, 1.2, 1.25), (.55, .52, .55, 1.1, 1.2)], "kagit bum*.6@1.6"),
    S("bahce", "Bahçeye gömdüm. Köpek çıkardı!", "I buried it in the yard. The dog dug it up!", s2, (.5, .6, 1.05, 1.18), "kurek kagit@1.2"),
    S("kutup", "Kutba kargoladım. Geri geldi, üstelik imzalanmış!", "I mailed it to the North Pole. It came back, signed!", s3, [(0, .5, .62, 1.1, 1.18), (.55, .5, .56, 1.15, 1.25)], "ruzgar*.7 pop@1.6"),
    S("bahce", "Ben de roket yaptım.", "So I built a rocket.", s4, (.52, .55, 1.0, 1.0), "tak roket@.7", sars=lambda u: 12 if u > .8 else 0, ek=.6),
    S("uzay", "Ay'a saklarsam babam bulamaz!", "Nobody looks for a report card on the moon!", s5, (.5, .5, 1.0, 1.12), "roket*.6"),
    S("ay", "Çukur kazdım. Kürek bir şeye çarptı.", "I dug a hole. My shovel hit something.", s6, (.5, .65, 1.1, 1.25), "kurek*.6 kurek*.6@.7 kurek@1.3"),
    S("ay", "Eski bir kutu. İçinde başka bir karne vardı!", "An old box. With another report card inside!", s7, (.52, .62, 1.05, 1.2), "gicir@.8 parla*.7@1.1"),
    S("#2b2a3a-#0d0c14", "Bin dokuz yüz seksen dokuz. Matematik iki, beden beş.", "Nineteen eighty-nine. Math, D. Gym, A.", s8, [(0, .5, .42, 1.15, 1.2), (.5, .5, .53, 1.15, 1.25)], "kagit", alt=.16),
    S("#2b2a3a-#0d0c14", "Soyadı, benim soyadımdı!", "And the last name was mine!", s9, (.55, .62, 1.2, 1.3), "dram", alt=.78),
    S("ay", "Sonra biri omzuma dokundu.", "Then someone tapped my shoulder.", s10, (.5, .58, 1.1, 1.45), "tak*.8@.85 dram@.95", ek=.3),
    S("ay", [("baba", "O benim! Ben de babamdan saklamıştım.")], [("baba", "That's mine! I hid it from my dad too.")], s11, (.45, .55, 1.3, 1.15), "bum*.5"),
    S("ay", "Hiç konuşmadık. İki karneyi yan yana gömdük.", "We didn't say a word. We buried them side by side.", s12, (.5, .65, 1.1, 1.2), "kurek*.5 kurek*.5@.9"),
    S("ay", "Kürek yine bir şeye çarptı. Bir kutu daha!", "The shovel hit something again. Another box!", s13, (.52, .62, 1.1, 1.22), "kurek*.6 kurek@.8 parla*.6@1.5"),
    S("ay", "Dedeminki! Onun da matematiği ikiymiş.", "Grandpa's! He got a D in math too.", s14, (.5, .58, 1.2, 1.02), "pop tezahurat*.5@1.0", son=True, ek=1.1),
]
