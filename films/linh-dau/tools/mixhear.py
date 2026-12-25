import sys, soundfile as sf, librosa
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8", cpu_threads=2); a, b = float(sys.argv[3]), float(sys.argv[4])
y, sr = sf.read(sys.argv[2], dtype="float32", start=int(a*48000), stop=int(b*48000)); z = librosa.resample(y.mean(1), orig_sr=sr, target_sr=16000)
s, _ = m.transcribe(z, language="vi", beam_size=3, condition_on_previous_text=False, vad_filter=False)
for x in s: print(f"{a+x.start:.1f}-{a+x.end:.1f} {x.text.strip()}", flush=True)
