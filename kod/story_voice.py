"""Hikâye serisi için karakter sesleri. TR: Piper (fettah / fahrettin), EN: Kokoro.
Her karakterin ses tonu, hızı ve perdesi burada. Önbellek: cache/story/<hash>.npy"""
import hashlib, os, subprocess, wave, io
import numpy as np

SR = 44100
ROOT = os.path.dirname(os.path.abspath(__file__))
PIPER_DIR = "/home/claude/dl_tts/piper"
KOKORO_DIR = "/home/claude/dl_tts/kokoro"
CACHE = os.path.join(ROOT, "cache", "story")

# Kömür'ün TR sesi kullanıcı seçimine göre değişebilir: KOMUR_TR = "fettah" | "fahrettin"
KOMUR_TR = os.environ.get("KOMUR_TR", "fahrettin")
OTHER_TR = "fahrettin" if KOMUR_TR == "fettah" else "fettah"

def cast(lang):
    if lang == "tr":
        return {
            "komur": dict(model=KOMUR_TR, speed=1.0, pitch=1.0),
            "demli": dict(model=OTHER_TR, speed=0.92, pitch=0.9),     # yaşlı, bilge çaydanlık
            "tiki":  dict(model=KOMUR_TR, speed=1.18, pitch=1.22),    # hiperaktif kumanda
            "bekir": dict(model=OTHER_TR, speed=0.95, pitch=0.8),     # tok sesli buzdolabı
            "zirr":  dict(model=OTHER_TR, speed=1.15, pitch=1.3),     # telaşlı çalar saat
            "lutfi": dict(model=KOMUR_TR, speed=0.95, pitch=1.1),     # yumuşak lamba
            "mahmut": dict(model=OTHER_TR, speed=1.05, pitch=1.12),   # modem
            "spiker": dict(model=OTHER_TR, speed=1.05, pitch=1.0),
            "ayakkabi": dict(model=KOMUR_TR, speed=1.1, pitch=1.35),
            "cay": dict(model=OTHER_TR, speed=1.12, pitch=1.2),
            "telefon": dict(model=OTHER_TR, speed=1.08, pitch=1.15),
            "emre": dict(model=OTHER_TR, speed=1.0, pitch=1.05),
            "zombi": dict(model=OTHER_TR, speed=0.72, pitch=0.78),
            # Zombi Salgını (film) karakterleri
            "anlatici": dict(model=KOMUR_TR, speed=0.88, pitch=1.0),
            "nermin": dict(model=OTHER_TR, speed=0.95, pitch=1.32, formant="shifted"),
            "deniz": dict(model=OTHER_TR, speed=1.06, pitch=1.38, formant="shifted"),
            "anne": dict(model=OTHER_TR, speed=0.96, pitch=1.3, formant="shifted"),
            "hikmet": dict(model=OTHER_TR, speed=0.9, pitch=0.86),
            "radyo": dict(model=OTHER_TR, speed=1.02, pitch=0.97),
            "adam": dict(model=OTHER_TR, speed=1.05, pitch=0.93),
        }
    EN_K = float(os.environ.get("EN_K", "1.14"))   # Shorts: 1.14 (3 dk altı); Zombi filmi (yatay): 1.0
    base = {
        "komur": dict(voice="am_michael", speed=1.0, pitch=1.0),
        "demli": dict(voice="bm_george", speed=0.95, pitch=0.95),
        "tiki":  dict(voice="am_puck", speed=1.15, pitch=1.08),
        "bekir": dict(voice="am_onyx", speed=0.95, pitch=0.9),
        "zirr":  dict(voice="bm_fable", speed=1.12, pitch=1.15),
        "lutfi": dict(voice="am_echo", speed=0.98, pitch=1.0),
        "mahmut": dict(voice="am_fenrir", speed=1.05, pitch=1.05),
        "spiker": dict(voice="bm_lewis", speed=1.05, pitch=1.0),
        "ayakkabi": dict(voice="am_puck", speed=1.1, pitch=1.3),
        "cay": dict(voice="am_puck", speed=1.1, pitch=1.15),
        "telefon": dict(voice="af_bella", speed=1.05, pitch=1.0),
        "emre": dict(voice="am_liam", speed=1.0, pitch=1.0),
        "zombi": dict(voice="am_onyx", speed=0.75, pitch=0.8),
        "anlatici": dict(voice="am_michael", speed=0.86, pitch=1.0),
        "nermin": dict(voice="af_sarah", speed=0.92, pitch=0.97),
        "deniz": dict(voice="af_nicole", speed=1.0, pitch=1.0),
        "anne": dict(voice="af_heart", speed=0.92, pitch=1.0),
        "hikmet": dict(voice="bm_george", speed=0.88, pitch=0.92),
        "radyo": dict(voice="bm_lewis", speed=1.0, pitch=1.0),
        "adam": dict(voice="am_adam", speed=1.0, pitch=1.0),
    }
    for v in base.values():
        v["speed"] = round(v["speed"] * EN_K, 3)
    return base

_piper, _kokoro = {}, None

def _post(a, sr, pitch, formant="preserved"):
    """Yumuşak, doğal zincir: hafif sıcaklık + kompresör. Perde sadece eşyalar için."""
    af = []
    if abs(pitch - 1.0) > 0.01:
        af.append(f"rubberband=pitch={pitch:.3f}:formant={formant}")
    af += ["highpass=f=70", "equalizer=f=220:t=q:w=1:g=2", "equalizer=f=3200:t=q:w=1.5:g=-1.5",
           "deesser=i=0.4", "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120"]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", ",".join(af),
                          "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"], input=np.asarray(a, np.float32).tobytes(),
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    pk = np.abs(x).max() or 1
    return (x / pk * 0.6).astype(np.float32)

def speak(text, who, lang):
    c = dict(cast(lang)[who])
    if lang == "tr" and who in ("komur", "anlatici") and os.environ.get("ESKI_SES") != "1":     # 30 Ara: kullanıcı "Almancı gibi konuşmasın ses" dedi
        import super_ses
        c = dict(model="super", sid=super_ses.SID, speed=super_ses.HIZ, pitch=1.0)
    key = hashlib.md5(repr((text, lang, sorted(c.items()))).encode()).hexdigest()
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, key + ".npy")
    if os.path.exists(p):
        return np.load(p)
    global _kokoro
    if c.get("model") == "super":
        a, sr = super_ses.speak(text)
    elif lang == "tr":
        from piper import PiperVoice
        from piper.config import SynthesisConfig
        m = c["model"]
        if m not in _piper:
            _piper[m] = PiperVoice.load(os.path.join(PIPER_DIR, f"tr_TR-{m}-medium.onnx"))
        buf = io.BytesIO()
        with wave.open(buf, "wb") as w:
            _piper[m].synthesize_wav(text, w, syn_config=SynthesisConfig(length_scale=1.0 / c["speed"], noise_scale=0.6, noise_w_scale=0.7))
        buf.seek(0)
        with wave.open(buf) as w:
            sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    else:
        if _kokoro is None:
            from kokoro_onnx import Kokoro
            _kokoro = Kokoro(os.path.join(KOKORO_DIR, "kokoro-v1.0.onnx"), os.path.join(KOKORO_DIR, "voices-v1.0.bin"))
        a, sr = _kokoro.create(text, voice=c["voice"], speed=c["speed"], lang="en-gb" if c["voice"].startswith("b") else "en-us")
    x = _post(a, sr, c["pitch"], c.get("formant", "preserved"))
    np.save(p, x)
    return x
