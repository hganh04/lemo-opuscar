"""hear.py model files... : transcript, length, median pitch. English for the app and for bare English parts"""
import sys, numpy as np, soundfile as sf, librosa, re
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8", cpu_threads=2)
for f in sys.argv[2:]:
    y, sr = sf.read(f, dtype="float32"); y = y if y.ndim == 1 else y.mean(1); z = librosa.resample(y, orig_sr=sr, target_sr=16000); n = f.split("/")[-1]
    lang = "en" if re.match(r"(app|b1-|.*\.0-)", n) else "vi"; s, _ = m.transcribe(np.pad(z, 4800), language=lang, beam_size=3, condition_on_previous_text=False)
    f0 = librosa.yin(z, fmin=60, fmax=420, sr=16000, frame_length=1024); print(f"{n} {len(y)/sr:.1f}s f0={np.median(f0):.0f} {' '.join(x.text.strip() for x in s)}", flush=True)
