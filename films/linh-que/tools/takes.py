"""Record the lines of every short episode with one loaded model: takes.py "t41 t51" [seeds "1,2"] [only id,id] -> <film>/out/takes/<id>[.<part>]-<seed>.wav
A line that mixes languages is recorded in "parts"; "en3:" says a lone English word three times (picked in picks.json). What exists is skipped, so it can be started again after a stop.
Between two lines it looks at $WORK/retake.txt ("t51 c4.1 2": film, take, seed): those are recorded first."""
import json, sys, os
from pathlib import Path
from tts_common import load, say
B = Path(__file__).resolve().parents[1]; films = sys.argv[1].split(); seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "1").split(",")]; only = set(filter(None, (sys.argv[3] if len(sys.argv) > 3 else "").split(",")))
cast = json.loads((B/"cast/cast.json").read_text("utf-8")); m = None; RE = Path(os.environ["WORK"])/"retake.txt"
def jobs(l):
    if "copy" in l: return []
    if "parts" not in l: return [(l["id"], l["say"], "vi", l.get("style", ""))]
    r = []
    for i, p in enumerate(l["parts"]): lang, tx = p.split(":", 1); r.append((f"{l['id']}.{i}", " ".join([f"{tx}."]*3) if lang == "en3" else tx, lang[:2], l.get("style", "") if lang == "vi" else ""))
    return r
def rec(f, l, j, seed):
    global m
    name, tx, lang, sty = j; o = B/f/f"out/takes/{name}-{seed}.wav"
    if o.exists(): return
    o.parent.mkdir(parents=True, exist_ok=True); m = m or load(); w = {"trum": "narrator", "khach": "client", "xba": "ba", "me2": "me", "ti": "young", "bong": "dau", "kieu": "client", "kid": "na", "phu": "minh", "dn2": "dn", "dn3": "dn", "mem": "dn"}.get(l["who"], l["who"]); print(f, end=" ")
    say(m, o, sty+tx, seed, B/f"cast/{w}.flac", None if lang == "en" or sty else cast[w]["ref_text"])   # English words take only the timbre; so does a styled line
def lines(f): return json.loads((B/f/"lines.json").read_text("utf-8"))   # read when its turn comes: a line may have been reworded meanwhile
def retakes():
    while RE.exists() and (q := [x.split() for x in RE.read_text().splitlines() if x.strip()]):
        for f, n, s in q:
            for l in lines(f):
                for j in jobs(l):
                    if j[0] == n: rec(f, l, j, int(s))
        done = [" ".join(x) for x in q]; RE.write_text("\n".join(x for x in RE.read_text().splitlines() if " ".join(x.split()) not in done))
for f in films:
    for seed in seeds:
        for l in lines(f):
            if only and l["id"] not in only: continue
            for j in jobs(l): retakes(); rec(f, l, j, seed)
retakes(); print("ALLDONE", flush=True)
