"""Kısa ses efektleri, tamamı sentez (telif yok)."""
import numpy as np, functools
SR = 44100
def n(d, s=1): return np.random.default_rng(s).uniform(-1, 1, int(d * SR)).astype(np.float32)
def z(d): return np.arange(int(d * SR)) / SR
def lp(x, f):
    a = np.exp(-2 * np.pi * f / SR); import scipy.signal as g; return g.lfilter([1 - a], [1, -a], x)
def hp(x, f): return x - lp(x, f)
def bp(x, a, b):
    import scipy.signal as g; return g.sosfilt(g.butter(2, [a, b], "band", fs=SR, output="sos"), x)
def sn(f, d, k=0): t = z(d); return np.sin(2 * np.pi * f * t) * np.exp(-t * k)
def sw(a, b, d, k=0): t = z(d); f = a * (b / a) ** (t / d); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * k)
def kat(*p): return np.concatenate(p)
def bos(d): return np.zeros(int(d * SR))
def top(*p):
    m = max(len(x) for x in p); return sum(np.pad(x, (0, m - len(x))) for x in p)
@functools.lru_cache(None)
def F(ad):
    x = _f(ad); x = np.asarray(x, np.float32); x = x / (np.abs(x).max() + 1e-6) * .8; k = min(200, len(x) // 4); x[-k:] *= np.linspace(1, 0, k); return x.astype(np.float32)
def _f(a):
    if a == "whoosh": t = z(.34); return bp(n(.34), 500, 3500) * np.sin(np.pi * t / .34) ** 2
    if a == "tik": return hp(n(.02), 2000) * np.exp(-z(.02) * 200)
    if a == "pop": return sw(300, 900, .09, 18)
    if a == "ding": return top(sn(1320, .9, 6), .5 * sn(2640, .9, 8), .3 * sn(3960, .6, 12))
    if a == "misket":   # sekerek yuvarlanan misket
        o = np.zeros(int(1.6 * SR)); t = 0; d = .26
        while t < 1.2 and d > .02:
            v = top(sn(2100, .05, 90), .6 * sn(3400, .04, 120), .5 * sn(420, .06, 60)); i = int(t * SR); o[i:i + len(v)] += v * (d / .26) ** .6; t += d; d *= .74
        r = bp(n(1.6, 3), 600, 2600) * (.12 * np.clip(z(1.6) - .6, 0, 1)); return o + r * (np.sin(2 * np.pi * 14 * z(1.6)) * .4 + .6)
    if a == "kapi": return kat(*[top(lp(n(.13, i), 500) * np.exp(-z(.13) * 40) * 3, sn(140, .13, 35)) for i in range(3)])
    if a == "tak": return top(lp(n(.1), 900) * np.exp(-z(.1) * 60) * 2, sn(220, .1, 50))
    if a == "tiktik": return kat(_f("tak"), bos(.08), _f("tak"))
    if a == "gicir": t = z(.9); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(90 + 60 * np.sin(t * 5)) / SR)), 500, 2500) * np.sin(np.pi * t / .9)
    if a == "zil": return top(kat(sn(988, .45, 5), bos(.6)), kat(bos(.4), sn(784, .9, 4)))
    if a == "bum": return top(sw(120, 35, .8, 5), lp(n(.8), 300) * np.exp(-z(.8) * 6) * 2)
    if a == "dram": return top(*[sn(f, 1.6, 2) * .5 for f in (98, 104, 147, 196)], lp(n(1.6), 200) * np.exp(-z(1.6) * 4) * 2)
    if a == "gurul": return lp(n(2.0, 6), 110) * np.sin(np.pi * z(2.0) / 2.0) * 4
    if a == "simsek": return top(n(.5, 2) * np.exp(-z(.5) * 14), lp(n(2.0, 6), 160) * np.exp(-z(2.0) * 2) * 6)
    if a == "yagmur": return bp(n(2.2, 4), 1500, 8000) * np.sin(np.pi * z(2.2) / 2.2) ** .5
    if a == "su": return bp(n(1.3, 5), 300, 1800) * np.sin(np.pi * z(1.3) / 1.3)
    if a == "ruzgar": t = z(2.0); return bp(n(2.0, 7), 250, 900) * np.sin(np.pi * t / 2) * (.7 + .3 * np.sin(t * 9))
    if a == "yirt": t = z(.42); return hp(n(.42, 8), 1500) * (.4 + .6 * (np.sin(2 * np.pi * 38 * t) > 0)) * np.linspace(.4, 1, len(t))
    if a == "kagit": return bp(n(.22, 9), 1800, 7000) * np.exp(-z(.22) * 14)
    if a == "para": return top(sn(2500, .5, 9), .8 * sn(3300, .5, 11), kat(bos(.08), sn(2900, .4, 10)))
    if a == "kasa": return kat(_f("tak") * .5, _f("para"))
    if a == "alkis": t = z(1.8); return bp(n(1.8, 10), 700, 4000) * (.5 + .5 * n(1.8, 11) ** 2) * np.sin(np.pi * t / 1.8) ** .6
    if a == "tezahurat": t = z(1.8); return top(bp(n(1.8, 12), 350, 1400) * np.sin(np.pi * t / 1.8) ** .7, .15 * sum(np.sin(2 * np.pi * f * t + 3 * np.sin(t * 6 + f)) for f in (330, 415, 494, 560)) * np.sin(np.pi * t / 1.8))
    if a == "korna": return top(*[np.sign(sn(f, .5)) * .3 for f in (392, 494)]) * np.minimum(1, z(.5) * 40)
    if a == "kornalar": return kat(_f("korna"), bos(.08), _f("korna")[:9000] * .8, bos(.05), _f("korna")[:12000])
    if a == "parla": return top(*[kat(bos(i * .06), sn(f, .8, 6)) for i, f in enumerate((1047, 1319, 1568, 2093, 2637))])
    if a == "yukari": return top(sw(220, 880, .7, 1), .4 * sw(440, 1760, .7, 1)) * np.sin(np.pi * z(.7) / .7)
    if a == "asagi": return top(sw(900, 160, 1.0, .5), .4 * sw(1800, 320, 1.0, .5)) * np.sin(np.pi * z(1.0) / 1.0) ** .5
    if a == "elek": t = z(.6); return np.sign(np.sin(2 * np.pi * 100 * t)) * n(.6, 14) * (n(.6, 15) > .2) * np.exp(-t * 3)
    if a == "fis": return top(_f("tak"), kat(bos(.05), sn(60, .7, 2) + .3 * sn(180, .7, 2)))
    if a == "roket": t = z(2.2); return lp(n(2.2, 16), 700) * np.minimum(1, t * 3) * 3
    if a == "kum": return hp(n(1.2, 17), 2500) * np.sin(np.pi * z(1.2) / 1.2)
    if a == "silk": return kat(*[lp(n(.16, i), 700) * np.sin(np.pi * z(.16) / .16) * 3 for i in range(3)])
    if a == "supurge": t = z(1.8); return top(bp(n(1.8, 18), 400, 3000), .25 * np.sign(np.sin(2 * np.pi * 118 * t))) * np.minimum(1, np.minimum(t * 4, (1.8 - t) * 4))
    if a == "kurek": return top(hp(n(.25, 19), 1200) * np.exp(-z(.25) * 14), kat(bos(.2), sn(900, .5, 10) + .6 * sn(1430, .5, 12)))
    if a == "catla": return kat(*[hp(n(.05, i), 1500) * np.exp(-z(.05) * 90) for i in range(4)])
    if a == "klik": return kat(hp(n(.02), 1500), bos(.09), hp(n(.02, 2), 2500) * .8)
    if a == "hapsu": t = z(.5); return bp(n(.5, 20), 800, 5000) * np.exp(-((t - .12) * 14) ** 2) + .4 * sw(700, 300, .5, 9)
    if a == "kanat": return _f("whoosh")
    if a == "alarm": return kat(*[np.sign(sn(f, .16)) * .4 for f in (880, 660, 880, 660, 880)])
    if a == "kalp": return kat(sn(55, .18, 14), bos(.12), sn(48, .22, 12), bos(.35), sn(55, .18, 14), bos(.12), sn(48, .22, 12))
    if a == "yaylan": t = z(.5); return np.sin(2 * np.pi * np.cumsum(260 + 160 * np.sin(t * 40) * np.exp(-t * 5)) / SR) * np.exp(-t * 6)
    if a == "telsiz": return kat(_f("klik"), bp(n(.3, 21), 900, 2600) * .4, _f("klik"))
    raise KeyError(a)
