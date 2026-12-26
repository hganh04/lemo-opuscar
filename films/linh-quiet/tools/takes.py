"""Record lines.json: takes.py [--seeds 1,2] [--who linh,khoa] [--only a1,c2] -> out/takes/<id>[.<part>]-<seed>.wav
A line that mixes languages is recorded in "parts"; "en3:" says a lone English word three times (the clearest is picked in picks.json)."""
import argparse, json
from pathlib import Path
from tts_common import load, say
H = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser(); ap.add_argument("--seeds", default="1,2"); ap.add_argument("--who", default=""); ap.add_argument("--only", default=""); ap.add_argument("--lines", default="lines.json"); ap.add_argument("--plain", action="store_true"); A = ap.parse_args()
cast = json.loads((H/"cast/cast.json").read_text("utf-8")); (H/"out/takes").mkdir(parents=True, exist_ok=True)
who, only = set(filter(None, A.who.split(","))), set(filter(None, A.only.split(",")))
STYLE = {"vua": "(a pompous, booming king proclaiming loudly in a throne room)"}
jobs = []
for l in json.loads((H/A.lines).read_text("utf-8")):
    if (who and l["who"] not in who) or (only and l["id"] not in only): continue
    if "parts" not in l: jobs.append((l["id"], l["say"], l["who"], "en" if l.get("en") else "vi", l.get("style", "") if not A.plain else ""))
    for i, p in enumerate(l.get("parts", [])):
        lang, tx = p.split(":", 1)
        jobs.append((f"{l['id']}.{i}", " ".join([f"{tx}."]*3) if lang == "en3" else tx, l["who"], lang[:2], ""))
m = load()
for seed in map(int, A.seeds.split(",")):
    for name, tx, w, lang, sty in jobs:
        c = "thay" if w == "vua" else w; ref = H/f"cast/{c}.flac"
        # English words take only the timbre, so that the Vietnamese clip does not pull their accent; so does the styled king
        say(m, H/f"out/takes/{name}-{seed}.wav", (sty or STYLE.get(w, "")) + tx, seed, ref, None if lang == "en" or w in STYLE or sty else cast[c]["ref_text"])
print("ALLDONE", flush=True)
