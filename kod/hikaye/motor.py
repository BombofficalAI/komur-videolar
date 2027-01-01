"""Hikâye motoru: 3D mekân plakası + 2D karakter + kelime kelime altyazı -> 1080x1920 Short.
Bölüm dosyası (bolum/<id>.py): MUZIK, SAHNELER = [S(...), ...]. Kullanım: python3 motor.py <id> <tr|en> cikti.mp4 | python3 motor.py <id> <tr|en> --kare /tmp/k.jpg"""
import os, sys, json, math, random, subprocess, importlib
import numpy as np, cairo
from PIL import Image
BURA = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, BURA); sys.path.insert(0, os.path.join(BURA, "bolum"))
import kisi as KS, esya as E, efekt
W, H, FPS, SR = 1080, 1920, 30, 44100
PLAKA = os.environ.get("PLAKA", "/home/claude/plaka"); MZ = os.path.join(os.path.dirname(BURA), "music")
SIN, COS, PI = math.sin, math.cos, math.pi
yum = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0, min(1, u)))
geri = lambda u: (lambda v: 1 + 2.70158 * (v - 1) ** 3 + 1.70158 * (v - 1) ** 2)(max(0, min(1, u)))     # hafif taşan geliş
def ara(t, a, b): return max(0., min(1., (t - a) / (b - a)))

GECE = (.05, .07, .22, .30)
TON = {"yatak_gece": GECE, "bosdaire": (.05, .08, .25, .38), "cati_gece": (.04, .06, .25, .30), "cati_gok": (.04, .06, .25, .30), "koridor_gece": (.03, .03, .10, .42), "salon_gece": (.15, .08, .05, .22),
       "sokak_gece": (.05, .06, .22, .28), "park": (.03, .06, .15, .30), "park_yildiz": (.05, .07, .22, .22), "yeralti": (.5, .15, 0, .28), "misafir": (.25, .08, .05, .20), "sokak_aksam": (.5, .2, .15, .22),
       "copluk": (.4, .22, .15, .16), "poset1": (.4, .6, .9, .14), "poset2": (.8, .35, .1, .18), "poset3": (.35, .22, .1, .28), "dolap": (.12, .07, .04, .22), "orman": (.5, .25, .1, .16), "osmanli": (.6, .4, .15, .10), "kutup": (.5, .55, .8, .12), "asansor": (.3, .3, .2, .08)}

class S:
    def __init__(s, yer, tr, en, ciz, cam=(.5, .55, 1.0, 1.08), fx="", ek=0., alt=.25, sars=0, bas=0., son=False, konus=True, ton=0, gec="", mn=1.5, dgm=1520):
        s.dgm = dgm
        s.yer, s.tr, s.en, s.ciz, s.fx, s.ek, s.alt, s.sars, s.bas, s.son, s.ton, s.gec, s.mn = yer, tr, en, ciz, fx, ek, alt, sars, bas, son, ton, gec, mn
        s.cam = cam if isinstance(cam, list) else [(0, *cam)]

