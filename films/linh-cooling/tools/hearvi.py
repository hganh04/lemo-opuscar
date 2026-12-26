"""hear every take of the given ids as Vietnamese; "#en": utterance by utterance in English. hearvi.py <whisper folder> files…"""
import sys, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8", cpu_threads=2)
for f in sys.argv[2:]:
    f, _, en = f.partition("#"); y, sr = sf.read(f, dtype="float32"); z = librosa.resample(y, orig_sr=sr, target_sr=16000); segs = [(0, len(z))]
    if en:
        hop = 160; r = np.sqrt(np.mean(z[:len(z)//hop*hop].reshape(-1, hop)**2, axis=1)); on = np.flatnonzero(r > .02*r.max()); c = np.flatnonzero(np.diff(on) > 12); segs = [(on[a]*hop, (on[b]+1)*hop) for a, b in zip(np.r_[0, c+1], np.r_[c, len(on)-1])]
    for i, (a, b) in enumerate(segs):
        s, _ = m.transcribe(np.pad(z[a:b], 8000), language="en" if en else "vi", beam_size=4, condition_on_previous_text=False); print(f.split("/")[-1], i, f"{(b-a)/16000:.2f}s", " ".join(x.text.strip() for x in s), flush=True)
