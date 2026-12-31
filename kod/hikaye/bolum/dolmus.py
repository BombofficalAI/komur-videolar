from motor import *
MUZIK = "bartmann_tick_tick_boom"
def pr(g, x, y, w, rot=0): E.para(g.c, x, y, w, g.L("200", "$20"), rot, (.88, .66, .86) if g.d == "tr" else (.62, .8, .62))
def oturan(g, y0=1.4):
    if g.d == "tr": g.kal([(-.12, 3.2), (-.3, 2.2), (.35, 1.5)], "dur", ["normal", "yorgun", "normal"], 3)
    else: g.kal([(-.75, .55), (-.25, .7), (.3, .7), (.8, .55)], "otur", ["guler", "mutlu", "saskin", "guler"], 3)
def s1(g): oturan(g); q = g.k(0, -.1, poz="goster", yuz="mutlu"); pr(g, q["sag"][0] + 40, q["sag"][1] - 20, 190, -.25)
def s2(g):
    X = [-.85, -.3, .28, .85]; tp = ["teyze", "genc", "baba", "kiz"]; n = min(3, int(g.p * 4)); u = (g.p * 4) % 1; el = []
    for i, x in enumerate(X): el.append(g.k(x, .15 * (i % 2), tip=tp[i], poz="uzat" if i == n else "tek" if i == n - 1 else "dur", yuz="normal" if i != n else "saskin", bak=(.8, .2)))
    a = el[n]["sol"] if u < .5 else el[n]["sag"]; pr(g, a[0] + 20, a[1] - 25 - 60 * SIN(u * PI), 170, SIN(u * 6) * .3)
def s3(g):
    q = g.k(-.35, .2, tip="sofor", poz="goster", yuz="supheli"); g.k(.95 - min(.35, g.t * .4), 0, tip="anne", poz="tek", yuz="saskin", ayna=True); pr(g, q["sag"][0] + 50, q["sag"][1] - 20, 190, .1 + SIN(g.t * 8) * .1)
def s4(g):
    c = g.c; x = 200 + g.t * 260; E.vapur(c, 330 + g.t * 90, 1130, 900, g.t); q = g.k(px=(430 + g.t * 90, 915, 360), tip="dede", poz="goster", yuz="mutlu"); pr(g, q["sag"][0] + 45, q["sag"][1] - 18, 150, SIN(g.t * 7) * .15); E.dalga(c, 1110, g.t, 90); E.dalga(c, 1330, g.t + 2, 110, (.1, .4, .65), hiz=3.2)
    for i in range(3): X, Y = 200 + i * 300 + g.t * 40, 560 + 60 * SIN(i * 2 + g.t); E.cizgi(c, [(X - 45, Y - 18 * abs(SIN(g.t * 7 + i))), (X, Y), (X + 45, Y - 18 * abs(SIN(g.t * 7 + i)))], 9, (1, 1, 1))
def s4b(g):
    c = g.c; x = 480 + g.t * 170; y = 1700; E.kutu(c, x - 560, y - 560, 1120, 480, 50, (.9, .3, .2), 10); [E.dai(c, x + d * 330, y - 80, 85, (.14, .14, .16), 10) or E.dai(c, x + d * 330, y - 80, 34, (.75, .75, .8), 0) for d in (-1, 1)]; tp = ["teyze", "genc", "takim", "kiz"]
    for i in range(4):
        X = x - 390 + i * 260; c.save(); E.yuvar(c, X - 105, y - 500, 210, 210, 20); c.set_source_rgb(.72, .88, .95); c.fill_preserve(); c.clip(); g.k(px=(X, y + 30, 470), tip=tp[i], poz="tek", yuz="normal"); c.restore(); E.yuvar(c, X - 105, y - 500, 210, 210, 20); c.set_source_rgb(*E.KOYU); c.set_line_width(9); c.stroke()
    u = min(3, g.t / g.T * 3.4); pr(g, x - 390 + u * 260, y - 330 - 50 * abs(SIN(u * PI)), 150, SIN(g.t * 8) * .2)
