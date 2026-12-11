#!/usr/bin/env python3
"""Karakter sesi: TR = zerre-tts (Apache-2.0), EN = Kokoro-82M (Apache-2.0).
İkisine de aynı 'sevimli + hafif cızırtılı' efekt zinciri uygulanır."""
import os, subprocess, tempfile
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
KOKORO_DIR = "/home/claude/dl_tts/kokoro"
OUT_SR = 44100
_tr = _en = None

# perde ~3 yarım ton yukarı, harmonik 'cızırtı', parlaklık ve sıkıştırma
FX = ("rubberband=pitch=1.19:formant=shifted,"
      "highpass=f=95,aexciter=amount=1.6:drive=7:freq=2800:blend=0,"
      "equalizer=f=3200:t=q:w=1.2:g=3,equalizer=f=250:t=q:w=1:g=-2,"
      "acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=3")

def _fx(a, sr):
    with tempfile.TemporaryDirectory() as d:
        i, o = os.path.join(d, "i.f32"), os.path.join(d, "o.f32")
        a.astype(np.float32).tofile(i)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", i,
                        "-af", FX + f",aresample={OUT_SR}", "-f", "f32le", "-ar", str(OUT_SR), "-ac", "1", o], check=True)
        b = np.fromfile(o, np.float32)
    pk = np.abs(b).max()
    return b / pk * 0.92 if pk > 0 else b

def speak(text, lang, cfg):
    global _tr, _en
    if lang == "tr":
        if _tr is None:
            from tts import TTS
            _tr = TTS()
        a = _tr.speak(text, voice=cfg.get("tr_voice", 0), speed=cfg.get("tr_speed", 1.2))
        sr = 24000
    else:
        if _en is None:
            from kokoro_onnx import Kokoro
            _en = Kokoro(os.path.join(KOKORO_DIR, "kokoro-v1.0.onnx"), os.path.join(KOKORO_DIR, "voices-v1.0.bin"))
        a, sr = _en.create(text, voice=cfg.get("en_voice", "am_puck"), speed=cfg.get("en_speed", 1.08), lang="en-us")
    if cfg.get(f"{lang}_fx", cfg.get("fx", True)):
        return _fx(np.asarray(a, np.float32), sr)
    n = int(len(a) * OUT_SR / sr)
    return np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a).astype(np.float32)
