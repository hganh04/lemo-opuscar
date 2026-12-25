# capface.py <film folder> <mp4> <out>: one frame in the middle of each spoken line -> <out>.jpg. Look for captions on mouths
import json,sys,subprocess,os
d,m,o=sys.argv[1:4]; E=json.load(open(d+'/events.json')); D=json.load(open(d+'/voice/dur.json')); os.makedirs(o,exist_ok=True); V=[(e['id'],e['t']) for e in E['ev'] if e['type']=='vo']; P=[]
for k,(i,t) in enumerate(V): P.append(subprocess.Popen(['ffmpeg','-v','error','-y','-ss',f'{t+D[i]*.45:.2f}','-i',m,'-frames:v','1','-vf','scale=300:-1',f'{o}/{k:02d}_{i}.png'])); (k%4==3) and [p.wait() for p in P]
[p.wait() for p in P]; subprocess.run(['montage','-label','%t']+[f'{o}/{k:02d}_{i}.png' for k,(i,t) in enumerate(V)]+['-tile','8x','-geometry','+3+3',o+'.jpg'])
