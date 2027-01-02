"""timbre.py <source.wav> <target voice.flac> <out.wav> [tau]: keeps what is said and how it is pronounced, changes only whose voice it is (OpenVoice V2 converter, MIT; code and weights in $WORK/ov).
Once per machine: $WORK/ov/ckpt/{config.json,checkpoint.pth} from huggingface.co/myshell-ai/OpenVoiceV2/resolve/main/converter/, and models, modules, commons, attentions, transforms, mel_processing, utils, __init__ (.py) from raw.githubusercontent.com/myshell-ai/OpenVoice/main/openvoice/ into $WORK/ov/src."""
import json, os, sys, types, pathlib, numpy as np, torch, librosa, soundfile as sf
O = pathlib.Path(os.environ["WORK"])/"ov"; p = types.ModuleType("openvoice"); p.__path__ = [str(O/"src")]; sys.modules["openvoice"] = p
from openvoice.models import SynthesizerTrn
from openvoice.mel_processing import spectrogram_torch
torch.set_num_threads(2); h = json.load(open(O/"ckpt/config.json")); D = h["data"]; SR = D["sampling_rate"]
net = SynthesizerTrn(len(h.get("symbols", [])), D["filter_length"]//2+1, n_speakers=D["n_speakers"], **h["model"]).eval(); net.load_state_dict(torch.load(O/"ckpt/checkpoint.pth", map_location="cpu", weights_only=True)["model"], strict=False)
def spec(f): y = librosa.load(f, sr=SR)[0]; return spectrogram_torch(torch.from_numpy(y)[None], D["filter_length"], SR, D["hop_length"], D["win_length"], center=False)
def se(f): return net.ref_enc(spec(f).transpose(1, 2)).unsqueeze(-1)
def convert(src, tgt, out, tau=.3):
    with torch.no_grad(): s = spec(src); y = net.voice_conversion(s, torch.LongTensor([s.size(-1)]), sid_src=se(src), sid_tgt=se(tgt), tau=float(tau))[0][0, 0].numpy()
    y = librosa.resample(y, orig_sr=SR, target_sr=48000); sf.write(out, y*min(1, .97/np.abs(y).max()), 48000, subtype="PCM_24")
if __name__ == "__main__": convert(*sys.argv[1:])
