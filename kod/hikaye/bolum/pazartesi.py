from motor import *
MUZIK = "komiku_action_epic"
GUN = {"tr": "PAZARTESİ SALI ÇARŞAMBA PERŞEMBE CUMA CUMARTESİ PAZAR".split(), "en": "MONDAY TUESDAY WEDNESDAY THURSDAY FRIDAY SATURDAY SUNDAY".split()}
def tak(g, x, y, w, i, rot=0, no=""): E.takvim(g.c, x, y, w, GUN[g.d][i], no, rot, (.86, .14, .15) if i < 5 else (.2, .5, .85))
def s1(g):
    c = g.c; X, Y = g.P(.48, .2, 1.25); tak(g, X, Y, 270, 1, no="5"); u = max(0, g.t - .55); q = g.k(-.28, 0, poz="goster" if u == 0 else "yirt" if u < .5 else "tek", yuz="kizgin", faz=-.5 if 0 < u < .5 else 0)
    if u < .75: tak(g, X - u * 260, Y - 60 * SIN(u * 3) + u * 200, 270, 0, -u * 1.0, "4")
    bx, by = g.P(.05 if 0 else -.95, -.1); E.cop(c, *g.P(.62, -.15), 330, .0 if g.t < 1.2 else .9 * math.exp(-(g.t - 1.2) * 0) * (1 - yum((g.t - 1.9) / .3)))
    if .75 <= u: v = min(1, (u - .75) / .55); a, b = g.P(.62, -.15, .75); 0 if v >= 1 else tak(g, X - 195 + (a - X + 195) * v, Y + 100 + (b - Y - 100) * v - 170 * SIN(v * PI), 270 * (1 - v * .6), 0, -.8 - v * 5, "4")
def s2(g):
    u = min(1, g.t / .5); g.k(-.1, 0, poz="kollar" if g.t > .5 else "bel", yuz="guler" if g.t > .5 else "uyku"); X, Y = g.P(.75, 0, 1.5); tak(g, X - 60, Y + 60, 240 * (1 + .1 * SIN(g.t * 8) * (g.t > .5)), 1, SIN(g.t * 5) * .06, "5"); g.isik(*g.P(.35, 1, 1.4), 500, (1, .95, .7), .25)
def s3(g): g.kal([(-1.0, 3), (-.3, 3.2), (.4, 3), (1.1, 3), (-.85, 1.6), (.9, 1.6), (-.55, .6), (.65, .6)], ["zipla", "kollar"], "guler", 4); g.k(0, 0, poz="zipla", yuz="guler"); E.konfeti(g.c, g.t)
def s4(g):
    for i, (tp, x, y) in enumerate([("adam", -.8, .7), ("ogretmen", .85, .7), ("takim", -.4, .35), ("anne", .42, .35)]): g.k(x, y, tip=tp, poz=["yukari", "goster", "kollar", "bel"][i], yuz="kizgin", faz=i)
    q = g.k(0, -.15, poz="tasi", yuz="korku"); x, y = (q["sol"][0] + q["sag"][0]) / 2, q["sol"][1] - 205; tak(g, x, y, 280, 1, SIN(g.t * 10) * .05, "12"); E.cizgi(g.c, [(x - 110, y - 90), (x + 110, y + 120)], 26, (.1, .1, .12))
def s5(g):
    q = g.k(-.35, 0, poz="kos", yuz="kizgin"); n = 3
    for i in range(n):
        u = g.t - i * g.T / 3.4
        if 0 < u: v = min(1, u / .75); a, b = g.P(.6, -.1, .8); tak(g, q["sag"][0] + (a - q["sag"][0]) * v, q["sag"][1] + (b - q["sag"][1]) * v - 420 * SIN(v * PI), 250 * (1 - .55 * v), 1 + i, v * 6) if v < 1 else None
    E.cop(g.c, *g.P(.6, -.15), 380, .9)
def s6(g):
    q = g.k(-.42, .1, tip="patron", poz="goster", yuz="mutlu"); g.k(.48, 0, poz="tek", yuz="uzgun" if g.t > .9 else "saskin", ayna=True, bak=(0, .4)); x, y = q["sag"]; E.para(g.c, x + 60, y - 10, 60 + 0 * g.t, g.L("3", "$3"), .1)
    for i in range(3): tak(g, 330 + i * 210, 640, 165, 4 + i, SIN(g.t * 3 + i) * .05)
