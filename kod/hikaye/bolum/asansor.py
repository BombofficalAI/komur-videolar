from motor import *
MUZIK = "komiku_tension"
def kat(g, t, col=(1, .35, .15)): E.pano(g.c, 540, 640, 300, 170, [t], (.05, .05, .07), col, 22, 120)
def iki(g, p1="dur", y1="normal", p2="dur", y2="normal", b1=(0, 0), b2=(0, 0), **k): g.k(-.42, 0, poz=p1, yuz=y1, bak=b1, **k); g.k(.45, .05, tip="komsu", poz=p2, yuz=y2, bak=b2)
def s1(g): kat(g, "0"); iki(g, "dur", "supheli", "kavus", "yorgun", (SIN(g.t * 2.2), .5), (-SIN(g.t * 2.2), .5))
def s2(g): n = [0, -1, -2, -3][min(3, int(max(0, g.t - 1.2) / .55))]; kat(g, str(n).replace("-", "−")); iki(g, "bas" if g.t > 2 else "dur", "korku" if g.t > 1.2 else "supheli", "kollar" if g.t > 1.6 else "dur", "saskin" if g.t > 1.2 else "yorgun", (0, 1), (0, 1))
def s3(g): kat(g, "−3"); iki(g, "goster", "korku", "omuz", "korku", (.3, 1), (0, 1)); g.isik(540, 640, 400, (1, .2, .1), .25 + .15 * SIN(g.t * 9))
def s4(g): kat(g, "−3" if g.t < 1.1 else "−2", (1, .35, .15) if g.t < 1.1 else (.4, 1, .5)); iki(g, "kavus" if g.t < 1.1 else "kollar", "supheli" if g.t < 1.1 else "saskin", "dur", "yorgun" if g.t < 1.1 else "saskin", (.7, .3), (-.5, .4)); g.t < 1.1 and E.balon(g.c, 380, 830, 0, 0, (0, 0)) if 0 else None
def s5(g): n = -2 + int(yum((g.t - .5) / .9) * 4); kat(g, str(n).replace("-", "−"), (.4, 1, .5)); iki(g, "zipla" if g.t > .9 else "dur", "guler", "goster", "guler", ayna=False)
def s6(g): n = 2 + int((g.t / g.T) ** 1.3 * 37); kat(g, str(n), (.4, 1, .5)); iki(g, ["goster", "omuz", "yukari"][int(g.t * 2.2) % 3], "guler", ["yukari", "goster", "omuz"][int(g.t * 2.2) % 3], "guler", konus=1)
def kabin(g, x, y, h, p1, y1, p2, y2, don=0, no="40", alev=False):
    c = g.c; w = h * .74
    with E.yer(c, x, y, don):
        E.cizgi(c, [(0, -h * .5), (0, -2400)], 14, (.2, .2, .24)); E.kutu(c, -w / 2, -h / 2, w, h, 20, (.55, .57, .62), 12); E.kutu(c, -w * .43, -h * .4, w * .86, h * .86, 8, (.82, .78, .66), 8); E.kutu(c, -w * .16, -h * .485, w * .32, h * .07, 6, (.05, .05, .07), 3); E.yazi(c, 0, -h * .432, h * .055, no, (1, .5, .2))
        g.k(px=(-w * .2, h * .44, h * .6), poz=p1, yuz=y1); g.k(px=(w * .21, h * .44, h * .6), tip="komsu", poz=p2, yuz=y2); E.cizgi(c, [(-w * .43, h * .46), (w * .43, h * .46)], 14, (.4, .42, .46))
def s7(g):
    y = 1180 - 420 * geri(g.t / 1.2) + 14 * SIN(g.t * 3); kabin(g, 540, y + 90, 660, "kollar", "guler", "kollar", "guler", SIN(g.t * 2) * .05)
    for i in range(12): r = random.Random(i); v = g.t * r.uniform(300, 600); E.kutu(g.c, 540 + (r.random() - .5) * 900 * min(1, g.t * 2 + .3), 1300 + v * g.t * .8 - 300 * g.t + r.uniform(0, 200), 60, 34, 4, (.7, .35, .25), 4)
