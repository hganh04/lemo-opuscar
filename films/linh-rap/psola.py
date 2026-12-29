import numpy as np,parselmouth
from parselmouth.praat import call
def marks(x,sr):
    s=parselmouth.Sound(x,sr); p=call(s,"To Pitch (ac)",0,120,15,"no",.03,.4,.01,.35,.14,520); P=call([s,p],"To PointProcess (cc)"); k=call(P,"Get number of points")
    t=np.array([call(P,"Get time from index",i+1) for i in range(k)]); out=[]; voiced=[]; last=0; end=len(x)/sr
    def fill(a,b):
        m=max(1,int(round((b-a)/.005))); 
        for j in range(1,m): out.append(a+(b-a)*j/m); voiced.append(False)
    out.append(0.); voiced.append(False)
    for q in t:
        if q-out[-1]>.0143: fill(out[-1],q)
        out.append(q); voiced.append(True)
    fill(out[-1],end); return np.array(out),np.array(voiced)
def stretch(x,sr,src,dst):
    """src/dst: matching times in seconds, both rising. Pitch stays."""
    M,V=marks(x,sr); per=np.diff(M,append=M[-1]+.005); pre=np.diff(M,prepend=M[0]-.005); n=int(dst[-1]*sr); y=np.zeros(n+sr//5); w=np.zeros(n+sr//5); t=0.; k=0; rng=np.random.default_rng(1); prev=-1
    while t<dst[-1]:
        u=np.interp(t,dst,src); i=int(np.argmin(abs(M-u))); i0=i
        if not V[i] and i==prev and i+1<len(M): i=min(len(M)-1,max(0,i+int(rng.integers(-1,2))))   # hiss: no buzzing from repeats
        L,R=min(pre[i],.0143),min(per[i],.0143); a,b=max(1,int(L*sr)),max(1,int(R*sr)); c=int(M[i]*sr); h=np.r_[np.hanning(2*a+1)[:a],np.hanning(2*b+1)[b:]]
        g=x[max(0,c-a):c+b+1]; off=max(0,a-c); g=np.pad(g,(off,len(h)-len(g)-off)) if len(g)+off<=len(h) else g[:len(h)]
        z=int(t*sr)-a; j0=max(0,-z); y[z+j0:z+len(h)]+=(g*h)[j0:]; w[z+j0:z+len(h)]+=h[j0:]; prev=i0; t+=max(.0018,R if V[i] else .005)
    return (y/np.maximum(w,.35))[:n]
