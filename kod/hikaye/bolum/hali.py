from motor import *
MUZIK = "holizna_make_funk"
from bolum_ortak import korkuluk
def s1(g, m=.6):
    q = g.k(-.05, .2, poz="silk", yuz="mutlu"); Y = korkuluk(g); X = 520; E.hali(g.c, X, Y + 190 + 10 * SIN(g.t * 14), 560, 420, g.t, .06); E.kum(g.c, X, Y + 380, 520, 420, g.t, int(30 + 40 * g.t))
def s2(g): g.k(-.45, -.1, poz="bas", yuz="korku", bak=(.5, .8)); E.kum(g.c, 540, -100, 1100, 1700, g.t * .7, 170)
def s3(g): g.k(-.45, 0, poz="kollar", yuz="saskin", bak=(.4, .3)); g.k(.35, 1.0, tip="takim", poz="yuru", yuz="yorgun", yon=1); g.k(.85, 1.6, tip="teyze", poz="omuz", yuz="saskin")
def s4(g):
    x = 250 + g.t * 130; Y = g.P(0, 0)[1]; E.deve(g.c, x, Y, 520, g.t); q = g.k(px=(x + 5, Y - 330, 560), poz="otur", yuz="guler"); g.golge(x, Y + 6, 330, .3); E.torba(g.c, x - 120, Y - 260, 130, (.95, .95, .97), "", .1)
def s5(g):
    c = g.c; E.dalga(c, 1130, .6, 160, (.93, .77, .45), ust=(.98, .87, .6), hiz=0); E.dalga(c, 1420, 2.1, 200, (.87, .7, .38), ust=(.95, .82, .52), hiz=0); g.k(px=(330 + 130 * g.t, 1250 - 105 * g.t, 330), poz="yuru" if g.t < 1.6 else "kollar", yuz="yorgun" if g.t < 1.6 else "guler")
def s6(g):
    q = g.k(-.35, .2, poz="silk", yuz="yorgun", bak=(.8, .2)); g.k(.55, .55, tip="anne", poz="yukari", yuz="kizgin", yon=-1, bak=(-.5, 0)); Y = korkuluk(g); E.hali(g.c, 420, Y + 190, 480, 380, g.t, .06); E.kum(g.c, 420, Y + 360, 420, 420, g.t, 50)
def s7(g):
    X, Y = g.P(.25, .4); u = min(1, (g.t / .55) ** 2); s = math.exp(-max(0, g.t - .55) * 6) * (g.t > .55); y = Y - (1 - u) * 1300; E.piramit(g.c, X, y, 800); r = random.Random(1)
    if g.t > .55: v = g.t - .55; [E.dai(g.c, X + COS(a) * (300 + 500 * v), Y - abs(SIN(a)) * 200 * v, 90 * max(0, 1 - v), (.93, .8, .52, .8), 0) for a in [i * PI / 9 for i in range(10)] if v < 1]
    g.k(-.62, -.35, poz="kollar" if g.t > .5 else "dur", yuz="korku" if g.t > .5 else "saskin", bak=(.7, .8))
def s8(g):
    X, Y = g.P(.2, .4); E.piramit(g.c, X, Y, 1000, isik=.5 + .5 * SIN(g.t * 9) ** 2); x = X - 200; k = 130; g.isik(x, Y - 90, 260, (1, .85, .4), .5); [E.dai(g.c, x - 60 - 200 * ((g.t * 1.2 + i * .2) % 1), Y - 20 - 90 * SIN(((g.t * 1.2 + i * .2) % 1) * 3) * (.3 + i * .15), 16 * (1 - (g.t * 1.2 + i * .2) % 1) + 4, (.93, .8, .52), 0) for i in range(5)]; g.k(-.72, -.3, poz="kulak", yuz="saskin", bak=(.8, 0))
def s9(g):
    X, Y = g.P(.2, .4); E.piramit(g.c, X, Y, 1000, isik=.8 + .2 * SIN(g.t * 9)); x = X - 200; g.isik(x, Y - 90, 330, (1, .85, .4), .7); u = .5 + .5 * SIN(g.t * 1.8); c = g.c; c.save(); E.yuvar(c, x - 65, Y - 227, 130, 227, 65); c.clip(); E.elp(c, x - 40 + 80 * u, Y - 60, 34, 100, (.12, .07, .04), 0); E.dai(c, x - 40 + 80 * u, Y - 170, 28, (.12, .07, .04), 0); c.restore(); g.k(-.72, -.3, poz="dusun", yuz="korku", bak=(.8, 0))
SAHNELER = [
    S("balkon", "Balkondan halıyı silkeledim. Biraz kum döküldü.", "I shook a rug off my balcony. A little sand fell out.", s1, (.5, .58, 1.0, 1.12), "silk silk@.6 kum@1.0"),
    S("sokak_kum", "Biraz daha silkeledim. Arabalar kuma gömüldü!", "I shook it some more. The cars got buried!", s2, (.5, .6, 1.0, 1.15), "silk kum@.4 kum@1.2"),
    S("col", "Sabah mahalle çöl olmuştu.", "By morning, our street was a desert.", s3, (.5, .6, 1.2, 1.0), "ruzgar"),
    S("col", "Artık bakkala deveyle gidiyorum.", "I took a camel to the store.", s4, (.5, .65, 1.05, 1.2), "tiktik*.6 tiktik*.6@.5 tiktik*.6@1.0"),
    S("cephe", "Eve üçüncü kattan girdim.", "I came home through the third floor.", s5, (.5, .55, 1.05, 1.25), "kum ding*.6@1.6"),
    S("balkon", [("anne", "Köşeleri de silkele!")], [("anne", "Get the corners too!")], s6, (.52, .55, 1.12, 1.25), "silk"),
    S("col", "Köşeden bir piramit düştü!", "A pyramid fell out of the corner!", s7, (.5, .6, 1.0, 1.1), "asagi*.6 bum@.55 kum@.7", sars=lambda u: 26 * math.exp(-(u - .55) * 5) if u > .55 else 0, ek=.15),
    S("col", "Kapısı vardı. İçeriden elektrikli süpürge sesi geliyordu.", "It had a door. And inside, somebody was vacuuming.", s8, [(0, .5, .62, 1.0, 1.08), (.45, .4, .75, 1.45, 1.6)], "supurge*.5@.8"),
    S("col", "Sence içeride kim var?", "Who's in there?", s9, (.4, .74, 1.5, 1.32), "supurge*.4", dgm=300, son=True, ek=1.4),
]