# (ad, x, y, etiket yönü) kıta çizimindeki gerçek yerler; TR haritası Avrasya'ya yakın
SEH = lambda g: g.L([("ANKARA", 636, 868, -1), ("TAHRAN", 726, 925, 1), ("PEKİN", 930, 832, -1)], [("CHICAGO", 250, 830, -1), ("LONDON", 500, 748, -1), ("BEIJING", 895, 832, -1)])
YAKIN = lambda g: (1.8, 770, 870, 540, 960) if g.d == "tr" else (1, 0, 0, 0, 0)
def harita(g):
    c = g.c; r = random.Random(7)
    for (x, y, rx, ry) in [(230, 860, 210, 170), (300, 1200, 130, 190), (560, 800, 150, 120), (600, 1130, 150, 210), (820, 850, 230, 190), (900, 1240, 110, 80)]:
        c.new_path(); n = 14
        for i in range(n + 1): a = i / n * 2 * PI; k = 1 + .16 * SIN(a * 3 + x) + .08 * SIN(a * 5 + y); (c.move_to if i == 0 else c.line_to)(x + COS(a) * rx * k, y + SIN(a) * ry * k)
        E.dol(c, (.45, .68, .4), 6, (.2, .35, .3))
def s5(g):
    c = g.c; z0, a0, b0, a1, b1 = YAKIN(g); T = lambda x, y: ((x - a0) * z0 + a1, (y - b0) * z0 + b1)
    c.save(); c.translate(a1, b1); c.scale(z0, z0); c.translate(-a0, -b0); harita(g); c.restore()
    P = SEH(g); n = min(2.0, g.t / (g.T * .28)); pts = [T(p[1], p[2]) for p in P]; ray = lambda a, b, u: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - 80 * SIN(u * PI))
    for i in (1, 2):
        if n > i - 1: u = min(1, n - i + 1); [E.dai(c, *ray(pts[i - 1], pts[i], q / 14), 7, (1, 1, 1), 0) for q in range(int(14 * u) + 1)]
    i = min(1, int(n)); u = min(1, n - i); X, Y = ray(pts[i], pts[i + 1], u); pr(g, X + g.L(170 - 150 * max(0, n - 1), 0), Y + g.L(75, 95), 180, SIN(g.t * 9) * .15)
    for i, p in enumerate(P):
        if n >= i - .15: x, y = pts[i]; z = geri((n - i + .15) / .3); E.dai(c, x, y, 20 * z, (.9, .15, .15), 6); E.rozet(c, x, y + 80 * p[3], 44 * max(.1, z), p[0], (.15, .2, .35))
def s6(g):
    g.k(-.62, .3, tip="takim", poz="omuz", yuz="supheli"); g.k(.62, .3, tip="teyze", poz="omuz", yuz="saskin"); q = g.k(0, 0, tip="pazarci", poz="omuz", yuz="saskin"); pr(g, q["sag"][0] + 20, q["sag"][1] - 50, 170, SIN(g.t * 6) * .15)
def s7(g):
    X, Y = 420 + SIN(g.t) * 20, 1330 + COS(g.t * .8) * 24; q = g.k(px=(X, Y, 640), tip="astronot", poz="goster", yuz="saskin", don=-.18 + SIN(g.t * .7) * .1); u = max(0, g.t - 1.2); pr(g, q["sag"][0] + 50 + u * 230, q["sag"][1] - 30 - u * 260, 190 - u * 45, u * 2.2)
def sakal(g, q, col=(.92, .92, .92)):
    x, y, r = q["bas"]; c = g.c; c.new_path(); c.arc(x, y, r * .97, .08 * PI, .92 * PI); c.curve_to(x - r * .7, y + r * 2.1, x + r * .7, y + r * 2.1, x + r * .94, y + r * .25); c.close_path(); E.dol(c, col, 4); E.elp(c, x + .03 * r, y + .5 * r, r * .2, r * .07, (.4, .1, .1), 0)
def s8(g): sakal(g, g.k(-.05, 0, poz="kavus", yuz="yorgun")); Y = [2027, 2037, 2047, 2057, 2067][min(4, int(g.t / g.T * 5.6))]; E.pano(g.c, 540, 760 if 0 else 700, 380, 170, [str(Y)], s=120)
def s9(g):
    q = g.k(.1, 0, poz="dur", yuz="saskin" if g.t > 1.2 else "yorgun", bak=(-1, -.1) if g.t > 1.2 else (0, 0)); sakal(g, q); u = yum(g.t / .8); X, Y = g.P(.1, 0, 1.02); g.el(X - 190 - (1 - u) * 500, Y + SIN(g.t * 12) * 6 * (g.t < 1.4), 95, .08)
