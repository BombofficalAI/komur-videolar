from motor import *
MUZIK = "bartmann_tick_tick_boom"
def s1(g): u = 1 - (1 - min(1, g.t / 1.6)) ** 2; x, y = 720 - 230 * u, 560 + 420 * u + 18 * SIN(g.t * 3); E.bulut(g.c, x, y, 190 + 130 * u, 0, g.t)
def s2(g):
    X, Y = 830, 1010; q = g.k(-.42, 0, poz="goster", yuz="mutlu"); x, y = q["sag"]; E.buhari(g.c, x + 90, y - 60, 300, g.t, 4, .55)
    with E.yer(g.c, x + 60, y - 10, -.25) as c: E.elp(c, 0, 0, 75, 58, (.75, .78, .84), 6); E.yol(c, [(60, -20), (120, -60), (128, -46), (70, 22)], (.75, .78, .84), 6); c.new_path(); c.arc(-10, -40, 45, PI * 1.05, PI * 1.95); c.set_source_rgb(*E.KOYU); c.set_line_width(14); c.stroke()
    E.bulut(g.c, x + 170, y - 330 + 12 * SIN(g.t * 4), 260 + 110 * yum(g.t / g.T), 0, g.t)
def s3(g): n = g.t > g.T * .48; u = geri((g.t - g.T * .48) / .3) if n else 0; E.bulut(g.c, 600 + 40 * u, 1130 - 90 * u + 10 * SIN(g.t * 2), 360 + 560 * u, .05, g.t); g.k(-.55, -.2, poz="omuz" if n else "bel", yuz="saskin" if n else "mutlu", bak=(.9, .1))
def s4(g): E.bulut(g.c, 800, 950 + 10 * SIN(g.t * 3), 900, .1, g.t); g.k(.35, -.1, poz="kollar", yuz="korku", yon=-1, bak=(-.7, 0)); g.k(-.6, 0, tip="anne", poz="omuz", yuz="supheli", bak=(.7, .4))
def tv(g): g.isik(540, 1900, 1100, (.35, .55, 1), .35 + .12 * SIN(g.t * 13) * SIN(g.t * 7))
def s5(g):
    E.bulut(g.c, 620, 830 + 8 * SIN(g.t * 9), 860, .38, g.t); E.yagmur(g.c, 620, 980, 660, 560, g.t, 46); g.grup(lambda: g.k(-.58, -.2, poz="kavus", yuz="uzgun", bak=(.3, -.3))); X, Y = g.P(.2, -.1); E.elp(g.c, X, Y + 30, 330, 40 + 10 * SIN(g.t * 6), (.4, .65, .9, .55), 0); tv(g)
def semsiye(c, x, y, r, col=(.2, .45, .75)):
    E.cizgi(c, [(x, y - r * .5), (x, y + r * .75)], 12, E.KOYU); c.new_path(); c.arc(x, y - r * .1, r, PI, 0)
    for i in range(4): c.arc(x + r * (.75 - i * .5), y - r * .1, r * .25, 0, PI) if 0 else c.curve_to(x + r * (1 - i * .5) - r * .1, y - r * .25, x + r * (.5 - i * .5) + r * .1, y - r * .25, x + r * (.5 - i * .5), y - r * .1)
    c.close_path(); E.dol(c, col, 7)
def s6(g):
    g.k(.55, 0, poz="kulak", yuz="korku", ayna=True); q = g.k(-.4, .1, tip="komsu", poz="tek", yuz="kizgin"); x, y = q["sag"]; semsiye(g.c, x, y - 240, 220); E.yagmur(g.c, 400, 620, 560, 260, g.t, 26); X, Y = g.P(-.4, .1); E.elp(g.c, X, Y + 10, 230, 30, (.4, .65, .9, .55), 0)
def s7(g):
    k = (g.t * 1.0) % 1.3; E.bulut(g.c, 600, 800, 900, .85, g.t * 2)
    if .5 < g.t < .62 or .8 < g.t < .95: g.karart(.55, (1, 1, .9)); E.simsek(g.c, 560, 930, 460)
    g.grup(lambda: g.k(-.6, -.2, poz="bas", yuz="korku", bak=(.6, .5)))
    if g.t > 1.25: g.karart(.72, (0, 0, .03)); X, Y = g.P(-.6, -.2, 1.24); [E.elp(g.c, X + d * 40, Y, 24, 34, (1, 1, 1), 0) or E.dai(g.c, X + d * 40 + 6, Y, 9, (0, 0, 0), 0) for d in (-1, 1)] if (g.t % 1.1) > .12 else 0
