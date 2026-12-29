import sys,json,numpy as np,librosa,torch
sys.path.insert(0,"../w"); import os; os.chdir("../w"); fs=sys.argv[1:]; sys.argv=["x"]; src=open("align.py").read().split("out=json.load")[0]; exec(src); os.chdir("../ace"); torch.set_num_threads(4)
B4=240/105; off=.065+9*B4-(.065+8*B4); rf,_=librosa.load("seg/B.wav",sr=16000); en=lambda x:np.log1p(200*librosa.feature.rms(y=x,frame_length=512,hop_length=80)[0]); R={}
for f in fs:
    x,_=librosa.load(f,sr=16000); row=[]
    for b in range(9,25,2):
        a=off+(b-9)*B4; i,j=int((a-.12)*16000),int((a+2*B4-.08)*16000); s=x[i:j]; W=words(b)
        with torch.no_grad(): lp=m(torch.tensor((s-s.mean())/(s.std()+1e-7))[None]).logits.log_softmax(-1)
        ids=[];own=[]
        for k,w in enumerate(W):
            if k: ids.append(sp); own.append(-1)
            for ch in w:
                if ch in V: ids.append(V[ch]); own.append(k)
        al,sc=AF.forced_align(lp,torch.tensor([ids]),blank=blank); q=AF.merge_tokens(al[0],sc[0],blank=blank); P=[[] for _ in W]
        for k,z in zip(own,q):
            if k>=0: P[k].append(z.score)
        p=float(np.mean([np.exp(np.mean(z)) for z in P])); e,r=en(s),en(rf[i:j]); e,r=e-e.mean(),r-r.mean(); RG=range(-30,31); c=[float((np.roll(e,-k)*r).sum()/np.sqrt((e**2).sum()*(r**2).sum())) for k in RG]; row.append((round(p,2),RG[int(np.argmax(c))]*5,round(max(c),2)))
    R[f]=row; print(f.ljust(16)," ".join(f"{p:.2f}/{d:+d}ms/{c:.2f}" for p,d,c in row)," mean %.2f"%np.mean([z[0] for z in row]),flush=True)
json.dump(R,open("score.json","w"))
