"""Record the lines of every short episode with one loaded model: takes.py "t41 t51" [seeds "1,2"] [only id,id] -> <film>/out/takes/<id>[.<part>]-<seed>.wav
A line that mixes languages is recorded in "parts"; "en3:" says a lone English word three times (the clearest is picked in picks.json). What exists is skipped, so it can be started again after a stop."""
import json, sys
from pathlib import Path
from tts_common import load, say
B = Path(__file__).resolve().parents[1]; films = sys.argv[1].split(); seeds = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "1").split(",")]; only = set(filter(None, (sys.argv[3] if len(sys.argv) > 3 else "").split(",")))
cast = json.loads((B/"cast/cast.json").read_text("utf-8")); m = None
for seed in seeds:
    for f in films:
        H = B/f; (H/"out/takes").mkdir(parents=True, exist_ok=True)
        for l in json.loads((H/"lines.json").read_text("utf-8")):   # read when its turn comes: a line may have been reworded meanwhile
            if only and l["id"] not in only: continue
            jobs = [(l["id"], l["say"], "vi", l.get("style", ""))] if "parts" not in l else []
            for i, p in enumerate(l.get("parts", [])): lang, tx = p.split(":", 1); jobs.append((f"{l['id']}.{i}", " ".join([f"{tx}."]*3) if lang == "en3" else tx, lang[:2], ""))
            for name, tx, lang, sty in jobs:
                o = H/f"out/takes/{name}-{seed}.wav"
                if o.exists(): continue
                m = m or load(); w = l["who"]; print(f, end=" ")
                say(m, o, sty+tx, seed, B/f"cast/{w}.flac", None if lang == "en" or sty else cast[w]["ref_text"])   # English words take only the timbre; so does a styled line
print("ALLDONE", flush=True)
