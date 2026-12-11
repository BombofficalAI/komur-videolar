import sys, os, time, json, subprocess, runpy
sys.argv_saved = list(sys.argv)
lang = sys.argv[1]; eps = [int(x) for x in sys.argv[2].split(",")]
ROOT = "/home/claude/kanal"; OUT = "/home/claude/komur-videolar/v/zombi_film"; os.makedirs(OUT, exist_ok=True)
sys.argv = ["x"]; sys.path.insert(0, ROOT)
import render_film as F
for n in eps:
    out = f"{OUT}/zf{n:02d}_{lang}.mp4"
    if os.path.exists(out): continue
    need = {s["p"] for s in F.load_ep(n)["shots"] if "p" in s}
    while True:
        meta = json.load(open(f"{ROOT}/film3d/plates/spots.json"))
        miss = [p for p in need if p not in meta]
        if not miss: break
        time.sleep(30)
    F.META.clear(); F.META.update(meta); F._PL.clear(); F._HL.clear()
    t = time.time()
    r = subprocess.run(["python3", f"{ROOT}/render_film.py", str(n), lang, out + ".part.mp4"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode == 0:
        os.rename(out + ".part.mp4", out)
        print("DONE", n, lang, round(time.time() - t), flush=True)
    else:
        print("FAIL", n, lang, r.stderr[-800:], flush=True)
