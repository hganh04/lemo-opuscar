import torch,json,os,glob,sys
from safetensors import safe_open
from safetensors.torch import save_file
d="ck/acestep-v15-xl-turbo"
for f in sorted(glob.glob(d+"/model-*.safetensors")):
    T={}
    with safe_open(f,"pt") as s:
        for k in s.keys():
            t=s.get_tensor(k); T[k]=t.to(torch.bfloat16) if t.is_floating_point() else t
    save_file(T,f+".tmp",metadata={"format":"pt"}); os.replace(f+".tmp",f); print(f,os.path.getsize(f)>>20,flush=True); del T
