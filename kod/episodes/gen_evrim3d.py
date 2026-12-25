#!/usr/bin/env python3
"""3D deneme (25 Ara 2026, kullanıcı: "1 3d et bakalım tutacak mı"): evrim_tr/en.json'un aynısı, dünya ve Kömür 3D.
Önce kareler: cd kod/film3d && python3 evrim3d.py evrim3d_plan.json kareler/evrim3d   (~1 saat, Cycles CPU)
Sonra: python3 render_hero.py episodes/evrim3d_tr.json ../v/evrim3d_tr.mp4 (EN aynı). Kareler repoya konmaz (.gitignore)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
for lang in ("tr", "en"):
    e = json.load(open(os.path.join(D, f"evrim_{lang}.json"), encoding="utf-8"))
    e["id"] = f"evrim3d_{lang}"; e["bg3d"] = "film3d/kareler/evrim3d"; e["bg3d_fps"] = 12
    json.dump(e, open(os.path.join(D, f"evrim3d_{lang}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yazıldı", e["id"])
