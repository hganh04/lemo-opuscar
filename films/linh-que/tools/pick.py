#!/usr/bin/env python3
"""pick.py <tNN> [id=spec ...]: writes picks.json: the first take of each line (or the given take numbers).
spec: "2" (take 2 of the whole line) or "1#1,2,1" for the parts of a mixed line."""
import json,sys,pathlib
d=pathlib.Path(__file__).parent.parent/sys.argv[1]; o=dict(a.split('=') for a in sys.argv[2:]); out={}
for l in json.load(open(d/'lines.json')):
    i=l['id']; s=o.get(i,'').split(',')
    if 'parts' not in l: out[i]=[f"{i}-{s[0] or 1}~0.28"]; continue
    r=[]
    for k,p in enumerate(l['parts']):
        v=(s[k] if k<len(s) else '') or '1'
        if p.startswith('en3'): v=v if '#' in v else v+'#0'
        else: v+='~0.25'
        if r: r.append(0.06)
        r.append(f"{i}.{k}-{v}")
    out[i]=r
json.dump(out,open(d/'picks.json','w'),ensure_ascii=False); print(json.dumps(out,ensure_ascii=False))
