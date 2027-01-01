from motor import *
from bolum_ortak import golge_kisi
MUZIK = "komiku_tension"
GUN = {"tr": "PAZARTESİ SALI ÇARŞAMBA PERŞEMBE CUMA CUMARTESİ PAZAR".split(), "en": "MONDAY TUESDAY WEDNESDAY THURSDAY FRIDAY SATURDAY SUNDAY".split()}
def tak(g, x, y, w, i, rot=0, no=""): E.takvim(g.c, x, y, w, GUN[g.d][i], no, rot, (.86, .14, .15) if i < 5 else (.2, .5, .85))
def duvar(g): return g.P(.34, 1.2, 1.55)
def s1(g):
    c = g.c; X, Y = g.P(.48, .2, 1.25); u = max(0, g.t - .55); q = g.k(-.28, 0, poz="goster" if u == 0 else "yirt" if u < .5 else "tek", yuz="kizgin", faz=-.5 if 0 < u < .5 else 0)
    if u < .75: tak(g, X - u * 260, Y - 60 * SIN(u * 3) + u * 200, 270, 0, -u * 1.0, "4")
    E.cop(c, *g.P(.62, -.15), 330, .0 if g.t < 1.2 else .9 * (1 - yum((g.t - 1.9) / .3)))
    if .75 <= u: v = min(1, (u - .75) / .55); a, b = g.P(.62, -.15, .75); 0 if v >= 1 else tak(g, X - 195 + (a - X + 195) * v, Y + 100 + (b - Y - 100) * v - 170 * SIN(v * PI), 270 * (1 - v * .6), 0, -.8 - v * 5, "4")
def s2(g): X, Y = duvar(g); z = 1 + .12 * math.exp(-max(0, g.t - 1.0) * 5) * (g.t > 1.0); tak(g, X, Y, 270 * z, 0, 0, "4"); g.k(-.5, 0, poz="kollar" if g.t > 1.0 else "dur", yuz="saskin" if g.t > 1.0 else "uyku", bak=(.8, .2))
def kirli(g, X, Y, s=270): r = random.Random(4); [E.elp(g.c, X + r.uniform(-.48, .48) * s, Y + r.uniform(-.1, .6) * s, r.uniform(14, 44), r.uniform(10, 30), (.36, .23, .13), 0, r.random() * 3) for _ in range(16)]
def s3a(g): X, Y = g.P(.38, -.1); E.elp(g.c, X, Y, 190, 42, (.25, .16, .1), 6); tak(g, X, Y - 90 + 60 * yum(g.t), 190, 0, .1, "4"); q = g.k(-.25, 0, poz="kaz", yuz="kizgin"); E.kurek(g.c, q["sag"][0] + 30, q["sag"][1] + 30, 420, -.5)
def s3(g): X, Y = duvar(g); tak(g, X, Y, 270, 0, .03, "4"); kirli(g, X, Y); [E.dai(g.c, X + (i - 2) * 50, Y + 190 + ((g.t * .9 + i * .21) % 1) * 560, 10, (.36, .23, .13), 0) for i in range(5)]; g.k(-.5, 0, poz="bas", yuz="saskin", bak=(.8, .2))
def s4a(g): c = g.c; E.vapur(c, 330 + g.t * 60, 1130, 900, g.t); u = min(1, max(0, g.t - .2) / .8); g.k(px=(430 + g.t * 60, 915, 360), poz="yirt" if 0 else "goster", yuz="kizgin"); tak(g, 560 + 330 * u, 760 - 380 * SIN(u * PI * .8) + 520 * u * u, 130, 0, u * 7, "4") if u < 1 else None; E.dalga(c, 1110, g.t, 90); E.dalga(c, 1330, g.t + 2, 110, (.1, .4, .65), hiz=3.2)
def s4(g):
    X, Y = duvar(g); tak(g, X, Y, 270, 0, .03, "4"); [E.elp(g.c, X + (i - 2.5) * 48, Y + 170 + ((g.t * 1.1 + i * .31) % 1) * 600, 9, 15, (.45, .75, .95), 0) for i in range(6)]; a, b = g.P(.34, .9); E.elp(g.c, a, b, 210, 34, (.45, .7, .92, .6), 0); E.cizgi(g.c, [(X + 60, Y - 150), (X + 90, Y + 20), (X + 50, Y + 120)], 20, (.2, .5, .25)); g.k(-.5, 0, poz="kollar", yuz="korku", bak=(.8, .2))
