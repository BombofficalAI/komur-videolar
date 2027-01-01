"""Hikâye videolarının sesleri. TR: Supertonic 3 (Ses 2 = sid 5 Kömür), EN: Kokoro (am_michael Kömür).
TR satırları konuşma tanımayla dinlenir, metinle uyuşmayan yeniden üretilir. Önbellek: kod/cache/h/"""
import os, sys, re, hashlib, difflib
import numpy as np
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, K)
import super_ses as S, story_voice as V
SR = 44100; C = os.path.join(K, "cache", "h"); os.makedirs(C, exist_ok=True)
ASRD = "/home/claude/dl_tts/asr/sherpa-onnx-whisper-turbo/turbo-"
TR = {"komur": (5, 1.2, 1), "anne": (1, 1.15, 1), "teyze": (3, 1.12, 1), "kiz": (0, 1.25, 1), "ogretmen": (2, 1.2, 1), "komsu": (6, 1.2, 1), "baba": (7, 1.2, 1), "adam": (8, 1.2, 1),
      "sofor": (9, 1.2, 1), "dede": (7, 1.05, .93), "patron": (6, 1.15, .93), "kurye": (8, 1.3, 1.04), "pazarci": (9, 1.25, 1), "esnaf": (6, 1.12, .96), "takim": (7, 1.2, 1), "eski": (9, 1.08, .92), "evren": (6, .98, .8), "kalabalik": (8, 1.2, 1), "mumya": (9, 1.1, .9), "astronot": (8, 1.2, 1)}
EN = {"komur": ("am_michael", 1.2, 1), "anne": ("af_heart", 1.12, 1), "teyze": ("bf_emma", 1.05, .97), "kiz": ("af_bella", 1.12, 1), "ogretmen": ("af_sarah", 1.12, 1), "komsu": ("am_onyx", 1.12, 1), "baba": ("am_fenrir", 1.12, 1), "adam": ("am_adam", 1.12, 1),
      "sofor": ("am_puck", 1.12, 1), "dede": ("bm_george", 1.05, .97), "patron": ("bm_lewis", 1.1, 1), "kurye": ("am_liam", 1.15, 1), "pazarci": ("am_puck", 1.15, 1), "esnaf": ("bm_george", 1.05, 1), "takim": ("bm_lewis", 1.12, 1), "eski": ("am_onyx", 1.0, .93), "evren": ("am_onyx", .95, .8), "kalabalik": ("am_adam", 1.12, 1), "mumya": ("am_onyx", 1.08, .95), "astronot": ("am_adam", 1.12, 1)}
DIS = os.environ.get("KOMUR_SES", "")      # dışarıda seslendirilen TR sesin adı (ses_bol.py); boşsa Supertonic
DHIZ = float(os.environ.get("KOMUR_HIZ", 1))
_rec = None
def dinle(x):
    global _rec
    import sherpa_onnx as s, subprocess
    if _rec is None: _rec = s.OfflineRecognizer.from_whisper(encoder=ASRD + "encoder.int8.onnx", decoder=ASRD + "decoder.int8.onnx", tokens=ASRD + "tokens.txt", language="tr", num_threads=int(os.environ.get("TH", 4)))
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-f", "f32le", "-ar", "16000", "-"], input=x.tobytes(), capture_output=True).stdout, np.float32)
    st = _rec.create_stream(); y = np.concatenate([np.zeros(3200, np.float32), y, np.zeros(16000 * 2, np.float32)]); st.accept_waveform(16000, y); _rec.decode_stream(st); return st.result.text
_B = ",bir,iki,üç,dört,beş,altı,yedi,sekiz,dokuz".split(","); _O = ",on,yirmi,otuz,kırk,elli,altmış,yetmiş,seksen,doksan".split(",")
def oku(n):
    if n == 0: return "sıfır"
    o = ""
    if n >= 1000: o += ("" if n // 1000 == 1 else oku(n // 1000)) + "bin"; n %= 1000
    if n >= 100: o += ("" if n // 100 == 1 else _B[n // 100]) + "yüz"; n %= 100
    return o + _O[n // 10] + _B[n % 10]
def sade(t):
    t = re.sub(r"(\d+)\.(?=\s*\w)", lambda m: oku(int(m[1])) + "inci", t) if 0 else t; t = re.sub(r"\d+", lambda m: oku(int(m[0])), t)
    t = t.replace("İ", "i").replace("I", "ı").lower(); return re.sub(r"[^a-zçğıöşü0-9 ]", "", t.replace("â", "a").replace("î", "i").replace("û", "u"))
def benzer(a, b): return difflib.SequenceMatcher(None, sade(a).replace(" ", ""), sade(b).replace(" ", "")).ratio()
def kirp(x):
    e = np.abs(x); i = np.where(e > .012)[0]
    if len(i) == 0: return x
    return x[max(0, i[0] - 500):min(len(x), i[-1] + 2200)]
def yol(t, who, lang):
    c = (TR if lang == "tr" else EN)[who]; return os.path.join(C, hashlib.md5(repr((t, who if lang == "en" else c, c, lang, 1)).encode()).hexdigest() + ".npy"), c
def ses(t, who, lang, log=True):
    if lang == "tr" and DIS:
        q = os.path.join(C, DIS, hashlib.md5(t.encode()).hexdigest() + ".npy")
        if not os.path.exists(q): raise SystemExit(f"{DIS} sesinde eksik replik: {who}: {t}")
        x = np.load(q)
        if DHIZ != 1:
            import subprocess; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={DHIZ}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stdout, np.float32)
        x = kirp(x); return x * (.1 / (np.sqrt((x ** 2).mean()) + 1e-6)) if len(x) else x
    p, c = yol(t, who, lang)
    if os.path.exists(p): return np.load(p)
    if lang == "tr":
        en = (-1, None, "")
        n = len(sade(t).split()); m = t if n > 4 else t.rstrip() + ".."; tek = lambda q: (sade(q).split() or [""])[-1]
        for k in range(9):
            a, sr = S.speak(m, c[0], adim=18, hiz=c[1] * (.86 if n <= 4 else .93 if n <= 6 else 1) * (1 if k < 4 else .94)); x = kirp(V._post(a, sr, c[2])); h = dinle(x); b = benzer(t, h); b -= .1 * (difflib.SequenceMatcher(None, tek(t), tek(h)).ratio() < .82)
            if b > en[0]: en = (b, x, h)
            if b >= .965: break
        b, x, h = en
        with open("/tmp/ses_log.txt", "a") as f: f.write(f"{b:.3f} | {who} | {t} | {h}\n")
        if log: print(f"{b:.3f} {t} -> {h}", flush=True)
    else:
        if V._kokoro is None:
            from kokoro_onnx import Kokoro
            V._kokoro = Kokoro(os.path.join(V.KOKORO_DIR, "kokoro-v1.0.onnx"), os.path.join(V.KOKORO_DIR, "voices-v1.0.bin"))
        a, sr = V._kokoro.create(t, voice=c[0], speed=c[1], lang="en-gb" if c[0][0] == "b" else "en-us"); x = kirp(V._post(a, sr, c[2]))
    np.save(p, x); return x
