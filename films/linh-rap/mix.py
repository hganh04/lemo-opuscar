import json,numpy as np,soundfile as sf,soxr,subprocess,warp,synth
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,lfilter
sr=48000; n=synth.n; B4=warp.B4; O=warp.O; S=B4/16; T=lambda b,s:O+b*B4+s*S
pick=json.load(open("pick.json")); dbl=json.load(open("dbl.json"))
def shelf(x,f,db,hi=True):
    y=sosfilt(butter(1,f,"high" if hi else "low",fs=sr,output="sos"),x,axis=0); return x+y*(10**(db/20)-1)
def peak(x,f,q,db):
    A=10**(db/40);w=2*np.pi*f/sr;a=np.sin(w)/2/q;c=np.cos(w); return lfilter(np.array([1+a*A,-2*c,1-a*A])/(1+a/A),np.array([1+a/A,-2*c,1-a/A])/(1+a/A),x,axis=0)
def comp(x,th,ratio,at=.004,re=.09,mk=0):
    e=20*np.log10(np.abs(x)+1e-6); g=np.minimum(0,(th-e)*(1-1/ratio)); h=24; g=g[:len(g)//h*h].reshape(-1,h).min(1); o=np.zeros(len(g)); c=0; a,r=np.exp(-h/sr/at),np.exp(-h/sr/re)
    for i,q in enumerate(g): k=a if q<c else r; c=k*c+(1-k)*q; o[i]=c
    return x*10**((np.interp(np.arange(len(x)),np.arange(len(o))*h,o)+mk)/20)
def voice(P):
    V=np.zeros(n+sr); 
    for b in range(9,25,2):
        warp.pick=P; t0,y,_=warp.take(b,False)
        if f"{b}b" in P:   # second bar from another take, joined just before its first consonant
            warp.pick={**P,str(b):P[f"{b}b"]}; t1,y1,_=warp.take(b,False); lv_=lambda q:np.sqrt((q[abs(q)>.02]**2).mean()); y1=y1*lv_(y)/lv_(y1)
            c=T(b+1,0)-.078; F=np.clip((t0+np.arange(len(y))/sr-c)/.012,0,1); y=y*(1-F); N=max(len(y),int(round((t1-t0)*sr))+len(y1)); z=np.zeros(N); z[:len(y)]=y; k=int(round((t1-t0)*sr)); F=np.clip((t1+np.arange(len(y1))/sr-c)/.012,0,1); y1=y1*F; a=max(0,-k); z[k+a:k+len(y1)]+=y1[a:]; y=z
        t0+=.014; y=y/(np.sqrt((y[abs(y)>.02]**2).mean()))*.13; i=int(t0*sr); V[i:i+len(y)]+=y
    return V[:n]
def chain(x):
    x=sosfilt(butter(3,115,"high",fs=sr,output="sos"),x); x=peak(x,320,1.1,-3); x=comp(x,-24,3.5,mk=5); x=peak(x,3200,.9,3.5); x=shelf(x,8500,2.5); x=np.tanh(1.5*x)/1.35
    s=sosfiltfilt(butter(2,[5500,10500],"band",fs=sr,output="sos"),x); e=np.sqrt(np.convolve(s**2,np.ones(480)/480,"same")); return x-s*np.clip(1-.045/(e+1e-6),0,.65)
def lv(x,a,z): y=x[int(a*sr):int(z*sr)]; y=y[np.abs(y)>1e-3]; return 20*np.log10(np.sqrt((y**2).mean()))
lead=chain(voice(pick)); two=chain(voice(dbl)); g=10**((-15-lv(lead,21,55))/20); lead*=g; two*=10**((-15-lv(two,21,55))/20)
# the second voice only leans on the rhymes (last beat of each bar) and on the last line
m=np.zeros(n)
for b in range(9,25):
    a,z=(T(b,11.6),T(b,15.8)) if b<23 else (T(23,0),T(24,8)); m[int(a*sr):int(z*sr)]=1
m=np.convolve(m,np.hanning(960)/480,"same"); st=np.c_[lead,lead]*1.0; d=int(.012*sr); t2=two*m*.42
st[:,0]+=t2*1.1; st[d:,1]+=t2[:-d]*1.1
def ad(f,t,g,pan):
    x,s=sf.read(f); x=soxr.resample(x,s,sr); e=np.abs(x); i=np.argmax(e>.06*e.max()); x=chain(np.r_[x[max(0,i-900):],np.zeros(4800)]); x*=10**((-16.5+g-20*np.log10(np.sqrt((x[abs(x)>.02]**2).mean())))/20); k=int(t*sr); k2=min(n,k+len(x)); y=x[:k2-k]; st[k:k2,0]+=y*np.sqrt(1-pan); st[k:k2,1]+=y*np.sqrt(1+pan); return len(x)/sr
print("ad",ad(f"r/ad1-{pick['ad1']}.wav",T(7,0),0,-.35),ad(f"r/ad2-{pick['ad2']}.wav",T(8,5),0,.35))
# room, and an echo that answers the end of every second bar
w=fftconvolve(st,synth.ir[:int(.7*sr)]*np.exp(-np.arange(int(.7*sr))/sr/.12)[:,None],axes=0)[:n]; E=np.zeros((n,2)); q=4*S*.75
for b in range(10,25,2):
    a,z=int(T(b,12.5)*sr),int(T(b,16)*sr); 
    if b==24: a,z=int(T(b,4.5)*sr),int(T(b,8.2)*sr)
    y=sosfilt(butter(2,[500,3500],"band",fs=sr,output="sos"),lead[a:z]*np.hanning(z-a)**.3)
    for k in range(1,5 if b==24 else 3):
        i=a+int(k*q*sr); j=min(n,i+len(y)); E[i:j,k%2]+=y[:j-i]*.30*.55**(k-1)
vox=st+.10*w+E
env=np.sqrt(np.convolve((lead**2),np.ones(2400)/2400,"same")); duck=1-.28*np.clip(env/.12,0,1)
beat=np.c_[synth.bass,synth.bass]*.95+synth.dr*1.25+synth.ld*1.15*duck[:,None]
# the voice's own band opens a little in the lead
x=vox+beat; x=np.tanh(x*1.15)/1.08; f=int(1.6*sr); x[-f:]*=np.linspace(1,0,f)[:,None]
sf.write("vox.wav",vox.astype("float32"),sr,subtype="FLOAT"); sf.write("pre.wav",x.astype("float32"),sr,subtype="FLOAT")
print("lead %.1f beat %.1f"%(lv(lead,21,55),lv(beat[:,0],21,55)))
