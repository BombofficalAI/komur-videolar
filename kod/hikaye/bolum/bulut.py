from motor import *
MUZIK = "bartmann_tick_tick_boom"
def semsiye(c, x, y, r, col=(.2, .45, .75)):
    E.cizgi(c, [(x, y - r * .5), (x, y + r * .75)], 12, E.KOYU); c.new_path(); c.arc(x, y - r * .1, r, PI, 0)
    for i in range(4): c.arc(x + r * (.75 - i * .5), y - r * .1, r * .25, 0, PI) if 0 else c.curve_to(x + r * (1 - i * .5) - r * .1, y - r * .25, x + r * (.5 - i * .5) + r * .1, y - r * .25, x + r * (.5 - i * .5), y - r * .1)
    c.close_path(); E.dol(c, col, 7)
def s6(g):
    g.k(.55, 0, poz="kulak", yuz="korku", ayna=True); q = g.k(-.4, .1, tip="komsu", poz="tek", yuz="kizgin"); x, y = q["sag"]; semsiye(g.c, x, y - 240, 220); E.yagmur(g.c, 400, 620, 560, 260, g.t, 26); X, Y = g.P(-.4, .1); E.elp(g.c, X, Y + 10, 230, 30, (.4, .65, .9, .55), 0)
def anaBulut(g, y=430, w=1500): E.bulut(g.c, 540 + 10 * SIN(g.t * 9), y, w, .95, g.t); E.bulut(g.c, 200, y + 130, w * .6, 1.0, g.t + 1); E.bulut(g.c, 900, y + 110, w * .6, 1.0, g.t + 2)
KOYU_T = (.05, .07, .2, .35)
def s1(g):
    k = .55 < g.t < .68 or .85 < g.t < .95; X, Y = g.P(.1, .1, .25); g.isik(X, Y, 520, (.7, .8, 1), .65 if k else .12); g.grup(lambda: g.k(-.12, .35, .42, poz="yatak" if g.t < .7 else "otur", yuz="uyku" if g.t < .6 else "korku", golge=False))
def s2(g):
    c = g.c; E.kutu(c, -40, 300, 1160, 420, 30, (.2, .28, .52), 10); E.kutu(c, -40, 700, 1160, 90, 10, (.3, .2, .16), 8); [E.kutu(c, x, 780, 90, 560, 8, (.3, .2, .16), 8) for x in (20, 970)]; c.rectangle(0, 1330, 1080, 600); c.set_source_rgb(.2, .14, .16); c.fill()
    x = 560 + 6 * SIN(g.t * 38); E.bulut(c, x, 1180, 420, .15, g.t); f = g.t % 1.1
    if f < .12: g.isik(x, 1250, 420, (.8, .85, 1), .6); E.simsek(c, x, 1270, 120)
    [E.cizgi(c, [(x + d * 270, 1120), (x + d * 300, 1180)], 9, (1, 1, 1, .7)) for d in (-1, 1)]
def s3(g):
    X, Y = 830, 1010; q = g.k(-.42, 0, poz="goster", yuz="mutlu"); x, y = q["sag"]; E.buhari(g.c, x + 90, y - 60, 300, g.t, 4, .55)
    with E.yer(g.c, x + 60, y - 10, -.25) as c: E.elp(c, 0, 0, 75, 58, (.75, .78, .84), 6); E.yol(c, [(60, -20), (120, -60), (128, -46), (70, 22)], (.75, .78, .84), 6); c.new_path(); c.arc(-10, -40, 45, PI * 1.05, PI * 1.95); c.set_source_rgb(*E.KOYU); c.set_line_width(14); c.stroke()
    E.bulut(g.c, x + 170, y - 330 + 12 * SIN(g.t * 4), 260 + 260 * yum(g.t / g.T), 0, g.t)
def s4(g): X, Y = g.P(.2, -.1); E.bulut(g.c, 640, 900 + 8 * SIN(g.t * 6), 960, .25, g.t); E.yagmur(g.c, 640, 1060, 700, 560, g.t, 40); g.k(-.6, -.2, poz="kollar", yuz="saskin", bak=(.8, .2)); E.elp(g.c, X, Y + 30, 330, 40 + 10 * SIN(g.t * 6), (.4, .65, .9, .55), 0)
def s6(g):
    g.k(.55, 0, poz="kulak", yuz="korku", ayna=True); q = g.k(-.4, .1, tip="komsu", poz="tek", yuz="kizgin"); x, y = q["sag"]; semsiye(g.c, x, y - 240, 220); E.yagmur(g.c, 400, 620, 560, 260, g.t, 26); X, Y = g.P(-.4, .1); E.elp(g.c, X, Y + 10, 230, 30, (.4, .65, .9, .55), 0)
def s7(g):
    g.karart(.4, (.04, .05, .14)); anaBulut(g, 240 + 190 * yum(g.t / 1.6)); f = g.t % 1.2
    if g.t > .9 and f < .13: g.karart(.4, (1, 1, .9)); E.simsek(g.c, 320, 620, 520)
    g.grup(lambda: (g.kal([(-.9, 2.2), (.9, 2.0), (.5, 3)], "kos", "korku", 5), g.k(0, 0, poz="dur", yuz="korku", bak=(0, 1))), KOYU_T)
def s8(g):
    g.karart(.5, (.04, .05, .14)); k = int(g.t / .55); w = [(300, 560), (790, 560), (300, 1010), (790, 1010), (545, 1380)][k % 5]; c = g.c; E.bulut(c, 540 + 30 * SIN(g.t * 2), 130, 1500, .95, g.t); c.new_path(); c.move_to(500, 260); c.line_to(w[0] - 150, w[1] + 190); c.line_to(w[0] + 150, w[1] + 190); c.line_to(580, 260); c.close_path(); c.set_source_rgba(.85, .9, 1, .32); c.fill(); g.isik(w[0], w[1], 260, (.85, .9, 1), .7); E.yagmur(c, 540, 300, 1100, 1500, g.t, 60)
