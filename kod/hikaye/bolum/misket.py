from motor import *
MUZIK = "komiku_tension"; MZ_SES = .9
def tavan(g, n=1):      # tavandan gelen misket sesi: titreşim çizgileri
    X, Y = g.P(.1, 0, 2.75)
    for i in range(3): a = max(0, 1 - ((g.t * 1.4 + i * .33) % 1)); r = 60 + 150 * (1 - a); g.c.new_path(); g.c.arc(X, Y - 40, r, .15 * PI, .85 * PI); g.c.set_source_rgba(1, 1, 1, a * .8); g.c.set_line_width(9); g.c.stroke()
def s1(g):
    tavan(g); X, Y = g.P(-.35, .9, 0)
    g.grup(lambda: (g.k(-.3, .8, .5, poz="yatak", yuz="saskin", bak=(.1, 1)), yorgan(g)))
def yorgan(g):
    c = g.c; a, b = g.P(-.62, .75, .74), g.P(1.35, .75, 0); u = SIN(g.t * 2) * 5; E.yuvar(c, a[0], a[1] + u, b[0] - a[0], b[1] - a[1] - 90 - u, 60); E.dol(c, (.35, .5, .85), 7); E.cizgi(c, [(a[0] + 30, a[1] + 60 + u), (b[0] - 40, a[1] + 60 + u)], 12, (.55, .68, .95))
def s1b(g): g.grup(lambda: (g.k(-.3, .8, .5, poz="yatak", yuz="kizgin", bak=(0, 1)), yorgan(g)))
def s2(g): g.grup(lambda: g.k(-.5 + g.t * .75, 0, poz="yuru", yuz="kizgin"))
def s3(g): g.k(.55, 0, poz="tek" if g.t < .8 else "dur", yuz="supheli", ayna=True); g.k(-.5, .25, tip="komsu", poz="yukari" if g.t > 1.2 else "omuz", yuz="yorgun", bak=(.6, .3))
def s4(g): g.k(.62, 0, poz="dur", yuz="saskin", bak=(-1, .3)); g.k(-.02, .1, tip="komsu", poz="kavus", yuz="supheli"); g.k(-.62, .25, tip="teyze", poz="yukari", yuz="kizgin")
def s5(g):
    for i, (tp, x, y) in enumerate([("genc", -.95, 1.0), ("adam", -.35, 1.0), ("ogretmen", .25, 1.0), ("dede", .85, 1.0), ("kiz", -.75, .5), ("teyze", .95, .45), ("baba", -.2, .5), ("anne", .42, .5), ("komsu", -.85, -.05), ("sofor", .7, -.05)]): g.k(x, y, tip=tp, poz="yuru" if g.t < .9 else "dur", yuz=["uyku", "yorgun", "supheli", "kizgin"][i % 4] if g.t < 1.1 else "supheli", faz=i * .4, bak=(0, .5))
    g.k(-.08, -.25, poz="yukari", yuz="kizgin", bak=(0, 1))
def s6(g): g.grup(lambda: (g.k(-.55, 0, poz="kapi" if 0 else "it", yuz="korku"), g.k(-.95, -.2, tip="komsu", poz="kulak", yuz="korku")))
def s7(g):
    x = -1.1 + 1.25 * (1 - (1 - min(1, g.t / 1.5)) ** 2); X, Y = g.P(x, -.1, 0); s = g.m() * .13; g.golge(X, Y, s * 1.2, .5); E.misket(g.c, X, Y - s, s, x * 9); g.isik(X, Y - s, s * 3, (.5, .7, 1), .25)
def s7b(g):
    X, Y = g.P(.15, -.1, 0); s = g.m() * .07; g.golge(X, Y, s * 1.2, .5); E.misket(g.c, X, Y - s, s, 1.3); g.grup(lambda: g.k(-.35, .2, poz="comel", yuz="supheli", bak=(.7, -.8)))
