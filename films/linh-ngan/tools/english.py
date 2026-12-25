"""english.py: the English terms, said by voices described as native American, then given each character's voice (timbre.py). -> $WORK/en/<term>-<f|m>-<seed>.wav"""
import os
from pathlib import Path
from tts_common import load, say
O=Path(os.environ["WORK"])/"en"; O.mkdir(exist_ok=True); m=load(); B="standard American English pronunciation, clean studio recording"
V={"f":f"A young American woman, twenty-one, bright cheerful clear voice, {B}","m":f"A fifty-year-old American man, calm professor, clear mid-low voice, {B}","y":f"A nineteen-year-old American man, calm young voice, clear, {B}","v":f"A forty-year-old American woman, a cool confident lawyer, clear voice, {B}"}
J=[("invitation-to-treat","f"),("frustration","f"),("frustration","m"),("force-majeure","f"),("force-majeure","m"),("default","f"),("default","y"),("party","v"),("remedy","f"),("remedy","m"),("fair-wear-and-tear","f"),("good-faith","f"),("good-faith","y"),("third-party","f")]
for t,v in J:
    w=t.replace("-"," "); say(m,O/f"{t}-{v}-1.wav",f"({V[v]})The word is {w}. {w.capitalize()}. {w.capitalize()}.",1)
print("ALLDONE",flush=True)
