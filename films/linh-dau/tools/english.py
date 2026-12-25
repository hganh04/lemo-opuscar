"""english.py: the English of episodes 1 to 3, said by voices described as native American; putenglish.py then gives each reading the character's own voice (timbre.py). -> $WORK/en/<name>-<seed>.wav
  english.py [seed]"""
import os, sys
from pathlib import Path
from tts_common import load, say
O = Path(os.environ["WORK"])/"en"; O.mkdir(exist_ok=True); seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1; m = load(); B = "standard American English pronunciation, clean studio recording"
V = {"linh": f"A young American woman, twenty-one, bright cheerful clear voice, {B}", "narrator": f"A thirty-five-year-old American man with a warm deep clear voice, documentary narrator, {B}", "minh": f"A nineteen-year-old American man, calm young voice, clear, {B}", "sep": f"A fifty-year-old American office boss, energetic, loud and hurried, clear mid-low voice, {B}"}
T = {"linh": ["Execute", "Without prejudice", "Time is of the essence", "Consideration"], "narrator": ["Execute the agreement", "Execute", "Perform", "Without prejudice", "Time is of the essence"], "minh": ["Fun ruin", "Due date"]}
S = {"t1.b2": "Have the client execute the agreement. Today!", "t1.j1": "This offer is made without prejudice.", "t2.c1": "Without prejudice. We offer five hundred million to settle."}
for who, ts in T.items():
    for t in ts: say(m, O/f"{who}-{t.lower().replace(' ', '-')}-{seed}.wav", f"({V[who]})The words are: {t.lower()}. {t}. {t}.", seed)
for k, t in S.items(): say(m, O/f"sep-{k}-{seed}.wav", f"({V['sep']}){t}", seed)
print("ALLDONE", flush=True)
