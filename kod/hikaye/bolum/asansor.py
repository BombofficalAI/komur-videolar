from motor import *
from bolum_ortak import golge_kisi
MUZIK = "komiku_tension"
def kat(g, t, col=(1, .35, .15)): E.pano(g.c, 540, 640, 300, 170, [t], (.05, .05, .07), col, 22, 120)
def iki(g, p1="dur", y1="normal", p2="dur", y2="normal", b1=(0, 0), b2=(0, 0), **k): g.k(-.42, 0, poz=p1, yuz=y1, bak=b1, **k); g.k(.45, .05, tip="komsu", poz=p2, yuz=y2, bak=b2)
def s1(g): kat(g, str(3 - min(3, int(g.t * 1.4)))); iki(g, "dur", "supheli", "kavus", "yorgun", (.8, .1), (0, .5))
def s2(g):
    u = g.t > g.T * .5; kat(g, "0" if not u else "5"); u and g.karart(.45, (.03, .04, .18)); g.grup(lambda: iki(g, "salla" if not u else "omuz", "mutlu" if not u else "saskin", "kavus", "yorgun", (.8, .1), (0, .5)), (.03, .04, .18, .4 if u else 0.001)); E.rozet(g.c, 540, 810, 52, g.L("SABAH", "MORNING") if not u else g.L("AKŞAM", "NIGHT"), (.95, .65, .15) if not u else (.2, .22, .5))
