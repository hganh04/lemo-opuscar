import sys, json; from pathlib import Path
H=Path(sys.argv[1]); sys.path.insert(0,str(H/"audio")); from foley import *
E=json.load(open(H/"events.json"))["ev"]; seen={}; bad=0
for e in E:
    t=e["type"]
    if t in ("vo","sub","shot","gasp","laugh","cheer","scream","tick"): continue
    d=round(e.get("d",0),2); 
    if (t,d) in seen: continue
    seen[(t,d)]=1
    try:
        x=FX[t][0]() if t in FX else LONG[t][0](e["d"]); assert np.isfinite(x).all() and np.abs(x).max()>1e-4
    except Exception as ex: bad+=1; print("BAD",t,d,repr(ex)[:160])
print(len(seen),"sounds tried,",bad,"bad")
