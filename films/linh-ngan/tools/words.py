"""voice/*.wav -> voice/words.json: when every word is said ([word, share of letters so far, start, end]). words.py <faster-whisper model folder> [ids]. Needs faster-whisper + librosa."""
import json, sys
from pathlib import Path
import soundfile as sf, librosa, numpy as np
from faster_whisper import WhisperModel
import os; B = Path(__file__).resolve().parents[1]; H = Path(os.environ["FILM"]).resolve(); L = json.loads((H/"lines.json").read_text("utf-8")); m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8", cpu_threads=2); O = json.loads((H/"voice/words.json").read_text("utf-8")) if (H/"voice/words.json").exists() else {}; only = set(sys.argv[2:])
for l in L:
    if only and l["id"] not in only: continue
    y, sr = sf.read(H/"voice"/f"{l['id']}.wav", dtype="float32"); z = librosa.resample(y, orig_sr=sr, target_sr=16000); s, _ = m.transcribe(np.pad(z, 3200), language="en" if l.get("en") else "vi", word_timestamps=True, beam_size=2, condition_on_previous_text=False); W = [w for x in s for w in (x.words or [])]; d = len(y)/sr
    if not W: continue
    n = sum(len(w.word.strip()) for w in W); c = 0; R = []
    for w in W: c += len(w.word.strip()); R.append([w.word.strip(), round(c/n, 4), round(max(0, w.start-.2), 3), round(min(d, max(.05, w.end-.2)), 3)])
    O[l["id"]] = R; print(l["id"], " ".join(w[0] for w in R), flush=True)
(H/"voice/words.json").write_text(json.dumps(O, ensure_ascii=False), "utf-8")
