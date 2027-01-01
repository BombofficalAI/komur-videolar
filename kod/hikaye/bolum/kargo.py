from motor import *
MUZIK = "holizna_tension_in_the_air"
def notu(g, x, y, w, rot=0): E.kagit(g.c, x, y, w, w * .72, g.L(["EVDE", "YOKTUNUZ!"], ["SORRY WE", "MISSED YOU!"]), rot, (1, .95, .55), w * .17, (.75, .1, .1), max(2, w * .018))
def kapida(g, r=.05): X, Y = g.P(.02, .75, 1.45); notu(g, X, Y, 190, r)
def s1(g): kapida(g); g.k(-.48, 0, poz="dur" if g.t < 1.7 else "kollar", yuz="saskin" if g.t < 1.7 else "kizgin", bak=(.7, .3))
def s2(g):
    h = g.t > g.T * .62; q = g.k(.0, .2, poz="otur" if not h else "comel", yuz="kizgin" if not h else "uyku", bak=(0, 0), yon=-1); 
    if h: x, y, r = q["bas"]; u = (g.t - g.T * .62); [E.dai(g.c, x - r * .3 - (60 + 260 * u * 2) * COS(a), y + r * .6 + (60 + 200 * u * 2) * SIN(a), 9, (.75, .9, 1, max(0, 1 - u * 1.6)), 0) for a in (-.3, 0, .3, .6)]; E.yazi(g.c, x + 150, y - 175, 76, g.L("HAPŞU!", "ACHOO!"), (1, 1, 1), ol=16, rot=.12)
def s3(g): q = g.k(0, 0, poz="kollar", yuz="korku", bak=(0, .7)); x, y, r = q["bas"]; notu(g, x, y - r * .72, r * 1.75, -.06 + SIN(g.t * 20) * .02 * math.exp(-g.t))
def tuzak(g, iz=False):
    c = g.c; Y = g.P(0, .1)[1]; E.elp(c, 540, Y + 20, 470, 90, (.96, .95, .92), 0); r = random.Random(3); [E.elp(c, r.uniform(120, 960), Y + 20 + r.uniform(-85, 85), r.uniform(20, 50), 9, (.96, .95, .92), 0) for i in range(14)]
    a, b = g.P(-.8, .4, .45), g.P(.85, .4, .45); c.new_path(); c.move_to(*a); c.curve_to(400, a[1] + 40 + 8 * SIN(g.t * 5), 700, a[1] + 40, *b); c.set_source_rgb(.9, .2, .2); c.set_line_width(7); c.stroke()
    for i in range(4): x = a[0] + (b[0] - a[0]) * (.2 + i * .2); y = a[1] + 34; E.yol(c, [(x - 22, y + 40), (x - 14, y + 6), (x + 14, y + 6), (x + 22, y + 40)], (.95, .75, .2), 5); E.dai(c, x, y + 46, 8, (.4, .3, .1), 0)
def s4(g): tuzak(g); q = g.k(-.6, -.15, poz="silk", yuz="mutlu", bak=(.7, -.3)); E.kum(g.c, q["sag"][0] + 60, q["sag"][1], 130, 420, g.t, 30)
def s5(g): g.t > g.T * .56 and kapida(g, -.08); tuzak(g); g.k(.55, -.2, poz="bas", yuz="korku", ayna=True, bak=(.5, .3))
def s6(g):
    c = g.c; E.kutu(c, 130, 560, 820, 700, 40, (.1, .1, .13), 10); E.kutu(c, 170, 600, 740, 600, 14, (.16, .24, .22), 0); c.save(); E.yuvar(c, 170, 600, 740, 600, 14); c.clip(); E.kutu(c, 400, 660, 280, 540, 8, (.28, .4, .36), 6); E.dai(c, 640, 940, 14, (.6, .8, .7), 0); u = yum((g.t - 1.1) / .5); notu(g, 540, 800, 170, 0)
    X = 170 + 200 * u; g.el(X + 60, 830, 62, .1, (.55, .72, .64), (.12, .2, .17)); [E.cizgi(c, [(170, 600 + i * 20 + (g.t * 40) % 20), (910, 600 + i * 20 + (g.t * 40) % 20)], 3, (0, 0, 0, .25)) for i in range(30)]; c.restore(); (g.t % 1) < .6 and E.dai(c, 215, 645, 14, (1, .15, .1), 0); E.yazi(c, 330, 660, 34, g.L("KAMERA 1", "CAM 1"), (.8, 1, .9)); E.kutu(c, 440, 1260, 200, 60, 10, (.1, .1, .13), 6)
