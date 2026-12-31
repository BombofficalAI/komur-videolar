import esya as E
def korkuluk(g):
    c = g.c; Y = g.P(0, -.35, .95)[1]; [E.cizgi(c, [(x, Y), (x, 2000)], 16, (.2, .22, .28), False) for x in range(-20, 1130, 95)]; E.kutu(c, -40, Y - 22, 1160, 44, 14, (.26, .28, .35), 6); return Y