def gece(g, a=.66): g.karart(a, (.01, .02, .10))
def masa(g): E.kutu(g.c, -40, 1390, 760, 50, 10, (.36, .24, .2), 8); E.kutu(g.c, 20, 1440, 620, 560, 6, (.24, .16, .15), 8)
LAC = (.03, .04, .16, .45)
def s5(g): gece(g); g.grup(lambda: g.k(-.42, .1, poz="comel" if 0 else "dur", yuz="korku" if g.t > 1.2 else "supheli", bak=(SIN(g.t * 2), 0)), LAC); g.grup(lambda: masa(g), LAC); g.grup(lambda: tak(g, *duvar(g), 0 or 220, 5 + 1, 0, "3"), LAC)
def s6(g):
    gece(g); g.grup(lambda: tak(g, *duvar(g), 220, 6, 0, "3"), LAC); X = 1500 - g.t * 330; golge_kisi(g, lambda: g.k(px=(X, 1560, 1250), tip="anne", poz="yuru", yon=-1), .8, (0, 0, .03)); g.grup(lambda: (masa(g), g.k(px=(250, 2130, 900), poz="bas", yuz="korku", bak=(.8, .3))), LAC)
def s7(g):
    gece(g); X, Y = duvar(g); g.isik(X, Y, 420, (.6, .7, 1), .3); u = yum((g.t - .2) / .7); w = 270
    if g.t > .2: tak(g, X + 700 * (1 - u), Y, w, 0, 0, "4"); g.el(X + 130 + 700 * (1 - u), Y + 40, 84, PI, (.96, .8, .66), (.1, .32, .3)) if g.t < 1.9 else None
def s8(g): X, Y = duvar(g); tak(g, X, Y, 240, 0, 0, "4"); g.t < .25 and g.karart(.8 * (1 - g.t / .25), (1, 1, .9)); q = g.k(.55, .1, tip="anne", poz="bel" if g.kn == "anne" else "kollar", yuz="supheli" if g.kn == "anne" else "saskin", bak=(-.6, 0)); g.k(-.5, 0, poz="goster", yuz="saskin", bak=(.8, 0))
def s9(g):
    c = g.c; r = random.Random(3)
    for i in range(26): u = min(1, max(0, g.t * 1.6 - i * .05)); a = r.uniform(-1.1, 1.1); d = r.uniform(120, 520) * geri(u); x, y = 540 + SIN(a) * d, 1260 - COS(a) * d * 1.15; u > 0 and tak(g, x, y, 170, 0, a * .6, str(4 + 7 * (i % 4)))
    E.kutu(c, 290, 1230, 500, 400, 60, (.55, .3, .2), 12); E.cizgi(c, [(380, 1250), (430, 1050), (650, 1050), (700, 1250)], 24, (.4, .2, .14)); E.kutu(c, 490, 1330, 100, 70, 12, (.9, .72, .3), 6)
