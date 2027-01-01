from motor import *
MUZIK = "komiku_action_epic"
def boy(g, t): E.rozet(g.c, 800, 1340, 66, t, (.1, .45, .75), geri(g.t / .25))
def s1(g): u = yum((g.t - 1.2) / .6); g.k(-.1, 0, .22 * u, poz="salla" if g.t < 1.2 else "kollar", yuz="mutlu" if g.t < 1.2 else "saskin"); g.k(.75, .6, tip="genc", poz="dur", yuz="normal", bak=(-.6, 0))
def s2(g):
    u = g.t > g.T * .5; z = .06 if not u else .06 + .45 * yum((g.t - g.T * .5) / .5); q = g.k(.5, .3, tip="pazarci", poz="tut", yuz="yorgun", bak=(0, -.4)); E.simit(g.c, q["sag"][0], q["sag"][1] - 30, 62); g.k(-.4, 0, z, poz="salla" if not u else "uc", yuz="mutlu" if not u else "korku"); boy(g, "1 cm" if not u else "1,28 m") if g.t > .5 else 0
def ucak(g, x, y, s): c = g.c; E.yuvar(c, x - s, y - s * .13, s * 1.9, s * .28, s * .14); E.dol(c, (.96, .96, .98), 7); E.yol(c, [(x - s * .95, y - s * .05), (x - s * 1.1, y - s * .42), (x - s * .85, y - s * .42), (x - s * .62, y - s * .08)], (.86, .13, .15), 6); E.yol(c, [(x - s * .1, y + s * .05), (x + s * .25, y + s * .05), (x - s * .15, y + s * .5), (x - s * .35, y + s * .5)], (.82, .84, .9), 6); [E.dai(c, x - s * .55 + i * s * .17, y - s * .01, s * .045, (.3, .5, .75), 3) for i in range(7)]; E.yol(c, [(x + s * .72, y - s * .1), (x + s * .86, y - s * .02), (x + s * .68, y - s * .01)], (.3, .5, .75), 4)
def s3(g): u = g.t / g.T; g.k(px=(560 + 20 * SIN(g.t * 3), 1500 - 420 * u, 420), poz="uc", yuz="korku", bak=(0, -1)); boy(g, "82 m")
def s4(g): g.k(px=(520, 1420 + 20 * SIN(g.t * 2), 720), poz="uc", yuz="saskin", bak=(.3, -.5)); [E.bulut(g.c, x, (y + g.t * 420) % 2300 - 200, w, 0, g.t + i) for i, (x, y, w) in enumerate([(130, 300, 480), (960, 1100, 520), (200, 1700, 420)])]; boy(g, "1.310 m")
def s5(g): ucak(g, 620 - 30 * g.t, 1010, 470); g.k(px=(260, 1720 + 14 * SIN(g.t * 2), 560), poz="salla", yuz="mutlu", bak=(.6, .5)); boy(g, "10 km")
def s6(g): g.k(px=(540, 1560 + 22 * SIN(g.t * 1.4), 760), poz="omuz", yuz="korku", don=.12 * SIN(g.t), bak=(0, -1)); boy(g, "84 km")
def s7(g): g.k(px=(540, 1560 + 22 * SIN(g.t * 1.4), 900), poz="dusun", yuz="supheli" if g.t < 1.4 else "saskin", don=.05 * SIN(g.t), bak=(.3, .3))
def s8(g): k = g.kn == "astronot"; g.k(px=(760, 1480 + 18 * SIN(g.t * 1.2), 700), tip="astronot", poz="salla" if k else "dur", yuz="guler" if k else "saskin", don=.1 * SIN(g.t), bak=(-.6, 0)); g.k(px=(300, 1620 + 20 * SIN(g.t * 1.5), 680), poz="dur" if k else "salla", yuz="saskin" if k else "mutlu", bak=(.7, .2))
def s9(g): g.k(px=(540 + 20 * SIN(g.t * 4), 1420, 760), poz="uc", yuz="guler", bak=(0, -.6)); [E.cizgi(g.c, [(x, 1900 - (i * 331 + g.t * 2200) % 2100), (x, 1900 - (i * 331 + g.t * 2200) % 2100 + 180)], 9, (1, 1, 1, .7)) for i, x in enumerate((110, 250, 840, 980, 190, 920))]; g.isik(540, 1000, 520, (1, .9, .5), .3)
def s10(g): g.k(-.55, 0, z=max(0, .5 - g.t * .9), poz="kollar", yuz="guler"); g.k(.05, .6, tip="pazarci", poz="salla", yuz="guler", bak=(-.5, 0)); g.k(.5, .4, tip="sofor", poz="salla", yuz="guler", bak=(-.5, 0)); g.k(.95, .7, tip="genc", poz="salla", yuz="guler", bak=(-.5, 0))
def s11(g): g.kal([(-.95, 2.2), (.95, 2.0), (-.5, 2.8), (.5, 2.6)], ["salla", "kollar"], "guler", 6); g.k(0, 0, poz="salla", yuz="guler"); E.konfeti(g.c, g.t, 40)
SAHNELER = [
    S("sokak", "Kolay gelsin dediğim an havalandım! Her seferinde iki kat yükseğe.", "", s1, [(0, .5, .6, 1.15, 1.2), (.5, .45, .62, 1.3, 1.4)], "pop yukari*.6@1.2"),
    S("pazar", "Simitçiye söyledim, bir santim. Sekizincide bir metreyi geçtim!", "", s2, (.48, .6, 1.1, 1.2), "pop@.5 yukari@1.8", alt=.2),
    S("cephe", "On dördüncüde bütün binayı aştım!", "", s3, (.5, .5, 1.2, 1.0), "yukari ruzgar*.6", alt=.2),
    S("gok_gun", "On sekizincide bulutların arasındaydım.", "", s4, (.5, .55, 1.05, 1.15), "ruzgar", alt=.2),
    S("gok_gun", "Pilota da söyledim. Dilim alışmış!", "", s5, (.5, .55, 1.0, 1.1), "ruzgar*.7 yukari@1.2", alt=.2),
    S("uzay", "Gökyüzü karardı. Nasıl ineceğimi bilmiyordum.", "", s6, (.5, .6, 1.0, 1.15), "dram*.6 kalp@1.2", alt=.2),
    S("uzay", "Sonra fark ettim. Bana kimse cevap vermemişti!", "", s7, (.5, .6, 1.1, 1.35), "kalp dram@1.5", alt=.2),
    S("uzay", [("komur", "Astronota da söyledim. Kolay gelsin!"), ("astronot", "Sağ ol kardeşim!")], "", s8, [(0, .4, .58, 1.15, 1.2), (.62, .65, .54, 1.3, 1.4)], "telsiz parla*.8@2.2", alt=.2),
    S("gok_gun", "Bir anda yere inmeye başladım!", "", s9, (.5, .55, 1.0, 1.1), "asagi ruzgar*.7", alt=.2),
    S("sokak", [("komur", "Meğer iki kelime yetiyormuş."), ("kalabalik", "Sağ ol!")], "", s10, (.5, .58, 1.15, 1.05), "tak*.6@.6 alkis*.6@1.6"),
    S("sokak", "Artık herkes cevap veriyor. Ayaklarım yere basıyor!", "", s11, (.5, .58, 1.2, 1.02), "tezahurat*.7", son=True, ek=1.1),
]