def s8(g): tavan(g); g.grup(lambda: (g.k(-.1, 0, poz="kulak", yuz="korku", bak=(0, 1)), g.k(.55, .3, tip="teyze", poz="bas", yuz="korku"), g.k(-.75, .3, tip="komsu", poz="yukari", yuz="saskin")))
def s9(g): g.grup(lambda: g.k(-.35 + .1 * g.t, 0, z=max(0, .5 - g.t * .9), poz="tirman" if g.t < .5 else "yuru", yuz="korku", bak=(.3, .5)))
def ayli(g, k=1.):
    r = 150 * k; x = 760 + SIN(g.t * .9) * 0 - 0; roll = g.t * 90 if g.sh.son else 0; g.isik(760 - roll, 430, r * 2.6, (.9, .9, .7), .35); E.ay(g.c, 760 - roll, 430, r, -roll / r)
def s10(g): ayli(g); g.grup(lambda: g.k(-.15, 0, poz="dur" if g.t < .7 else "yukari", yuz="saskin", bak=(.6, 1)))
def s11(g): ayli(g, 1.35); g.grup(lambda: g.k(-.35, 0, poz="kollar" if g.t > 1.6 else "dur", yuz="korku" if g.t > 1.2 else "saskin", bak=(.8, 1)))
def s11(g):
    ayli(g, .8); E.bulut(g.c, 560, 470 + 8 * SIN(g.t * 2), 760, .15, g.t); tp = ["baba", "komsu", "adam", "sofor", "anne"]
    def kule():
        for i, k in enumerate(tp): x = 540 + SIN(g.t * 2.2 + i * .5) * 5 * (i + 1); g.k(px=(x, 2010 - i * 232, 420), tip=k, poz="bel" if i < 4 else "yukari", yuz=["kizgin", "yorgun", "korku", "korku", "saskin"][i], faz=i)
        x = 540 + SIN(g.t * 2.2 + 2.5) * 30; g.k(px=(x, 850, 400), poz="tirman" if g.t < 1.6 else "yukari", yuz="korku" if g.t < 1.6 else "saskin", bak=(0, 1))
    g.grup(kule)
def yerYildiz(g):
    r = random.Random(4)
    for i in range(7): x = 120 + i * 140 + 25 * SIN(g.t * 1.2 + i * 2); y = 1310 + (i % 3) * 60; s = 40 + 6 * (i % 3); g.isik(x, y, 110, (.9, .8, .4), .45); E.yildiz(g.c, x, y, s * 1.35, (.35, .22, .05), g.t * (1 + i % 2)); E.yildiz(g.c, x, y, s, (1, .84, .25), g.t * (1 + i % 2))
def bulutlu(g, ic): E.bulut(g.c, 300, 1640, 1100, .1, g.t); E.bulut(g.c, 850, 1690, 1100, .05, g.t + 2); ic(); E.bulut(g.c, 200, 1880, 900, 0, g.t + 1); E.bulut(g.c, 900, 1900, 900, 0, g.t + 3)
def s12(g): bulutlu(g, lambda: (g.k(px=(690, 1560, 620), tip="kiz", poz="uzat", yuz="mutlu", ayna=True), yerYildiz(g)))
def s13(g): bulutlu(g, lambda: (yerYildiz(g), g.k(px=(730, 1580, 700), tip="kiz", poz="omuz", yuz="uzgun", bak=(-.6, 0)), g.k(px=(300, 1620, 640), poz="dur", yuz="saskin", bak=(.8, 0))))
def s14(g):
    def ic():
        g.k(px=(800, 1580, 700), tip="kiz", poz="kollar" if g.t > 1.3 else "dur", yuz="guler" if g.t > 1.3 else "saskin", bak=(-.6, 0)); q = g.k(px=(290, 1620, 680), poz="uzat", yuz="mutlu", bak=(.8, 0)); x, y = q["sag"]; u = yum((g.t - 1.0) / .4); g.isik(x + 50, y - 30, 120 + 460 * u, (.7, .85, 1), .35 + .5 * u); E.misket(g.c, x + 50, y - 30, 46, g.t) if u < .6 else E.yildiz(g.c, x + 50, y - 40, 80 * u, (1, .97, .7), g.t)
    bulutlu(g, ic)
