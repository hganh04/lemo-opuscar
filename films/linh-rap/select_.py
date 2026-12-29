import sys,json,numpy as np,soundfile as sf
mode=sys.argv[1]
if mode=="warp":
    import soxr,warp
    R={}
    ENGS={"r3":["rubberband-r3","-q","--fine"],"r2":["rubberband","-q","-2","-c","5"],"r2s":["rubberband","-q","-2","-c","4","--window-short"]}; EN=sys.argv[2] if len(sys.argv)>2 else "r3"; warp.ENG=ENGS[EN]
    for k in warp.A:
        b,s=k.split("-"); 
        try: warp.pick={b:s}; t0,y,c=warp.take(int(b),False)
        except Exception as e: print(k,"skip",repr(e)[:90]); continue
        sf.write(f"ws/{k}.wav",soxr.resample(np.r_[np.zeros(4800),y,np.zeros(9600)],48000,16000),16000); R[k]=dict(t0=t0-.1,cost=c)
    json.dump(R,open("ws.json","w"))
else:
    import torch,torchaudio.functional as AF,re,difflib
    sys.argv=["x"]; src=open("align.py").read().split("out=json.load")[0]; exec(src)
    R=json.load(open("ws.json")); H=json.load(open("words_heard.json")) if 0 else {}
    for k in sorted(R,key=lambda k:(int(k.split("-")[0]),k)):
        b=int(k.split("-")[0]); x,_=sf.read(f"ws/{k}.wav"); x=x.astype("float32"); W=words(b)
        with torch.no_grad(): lp=m(torch.tensor((x-x.mean())/(x.std()+1e-7))[None]).logits.log_softmax(-1)
        ids=[];own=[]
        for i,w in enumerate(W):
            if i: ids.append(sp); own.append(-1)
            for ch in w:
                if ch in V: ids.append(V[ch]); own.append(i)
        a,s=AF.forced_align(lp,torch.tensor([ids]),blank=blank); q=AF.merge_tokens(a[0],s[0],blank=blank); P=[[] for _ in W]
        for i,z in zip(own,q):
            if i>=0: P[i].append(z.score)
        P=[float(np.exp(np.mean(p))) for p in P]; g=[];l=-1
        for z in lp[0].argmax(-1).tolist():
            if z!=l and z!=blank: g.append(" " if z==sp else inv[z])
            l=z
        h="".join(g).split(); ok=sum(t.size for t in difflib.SequenceMatcher(None,W,h,False).get_matching_blocks())
        R[k].update(p=float(np.mean(P)),ok=ok/len(W)); print(k,"p %.2f right %.2f cost %.2f"%(np.mean(P),ok/len(W),R[k]["cost"]),"low",[w for w,p in zip(W,P) if p<.35],"|"," ".join(h))
    json.dump(R,open("ws.json","w"))