_pl = {}
def plaka(ad):
    if ad not in _pl:
        if ad.startswith("#"):
            a = [int(ad[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(ad[i:i + 2], 16) for i in (9, 11, 13)] if len(ad) > 8 else a
            g = np.linspace(0, 1, H)[:, None, None]; im = Image.fromarray(np.broadcast_to((np.array(a) * (1 - g) + np.array(b) * g), (H, W, 3)).astype(np.uint8)); M = None
        else: im = Image.open(f"{PLAKA}/{ad}.jpg").convert("RGB"); M = np.array(json.load(open(f"{PLAKA}/{ad}.json")))
        w, h = im.size; a = np.zeros((h, w, 4), np.uint8); r = np.asarray(im); a[..., 0], a[..., 1], a[..., 2], a[..., 3] = r[..., 2], r[..., 1], r[..., 0], 255
        _pl[ad] = (cairo.ImageSurface.create_for_data(a, cairo.FORMAT_RGB24, w, h), a, M)
    return _pl[ad]

class G:
    """Sahne yardımcısı: c (cairo), t (sn), p (0..1), T (süre), d ('tr'|'en')."""
    def __init__(g, c, t, T, d, sh, konusan): g.c, g.t, g.T, g.p, g.d, g.sh, g.kn = c, t, T, t / T, d, sh, konusan; g.M = plaka(sh.yer)[2]
    def L(g, a, b): return a if g.d == "tr" else b
    def P(g, x, y=0, z=0):
        if g.M is None: return (.5 + x / 2.3) * W, (.86 - z / 4.08 - 0 * y) * H
        v = g.M @ np.array([x, y, z, 1.]); return (v[0] / v[3] + 1) / 2 * W, (1 - v[1] / v[3]) / 2 * H
    def m(g, x=0, y=0): a, b = g.P(x, y, 0), g.P(x, y, 1.5); return math.hypot(a[0] - b[0], a[1] - b[1]) / 1.5      # metre -> piksel
    def grup(g, f, ton=None):
        c = g.c; k = ton or g.sh.ton or TON.get(g.sh.yer)
        if not k: return f()
        c.push_group(); r = f(); c.set_operator(cairo.OPERATOR_ATOP); c.identity_matrix(); c.set_source_rgba(*k); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint(); return r
    def golge(g, X, Y, r, a=.33):
        c = g.c; c.save(); c.translate(X, Y); c.scale(r, r * .2); rg = cairo.RadialGradient(0, 0, 0, 0, 0, 1); rg.add_color_stop_rgba(0, 0, 0, 0, a * 1.4); rg.add_color_stop_rgba(.6, 0, 0, 0, a * .8); rg.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(rg); c.arc(0, 0, 1, 0, 2 * PI); c.fill(); c.restore()
    def k(g, x=0, y=0, z=0, poz="dur", yuz="normal", tip="komur", boy=1.42, px=None, golge=True, **kw):
        """Karakter. px=(X, Y, boy_px) verilirse dünya yerine doğrudan ekran."""
        if px: X, Y, h = px
        else:
            X, Y0 = g.P(x, y, 0); s = g.m(x, y); h = boy * s; Y = Y0 - z * s
            if golge: g.golge(X, Y0, h * .2 / (1 + z), .33 / (1 + z))
        kw.setdefault("konus", g.kn == tip and tip != "komur")
        return KS.kisi(g.c, X, Y, h, g.t, poz, yuz, tip, **kw)
    def kal(g, yer, poz="dur", yuz="mutlu", tohum=1, **kw):
        """Kalabalık: yer = [(x, y), ...] arkadan öne çizilir. poz/yuz tek ya da liste."""
        tp = [k for k in KS.TIP if k not in ("komur", "astronot", "esnaf", "eski", "bakkal75", "kurye", "mumya", "babaay", "dedeay")]; r = random.Random(tohum); r.shuffle(tp); po = [poz] if isinstance(poz, str) else poz; yu = [yuz] if isinstance(yuz, str) else yuz
        for i, (x, y) in sorted(enumerate(yer), key=lambda q: -q[1][1]): g.k(x, y, tip=tp[i % len(tp)], poz=po[i % len(po)], yuz=yu[i % len(yu)], faz=i * .37, **kw)
    def el(g, x, y, s, rot=0, ten=(.88, .68, .52), kol=(.3, .32, .4), avuc=False, uz=9):
        """Ekrana kenardan giren el (kol ucu x, y; rot yönünde uzar)."""
        with E.yer(g.c, x, y, rot) as c:
            E.yuvar(c, -s * uz, -s * .62, s * (uz - .6), s * 1.24, s * .3); E.dol(c, kol, s * .09); E.yuvar(c, -s * .75, -s * .5, s * 1.3, s, s * .42); E.dol(c, ten, s * .08)
            if avuc: [(E.yuvar(c, s * .3, (-.5 + i * .27) * s, s * .95, s * .24, s * .12), E.dol(c, ten, s * .06)) for i in range(4)]; E.yuvar(c, -s * .25, -s * .92, s * .3, s * .6, s * .14); E.dol(c, ten, s * .06)
            else: [(E.yuvar(c, s * .1, (-.5 + i * .25) * s, s * .5, s * .25, s * .12), E.dol(c, ten, s * .06)) for i in range(4)]
    def par(g, n, f, tohum=1):
        r = random.Random(tohum)
        for i in range(n): f(i, r)
    def yazi(g, x, y, s, t, col=(1, 1, 1), kal=True, ort=True, ol=0, rot=0, w=None): E.yazi(g.c, x, y, s, t, col, kal, ort, ol, rot, w)
    def isik(g, x, y, r, col=(1, .9, .6), a=.6):
        c = g.c; rg = cairo.RadialGradient(x, y, 0, x, y, r); rg.add_color_stop_rgba(0, *col, a); rg.add_color_stop_rgba(1, *col, 0); c.set_source(rg); c.set_operator(cairo.OPERATOR_ADD); c.arc(x, y, r, 0, 2 * PI); c.fill(); c.set_operator(cairo.OPERATOR_OVER)
    def karart(g, a, col=(0, 0, 0)): g.c.save(); g.c.identity_matrix(); g.c.set_source_rgba(*col, a); g.c.paint(); g.c.restore()

def kur(ep, d):
    """Sesleri üretir, zaman çizelgesini kurar."""
    import sesler
    mod = importlib.import_module(ep); t = 0; cz = []; kel = []; sesl = []
    for sh in mod.SAHNELER:
        if isinstance(sh.yer, tuple): sh.yer = sh.yer[d == "en"]
        s = sh.tr if d == "tr" else sh.en; s = s if isinstance(s, list) else [("komur", s)] if s else []
        u = sh.bas; ko = []
        for who, m in s:
            x = sesler.ses(m.replace("|", ""), who, d); D = len(x) / SR; sesl.append((t + u, x)); ws = m.replace("|", "").split(); ag = [len(w.strip('.,?!"')) + 1.8 + (2.2 if w[-1] in ".?!" else 1.0 if w[-1] in ",:" else 0) for w in ws]; ag[-1] -= 1.6; q = 0
            for w, a in zip(ws, ag): kel.append((t + u + q / sum(ag) * D, t + u + (q + a) / sum(ag) * D, w, who, sh)); q += a
            ko.append((u, u + D, who)); u += D + .10
        T = max(sh.mn, u + .04 + sh.ek); cz.append((t, T, sh, ko)); t += T
    return mod, cz, kel, sesl, t

def obek(kel):
    """Kelimeleri ekranda birlikte duran 1-3 kelimelik öbeklere böler."""
    o = []; b = []
    for k in kel:
        if b and (k[4] is not b[-1][4] or k[3] != b[-1][3] or len(b) >= 3 or sum(len(x[2]) + 1 for x in b) + len(k[2]) > 15 or b[-1][2][-1] in ".?!,:"): o.append(b); b = []
        b.append(k)
    if b: o.append(b)
    return o

RENK = {"komur": (1, .86, .1)}
def altyazi(c, ob, t):
    for i, b in enumerate(ob):
        son = ob[i + 1][0][0] if i + 1 < len(ob) and ob[i + 1][0][4] is b[0][4] else b[-1][1] + .12
        if b[0][0] - .02 <= t < son:
            y = b[0][4].alt * H; c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); fs = 104; c.set_font_size(fs)
            tx = [k[2] if k[3] == "komur" else k[2] for k in b]; ws = [c.text_extents(w).x_advance for w in tx]; bo = fs * .27; tw = sum(ws) + bo * (len(ws) - 1)
            z = min(1, 960 / tw) * (.86 + .14 * geri((t - b[0][0] + .02) / .13)); c.save(); c.translate(W / 2, y); c.scale(z, z); x = -tw / 2
            for k, w, wx in zip(b, tx, ws):
                ak = k[0] <= t; c.move_to(x, 0); c.text_path(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(0, 0, 0, .95); c.set_line_width(24); c.stroke_preserve()
                c.set_source_rgb(*((RENK.get(k[3], (.45, .92, 1)) if t < k[1] + .02 else (1, 1, 1)) if ak else (1, 1, 1))); c.fill(); x += wx + bo
            c.restore(); return

def kare(surf, cz, ob, t, d, toplam):
    c = cairo.Context(surf); i = max(k for k, q in enumerate(cz) if q[0] <= t + 1e-6); t0, T, sh, ko = cz[i]; u = t - t0
    kn = next((w for a, b, w in ko if a <= u <= b), None); kb = [q for q in sh.cam if q[0] <= u / T + 1e-6][-1]; j = sh.cam.index(kb); so = sh.cam[j + 1][0] if j + 1 < len(sh.cam) else 1
    v = ara(u / T, kb[0], so); ub = u - kb[0] * T; fx, fy, z0, z1 = kb[1:5]; z = (z0 + (z1 - z0) * v) * (1 + .045 * math.exp(-ub * 9)); z = max(1.0, z)
    if len(kb) > 6: fx, fy = fx + (kb[5] - fx) * yum(v), fy + (kb[6] - fy) * yum(v)
    X = fx * W + SIN(t * 1.1) * 5 * z; Y = fy * H + COS(t * .9) * 5 * z; sar = sh.sars(u) if callable(sh.sars) else sh.sars
    if sar: X += SIN(t * 61) * sar; Y += COS(t * 53) * sar
    X = min(max(X, W / 2 / z), W - W / 2 / z); Y = min(max(Y, H / 2 / z), H - H / 2 / z)
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-X, -Y)
    s, _, _ = plaka(sh.yer); c.save(); c.scale(W / s.get_width(), H / s.get_height()); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint(); c.restore()
    g = G(c, u, T, d, sh, kn); sh.ciz(g); c.identity_matrix()
    # hafif vinyet + kesme parlaması
    rg = cairo.RadialGradient(W / 2, H * .52, H * .36, W / 2, H * .52, H * .66); rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0, 0, 0, .34); c.set_source(rg); c.paint()
    if sh.gec == "beyaz" and u < .25: c.set_source_rgba(1, 1, 1, .8 * (1 - u / .25)); c.paint()
    altyazi(c, ob, t)
    if sh.son: son(c, u - ko[-1][1] + .5, d, sh.dgm)