def s15(g): s = .5 + .5 * abs(SIN(g.t * 3)); X, Y = g.P(.62, 1.7, 1.75); g.isik(X, Y, 130, (1, .95, .7), .7 * s); E.yildiz(g.c, X, Y, 24 + 10 * s, (1, .97, .75)); s1(g) if 0 else uyuyan(g)
def uyuyan(g): X, Y = g.P(-.1, .2, .62); g.grup(lambda: g.k(-.12, .35, .42, poz="yatak", yuz="uyku", golge=False)); [E.yazi(g.c, 560 + i * 70 + 10 * SIN(g.t * 2 + i), 900 - i * 90 - 30 * ((g.t * .6 + i * .3) % 1), 60 + i * 22, "Z", (1, 1, 1), ol=10) for i in range(3)]
SAHNELER = [
    S("yatak_gece", "Üst kattan hep misket sesi geliyor.", "Every night, I hear marbles rolling upstairs.", s1, [(0, .45, .45, 1.0, 1.06), (.55, .42, .5, 1.45, 1.6)], "misket misket@1.5"),
    S("yatak_gece", "Bu gece dayanamadım, yukarı çıktım.", "Tonight I'd had enough. I went up.", s2, (.5, .6, 1.12, 1.2), "gicir@.9"),
    S("merdiven", [("komur", "Komşu, bu ses sizden mi?"), ("komsu", "Yok, bize de yukarıdan geliyor.")], [("komur", "Is that noise you?"), ("komsu", "Nope. It comes from above us too.")], s3, [(0, .5, .6, 1.1, 1.14), (.42, .42, .5, 1.3, 1.36)], "kapi*.7"),
    S("merdiven2", [("komur", "Bir üst kat."), ("teyze", "Biz değiliz, bize de yukarıdan geliyor!")], [("komur", "Next floor."), ("teyze", "Not us! It comes from above us too!")], s4, [(0, .5, .6, 1.05, 1.08), (.32, .32, .5, 1.3, 1.36)], "kapi*.7"),
    S("merdiven", "Sekizinci kata vardığımızda on bir kişiydik.", "By the eighth floor, there were eleven of us.", s5, (.5, .55, 1.0, 1.12), "tiktik tiktik@.5"),
    S("bosdaire", "En üst daire yıllardır boş. Ama kapısı açıktı.", "The top apartment has been empty for years. But the door was open.", s6, (.45, .55, 1.0, 1.2), "gicir dram@1.3"),
    S("bosdaire", "İçeride tek bir misket vardı.", "Inside, there was a single marble.", s7, [(0, .5, .8, 1.35, 1.5)], "misket"),
    S("bosdaire", "Elime aldım. Ses yine geldi, daha yukarıdan!", "I picked it up. Then the sound came again. From even higher!", s7b, [(0, .45, .62, 1.25, 1.35), (.45, .5, .4, 1.1, 1.0)], "misket@1.4 misket@2.2"),
    S("bosdaire", "Ama yukarıda sadece çatı var.", "But there's only the roof up there.", s8, (.5, .5, 1.1, 1.2), "dram"),
    S("cati_gece", "Çatıya çıktık. Kimse yok.", "We climbed onto the roof. Nobody.", s9, (.45, .6, 1.05, 1.15), "ruzgar"),
    S("cati_gok", "Sonra ses, gökyüzünden geldi.", "Then the sound came from the sky.", s10, (.55, .45, 1.0, 1.15), "misket@.9"),
    S("cati_gok", "On bir kişi omuz omuza çıktık. Buluta uzandım!", "Eleven of us climbed onto each other's shoulders. I reached the cloud!", s11, (.5, .6, 1.25, 1.0), "gicir*.7 gicir*.7@.9 yukari*.5@1.3", alt=.14, sars=5),
    S("gok_yildiz", "Üstünde küçük bir kız, yıldızlarla misket oynuyordu!", "On top, a little girl was playing marbles with the stars!", s12, (.52, .68, 1.3, 1.05), "misket parla*.7@.9"),
    S("gok_yildiz", [("kiz", "Bir tanesi aşağı düştü. Her gece onu arıyorum.")], [("kiz", "One of them fell. I look for it every night.")], s13, (.55, .66, 1.15, 1.28), "misket*.4"),
    S("gok_yildiz", "Cebimdeki misketi uzattım. Yıldız gibi parladı!", "I gave her the marble from my pocket. It lit up like a star!", s14, (.5, .66, 1.1, 1.25), "parla@1.1"),
    S("yatak_gece", "O gece bütün apartman ilk kez mışıl mışıl uyudu.", "That night, the whole building finally slept.", s15, (.55, .52, 1.2, 1.05), "parla*.4@.6", son=True, ek=1.1),
]
