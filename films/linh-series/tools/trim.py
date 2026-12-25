import sys, soundfile as sf, numpy as np   # trim.py <film> <who> <seed>: chosen design -> cast/<who>.flac
F,who,n=sys.argv[1:4]; x,sr=sf.read(f'{F}/out/design/{who}-{n}.wav'); i=np.flatnonzero(np.abs(x)>.02*np.abs(x).max()); x=x[max(0,i[0]-sr//20):i[-1]+sr//10]; sf.write(f'{F}/cast/{who}.flac',x,sr,subtype='PCM_24'); print(who,len(x)/sr)
