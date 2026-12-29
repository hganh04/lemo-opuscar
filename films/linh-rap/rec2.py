import json,sys
from pathlib import Path
from tts_common import load,say
from lyr import L
c=json.load(open("../cast/cast.json")); m=load(); st="(rapping fast over a trap beat, energetic, confident, punchy rhythm)"
Path("r").mkdir(exist_ok=True)
for a in sys.argv[1:]:
    b,seed=map(int,a.split("-")); t=L[b][1]+", "+L[b+1][1]+"."
    say(m,Path(f"r/{b}-{seed}.wav"),st+t[0].upper()+t[1:],seed,ref="../cast/linh.flac")
print("ALLDONE")