def s8(g): kabin(g, 540, 1000 + 10 * SIN(g.t * 2), 820, "dur", "supheli", "dusun", "yorgun", SIN(g.t * 1.4) * .02)
def s9(g):
    c = g.c; v = g.t * 1500; r = random.Random(5)
    for i in range(26):
        y = 2300 - ((v + i * 300) % 7800); x = r.choice([90, 190, 900, 990]) + r.uniform(-40, 40); k = i % 4
        if -300 < y < 2200: (E.kemik(c, x, y, 190, i) if k == 0 else E.dino(c, x if x < 500 else x, y + 100, 330, g.t, x > 500, [(.35, .6, .35), (.6, .45, .3), (.4, .5, .7)][i % 3]) if k == 2 and g.t > g.T * .55 else E.elp(c, x, y, 70, 50, (.45, .25, .16) if g.t > g.T * .3 else (.85, .68, .4), 8, i))
    [E.cizgi(c, [(q, (i * 311 - v * 2) % 2200 - 200), (q, (i * 311 - v * 2) % 2200)], 7, (1, .9, .8, .5)) for i, q in enumerate((60, 260, 330, 760, 840, 1020, 180, 930))]
    kabin(g, 540 + SIN(g.t * 17) * 12, 1000, 700, "dus", "korku", "dus", "korku", SIN(g.t * 9) * .1, "−99")
def s10(g): kabin(g, 540 + SIN(g.t * 5) * 6, 860 + g.t * 22, 640, "bas", "korku", "dus", "korku", SIN(g.t * 3) * .04, "−∞"); g.isik(540, 1900, 900, (1, .4, .05), .35 + .1 * SIN(g.t * 6))
def s11(g): kat(g, "−∞"); iki(g, "goster", "korku", "kavus", "korku", (0, -.1), (0, -.1)); g.isik(540, 1900, 1100, (1, .35, .05), .5 + .12 * SIN(g.t * 6))
SAHNELER = [
    S("asansor", "Asansörde komşumla baş başa kaldım. Kimse konuşmadı.", "I got stuck in an elevator with my neighbor. Nobody said a word.", s1, [(0, .5, .55, 1.0, 1.05), (.55, .5, .48, 1.3, 1.36)], "ding*.5 kalp*.6@1.2", alt=.165),
    S("asansor", "Sessizlik o kadar ağırdı ki, asansör battı!", "The silence got so heavy, the elevator started sinking!", s2, (.5, .5, 1.1, 1.2), "gicir@.9 asagi@1.2", alt=.165, sars=lambda u: 7 if u > 1.2 else 0),
    S("asansor", "Eksi üç. Bizim binada eksi üç yok!", "Minus three. Our building doesn't have a minus three!", s3, (.5, .48, 1.25, 1.38), "bum alarm*.35@.5", alt=.165),
    S("asansor", "Havalar da soğudu, dedim. Bir kat çıktık!", "Cold out today, I said. We went up a floor!", s4, [(0, .4, .5, 1.25, 1.3), (.5, .5, .5, 1.12, 1.18)], "ding@1.1 yukari*.7@1.1", alt=.165),
    S("asansor", [("komsu", "Bu kış sert geçecek!"), ("komur", "Dört kat birden!")], [("komsu", "Gonna be a rough winter!"), ("komur", "Four floors at once!")], s5, (.5, .52, 1.15, 1.25), "yukari@.5 ding@1.3", alt=.165),
    S("asansor", "Trafik! Maç! Domatesin fiyatı!", "Traffic! The game! The price of eggs!", s6, (.5, .5, 1.05, 1.4), "yukari ding@.7 ding@1.3 yukari@1.1", alt=.165, sars=4),
    S("gok_gun", "Kırkıncı katta çatıyı deldik.", "At floor forty, we went through the roof.", s7, (.5, .55, 1.0, 1.1), "bum yukari@.1 ruzgar*.5@.6", alt=.165, sars=lambda u: 22 * math.exp(-u * 5)),
    S("gok_gun", "Sonra laf bitti.", "Then we ran out of small talk.", s8, (.5, .5, 1.05, 1.35), "ruzgar*.6", alt=.165, ek=.35),
    S("yeralti", "Kumu geçtik, kayayı geçtik, dinozorları geçtik!", "We fell past the sand, past the rock, past the dinosaurs!", s9, (.5, .5, 1.0, 1.05), "asagi asagi*.8@1.0 gurul", sars=9),
    S("yeralti", "Altımız lav. Aklımda tek bir soru kaldı.", "Lava below us. And I had one question left.", s10, (.5, .55, 1.0, 1.1), "gurul*.7 kalp@.8"),
    S("asansor", "Sen olsan ne sorardın?", "What would you ask?", s11, (.5, .5, 1.2, 1.08), "kalp", alt=.165, son=True, ek=1.3),
]
