from motor import *
from bolum_ortak import golge_kisi
MUZIK = "holizna_tension_in_the_air"
def corap(c, x, y, s, rot=0, a=(.9, .2, .25), b=(1, 1, 1)):
    with E.yer(c, x, y, rot):
        P = lambda: (c.new_path(), c.move_to(-s * .22, -s * .6), c.line_to(s * .22, -s * .6), c.line_to(s * .2, s * .1), c.curve_to(s * .3, s * .2, s * .6, s * .2, s * .62, s * .42), c.curve_to(s * .6, s * .62, s * .2, s * .6, -s * .05, s * .56), c.curve_to(-s * .25, s * .5, -s * .22, s * .2, -s * .22, -s * .6), c.close_path())
        P(); c.set_source_rgb(*E.KOYU); c.set_line_width(s * .1); c.stroke_preserve(); c.set_source_rgb(*a); c.fill(); c.save(); P(); c.clip(); [E.cizgi(c, [(-s, -s * .48 + i * s * .2), (s, -s * .48 + i * s * .2)], s * .075, b, False) for i in range(6)]; c.restore()
def top(c, x, y, r): E.dai(c, x, y, r, (.9, .2, .2), 7); E.elp(c, x, y, r * .35, r * .96, (1, 1, 1), 4); E.dai(c, x - r * .35, y - r * .35, r * .14, (1, 1, 1, .8), 0)
def dis(c, x, y, s): E.yol(c, [(x - s * .5, y - s * .4), (x - s * .2, y - s * .5), (x, y - s * .4), (x + s * .2, y - s * .5), (x + s * .5, y - s * .4), (x + s * .36, y + s * .5), (x + s * .14, y + s * .5), (x, y + s * .1), (x - s * .14, y + s * .5), (x - s * .36, y + s * .5)], (1, 1, .97), 6)
def kumanda(c, x, y, s, rot=0):
    with E.yer(c, x, y, rot): E.kutu(c, -s * .18, -s * .5, s * .36, s, s * .08, (.14, .14, .17), 6); E.dai(c, 0, -s * .36, s * .06, (.9, .15, .15), 0); [E.dai(c, (i % 3 - 1) * s * .1, -s * .18 + (i // 3) * s * .13, s * .035, (.75, .75, .8), 0) for i in range(12)]
def tezgah(g, Y=1330, ust=False):
    c = g.c
    if ust: [E.cizgi(c, [(x, 700), (x, Y)], 22, (.45, .3, .2)) for x in (190, 990)]; [E.yol(c, [(150 + i * 110, 640), (260 + i * 110, 640), (260 + i * 110, 790), (205 + i * 110, 830), (150 + i * 110, 790)], [(.45, .2, .5), (.96, .93, .86)][i % 2], 6) for i in range(8)]
    E.kutu(c, 120, Y, 940, 60, 8, (.55, .36, .22), 8); E.kutu(c, 150, Y + 60, 880, 330, 6, (.45, .2, .5), 8)
def mal(g, Y=1330): c = g.c; corap(c, 300, Y - 92, 130, .05); top(c, 520, Y - 74, 72); E.anahtar(c, 720, Y - 50, 170, .3); dis(c, 900, Y - 48, 80)
def etiket(g, x, y, t, z=1): E.rozet(g.c, x, y, 46, t, (.15, .17, .22), z)
def s1(g): g.k(px=(650, 1560, 900), tip="pazarci", poz="omuz", yuz="guler", bak=(-.4, 0)); tezgah(g); mal(g); g.t > g.T * .5 and g.isik(300, 1240, 230, (1, .9, .4), .6); g.k(px=(160, 1880, 800), poz="dur" if g.t < g.T * .5 else "kollar", yuz="saskin", bak=(.7, .2))
def s2(g):
    c = g.c; n = min(2, int(g.p * 3)); u = (g.p * 3) % 1; z = geri(u / .25); g.isik(540, 1000, 700, (1, .85, .4), .5); top(c, 540, 1000, 230 * z) if n == 0 else E.anahtar(c, 540, 1000, 560 * z, -.3) if n == 1 else dis(c, 540, 1000, 380 * z)
    etiket(g, 760, 1290, g.L(["İLK TOPUM", "ESKİ ANAHTARIM", "SÜT DİŞİM"], ["MY FIRST BALL", "MY OLD KEY", "MY BABY TOOTH"])[n], geri((u - .15) / .2) if u > .15 else .01)
def s3(g): k = g.kn == "pazarci"; g.k(px=(690, 1560, 900), tip="pazarci", poz="yukari" if k and g.t < 1 else "omuz", yuz="guler" if k else "supheli", bak=(-.4, 0)); tezgah(g); mal(g); g.k(px=(200, 1880, 820), poz="omuz" if k else "goster", yuz="kizgin", bak=(.7, .3))
def s4(g): X = g.P(.45, 1.2); g.k(.1 + g.t * .12, 1.9, tip="pazarci", poz="yuru", yuz="normal"); x, y = g.P(.1 + g.t * .12, 1.9, 1.1); E.torba(g.c, x - 60, y + 30, 130, (.6, .48, .33)); g.grup(lambda: g.k(-.6 + g.t * .1, -.1, poz="yuru", yuz="supheli", bak=(.8, .2)))
def delik(g, X, Y, r=230): E.elp(g.c, X, Y, r, r * .26, (.03, .02, .04), 8)
def s5(g):
    X, Y = g.P(.25, .5); delik(g, X, Y); u = min(1, g.t / 1.1); c = g.c; c.save(); c.rectangle(0, 0, 1080, Y + 6); c.clip(); golge_kisi(g, lambda: g.k(px=(X, Y + 30 + 520 * u, 480), tip="pazarci", poz="yukari"), .9, (.05, .04, .08)) if u < 1 else 0; c.restore(); g.grup(lambda: g.k(-.6, -.15, poz="dur" if g.t < 1.2 else "kollar", yuz="saskin", bak=(.8, -.2)))
def tunel(g, n=26):
    c = g.c; r = random.Random(11); R = [(.9, .2, .25), (.2, .45, .85), (.95, .7, .2), (.3, .65, .4), (.55, .35, .7), (.9, .5, .6)]
    for i in range(n): a = i / n * 2 * PI + .1; d = r.uniform(.86, 1.12); x, y = 540 + COS(a) * 560 * d, 960 + SIN(a) * 860 * d; corap(c, x, y, r.uniform(80, 135), r.uniform(-1, 1), R[i % 6], (1, 1, 1))
def s6(g): g.isik(540, 900, 620, (1, .8, .45), .35); tunel(g, 34); g.grup(lambda: g.k(-.05, .2, poz="yuru" if g.t < 1 else "kollar", yuz="saskin", bak=(SIN(g.t * 3), .4)), (.5, .25, .05, .2))
def s7(g):
    tunel(g, 20); c = g.c; c.new_path(); c.move_to(440, 0); c.line_to(640, 0); c.line_to(860, 1700); c.line_to(240, 1700); c.close_path(); c.set_source_rgba(1, .93, .7, .35); c.fill(); g.isik(540, 120, 520, (1, .93, .7), .8); g.k(0, .2, poz="tirman" if g.t > .9 else "yukari", yuz="saskin", bak=(0, 1))
def s8(g):
    X, Y = g.P(.1, .9, .62); u = geri(g.t / .5); c = g.c; c.save(); c.rectangle(0, 0, 1080, Y); c.clip(); g.k(px=(X, Y + 560 - 260 * u, 760), poz="bas" if g.t > 1 else "kollar", yuz="saskin", bak=(SIN(g.t * 4), 0)); c.restore()
    E.kutu(c, X - 250, Y - 16, 230, 70, 30, (.9, .6, .2), 8) or 0; E.kutu(c, X + 20, Y - 16, 230, 70, 30, (.8, .25, .2), 8); g.k(.72, .1, tip="anne", poz="kollar", yuz="saskin", bak=(-.8, 0))
def s9(g):
    X, Y = g.P(.3, .9, .62); c = g.c; u = geri(g.t / .4); c.save(); c.rectangle(0, 0, 1080, Y); c.clip(); g.k(px=(X, Y + 620 - 300 * u, 860), tip="pazarci", poz="yukari" if g.t > 1.2 else "omuz", yuz="guler", bak=(-.5, 0)); c.restore(); E.kutu(c, X - 270, Y - 16, 250, 70, 30, (.9, .6, .2), 8); E.kutu(c, X + 20, Y - 16, 250, 70, 30, (.8, .25, .2), 8); g.k(-.6, -.15, poz="omuz", yuz="saskin", bak=(.8, .1))
def s10(g): a = g.k(.42, .1, tip="pazarci", poz="uzat", yuz="guler", ayna=True, bak=(.5, 0)); b = g.k(-.42, 0, poz="uzat", yuz="supheli" if g.t < .8 else "mutlu", bak=(.6, 0)); corap(g.c, 540, 760, 170, .1 * SIN(g.t * 4)); etiket(g, 540, 930, g.L("HAFTADA 1", "1 A WEEK"), geri((g.t - .5) / .25) if g.t > .5 else .01)
def s11(g): a = g.k(.45, .1, tip="pazarci", poz="goster", yuz="guler", ayna=True, bak=(.5, 0)); kumanda(g.c, a["sag"][0] - 20, a["sag"][1] - 60, 200, -.2); g.isik(a["sag"][0] - 20, a["sag"][1] - 60, 300, (1, .9, .5), .5); g.k(-.42, 0, poz="kollar", yuz="guler", bak=(.6, 0))
SAHNELER = [
    S("pazar", "Pazarda bir tezgâh gördüm. Kaybolan çorabımı satıyordu!", "I found a stall at the market. It was selling my lost sock!", s1, [(0, .5, .6, 1.0, 1.06), (.5, .32, .66, 1.5, 1.7)], "pop dram*.8@1.7", alt=.2),
    S("#6b4a7a-#2a1c3a", "Yanında ilk topum, eski anahtarım, hatta süt dişim!", "And my first ball, my old key, even my baby tooth!", s2, [(0, .5, .53, 1.0, 1.05), (.333, .5, .53, 1.0, 1.05), (.667, .5, .53, 1.0, 1.1)], "pop pop@1.1 pop@2.2", alt=.2),
    S("pazar", [("pazarci", "Kırk lira!"), ("komur", "Onlar zaten benim!"), ("pazarci", "Otuz olsun?")], [("pazarci", "Four bucks!"), ("komur", "But that's mine!"), ("pazarci", "Okay, three!")], s3, [(0, .6, .5, 1.2, 1.25), (.35, .3, .62, 1.3, 1.35), (.72, .62, .5, 1.35, 1.4)], "kasa*.6", alt=.2),
    S("sokak_gece", "Akşam gizlice peşine düştüm.", "That night, I followed him.", s4, (.5, .6, 1.05, 1.2), "tiktik*.5 tiktik*.5@.7"),
    S("sokak_gece", "Bir sokakta, yerdeki delikten aşağı indi.", "He climbed down a hole in the street.", s5, (.5, .65, 1.1, 1.3), "asagi*.6@.3 kalp@1.3"),
    S("yeralti", "Tünelin duvarları çorap doluydu. Hep tek tek!", "The tunnel was lined with socks. Not one matching pair!", s6, (.5, .5, 1.3, 1.0), "gicir*.6 ruzgar*.5"),
    S("yeralti", "Yukarıdan bir ışık sızıyordu. Ve annemin sesi!", "Light was coming from above. And so was my mom's voice!", s7, (.5, .42, 1.0, 1.25), "parla*.5 kalp@1.2"),
    S("salon", "Başımı çıkardım. Bizim koltuğun içindeydim!", "I popped out. I was inside our own couch!", s8, (.55, .52, 1.3, 1.15), "pop bum*.6@.9"),
    S("salon", [("pazarci", "Koltuğun arasına düşen bizimdir!")], [("pazarci", "What falls in the couch is ours!")], s9, (.6, .5, 1.2, 1.35), "pop tak*.5@.9"),
    S("salon", "Sıkı bir pazarlık yaptık. Haftada bir çorap!", "So we haggled. One sock a week!", s10, (.5, .55, 1.15, 1.05), "kasa@.5", alt=.2),
    S("salon", "Karşılığında, kaybolan kumandayı hep o buluyor!", "And whenever we lose the remote, he brings it back!", s11, (.52, .54, 1.2, 1.05), "parla*.7 alkis*.5@1.0", son=True, ek=1.2),
]