def s8(g): E.bulut(g.c, 640, 640 + 10 * SIN(g.t * 2), 860, .25, g.t); g.k(px=(300, 2230, 1250), poz="it" if g.t < 1.6 else "omuz", yuz="kizgin" if g.t < 1.6 else "yorgun", bak=(.8, .5))
def anaBulut(g, y=430, w=1500): E.bulut(g.c, 540 + 10 * SIN(g.t * 9), y, w, .95, g.t); E.bulut(g.c, 200, y + 130, w * .6, 1.0, g.t + 1); E.bulut(g.c, 900, y + 110, w * .6, 1.0, g.t + 2)
def s9(g):
    g.karart(.38, (.05, .07, .15)); anaBulut(g, 330 + 160 * yum(g.t / 1.2)); f = g.t % .9
    if g.t > .7 and f < .13: g.karart(.4, (1, 1, .9)); E.simsek(g.c, 300 + (int(g.t / .9) * 330) % 600, 760, 520)
    g.grup(lambda: g.k(0, 0, poz="dur", yuz="korku", bak=(0, 1)), (.05, .07, .2, .35))
def s10(g):
    g.karart(.38, (.05, .07, .15)); anaBulut(g, 420); X = g.P(-.35)[0]; E.bulut(g.c, X + 400, 1290 + 10 * SIN(g.t * 5), 420, .1, g.t); g.grup(lambda: g.k(-.35, -.1, poz="omuz", yuz="korku", bak=(.2, .6)), (.05, .07, .2, .3))
    if (g.t % 1.2) < .1: g.karart(.35, (1, 1, .9))
SAHNELER = [
    S("salon_pencere", "Pencereden eve küçücük bir bulut girdi.", "A tiny cloud floated in through my window.", s1, (.5, .5, 1.0, 1.15), "ruzgar*.7 pop@1.2"),
    S("mutfak", "Karnı açtır diye çaydanlık buharı verdim.", "I figured it was hungry, so I fed it steam.", s2, (.5, .56, 1.1, 1.25), "su*.5"),
    S("salon", "Akşam yastık kadardı. Sabah koltuk kadar oldu!", "By dinner it was pillow-sized. By morning, couch-sized!", s3, [(0, .5, .6, 1.15, 1.2), (.48, .5, .56, 1.0, 1.08)], "yaylan*.8@1.3"),
    S("salon", [("anne", "Burası niye duman oldu?")], [("anne", "Why is it so smoky in here?")], s4, (.5, .55, 1.05, 1.2), "gicir*.5"),
    S("salon_gece", "Akşam dizide ağladı. Bütün halı ıslandı.", "That night, it cried at a movie. The whole rug got soaked.", s5, (.5, .55, 1.0, 1.12), "yagmur"),
    S("merdiven", [("komsu", "Benim tavandan yağmur yağıyor!")], [("komsu", "It's raining from my ceiling!")], s6, (.45, .54, 1.12, 1.25), "kapi*.6 yagmur*.6"),
    S("salon_gece", "Ona kızdım. Şimşek çaktı, sigorta attı!", "I yelled at it. Lightning! It blew the fuse!", s7, (.45, .55, 1.05, 1.2), "simsek@.5 elek*.6@1.2", sars=lambda u: 16 if .5 < u < .95 else 0),
    S("salon_pencere", "Camı açtım. Hadi git, dedim. Gitmedi.", "I opened the window. Go on, I said. It wouldn't leave.", s8, (.5, .5, 1.0, 1.1), "gicir*.7"),
    S("sokak", "Çünkü dışarıda annesi bekliyordu.", "Because its mother was waiting outside.", s9, (.5, .45, 1.15, 1.0), "simsek@.65 gurul", sars=lambda u: 9 if u > .7 else 0, ton=(.05, .07, .2, .35)),
    S("sokak", "Şimdi ben ne yapayım?", "What do I do now?", s10, (.45, .58, 1.1, 1.0), "gurul simsek*.5@1.1", son=True, ek=1.3, ton=(.05, .07, .2, .3)),
]