def s7(g):
    q = [0]; g.grup(lambda: q.__setitem__(0, g.k(-.5 + g.t * .2, 0, poz="uzat", yuz="supheli"))); x, y = q[0]["sag"]; c = g.c; a = SIN(g.t * 2) * .12; c.set_operator(cairo.OPERATOR_ADD); c.new_path(); c.move_to(x + 20, y); c.line_to(x + 900, y - 260 + a * 900); c.line_to(x + 900, y + 230 + a * 900); c.close_path(); c.set_source_rgba(1, .95, .6, .28); c.fill(); c.set_operator(cairo.OPERATOR_OVER); E.kutu(c, x - 10, y - 16, 80, 32, 8, (.25, .25, .3), 5)
def s8(g): g.k(-.45, -.1, poz="kollar" if g.t > .6 else "tek", yuz="saskin", bak=(.6, .8))
def s9(g):
    c = g.c; g.isik(540, 1050, 560, (1, .7, .3), .35); E.koli(c, 540, 1080, 640, g.L("TARİH: BUGÜN", "DATE: TODAY")); E.buhari(c, 540, 840, 330, g.t, 4, .5); g.el(200 + 60 * yum(g.t / .5), 1160, 100, -.1, (.05, .05, .06), (.86, .13, .15))
def golgeAdam(g, x, h, a=.8):
    c = g.c; Y = g.P(0, .9)[1]; c.push_group(); g.k(px=(x, Y, h), tip="kurye", poz="tek", yuz="normal"); c.set_operator(cairo.OPERATOR_IN); c.identity_matrix(); c.set_source_rgb(.01, .01, .03); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint_with_alpha(a)
def s10(g): u = yum((g.t - .5) / .5); golgeAdam(g, 790, 830, .95 * u); g.k(-.25, -.15, poz="dur", yuz="korku", bak=(1, 0) if g.t > .9 else (0, 0)); g.t > .55 and E.yazi(g.c, 800, 760, 84, g.L("KLİK", "CLICK"), (1, .9, .3), ol=16, rot=.08)
def s11(g): golgeAdam(g, 790, 830 + 25 * g.t, .97); g.k(-.25, -.15, poz="kollar", yuz="korku", bak=(1, 0))
from bolum_ortak import raf
def s11(g): g.k(.38, .15, tip="kurye", poz="kollar", yuz="korku", bak=(-.6, 0)); g.k(-.42, -.15, poz="omuz" if g.t > 1 else "kollar", yuz="saskin", bak=(.8, 0))
def s12(g):
    raf(g, 5, 5, g.t); Y = 1640; E.kutu(g.c, -20, 1500, 1120, 440, 0, (.34, .36, .42), 0)
    for i in range(4): x = -150 + (i * 360 + g.t * 260) % 1400; q = g.k(px=(x, 1600 + (i % 2) * 90, 520), tip="kurye", poz="tasi", yuz="normal", faz=i * .4); E.koli(g.c, (q["sol"][0] + q["sag"][0]) / 2, q["sol"][1] - 70, 190)
    g.k(px=(330, 1830, 760), poz="kollar", yuz="saskin", bak=(.5, .5))
