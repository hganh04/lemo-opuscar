import numpy as np,soundfile as sf,soxr,json
src=open("mix.py").read(); exec(src.split("def voice(P)")[0]); exec("def chain(x)"+src.split("def chain(x)")[1].split("def lv(")[0])
N=int(58.6*sr); t8=O+8*B4
P={9:"n36",11:"n36",13:"m25a",15:"n36",17:"m25a",19:"n25",21:"n25",23:"n36"}; D={b:"n50" for b in P}; D[11]=D[23]="m36a"
def comp_(P):
    V=np.zeros(N)
    for b,k in P.items():
        x,s=sf.read(f"../ace/out/{k}.wav"); assert s==sr; x=x.mean(1) if x.ndim>1 else x
        a=T(b,0)-.085; z=T(b+2,0)-.085 if b<23 else T(24,9.5); i,j=int((a-t8)*sr),int((z-t8)*sr); g=x[i:j].copy(); act=g[abs(g)>.03*abs(g).max()]; g*=.13/np.sqrt((act**2).mean()); f=int(.012*sr); g[:f]*=np.linspace(0,1,f); g[-f:]*=np.linspace(1,0,f); k0=int(a*sr); V[k0:k0+len(g)]+=g
    return V
lead=chain(comp_(P)); two=chain(comp_(D))
I,_=sf.read("../ace/inst.wav"); I=np.pad(I,((0,max(0,N-len(I))),(0,0)))[:N]
vs,s=sf.read("vocals.wav"); vs=soxr.resample(vs.mean(1),s,sr)
def al(x,a=21,z=55): y=x[int(a*sr):int(z*sr)]; y=y[abs(y)>.02*abs(y).max()]; return 20*np.log10(np.sqrt((y**2).mean()))
ref=al(vs)+1.6; lead*=10**((ref-al(lead))/20); two*=10**((ref-al(two))/20); print("vocal ref",ref)
m=np.zeros(N)
for b in range(9,25):
    a,z=(T(b,11.6),T(b,15.7)) if b<23 else (T(23,0),T(24,8)); m[int(a*sr):int(z*sr)]=1
m=np.convolve(m,np.hanning(960)/480,"same"); d=int(.013*sr); st=np.c_[lead,lead]; t2=two*m*.38; st[:,0]+=t2; st[d:,1]+=t2[:-d]
def ad(f,t,pan):
    x,s=sf.read(f); x=soxr.resample(x,s,sr); i=np.argmax(abs(x)>.06*abs(x).max()); x=chain(np.r_[x[max(0,i-900):],np.zeros(4800)]); x*=10**((ref-1.5-al(np.r_[np.zeros(0),x],0,9))/20); k=int(t*sr); st[k:k+len(x),0]+=x*np.sqrt(1-pan); st[k:k+len(x),1]+=x*np.sqrt(1+pan)
ad("r/ad1-23.wav",T(7,0),-.35); ad("r/ad2-23.wav",T(8,5),.35)
rng=np.random.default_rng(3); ir=rng.standard_normal((int(.5*sr),2))*np.exp(-np.arange(int(.5*sr))/sr/.09)[:,None]; ir=sosfilt(butter(2,[350,6000],"band",fs=sr,output="sos"),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); w=fftconvolve(st,ir,axes=0)[:N]
E=np.zeros((N,2)); q=3*S
for b in range(10,25,2):
    a,z=(int(T(b,12.5)*sr),int(T(b,15.8)*sr)) if b<24 else (int(T(b,4.5)*sr),int(T(b,8.2)*sr)); y=sosfilt(butter(2,[500,3500],"band",fs=sr,output="sos"),lead[a:z]*np.hanning(z-a)**.3)
    for k in range(1,5 if b==24 else 3): i=a+int(k*q*sr); j=min(N,i+len(y)); E[i:j,k%2]+=y[:j-i]*.24*.55**(k-1)
vox=st+.09*w+E; t=np.arange(N)/sr; I=I*np.clip((T(25,0)-.04-t)/.55,0,1)[:,None]
sf.write("vox2.wav",vox.astype("float32"),sr,subtype="FLOAT"); sf.write("pre2.wav",(vox+I).astype("float32"),sr,subtype="FLOAT"); print("lead %.1f inst %.1f"%(al(lead),20*np.log10(np.sqrt((I[21*sr:55*sr]**2).mean()))))
