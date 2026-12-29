"""The beat, played again from nothing (no audio of the sample in it): 105 BPM, 808 on steps 0 3 6, one-bar rests, a sliding lead."""
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000; B4=240/105; S=B4/16; O=.065; DUR=59.0; n=int(DUR*sr); rng=np.random.default_rng(5)
bass=np.zeros(n); dr=np.zeros((n,2)); ld=np.zeros((n,2)); T=lambda b,s:O+b*B4+s*S
def put(d,t,x,g=1,pan=0):
    i=int(t*sr); m=min(len(x),n-i)
    if m<=0: return
    if d.ndim==1: d[i:i+m]+=g*x[:m]
    else: d[i:i+m,0]+=g*x[:m]*np.sqrt((1-pan)/2)*1.414; d[i:i+m,1]+=g*x[:m]*np.sqrt((1+pan)/2)*1.414
def filt(x,k,f,o=2): return sosfilt(butter(o,f,k,fs=sr,output="sos"),x,axis=0)
def e808(f,d):
    t=np.arange(int(d*sr))/sr; F=f*(1+.10*np.exp(-t/.055)+2.2*np.exp(-t/.007)); p=2*np.pi*np.cumsum(F)/sr
    x=np.sin(p)*np.exp(-t/.42); x=np.tanh(2.3*x+.25)-np.tanh(.25); x+=.10*np.sin(3*p)*np.exp(-t/.3)
    k=filt(rng.standard_normal(len(t)),"low",3500)*np.exp(-t/.004)*.35
    e=np.minimum(1,t/.002)*np.clip((d-t)/.018,0,1); return (x+k)*e
def hat(o=False):
    t=np.arange(int((.16 if o else .05)*sr))/sr; return filt(rng.standard_normal(len(t)),"high",7000,4)*np.exp(-t/(.05 if o else .013))
def clap():
    t=np.arange(int(.22*sr))/sr; e=sum((t>=a)*np.exp(-np.maximum(t-a,0)/.007) for a in (0,.010,.021))*.6+(t>=.028)*np.exp(-np.maximum(t-.028,0)/.045)
    return filt(rng.standard_normal(len(t)),"band",[900,7500])*e+.5*np.sin(2*np.pi*(210*t))*np.exp(-t/.018)
def rim(): t=np.arange(int(.06*sr))/sr; return (np.sin(2*np.pi*1700*t)+.6*np.sin(2*np.pi*820*t))*np.exp(-t/.008)
Bb,Eb,F=58.27,38.89,43.65
chord={**{b:Bb for b in(0,1,2,3,4,9,10,11,12,19,20)},**{b:Eb for b in(5,6,13,14,21,22)},**{b:F for b in(7,15,16,23)}}
for b in range(25):
    if b in chord:
        for s,l in((0,3),(3,3),(6,3.6 if chord[b]==Bb else 4.6)): put(bass,T(b,s),e808(chord[b],l*S))
    rest=b not in chord
    for s in (0,3,6,10,14): put(dr,T(b,s),hat(),.30 if s in(0,6) else .22,.18)
    if b%2==0 or rest:
        for s in((15,) if not rest else (13,13.5,15,15.5)): put(dr,T(b,s),hat(),.14,-.2)
    for s in(4,12):
        if b>=1: put(dr,T(b,s),clap(),.34); put(dr,T(b,s),rim(),.10,-.15)
    if rest and b!=24:
        put(dr,T(b,10),rim(),.16,.3); put(dr,T(b,14),clap(),.2)
# fills into each return of the bass
for b in(8,18):
    for i,s in enumerate((12,13,14,14.67,15.33)): put(dr,T(b,s),clap(),.14+.05*i,(-.3,.3)[i%2])
end=T(24,8); put(bass,end,e808(Bb,1.9),1.0); put(dr,end,clap(),.4); put(dr,end,hat(True),.35)
# lead: (step, midi, length) over two bars, one voice that slides
A=[(0,65,15),(16,65,6),(22,66,2),(24,57,2),(26,58,2),(28,57,3.5)]; A2=[(0,65,15),(16,65,6),(22,66,2),(24,57,2),(26,58,2),(28,57,1.6),(30,64.5,2)]
E1=[(0,63,14),(16,63,6),(22,65,3),(25,66,4)]; F1=[(0,60,8),(8,53,5),(16,53,6),(24,53,2),(26,65,3),(29,63,3)]; X=[(1,65,15),(16,65,6),(22,66,2),(24,57,2),(26,58,2),(28,57,3)]
P=[(1,A2),(3,A),(5,E1),(7,F1),(9,A),(11,A2),(13,E1),(15,F1),(17,X),(19,A2),(21,E1),(23,F1[:2])]
def lead(N,b):
    d=max(s+l for s,_,l in N)*S+.25; t=np.arange(int(d*sr))/sr; m=np.full(len(t),float(N[0][1])); e=np.zeros(len(t))
    for s,q,l in N:
        m[t>=s*S]=q; e[(t>=s*S)&(t<(s+l)*S)]=1
    a=np.exp(-1/(.022*sr)); from_=sosfilt([[1-a,0,0,1,-a,0]],m-m[0])+m[0]; e=sosfilt([[1-(c:=np.exp(-1/(.012*sr))),0,0,1,-c,0]],e)
    vib=.16*np.sin(2*np.pi*5.4*t)*np.clip((t%(.6))/.3,0,1); f=440*2**((from_+vib-69)/12)/2; p=2*np.pi*np.cumsum(f)/sr
    return sum(g*np.sin(k*p+k*.7) for k,g in((1,.40),(2,1.),(3,.26),(4,.42),(5,.10),(6,.28),(8,.18),(10,.08),(12,.07)))*e*(1-.12*np.sin(2*np.pi*5.4*t))
for b,N in P:
    x=np.tanh(.7*lead(N,b)); put(ld,T(b,0),x,.5,-.12); put(ld,T(b,0)+.011,x,.32,.45)
ir=rng.standard_normal((int(1.3*sr),2))*np.exp(-np.arange(int(1.3*sr))/sr/.28)[:,None]; ir=filt(filt(ir,"low",4200),"high",350); ir/=np.sqrt((ir**2).sum(0)); 
w=fftconvolve(ld,ir,axes=0)[:n]; ld=filt(ld*.8+w*.45,"high",160); w=fftconvolve(dr,ir,axes=0)[:n]; dr=dr+.12*w
db=lambda x:20*np.log10(np.sqrt((x[int(21*sr):int(38*sr)]**2).mean()))
def lvl(x,L): return x*10**((L-db(x))/20)
bass=lvl(bass,-13.5); ld=lvl(ld,-27); dr=lvl(dr,-26)
if __name__=="__main__":
    for k,v in dict(bass=np.c_[bass,bass],lead=ld,drums=dr).items(): sf.write(f"b_{k}.wav",v.astype("float32"),sr)
    m=np.c_[bass,bass]+ld+dr; sf.write("beat.wav",m.astype("float32"),sr,subtype="FLOAT"); print("peak",abs(m).max(),"dur",len(m)/sr)
