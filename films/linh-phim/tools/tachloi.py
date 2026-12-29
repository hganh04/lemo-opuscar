"""tachloi.py <song.wav, 44.1 kHz> <model folder> <out.wav> [start seconds] [length]: takes the voice out of a song (HT Demucs ft, MIT) and keeps the rest, 48 kHz stereo. Episode 3 uses it for the dance of milk and coffee.
Once per machine: $TTSPY -m pip install demucs==4.0.1; the model folder needs htdemucs_ft.yaml and its four .th files (huggingface.co/iBoostAI/Demucs-v4; the eight letters after the dash in each name are the start of the file's sha256). About two minutes for half a minute of music.
$TTSPY -I tools/tachloi.py full.wav demucs_repo t3/out/nen.wav 8 13"""
import sys, fractions, numpy as np, soundfile as sf, soxr, torch
from pathlib import Path
import demucs.htdemucs
from demucs.pretrained import get_model
from demucs.apply import apply_model
# the weights are read as data: only these types may appear in the files, nothing in them is run
torch.serialization.add_safe_globals([demucs.htdemucs.HTDemucs, fractions.Fraction, (np._core.multiarray.scalar, "numpy.core.multiarray.scalar"), np._core.multiarray.scalar, np.dtype, *(type(np.dtype(k)) for k in ("float64", "float32", "int64")), __import__("_codecs").encode])
src, repo, out = sys.argv[1:4]; a, n = (float(x) for x in (sys.argv[4:6] or (0, 1e9))); m = get_model("htdemucs_ft", repo=Path(repo)); m.eval(); x, sr = sf.read(src, dtype="float32"); assert sr == 44100
w = torch.from_numpy(x.T); r = w.mean(0); w = (w-r.mean())/r.std()
with torch.no_grad(): v = (apply_model(m, w[None], shifts=2, split=True, overlap=.25, device="cpu")[0][m.sources.index("vocals")]*r.std()+r.mean()).numpy().T
y = (x-v)[int(a*sr):int(min(len(x), (a+n)*sr))]; sf.write(out, soxr.resample(y, sr, 48000), 48000); print(out, len(y)/sr, "s")
