import sys, os, time, json, subprocess, re
lang = sys.argv[1]; eps = [int(x) for x in sys.argv[2].split(",")]
ROOT = "/home/claude/kanal"
sys.argv = ["x"]; sys.path.insert(0, ROOT)
import render_film as F
def outp(n): return (f"/home/claude/komur-videolar/v/zombi_film/zf{n:02d}_{lang}.mp4" if n < 100 else f"/home/claude/komur-videolar/v/ya3d/ya{n}_{lang}.mp4")
def needs(n):
    ep = F.load_ep(n); pl, ch = set(), set()
    for s in ep["shots"]:
        if "p" not in s: continue
        pl.add(s["p"])
        for tok in s.get("cast", "").split():
            nm = tok.split("@")[0]
            if nm in ("z", "horde"): ch.update(["z0", "z1", "z2", "z3"])
            else: ch.add(nm)
    return pl, ch
NEED = {n: needs(n) for n in eps}
while True:
    todo = [n for n in eps if not os.path.exists(outp(n))]
    if not todo: break
    meta = json.load(open(f"{ROOT}/film3d/plates/spots.json"))
    ready = [n for n in todo if all(p in meta for p in NEED[n][0]) and all(os.path.exists(f"{ROOT}/film3d/chars/{c}/meta.json") for c in NEED[n][1])]
    if not ready: time.sleep(30); continue
    n = ready[0]; out = outp(n); os.makedirs(os.path.dirname(out), exist_ok=True)
    t = time.time()
    r = subprocess.run(["python3", f"{ROOT}/render_film.py", str(n), lang, out + ".part.mp4"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode == 0:
        os.rename(out + ".part.mp4", out); print("DONE", n, lang, round(time.time() - t), flush=True)
    else:
        print("FAIL", n, lang, r.stderr[-800:], flush=True); eps.remove(n)
print("ALLDONE", lang, flush=True)