def son(c, u, d, y=1520):
    if u < 0: return
    z = geri(u / .3); c.save(); c.translate(W / 2, y); c.scale(z, z); E.yuvar(c, -215, -56, 430, 112, 56); c.set_source_rgb(.9, .1, .12); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(6); c.stroke(); E.yazi(c, 0, 19, 54, "ABONE OL" if d == "tr" else "SUBSCRIBE", (1, 1, 1)); c.restore()

def ses_yaz(mod, cz, sesl, sure, yol):
    N = int((sure + .3) * SR); vo = np.zeros(N, np.float32); fx = np.zeros(N, np.float32)
    def add(b, x, t, g=1.):
        i = int(t * SR)
        if 0 <= i < N: x = x[:N - i]; b[i:i + len(x)] += x * g
    for t, x in sesl: add(vo, x, t)
    for i, (t, T, sh, ko) in enumerate(cz):
        if i: add(fx, efekt.F("whoosh"), max(0, t - .09), .20)
        for q in sh.cam[1:]: add(fx, efekt.F("tik"), t + q[0] * T, .25)
        for f in sh.fx.split():
            a = f.split("@"); n, gn = (a[0].split("*") + ["1"])[:2]; add(fx, efekt.F(n), t + (float(a[1]) if len(a) > 1 else 0.02), .5 * float(gn))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", f"{MZ}/{mod.MUZIK}.mp3", "-t", str(sure + .3), "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"], capture_output=True, check=True).stdout
    mu = np.frombuffer(raw, np.float32)[:N].copy(); mu = np.pad(mu, (0, N - len(mu))); mu /= (np.sqrt((mu ** 2).mean()) + 1e-6); ev = np.abs(vo); k = int(.18 * SR); ev = np.convolve(ev, np.ones(k) / k, "same"); mu *= (.05 - .026 * np.clip(ev / .05, 0, 1))
    n = int(.5 * SR); mu[-n:] *= np.linspace(1, 0, n); m = vo * 1.15 + fx * .8 + mu * getattr(mod, "MZ_SES", 1.); m = np.tanh(m * 1.15) / 1.05
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.2:LRA=9", "-ar", "44100", yol], input=m.astype(np.float32).tobytes(), check=True)