def s3(g): kat(g, "2"); iki(g, "goster", "supheli", "mirilda" if g.t > 1.5 else "kavus", "korku" if g.t > 1.5 else "yorgun", (.8, .1), (-.7, 0))
def s4(g):
    c = g.c; E.kutu(c, 230, 560, 620, 1060, 40, (.7, .72, .76), 12); b = ["5", "4", "3", "2", "1", "0"]; u = g.t > g.T * .74
    for i, n in enumerate(b): x, y = 400 + (i % 2) * 280, 690 + (i // 2) * 210; E.dai(c, x, y, 78, (.93, .93, .95), 8); E.yazi(c, x, y + 28, 78, n, (.15, .15, .2))
    x, y = 540, 1420; u and g.isik(x, y, 360, (1, .2, .1), .8); E.dai(c, x, y, 78, (1, .35, .2) if u else (.85, .82, .78), 8)
    for d in (-1, 1):
        with E.yer(c, x, y, d * .55): E.kutu(c, -135, -24, 270, 48, 3, (.9, .82, .5), 4)
    v = yum((g.t - g.T * .5) / (g.T * .24)); g.el(1130 - 560 * v, 1700 - 250 * v, 92, PI + .45, (.05, .05, .06), (.86, .13, .15))
def s5(g): n = [0, -1, -2, -3][min(3, int(g.t / .35))]; kat(g, str(n).replace("-", "−")); iki(g, "goster" if g.t > 1.2 else "bas", "korku", "bas", "korku", (.3, 1), (0, 1)); g.isik(540, 640, 400, (1, .2, .1), .25 + .15 * SIN(g.t * 9))
def s6(g): X, Y = g.P(0, 1.3); g.isik(X, Y - 200, 420 + 30 * SIN(g.t * 8), (1, .8, .4), .45); g.grup(lambda: g.k(-.4 + g.t * .12, .1, poz="yuru" if g.t < 1.6 else "kulak", yuz="korku", bak=(.5, .2)))
def s7(g):
    X, Y = g.P(0, 1.3); g.isik(X, Y - 200, 600, (1, .8, .4), .6); golge_kisi(g, lambda: [g.k(x, 1.0, tip=t, poz="kollar" if (i + int(g.t * 2)) % 2 else "dur") for i, (t, x) in enumerate([("teyze", -.32), ("adam", 0), ("kiz", .32)])], .85); g.grup(lambda: g.k(-.45, -.1, poz="kulak", yuz="korku", bak=(.6, 0))); [E.yazi(g.c, 640 + 130 * SIN(i * 2.3), 1120 - 170 * ((g.t * .5 + i * .25) % 1) - 60 * i, 54, g.L("fıs fıs", "psst"), (1, 1, .9), ol=10, rot=.2 * SIN(i)) for i in range(4)]
SINIF = [(-.95, 1.3), (-.45, 1.5), (.1, 1.5), (-.75, .7), (-.2, .7)]
def s8(g): g.kal(SINIF, ["goster", "omuz", "dur"], "mutlu", 7, konus=True); g.k(.72, .7, tip="ogretmen", poz="yukari", yuz="guler", bak=(-.6, 0))
def s9(g): g.kal(SINIF[:3], "tut", "mutlu", 7); g.k(.72, .9, tip="ogretmen", poz="goster", yuz="mutlu", yon=-1, ayna=True, bak=(.6, 0)); g.k(-.35, -.1, poz="kollar", yuz="saskin", bak=(.5, .3)); E.pano(g.c, 540, 700, 760, 210, [g.L("ASANSÖR", "ELEVATOR"), g.L("SOHBETİ KURSU", "SMALL TALK CLASS")], (.13, .33, .24), (1, 1, .85), 16)
def s10(g): g.k(.55, .2, tip="ogretmen", poz="tut", yuz="uzgun", bak=(-.6, 0)); q = g.k(-.5, .2, tip="komsu", poz="kavus", yuz="uzgun", bak=(.3, -.5)); E.karne(g.c, 560, 1060, 260, g.d, g.L([("Selam", "1"), ("Hava", "1"), ("Veda", "1")], [("Hello", "F"), ("Weather", "F"), ("Bye", "F")]), "", .05)
def s11(g): kat(g, ["−3", "−2", "−1", "0", "1"][min(4, int(g.t / .5))], (.4, 1, .5)); iki(g, "dur", "supheli", "kollar" if g.t > 1 else "dur", "korku", (.8, .1), (0, .3))
def s12(g): kat(g, "2", (.4, 1, .5)); k = g.t > g.T * .45; iki(g, "kollar" if k else "tut", "guler" if k else "saskin", "omuz", "guler" if k else "korku", (.8, .1), (-.5, 0))
def s13(g): u = yum((g.t - .4) / 1.3); g.k(-.55, .2, poz="zipla", yuz="guler"); g.k(.75, .5, tip="teyze", poz="kollar", yuz="guler"); g.k(-.05 + .25 * u, .2 - .35 * u, tip="komsu", poz="yuru" if u < 1 else "kollar", yuz="guler"); E.konfeti(g.c, g.t)
SAHNELER = [
    S("asansor", "Komşum asansörden hiç inmiyor.", "My neighbor never gets off the elevator.", s1, [(0, .5, .55, 1.0, 1.05), (.5, .62, .5, 1.3, 1.38)], "ding*.5 kalp*.6@1.0", alt=.165),
    S("asansor", "Sabah biniyorum, orada. Akşam biniyorum, yine orada!", "Morning, he's in there. Night, he's still in there!", s2, [(0, .5, .52, 1.1, 1.15), (.5, .5, .52, 1.2, 1.3)], "ding*.6 ding*.6@1.6", alt=.165),
    S("asansor", "Neden inmiyorsun, dedim. Sadece sustu.", "Why don't you get off, I asked. He said nothing.", s3, (.52, .52, 1.1, 1.3), "kalp*.7@1.3", alt=.165),
    S("#3a3d48-#16181f", "Düğmelerin altında, bantla kapatılmış bir düğme vardı. Bastım!", "Under the buttons, one was taped over. So I pushed it!", s4, [(0, .5, .55, 1.0, 1.05), (.5, .5, .7, 1.3, 1.45)], "tak*.5@1.0 klik@2.6", alt=.17),
    S("asansor", "Eksi üç! Bizim binada eksi üç yok!", "Minus three! Our building doesn't have a minus three!", s5, (.5, .5, 1.1, 1.35), "asagi bum@1.1 alarm*.35@1.3", alt=.165, sars=lambda u: 8 if u < 1.1 else 0),
    S("koridor_gece", "Kapı açıldı. Koridorun sonundan sesler geliyordu.", "The doors opened. I heard voices down the hall.", s6, (.5, .55, 1.0, 1.2), "ding*.6 gicir*.6@.5"),
    S("koridor_gece", "Bir sürü insan, aynı şeyi fısıldıyordu!", "A crowd of people, whispering the same thing!", s7, (.5, .52, 1.15, 1.35), "ruzgar*.5 kalp@.7 kalp@1.6", alt=.17),
    S("sinif", [("kalabalik", "Havalar da soğudu!")], [("kalabalik", "Cold out today, huh?")], s8, (.45, .58, 1.2, 1.05), "klik dram*.5"),
    S("sinif", "Burası, asansörde sohbet etmeyi öğreten bir kursmuş!", "It was a class. For elevator small talk!", s9, (.5, .52, 1.2, 1.02), "ding*.6@.9", alt=.17),
    S("sinif", [("ogretmen", "Komşun üç yıldır sınıfta kalıyor.")], [("ogretmen", "Your neighbor has been failing for three years.")], s10, (.5, .55, 1.15, 1.25), "asagi*.6@.8"),
    S("asansor", "Yukarı çıkarken derin bir nefes aldı.", "On the way up, he took a deep breath.", s11, (.58, .52, 1.1, 1.35), "yukari*.5 kalp@.9 kalp@1.5", alt=.165),
    S("asansor", [("komsu", "Hava... Havalar da soğudu!")], [("komsu", "Cold... Cold out today, huh?")], s12, [(0, .68, .5, 1.45, 1.5), (.5, .5, .52, 1.1, 1.2)], "parla*.7@1.3", alt=.165),
    S("merdiven", "Ve ilk kez, asansörden indi!", "And for the first time ever, he got off!", s13, (.5, .55, 1.15, 1.02), "ding tezahurat@.3 alkis*.6@.5", son=True, ek=1.3),
]
