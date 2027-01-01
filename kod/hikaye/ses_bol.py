"""Uzun seslendirme dosyasını (ör. Google Vids dışa aktarımı) replik replik böler ve motorun önbelleğine koyar.
python3 ses_bol.py metin <ses_adı> <klasör>             -> okutulacak metinler: bölüm başına anlatıcı, yan karakterler ses grubuna göre (<2.400 karakter)
python3 ses_bol.py bol <ses_adı> <metin.txt> <ses.mp4>   -> böler, her repliği konuşma tanımayla eşleştirir, önbelleğe yazar
Önbellek adı sesler.yol() ile aynı; sesler.py içindeki DIS = "<ses_adı>" ise motor bu dosyaları kullanır."""
import os, sys, subprocess, importlib
import numpy as np
B = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [B, B + "/bolum"]
import sesler as S
SIRA = "kolay misket sira dolmus pazartesi asansor kablo bulut pazarlik kargo sepet misafir poset hali karne".split()
GRUP = {"kadin": ["anne", "ogretmen"], "yasli_kadin": ["teyze"], "kiz": ["kiz"], "yasli_erkek": ["dede", "eski", "sofor"], "erkek": ["komsu", "baba", "pazarci", "astronot"], "genc_erkek": ["kurye", "kalabalik"], "mumya": ["mumya"]}
def replikler():
    for e in SIRA:
        for s in importlib.import_module(e).SAHNELER:
            for w, t in ([("komur", s.tr)] if isinstance(s.tr, str) else s.tr or []): yield e, w, t
def metin(kl):
    os.makedirs(kl, exist_ok=True); R = list(replikler()); P = {}
    for e, w, t in R: P.setdefault(e if w == "komur" else "yan_" + next(g for g, k in GRUP.items() if w in k), []).append(t)
    for ad, L in P.items():
        L = list(dict.fromkeys(L)); open(f"{kl}/{ad}.txt", "w", encoding="utf-8").write("\n\n".join(L)); print(ad, len(L), sum(map(len, L)))
def parcalar(x, sr=S.SR, esik=.012, bos=.16):
    n = int(.01 * sr); e = np.sqrt(np.convolve(x[:len(x) // n * n] ** 2, np.ones(n * 3) / (n * 3), "same")[::n]); a = e > esik * max(1e-6, np.percentile(e, 99)) / .15; L = []; i = 0
    while i < len(a):
        if a[i]:
            j = i; son = i
            while j < len(a) and j - son < bos * 100:
                if a[j]: son = j
                j += 1
            L.append((i * n, (son + 1) * n)); i = j
        else: i += 1
    return L
def bol(ses_adi, mt, dosya):
    L = [l for l in open(mt, encoding="utf-8").read().split("\n\n") if l.strip()]
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", dosya, "-ac", "1", "-ar", str(S.SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); P = parcalar(x); print(len(L), "replik", len(P), "parça"); i = 0; kl = os.path.join(S.C, ses_adi); os.makedirs(kl, exist_ok=True); kotu = []
    for t in L:
        en = (-1, i + 1, None, "")
        for j in range(i + 1, min(len(P), i + 9) + 1):
            y = x[max(0, P[i][0] - 900):min(len(x), P[j - 1][1] + 2600)]; h = S.dinle(y); b = S.benzer(t, h)
            if b > en[0] + .005: en = (b, j, y, h)
            elif len(S.sade(h)) > len(S.sade(t)) * 1.35: break
        b, i, y, h = en; import hashlib; np.save(os.path.join(kl, hashlib.md5(t.encode()).hexdigest() + ".npy"), S.kirp(y) if 0 else y)
        print(f"{b:.3f} {t} -> {h}"); b < .9 and kotu.append(t)
    print("KONTROL:", kotu, "kalan parça", len(P) - i)
if __name__ == "__main__": metin(sys.argv[3]) if sys.argv[1] == "metin" else bol(*sys.argv[2:5])
