"""VoxCPM2 loader (Apache-2.0). MODEL = folder with the weights of openbmb/VoxCPM2."""
import os, time
from pathlib import Path
import numpy as np, soundfile as sf, torch
from voxcpm import VoxCPM
from voxcpm.model import voxcpm as v1, voxcpm2 as v2

def load():
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    if dev == "cpu" and "amx_bf16" not in Path("/proc/cpuinfo").read_text():
        for m in (v1, v2): m.pick_runtime_dtype = lambda *_a, **_k: "float32"
    return VoxCPM.from_pretrained(os.environ["MODEL"], load_denoiser=False, optimize=False, local_files_only=True, device=dev)

def say(model, out, text, seed, ref=None, ref_text=None):
    if out.exists(): return
    t = time.time(); kw = {}
    if ref: kw["reference_wav_path"] = str(ref)
    if ref_text: kw.update(prompt_wav_path=str(ref), prompt_text=ref_text)
    torch.manual_seed(seed)
    with torch.inference_mode():
        w = model.generate(text=text, cfg_value=2.0, inference_timesteps=10, **kw)
    w = np.asarray(w, np.float32).reshape(-1); sr = model.tts_model.sample_rate
    sf.write(out, w * min(1, 0.97 / np.abs(w).max()), sr, subtype="PCM_24")
    print(f"{out.name} {len(w)/sr:.1f}s in {time.time()-t:.0f}s", flush=True)
