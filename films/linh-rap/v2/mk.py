import soundfile as sf,numpy as np,soxr
v,_=sf.read("../w/vox.wav"); n=int(58.4*48000); v=v[:n]
I=sum(sf.read(f"../w/{k}.wav")[0] for k in("drums","bass","other")); I=soxr.resample(I,44100,48000)[:n]
I=np.pad(I,((0,n-len(I)),(0,0))); r=lambda x:np.sqrt((x[21*48000:55*48000]**2).mean())
sf.write("inst.wav",I.astype("float32"),48000); sf.write("srcB.wav",(v/abs(v).max()*.8).astype("float32"),48000)
m=I+v*(r(sf.read("../w/vocals.wav")[0])/r(v)); sf.write("srcA.wav",(m/abs(m).max()*.9).astype("float32"),48000)