def s7(g): g.grup(lambda: g.k(-.5 + g.t * .22, 0, poz="yuru", yuz="yorgun")); X, Y = g.P(.75, .6); [tak(g, X - 60 + i * 60, Y - 30 - (i % 2) * 40, 130, 0, .5 - i * .5) for i in range(3)]
def dag(g, cx, cy, w, h, n=70, s=130):
    r = random.Random(3); L = []
    for i in range(n): v = r.random() ** .8; L.append((v, cx + r.uniform(-1, 1) * w / 2 * v, cy - h * (1 - v), r.uniform(-1.2, 1.2)))
    for v, x, y, a in sorted(L): tak(g, x, y, s * (.8 + .5 * v), 0, a)
def s8(g): dag(g, 540, 1480, 1150, 780); g.grup(lambda: (g.k(-.55, -.25, poz="kollar", yuz="saskin", bak=(.6, .8)), g.k(.72, -.1, tip="dede", poz="omuz", yuz="supheli") if g.t > 1.4 else None))
def bos(g, x, y, w, rot=0):
    c = g.c; g.isik(x, y, w * 2.4, (.6, .9, 1), .7)
    with E.yer(c, x, y, rot): E.kutu(c, -w / 2, -w * .55, w, w * 1.1, w * .05, (.95, 1, 1), w * .02); E.yuvar(c, -w / 2, -w * .55, w, w * .33, w * .05); E.dol(c, (.35, .2, .75), w * .02); E.yazi(c, 0, -w * .33, w * .2, "? ? ?", (1, 1, 1)); E.yazi(c, 0, w * .36, w * .6, "8", (.35, .2, .75))
def s9(g):
    u = yum(g.t / 1.0); dag(g, 900, 1560, 700, 420, 24); dag(g, 160, 1560, 700, 420, 24); q = g.k(-.25, -.1, poz="kaz" if g.t < .9 else "tasi", yuz="saskin", ); 
    if g.t > .9: bos(g, (q["sol"][0] + q["sag"][0]) / 2, q["sol"][1] - 205, 260, SIN(g.t * 3) * .05)
def s10(g):
    X, Y = g.P(.42, .3, 1.35); bos(g, X, Y, 300, SIN(g.t * 2) * .04); g.k(-.4, 0, poz="dusun", yuz="supheli", bak=(.8, .3)); 
SAHNELER = [
    S("mutfak", "Pazartesiyi takvimden yırttım, çöpe attım.", "I ripped Monday off the calendar and threw it away.", s1, [(0, .58, .5, 1.2, 1.3), (.45, .6, .62, 1.05, 1.1)], "yirt@.5 tak@1.9"),
    S("yatak_gun", "Ertesi sabah uyandım. Salı!", "The next morning, it was Tuesday!", s2, (.55, .55, 1.05, 1.2), "parla@.5"),
    S("sokak", "Bütün dünya sokağa döküldü.", "The whole world ran outside to celebrate.", s3, (.5, .65, 1.05, 1.25), "tezahurat alkis*.7"),
    S("sokak", "Ama bir hafta sonra herkes salıdan nefret etti.", "But a week later, everybody hated Tuesday.", s4, (.5, .58, 1.05, 1.15), "dram*.6@.8"),
    S("mutfak", "Salıyı da attım, çarşambayı da! Perşembeyi de!", "I tossed Tuesday. I tossed Wednesday. Thursday too!", s5, (.55, .6, 1.05, 1.2), "yirt yirt@.8 yirt@1.7 tak@2.3"),
    S("market", "Haftada üç gün kaldı. Maaşım da üç günlük geldi!", "Now the week is three days long. So is my paycheck!", s6, [(0, .5, .5, 1.0, 1.03), (.5, .5, .55, 1.12, 1.18)], alt=.205, fx="pop pop@.2 pop@.4 asagi*.7@1.6"),
    S("copluk", "Pazartesiyi geri almak için çöplüğe gittim.", "So I went to the dump to get Monday back.", s7, (.5, .6, 1.0, 1.12), "ruzgar*.7"),
    S("copluk", "Dağ gibi pazartesi vardı. Meğer herkes atmış!", "There was a mountain of Mondays. Everybody had thrown theirs away!", s8, (.5, .55, 1.25, 1.0), "bum*.7 kagit@.5"),
    S("copluk", "En altta, hiç görmediğim bir gün buldum.", "At the very bottom, I found a day I'd never seen.", s9, [(0, .4, .65, 1.2, 1.3), (.55, .42, .55, 1.15, 1.2)], alt=.2, fx="kagit kagit@.4 parla@.95"),
    S("mutfak", "Bunu takvime asayım mı?", "Should I hang it up?", s10, (.55, .55, 1.15, 1.02), "parla*.5", son=True, ek=1.4),
]
