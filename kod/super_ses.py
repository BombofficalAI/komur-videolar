"""Türkçe anlatıcı (30 Ara 2026): Supertonic 3, sherpa-onnx ile bulutta çalışır, internet gerekmez.
Lisans: kod MIT, model OpenRAIL-M (ticari kullanım serbest; sesin yapay olduğu AÇIKLAMADA yazılır).
Kurulum: pip install sherpa-onnx ; model: github.com/k2-fsa/sherpa-onnx tts-models sherpa-onnx-supertonic-3-tts-int8-2026-05-11
sid 5-9 erkek hazır sesler (kimsenin klonu değil). KOMUR_SID ile değişir."""
import os
import numpy as np
D = os.environ.get("SUPER_DIR", "/home/claude/dl_tts/super/sherpa-onnx-supertonic-3-tts-int8-2026-05-11") + "/"
SID = int(os.environ.get("KOMUR_SID", 5)); HIZ = float(os.environ.get("KOMUR_HIZ", 1.28)); _t = None

def _yukle():
    global _t
    if _t is None:
        import sherpa_onnx as s
        m = s.OfflineTtsSupertonicModelConfig(duration_predictor=D + "duration_predictor.int8.onnx", text_encoder=D + "text_encoder.int8.onnx",
            vector_estimator=D + "vector_estimator.int8.onnx", vocoder=D + "vocoder.int8.onnx", tts_json=D + "tts.json",
            unicode_indexer=D + "unicode_indexer.bin", voice_style=D + "voice.bin")
        _t = s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=m, num_threads=int(os.environ.get("TH", 4)), provider="cpu")))
    return _t

def speak(text, sid=None, hiz=None, adim=24):
    import sherpa_onnx as s
    g = s.GenerationConfig(); g.sid = SID if sid is None else sid; g.num_steps = adim; g.speed = HIZ if hiz is None else hiz; g.extra["lang"] = "tr"
    r = _yukle().generate(text, g); return np.array(r.samples, np.float32), r.sample_rate
