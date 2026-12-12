"""Zombi Salgını yatay film render kuyruğu. Birden fazla işçi aynı anda çalışabilir (kilit dosyası).
Kullanım: EN_K=1.0 python3 film_worker.py "1en,2tr,2en,3tr,..."   (plakası hazır olan ilk işi alır)"""
import sys, os, time, json, subprocess
ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ROOT)
os.environ.setdefault("EN_K", "1.0"); os.environ.setdefault("ORIENT", "h")
sys.argv, args = sys.argv[:1], sys.argv[1:]
sys.path.insert(0, ROOT)
import render_film as F
jobs = [(int(j[:-2]), j[-2:]) for j in args[0].split(",")]
def outp(n, lang): return os.path.join(REPO, "v", "zombi_film", f"zf{n:02d}_{lang}.mp4")
def plates_needed(n):
    ep = F.load_ep(n)
    return {s["p"] for s in ep["shots"] if "p" in s}
NEED = {n: plates_needed(n) for n in {n for n, _ in jobs}}
failed = set()
while True:
    todo = [(n, l) for n, l in jobs if not os.path.exists(outp(n, l)) and not os.path.exists(outp(n, l) + ".lock") and (n, l) not in failed]
    if not todo: break
    sp = os.path.join(F.PL_DIR, "spots.json")
    meta = json.load(open(sp)) if os.path.exists(sp) else {}
    ready = [(n, l) for n, l in todo if all(p in meta for p in NEED[n])]
    if not ready: time.sleep(30); continue
    n, lang = ready[0]; out = outp(n, lang); os.makedirs(os.path.dirname(out), exist_ok=True)
    try:
        fd = os.open(out + ".lock", os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.close(fd)
    except FileExistsError:
        continue
    t = time.time()
    r = subprocess.run(["python3", os.path.join(ROOT, "render_film.py"), str(n), lang, out + ".part.mp4"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode == 0:
        os.rename(out + ".part.mp4", out)
        d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip()
        print("DONE", n, lang, d, round(time.time() - t), flush=True)
    else:
        print("FAIL", n, lang, r.stderr[-1500:], flush=True); failed.add((n, lang))
    os.remove(out + ".lock")
print("ALLDONE", flush=True)
