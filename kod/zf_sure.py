"""Zombi filmi bölüm sürelerini (seslendirme dahil) hesaplar. Kullanım: EN_K=1.0 python3 zf_sure.py tr,en 1-17"""
import sys, os
sys.argv, args = sys.argv[:1], sys.argv[1:]
import render_film as F
langs = args[0].split(",") if args else ["tr", "en"]
a, b = (args[1].split("-") if len(args) > 1 else ("1", "17"))
for n in range(int(a), int(b) + 1):
    for lang in langs:
        ep, segs, t, vo = F.build1(n, lang, 1.0)
        print(f"SURE {n} {lang} {t:.1f} vo={vo:.1f} shots={len(segs)}", flush=True)
