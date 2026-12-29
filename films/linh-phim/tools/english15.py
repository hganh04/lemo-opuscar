"""english15.py [seeds 1,2] [name,name …]: the English terms of episodes 15 to 20, said by voices described as native American -> $WORK/en15/<who>-<term>-<seed>.wav; put15.py gives them the character's own voice."""
import os, sys
from pathlib import Path
from tts_common import load, say
O = Path(os.environ["WORK"])/"en15"; O.mkdir(exist_ok=True); seeds = [int(x) for x in (sys.argv[1] if len(sys.argv) > 1 else "1").split(",")]; only = set(filter(None, (sys.argv[2] if len(sys.argv) > 2 else "").split(","))); m = load(); B = "standard American English pronunciation, clean studio recording"
V = {"linh": f"A young American woman, twenty-one, bright cheerful clear voice, {B}", "narrator": f"A thirty-five-year-old American man with a warm deep clear voice, documentary narrator, {B}", "thay": f"A fifty-year-old American man, calm dry professor, low clear unhurried voice, {B}", "vy": f"A thirty-three-year-old American woman, a composed confident attorney, clear mid-low voice, {B}"}
T = {"vy": ["Skeleton argument", "Under duress", "Red herring", "Time-barred", "Survival clause", "Class action"], "linh": ["Under the dress", "Under duress", "Red herring", "Time-barred", "Time bar", "Survival clause", "Class action"], "narrator": ["Skeleton argument", "Under duress", "Red herring", "Time-barred", "Survival clause"], "thay": ["Red herring", "Class action"]}
n = lambda w, t: f"{w}-{t.lower().replace(' ', '-')}"
for s in seeds:
    for w, ts in T.items():
        for t in ts:
            if not only or n(w, t) in only: say(m, O/f"{n(w, t)}-{s}.wav", f"({V[w]})The words are: {t.lower()}. {t}. {t}.", s)
    if not only or "linh-shout" in only: say(m, O/f"linh-shout-{s}.wav", f"(A young American woman, twenty-one, shouting a battle cry at the top of her lungs, triumphant, {B})Class action! Class action!", s)
print("ALLDONE", flush=True)