def s9(g):
    k = (g.t * 1.0) % 1.3; g.isik(950, 700, 500, (.7, .8, 1), .35 if g.t % .9 < .12 else .05); X, Y = g.P(.25, .5); E.bulut(g.c, X + 5 * SIN(g.t * 35), Y - 200, 420, .35, g.t); g.grup(lambda: g.k(-.5, -.15, poz="dusun" if g.t < 1.7 else "kollar", yuz="supheli" if g.t < 1.7 else "saskin", bak=(.8, 0)))
def s10(g): u = yum((g.t - .8) / 1.3); E.bulut(g.c, 420 + 330 * u, 1080 - 480 * u + 10 * SIN(g.t * 3), 620 - 330 * u, .1, g.t); g.k(px=(250, 2230, 1200), poz="it" if g.t < .8 else "salla", yuz="normal" if g.t < .8 else "uzgun", bak=(.8, .5))
def s11(g):
    u = yum(g.t / 1.2); g.karart(.38 * (1 - u), (.05, .07, .15)); g.isik(900, 250, 700, (1, .9, .6), .6 * u); w = 1300; k = .95 * (1 - u); E.bulut(g.c, 560, 480, w, k, g.t); E.bulut(g.c, 250 + 180 * u, 900 - 250 * u, 380, .1 * (1 - u), g.t + 1)
    g.t > 1.0 and [E.yazi(g.c, 430 + i * 110, 840 - 110 * ((g.t * .7 + i * .33) % 1), 80, "♥", (.95, .3, .35), ol=10) for i in range(3)]; g.kal([(-.8, 1.6), (.8, 1.5)], "kollar", "guler", 5); g.k(0, 0, poz="kollar", yuz="guler", bak=(.1, 1))
def s12(g):
    q = g.k(-.1, .2, poz="kollar", yuz="guler", bak=(.1, 1)); E.bulut(g.c, 540 + 12 * SIN(g.t * 1.5), 470, 760, 0, g.t); r = random.Random(3)
    for i in range(46): x = 540 + r.uniform(-.42, .42) * 760 + 18 * SIN(g.t * 2 + i); y = 560 + ((r.random() + g.t * r.uniform(.25, .4)) % 1) * 1040; E.dai(g.c, x, y, r.uniform(7, 15), (1, 1, 1), 2)
    import bolum_ortak; bolum_ortak.korkuluk(g)
SAHNELER = [
    S("yatak_gece", "Yatağımın altından gök gürültüsü geldi!", "I heard thunder. From under my bed!", s1, (.5, .55, 1.05, 1.3), "simsek@.5 gurul@.6", sars=lambda u: 12 if .5 < u < 1.1 else 0),
    S("#141a33-#070912", "Eğilip baktım. Küçücük bir bulut, tir tir titriyordu.", "I looked. It was a tiny cloud, shaking like a leaf.", s2, (.5, .6, 1.05, 1.35), "gurul*.4 simsek*.3@1.1"),
    S("mutfak", "Karnı açtır diye çaydanlık buharı verdim.", "I figured it was hungry, so I fed it steam.", s3, (.5, .56, 1.1, 1.25), "su*.5 yukari*.4@1.0"),
    S("salon_gece", "Sabaha kadar koltuğu geçti!", "By morning, it was bigger than the couch!", s4, (.5, .55, 1.15, 1.0), "yagmur yaylan*.6"),
    S("merdiven", [("komsu", "Benim tavandan yağmur yağıyor!")], [("komsu", "It's raining from my ceiling!")], s6, (.45, .54, 1.12, 1.25), "kapi*.6 yagmur*.6"),
    S("sokak", "O gece şehrin üstüne kapkara bir bulut çöktü.", "That night, a giant black cloud came over the city.", s7, (.5, .45, 1.2, 1.0), "gurul simsek@1.0 dram*.6@.4", sars=lambda u: 7 if u > 1 else 0, ton=KOYU_T, alt=.3),
    S("cephe", "Tek tek bütün pencerelere bakıyordu. Birini arıyordu!", "It was checking every window. It was looking for someone!", s8, (.5, .5, 1.0, 1.15), "yagmur*.7 kalp@.6 kalp@1.4 kalp@2.2", alt=.42),
    S("salon_gece", "Bizimki koltuğun arkasında ağladı. O an anladım: Annesiydi!", "Mine was crying behind the couch. That's when I got it: It was its mom!", s9, [(0, .6, .62, 1.15, 1.25), (.55, .3, .56, 1.35, 1.5)], "gurul*.5 dram*.8@2.0"),
    S("salon_pencere", "Camı açtım. Hadi, dedim. Seni bekliyor.", "I opened the window. Go on, I said. She's waiting.", s10, (.5, .5, 1.0, 1.1), "gicir*.7 ruzgar*.6@.6"),
    S("sokak", "Fırtına bir anda durdu. Bütün şehre güneş açtı!", "The storm just stopped. The sun came out!", s11, (.5, .5, 1.1, 1.0), "parla@.4 parla*.7@1.0 alkis*.4@1.2", alt=.42),
    S("balkon", "Ertesi gün yalnız benim balkonuma kar yağdı. Teşekkür etmeye gelmiş!", "The next day, it snowed. Only on my balcony. That was its thank you!", s12, (.5, .52, 1.15, 1.0), "parla*.6 parla*.4@1.5", alt=.16, son=True, ek=1.2),
]
