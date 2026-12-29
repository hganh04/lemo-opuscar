# provisional picks: seed 1 of every line that is already recorded
import json, sys
from pathlib import Path
H=Path(sys.argv[1]); L=json.load(open(H/'lines.json')); P=json.load(open(H/'picks.json')) if (H/'picks.json').exists() else {}
for l in L:
    if l['id'] in P: continue
    if 'copy' in l: P[l['id']]=P.get(l['copy']) or [f"{l['copy']}-1~0.3"]; continue
    ids=[f"{l['id']}.{i}" for i in range(len(l['parts']))] if 'parts' in l else [l['id']]; pk=[]
    for i,k in enumerate(ids):
        if (H/f'out/takes/{k}-en.wav').exists(): pk.append(f"{k}-en"); i<len(ids)-1 and pk.append(.08); continue
        f=[s for s in (1,2,3,4) if (H/f'out/takes/{k}-{s}.wav').exists()]; en='parts' in l and l['parts'][i].startswith('en3')
        if not f: pk=None; break
        pk.append(f"{k}-{f[0]}"+("#1" if en else "~0.3"))
        if i<len(ids)-1: pk.append(.08)
    if pk: P[l['id']]=pk
json.dump(P,open(H/'out/prov.json','w'),indent=1); print(len(P),'of',len(L)); json.dump(P,open(H/'picks.json','w'),indent=1)
