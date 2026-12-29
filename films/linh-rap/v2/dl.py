import json,subprocess,hashlib,os,sys
from concurrent.futures import ThreadPoolExecutor as P
repo,dst=sys.argv[1:3]
L=json.loads(subprocess.run(["curl","-fsSL","--retry","5","--retry-all-errors",f"https://huggingface.co/api/models/{repo}/tree/main?recursive=true"],capture_output=True,text=True,check=True).stdout)
L=[f for f in L if f["type"]=="file" and not f["path"].startswith("acestep-5Hz")]
def get(f):
    p=os.path.join(dst,f["path"]); os.makedirs(os.path.dirname(p) or ".",exist_ok=True)
    if not(os.path.exists(p) and os.path.getsize(p)==f["size"]):
        r=subprocess.run(["curl","-fsSL","--retry","6","--retry-all-errors","-o",p,f"https://huggingface.co/{repo}/resolve/main/{f['path']}"])
        if r.returncode: return "FAIL "+p
    if f.get("lfs"):
        h=hashlib.sha256()
        with open(p,"rb") as q:
            while b:=q.read(1<<24): h.update(b)
        return ("ok " if h.hexdigest()==f["lfs"]["oid"] else "BAD ")+p+" %d MB"%(f["size"]>>20)
with P(3) as e:
    for r in e.map(get,L):
        if r: print(r,flush=True)