def s10(g): g.grup(lambda: (g.k(.25, .5, .28, tip="anne", poz="otur", yuz="uyku", golge=False), g.k(-.5, -.1, poz="mirilda" if 0 else "omuz", yuz="guler" if g.t > 1.2 else "supheli", bak=(.7, 0)))); X, Y = g.P(.25, .5, 1.5); [E.yazi(g.c, X + 60 + i * 55, Y - 40 - i * 80 - 26 * ((g.t * .6 + i * .3) % 1), 56 + i * 20, "Z", (1, 1, 1), ol=10) for i in range(3)]
def s11(g): g.kal([(-1.0, 3), (-.3, 3.2), (.4, 3), (1.1, 3), (-.85, 1.6), (.9, 1.6)], ["zipla", "kollar"], "guler", 4); g.k(0, 0, poz="zipla", yuz="guler"); E.konfeti(g.c, g.t); tak(g, 330, 690, 250, 6, SIN(g.t * 4) * .06, "3"); g.t > .5 and tak(g, 750, 690, 250 * geri((g.t - .5) / .3), 6, -SIN(g.t * 4) * .06, "4")
SAHNELER = [
    S("mutfak", "Pazartesiyi takvimden yırttım, çöpe attım.", "I ripped Monday off the calendar and threw it away.", s1, [(0, .58, .5, 1.2, 1.3), (.45, .6, .62, 1.05, 1.1)], "yirt@.5 tak@1.9"),
    S("mutfak", "Sabah kalktım. Pazartesi yine duvardaydı!", "The next morning, Monday was back on the wall!", s2, [(0, .4, .6, 1.1, 1.15), (.45, .62, .5, 1.3, 1.5)], "dram*.8@1.05", alt=0.15),
    S("bahce", "Bahçeye gömdüm.", "I buried it in the yard.", s3a, (.5, .62, 1.05, 1.15), "kurek*.7 kurek*.7@.7"),
    S("mutfak", "Sabah toprak içinde geri gelmişti!", "It came back, covered in dirt!", s3, (.58, .54, 1.15, 1.35), "bum*.6 kum*.5@.3", alt=0.15),
    S("gok_gun", "Denize attım.", "I threw it in the ocean.", s4a, (.5, .5, 1.0, 1.1), "whoosh@.3 su@1.0", mn=1.5),
    S("mutfak", "Sabah duvardan su damlıyordu!", "By morning, the wall was dripping!", s4, (.58, .54, 1.15, 1.35), "su*.6 dram*.6@.5", alt=0.15),
    S("mutfak", "O gece uyumadım. Masanın arkasına saklandım.", "That night, I stayed up and hid behind the table.", s5, (.45, .6, 1.05, 1.25), "tik@.3 tik@.9 tik@1.5 tik@2.1", alt=0.15),
    S("mutfak", "Gece yarısı ayak sesleri duydum.", "At midnight, I heard footsteps.", s6, (.5, .55, 1.0, 1.15), "gicir*.6 tak*.6@.5 tak*.7@1.0 tak*.8@1.5", alt=0.15),
    S("mutfak", "Bir el uzandı, pazartesiyi duvara astı!", "A hand reached out and hung Monday back up!", s7, (.62, .5, 1.25, 1.5), "kalp dram@.5 tak@1.0", alt=0.15),
    S("mutfak", [("komur", "Işığı yaktım. Annem!"), ("anne", "Kendi kendine mi geliyor sandın?")], [("komur", "I hit the lights. Mom!"), ("anne", "You think it comes back by itself?")], s8, [(0, .5, .55, 1.05, 1.1), (.45, .68, .52, 1.35, 1.45)], "klik bum*.5@.7", alt=0.15),
    S("#6b4a7a-#2a1c3a", "Çantasında bütün yılın pazartesileri vardı!", "She had a whole year of Mondays in her bag!", s9, (.5, .55, 1.0, 1.12), "kagit kagit@.3 kagit@.6 pop@.9", alt=.16),
    S("salon_gece", "Ertesi pazar, koltukta uyuyakaldı.", "But next Sunday, she fell asleep on the couch.", s10, (.52, .55, 1.1, 1.22), "parla*.4@1.2", alt=0.15),
    S("sokak", "O hafta bütün dünya iki tane pazar yaşadı!", "And that week, the whole world got two Sundays!", s11, (.5, .58, 1.1, 1.0), "tezahurat alkis*.7 pop@.5", alt=.19, son=True, ek=1.1),
]