def main():
    ep, d, out = sys.argv[1:4]; mod, cz, kel, sesl, sure = kur(ep, d); ob = obek(kel); surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    if out == "--kare":
        ks = []; n = len(cz)
        for t, T, sh, ko in cz:
            for q in ([.12, .8] if T > 1.9 or len(sh.cam) > 1 else [.6]): ks.append(t + q * T)
        w, h = 216, 384; cols = 12; im = Image.new("RGB", (w * cols, h * math.ceil(len(ks) / cols)))
        for i, t in enumerate(ks):
            kare(surf, cz, ob, t, d, sure); a = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[..., 2::-1]; im.paste(Image.fromarray(a).resize((w, h)), ((i % cols) * w, (i // cols) * h))
        im.save(sys.argv[4], quality=88); print(ep, d, f"{sure:.1f} sn, {n} sahne"); return
    if out == "--an":
        kare(surf, cz, ob, float(sys.argv[5]), d, sure); surf.write_to_png(sys.argv[4]); return
    wv = out + ".wav"; ses_yaz(mod, cz, sesl, sure, wv)
    mx = int(min(2300, 9.0e6 * 8 / (sure + .3) / 1000 - 175))      # yükleme aracı dosya başına 10 MB alıyor
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wv, "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-maxrate", f"{mx}k", "-bufsize", f"{mx}k", "-threads", "2", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(int(sure * FPS)): kare(surf, cz, ob, f / FPS, d, sure); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait(); os.remove(wv); print(ep, d, f"{sure:.1f} sn", os.path.getsize(out) // 1000, "KB")
if __name__ == "__main__": main()
