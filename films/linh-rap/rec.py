import json,sys,os
from pathlib import Path
from tts_common import load,say
from lyr import L
c=json.load(open("../cast/cast.json")); m=load(); st="(rapping fast over a trap beat, energetic, confident, punchy rhythm)"
Path("r").mkdir(exist_ok=True); C=lambda s:s[0].upper()+s[1:]
for seed in map(int,sys.argv[1].split(",")):
    for b in range(9,25,2):
        say(m,Path(f"r/{b}-{seed}.wav"),st+C(L[b][1])+", "+L[b+1][1]+".",seed,ref="../cast/linh.flac")
    say(m,Path(f"r/ad1-{seed}.wav"),"(shouting, playful)Linh ơi! Sếp kêu kìa!",seed,ref="../cast/khoa.flac")
    say(m,Path(f"r/ad2-{seed}.wav"),"(energetic, excited)Dạ! Có em đây!",seed,ref="../cast/linh.flac")
print("ALLDONE")
