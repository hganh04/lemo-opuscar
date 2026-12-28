"""english.py: the English of episodes 1 to 3, said by voices described as native American; putenglish.py then gives each reading the character's own voice (timbre.py). -> $WORK/en/<name>-<seed>.wav
  english.py [seed] [name,name …]: only these (linh-new-year's-resolution, carter-t21.j3 …)
  english.py [seed]   episode 3's and 4's maxim, the app that cancels the order and thầy's "consideration" included"""
import os, sys
from pathlib import Path
from tts_common import load, say
O = Path(os.environ["WORK"])/"en"; O.mkdir(exist_ok=True); seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; m = load(); B = "standard American English pronunciation, clean studio recording"
V = {"linh": f"A young American woman, twenty-one, bright cheerful clear voice, {B}", "narrator": f"A thirty-five-year-old American man with a warm deep clear voice, documentary narrator, {B}", "minh": f"A nineteen-year-old American man, calm young voice, clear, {B}", "thay": f"A fifty-year-old American man, calm dry professor, low clear unhurried voice, {B}", "app": f"A bright polite American woman, the recorded voice of a delivery app, {B}", "sep": f"A fifty-year-old American office boss, energetic, loud and hurried, clear mid-low voice, {B}"}
T = {"linh": ["Execute", "Without prejudice", "Time is of the essence", "Consideration", "Act of God"], "thay": ["Consideration"], "narrator": ["Execute the agreement", "Execute", "Perform", "Without prejudice", "Time is of the essence"], "minh": ["Fun ruin", "Due date"]}
S = {"thay-t3.h3": "No consideration, no contract.", "app-t4.j1": "Your order is cancelled. Act of God.", "sep-t1.b2": "Have the client execute the agreement. Today!", "sep-t1.j1": "This offer is made without prejudice.", "sep-t2.c1": "Without prejudice. We offer five hundred million to settle."}
V["thu"] = f"A small plucky American boy, a high squeaky cartoon voice, earnest and energetic, {B}"; only = set(filter(None, (sys.argv[2] if len(sys.argv) > 2 else "").split(",")))
T["linh"].append("New Year's resolution"); T["thu"] = ["Resolution"]; T["narrator"].append("Resolution")
for who, ts in T.items():
    for t in ts:
        if not only or f"{who}-{t.lower().replace(' ', '-')}" in only: say(m, O/f"{who}-{t.lower().replace(' ', '-')}-{seed}.wav", f"({V[who]})The words are: {t.lower()}. {t}. {t}.", seed)
for k, t in S.items():
    if not only or k in only: say(m, O/f"{k}-{seed}.wav", f"({V[k.split('-')[0]]}){t}", seed)
print("ALLDONE", flush=True)
