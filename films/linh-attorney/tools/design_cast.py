"""Design new cast voices from cast/cast.json: design_cast.py who [seeds]"""
import json, sys
from pathlib import Path
from tts_common import load, say
H = Path(__file__).resolve().parents[1]; cast = json.loads((H/"cast/cast.json").read_text("utf-8"))
m = load(); (H/"out/design").mkdir(parents=True, exist_ok=True)
for seed in map(int, sys.argv[2].split(",")):
    for who in sys.argv[1].split(","):
        say(m, H/f"out/design/{who}-{seed}.wav", f"({cast[who]['design']}){cast[who]['ref_text']}", seed)
print("ALLDONE")