def s10(g):
    u = yum((g.t - .7) / .4); X, Y = 560, 1180; g.isik(X + 60, Y, 520 * u + 1, (1, .85, .4), .75 * u); g.el(X, Y, 210, 0, avuc=u > .3, uz=5); g.isik(X + 80, Y - 20, 330 * u + 1, (1, .95, .7), .95 * u)
    if u > .3: [E.yildiz(g.c, X + 80 + COS(i * 1.05 + g.t) * (190 + 40 * SIN(g.t * 3 + i)), Y - 30 + SIN(i * 1.05 + g.t) * (190 + 40 * SIN(g.t * 3 + i)), 26, rot=g.t * 2) for i in range(6)]
def s11(g):
    X, Y = g.P(.75, -.1, .55); g.isik(X, Y, 700, (1, .85, .4), .6); q = g.k(-.25, 0, poz="kollar", yuz="saskin", bak=(.9, -.4)); sakal(g, q); g.el(X, Y, 85, PI, avuc=True); g.isik(X - 50, Y, 220, (1, .95, .7), .95)
Y_ = ("dolmus", "stadyum")
SAHNELER = [
    S(Y_, "Dolmuşta iki yüz lira uzattım. Bir öğrenci!", "I passed twenty bucks down the row for one hot dog.", s1, [(0, .5, .62, 1.1, 1.15), (.55, .6, .55, 1.45, 1.55)], "kagit"),
    S(Y_, "Para elden ele gitti.", "It went hand to hand.", s2, (.5, .6, 1.1, 1.18), "kagit kagit@.4 kagit@.8 kagit@1.2"),
    S("sokak", "Ama şoför almadı, camdan dışarı uzattı!", "But the hot dog guy didn't take it. He passed it on!", s3, (.5, .62, 1.15, 1.25), "korna*.5@.3 kagit@1"),
    S("sokak_aksam", "Para otobüse bindi.", "It caught a bus.", s4b, (.5, .65, 1.05, 1.2), "korna*.5 kagit@.6", mn=1.3),
    S("gok_gun", "Oradan vapura geçti.", "Then a ferry.", s4, (.5, .55, 1.0, 1.1), "su ruzgar*.5", mn=1.5),
    S("#3a78b0-#1d4a78", "Ankara, Tahran, Pekin. Herkes yanındakine uzattı.", "Chicago, London, Beijing. Everybody just passed it along.", s5, (.5, .52, 1.0, 1.08), "pop pop@.9 pop@1.6 whoosh@.5"),
    S("pazar", "Kimse neden uzattığını bilmiyordu.", "Nobody knew why.", s6, (.5, .6, 1.15, 1.25), "yaylan@.4"),
    S("uzay", "En son bir astronot, boşluğa uzattı.", "The last one was an astronaut. He passed it into space.", s7, (.5, .55, 1.0, 1.15), "telsiz ruzgar*.4@.8", alt=.19),
    S(Y_, "Ben hâlâ para üstümü bekliyorum. Kırk yıl geçti.", "I'm still waiting for my change. It's been forty years.", s8, (.5, .55, 1.0, 1.15), "tik@.5 tik@.9 tik@1.3 tik@1.7 tik@2.1", alt=.19),
    S(Y_, [("komur", "Dün omzuma biri dokundu."), ("eski", "Para üstünüz.")], [("komur", "Yesterday, someone tapped my shoulder."), ("eski", "Your change.")], s9, [(0, .5, .6, 1.1, 1.15), (.6, .5, .5, 1.5, 1.6)], "tak@.6 dram*.7@1.7"),
    S("#2a1c3a-#0c0814", "Avucunu açtı. Parlıyordu.", "He opened his hand. It was glowing.", s10, (.5, .6, 1.0, 1.15), "parla@.8"),
    S(Y_, "Peki o avuçta ne vardı?", "What do you think was in it?", s11, (.5, .58, 1.1, 1.0), "parla*.5", son=True, ek=1.3),
]
