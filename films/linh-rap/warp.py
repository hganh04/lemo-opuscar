"""put every word's vowel on its 16th note: one time map per two-bar take, silence where the sample breathes"""
import json,sys,numpy as np,soundfile as sf,subprocess,soxr
import psola
from lyr import L,B4,O
import os; CA=float(os.environ.get("CA",.015)); CB=float(os.environ.get("CB",.5)); KEEP=float(os.environ.get("KEEP",.8)); ENG=["rubberband-r3","-q","--fine"]; S=B4/16; A=json.load(open("align.json")); pick=json.load(open("pick.json")); sr=48000
import librosa
def slots(b): return [b*16+i for i,c in enumerate(L[b][0].replace(" ","")) if c=="X"]
def onset(x,a,z):   # vowel onset near the aligned frame: steepest rise of the 200-3000 Hz energy
    h=int(.004*sr); e=20*np.log10(np.sqrt(np.convolve(x**2,np.ones(int(.016*sr))/int(.016*sr),"same"))+1e-4)[::h]
    i,j=int(a*sr/h),max(int(a*sr/h)+3,int(z*sr/h)); d=e[i+3:j+3]-e[i:j][:len(e[i+3:j+3])]
    return a+(int(np.argmax(d))+1.5)*h/sr if len(d) and d.max()>2.5 else None
def depause(x,W,off):   # commas: every silence is cut to 35 ms and the word times move with it
    h=int(.005*sr); e=np.array([np.sqrt((x[i:i+2*h]**2).mean()) for i in range(0,len(x)-2*h,h)]); th=np.percentile(e,95)*.045; q=e<th; keep=np.ones(len(x),bool); i=0; cuts=[]
    while i<len(q):
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>12 and i>0 and j<len(q): keep[(i+4)*h:(j-3)*h]=False; cuts.append(((i+4)*h/sr,(j-3)*h/sr))
        i=j+1
    f=int(.003*sr)
    for a,c in cuts:
        a,c=int(a*sr),int(c*sr); x[a-f:a]*=np.linspace(1,0,f); x[c:c+f]*=np.linspace(0,1,f)
    for w in W:
        for k in("s","v","e"):
            t=w[k]+off; w[k]=t-sum(min(max(t-a,0),c-a) for a,c in cuts)-off
    return x[keep]
def take(b,verbose=True):
    k=f"{b}-{pick[str(b)]}"; q=A[k]; x,s0=sf.read(f"r/{k}.wav"); x=soxr.resample(x,s0,sr); x=np.r_[np.zeros(sr//10),x,np.zeros(sr//5)]; off=.1
    W=[dict(w) for w in q["words"]]; x=depause(x,W,off); G=[O+s*S for s in slots(b)+slots(b+1)]; assert len(G)==len(W),(b,len(G),len(W))
    v=[];
    for i,w in enumerate(W):
        lo=(W[i-1]["v"]+.05 if i else 0); a=max(lo,w["v"]-.07); t=onset(x,a+off,w["v"]+.035+off); v.append(t if t else w["v"]+off)
    for i in range(1,len(v)): v[i]=max(v[i],v[i-1]+.06)
    nat_=np.diff(v); g_=np.diff(G); n_=len(G); M=np.zeros((n_,n_)); y_=np.zeros(n_)   # a little human swing: on the beat it stays, between beats it may give
    for i in range(n_):
        w_=1/(.010 if (slots(b)+slots(b+1))[i]%4==0 else .022)**2; M[i,i]+=w_; y_[i]+=w_*G[i]
    for i in range(n_-1):
        if g_[i]<1.55*nat_[i] or g_[i]<.16:
            w_=1/.05**2; M[i,i]+=w_; M[i+1,i+1]+=w_; M[i,i+1]-=w_; M[i+1,i]-=w_; y_[i+1]+=w_*nat_[i]; y_[i]-=w_*nat_[i]
    G0=G; G=list(np.linalg.solve(M,y_)); T0=G[0]-.25; pts=[]; mute=[]; rate=[]
    lead0=min(v[0]-.02,.22); pts.append((v[0]-lead0,G[0]-lead0))
    for i in range(len(v)):
        if i:   # the consonant keeps its own speed, the vowel takes the stretch
            c=float(np.clip(v[i]-(W[i]["s"]+off)+CA,.03,.115)); c=min(c,CB*(G[i]-G[i-1]),.62*(v[i]-v[i-1])); pts.append((v[i]-c,G[i]-c*KEEP))
        pts.append((v[i],G[i])); 
        nxt=v[i+1] if i+1<len(v) else min(len(x)/sr-.02,W[i]["e"]+off+.16)
        gn=G[i+1] if i+1<len(v) else G[i]+(nxt-v[i])*1.15
        nat,av=nxt-v[i],gn-G[i]; rate.append(av/nat)
        if i+1<len(v) and av>1.55*nat:      # hold a little, then breathe; the consonant of the next word keeps its natural length
            c=min(max(.02,v[i+1]-(W[i+1]["s"]+off)),.4*nat)+.02; e=v[i+1]-c-.03; g1=G[i]+(e-v[i])*1.45; g2=gn-c-.03
            if g2-g1>.05: pts+= [(e-.004,g1),(e,g2)]; mute.append((g1,gn-c*.8+.004))
    pts.append((pts[-1][0]+.0,pts[-1][1]) if 0 else (nxt,gn)); end=gn
    P=[pts[0]]
    for p in pts[1:]:
        if p[0]>P[-1][0]+.002 and p[1]>P[-1][1]+.002: P.append(p)
    s0_,t0=P[0]; seg=x[int(s0_*sr):int(P[-1][0]*sr)]; y=psola.stretch(seg,sr,[a-s0_ for a,_ in P],[c-t0 for _,c in P])
    t=t0+np.arange(len(y))/sr; e=np.ones(len(y)); f=.012
    for a,c in mute: e*=1-np.clip(np.minimum((t-a)/f,(c-t)/f),0,1)
    e*=np.clip((t-t[0])/.01,0,1)*np.clip((t[-1]-t)/.05,0,1)
    if verbose: print(k,"stretch %.2f..%.2f mean %.2f"%(min(rate),max(rate),np.mean(rate)),"fast:",[(W[i]["w"],round(r,2)) for i,r in enumerate(rate) if r<.6],"breaths",len(mute))
    return t0,y*e,np.mean(np.abs(np.log(rate)))
if __name__=="__main__":
    V=np.zeros(int(60*sr))
    for b in range(9,25,2):
        t0,y,_=take(b); y=y/ (np.sqrt((y[abs(y)>.02]**2).mean())+1e-9)*.12; i=int(t0*sr); V[i:i+len(y)]+=y
    sf.write("rap.wav",V.astype("float32"),sr,subtype="FLOAT")