def s13(g): raf(g, 5, 5, 0); E.kutu(g.c, -20, 1500, 1120, 440, 0, (.34, .36, .42), 0); k = g.kn == "kurye"; g.k(px=(760, 1700, 780), tip="kurye", poz="omuz" if k else "dur", yuz="saskin", bak=(-.6, 0)); g.k(px=(300, 1740, 720), poz="dur" if k else "omuz", yuz="yorgun" if k else "supheli", bak=(.7, .2))
def s14(g):
    g.k(.45, .15, tip="kurye", poz="salla", yuz="guler", bak=(-.5, 0)); q = g.k(-.42, -.1, poz="tasi", yuz="guler"); E.koli(g.c, (q["sol"][0] + q["sag"][0]) / 2, q["sol"][1] - 80, 230); X, Y = g.P(.02, .8, 1.75); E.zil(g.c, X, Y, 46); u = g.t % .9
    if u < .5: [E.cizgi(g.c, [(X + COS(a) * 75, Y + SIN(a) * 75), (X + COS(a) * 105, Y + SIN(a) * 105)], 9, (1, .9, .4)) for a in [i * PI / 4 + .2 for i in range(8)]]
SAHNELER = [
    S("koridor", "Kapımda bir not: Evde yoktunuz. Ama evdeydim!", "A note on my door: Sorry we missed you. But I was home!", s1, [(0, .5, .42, 1.5, 1.4), (.5, .45, .55, 1.1, 1.18)], "kagit"),
    S("koridor", "Ertesi gün kapının dibinde bekledim. Bir kere hapşırdım.", "The next day, I waited right by the door. I sneezed once.", s2, (.5, .65, 1.15, 1.35), "tik@.4 tik@.9 tik@1.4 hapsu@1.9"),
    S("koridor", "Kâğıt alnıma yapışmıştı!", "The note was stuck to my forehead!", s3, (.5, .5, 1.2, 1.5), "kagit bum*.5"),
    S("koridor", "Ben de ip gerdim, zil bağladım, un serptim.", "So I set a trap. String, bells and flour.", s4, (.5, .62, 1.1, 1.22), "ding ding@.7 kum@1.3"),
    S("koridor", "Sabah unda tek bir ayak izi yoktu. Ama not vardı!", "By morning, not one footprint. But there was a note!", s5, [(0, .5, .78, 1.45, 1.5), (.55, .5, .5, 1.1, 1.25)], "dram*.7@1.6"),
    S("#1b2733-#0b1016", "Kameraya baktım. Not içeriden yapıştırılmış!", "I checked the camera. Someone put it up from the inside!", s6, (.5, .5, 1.0, 1.2), "telsiz elek*.3@.5 dram@1.2"),
    S("koridor_gece", "Bütün evi aradım.", "I searched the whole house.", s7, (.5, .55, 1.05, 1.15), "gicir*.7"),
    S("dolap", "Dolapta dört yıllık kargolarım duruyordu.", "In the closet were four years of my packages.", s8, (.5, .5, 1.0, 1.15), "gicir*.6 bum*.5@.6"),
    S("dolap", "En üsttekinin tarihi bugündü. Hâlâ sıcaktı.", "The top one was dated today. It was still warm.", s9, (.5, .55, 1.05, 1.25), "tak*.6"),
    S("dolap", "Sonra arkamda bir kalem tıkladı.", "Then a pen clicked behind me.", s10, (.5, .55, 1.05, 1.2), "klik@.55 dram@.7", ek=.25),
    S("dolap", [("kurye", "Yakalandık! Depoyu sizin dolaba kurmuştuk.")], [("kurye", "Busted! We built our warehouse in your closet.")], s11, (.55, .54, 1.25, 1.1), "bum*.6"),
    S("#55606e-#262c36", "Dolabın arkasında kocaman bir kargo deposu vardı!", "Behind my coats was a giant warehouse!", s12, (.5, .6, 1.25, 1.0), "gicir*.7 telsiz*.5@.8"),
    S("#55606e-#262c36", [("komur", "Peki niye hiç zili çalmadınız?"), ("kurye", "Zil mi? Onu hiç denemedik!")], [("komur", "So why didn't you ever ring the bell?"), ("kurye", "The bell? We never tried that!")], s13, [(0, .38, .6, 1.25, 1.3), (.5, .6, .6, 1.3, 1.36)], "tak*.5"),
    S("koridor", "Şimdi kargom iki saniyede geliyor. Zili de çalıyorlar!", "Now my packages take two seconds. And they ring the bell!", s14, (.5, .56, 1.05, 1.15), "zil@.1 zil*.8@1.8", son=True, ek=1.0),
]
