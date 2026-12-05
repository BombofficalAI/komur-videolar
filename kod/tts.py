#!/usr/bin/env python3
"""zerre-tts (Apache-2.0) Türkçe seslendirme — tarayıcı demosundaki fonemleştiricinin Python portu."""
import json, os, re
import numpy as np
import onnxruntime as ort

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tts")
SR = 24000
VOWEL = set("aeiouyøœɯ")
BACK = set("aıou")
BASE = dict(a="a", b="b", c="dʒ", ç="tʃ", d="d", e="e", f="f", g="g", h="h", ı="ɯ", i="i", j="ʒ", k="k", l="l",
            m="m", n="n", o="o", ö="œ", p="p", r="ɾ", s="s", ş="ʃ", t="t", u="u", ü="y", v="v", y="j", z="z")
NUM = {0: "sıfır", 1: "bir", 2: "iki", 3: "üç", 4: "dört", 5: "beş", 6: "altı", 7: "yedi", 8: "sekiz", 9: "dokuz"}
TENS = {1: "on", 2: "yirmi", 3: "otuz", 4: "kırk", 5: "elli", 6: "altmış", 7: "yetmiş", 8: "seksen", 9: "doksan"}

def say_int(n):
    if n == 0:
        return "sıfır"
    out = []
    for val, name in ((10**9, "milyar"), (10**6, "milyon"), (1000, "bin")):
        if n >= val:
            q, n = divmod(n, val)
            out.append(name if (q == 1 and val == 1000) else say_int(q) + " " + name)
    if n >= 100:
        q, n = divmod(n, 100)
        out.append("yüz" if q == 1 else NUM[q] + " yüz")
    if n >= 10:
        q, n = divmod(n, 10)
        out.append(TENS[q])
    if n:
        out.append(NUM[n])
    return " ".join(out)

def normalize(text):
    def dec(m):
        a, b = m.group(1).replace(".", ""), m.group(2)
        return say_int(int(a)) + " virgül " + say_int(int(b))
    text = re.sub(r"(\d[\d.]*),(\d+)", dec, text)
    text = re.sub(r"\d[\d.]*", lambda m: say_int(int(m.group(0).replace(".", ""))), text)
    return text

def tr_lower(s):
    return s.replace("I", "ı").replace("İ", "i").lower()

class TTS:
    def __init__(self):
        lex = json.load(open(os.path.join(D, "lexicon-tr.json"), encoding="utf-8"))
        self.words = lex["words"]
        self.symbols = lex["symbols"]
        self.idx = {s: i for i, s in enumerate(self.symbols)}
        self.sess = ort.InferenceSession(os.path.join(D, "model.onnx"), providers=["CPUExecutionProvider"])

    def fallback(self, w):
        ph, st = [], []
        for i, ch in enumerate(w):
            if ch == "ğ":
                if ph and i > 0 and w[i - 1] in "aeıioöuü":
                    ph[-1] += "ː"
                continue
            if ch not in BASE:
                continue
            nxt = w[i + 1] if i + 1 < len(w) else ""
            front = nxt in "eiöü" and nxt != ""
            p = BASE[ch]
            if ch == "k" and front: p = "c"
            if ch == "g" and front: p = "ɟ"
            if ch == "l" and i > 0 and w[i - 1] in BACK: p = "ɫ"
            ph.append(p); st.append(0)
        for i in range(len(ph) - 1, -1, -1):
            if ph[i].replace("ː", "") in VOWEL:
                st[i] = 1
                break
        return ph, st

    def phonemize(self, text):
        ids, stress = [], []
        def push(sym, lv=0):
            if sym in self.idx:
                ids.append(self.idx[sym]); stress.append(lv)
        push("<bos>")
        last_word = False
        for tok in re.findall(r"[^\W\d_]+|[.,!?;:—…]", text):
            if re.match(r"^[^\W\d_]+$", tok):
                if last_word:
                    push("<sp>")
                key = tr_lower(tok)
                e = self.words.get(key)
                if e:
                    ph = [p for p in e[0].split(" ") if p]
                    lv = [int(c) for c in e[1]]
                else:
                    ph, lv = self.fallback(key)
                for p, l in zip(ph, lv):
                    push(p, l)
                last_word = True
            else:
                push(tok)
                last_word = False
        push("<eos>")
        return ids, stress

    def speak(self, text, voice=0, speed=1.0, pitch_shift=0.0, pitch_range=1.0):
        text = normalize(text)
        sents = [s for s in re.split(r"(?<=[.!?…])\s+", re.sub(r"\s+", " ", text).strip()) if s]
        chunks = []
        for s in sents:
            ids, st = self.phonemize(s)
            if len(ids) < 3:
                continue
            out = self.sess.run(None, {
                "tokens": np.array([ids], np.int64), "stress": np.array([st], np.int64),
                "voice": np.array([voice], np.int64), "speed": np.array([speed], np.float32),
                "pitch_shift": np.array([pitch_shift], np.float32), "pitch_range": np.array([pitch_range], np.float32)})
            a = np.asarray(out[0], np.float32).reshape(-1)
            chunks.append(a)
            chunks.append(np.zeros(int(0.12 * SR), np.float32))
        a = np.concatenate(chunks) if chunks else np.zeros(1, np.float32)
        pk = np.abs(a).max()
        return a / pk * 0.95 if pk > 0 else a

if __name__ == "__main__":
    import sys, wave
    t = TTS()
    for v in (0, 1):
        a = t.speak(sys.argv[1] if len(sys.argv) > 1 else "Bugün garip bir şey oldu. Her saniye bir santim uzuyorum! 1 yıl sonra 315 kilometre olacağım.", voice=v)
        with wave.open(f"/home/claude/kanal/test_voice{v}.wav", "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((a * 32767).astype(np.int16).tobytes())
        print(v, len(a) / SR)
