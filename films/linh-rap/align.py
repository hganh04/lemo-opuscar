"""word timing of every take: ctc forced alignment -> vowel onset of each word; also how well the recogniser agrees"""
import json,sys,torch,torchaudio.functional as AF,librosa,numpy as np,glob,re,os
from transformers import Wav2Vec2ForCTC,Wav2Vec2Config
from lyr import L
D="../w2v"; cfg=Wav2Vec2Config.from_pretrained(D); m=Wav2Vec2ForCTC(cfg); r=m.load_state_dict(torch.load(D+"/pytorch_model.bin",weights_only=True,map_location="cpu"),strict=False); print("missing",r.missing_keys[:4]); m.eval(); torch.set_num_threads(2)
V=json.load(open(D+"/vocab.json")); inv={i:c for c,i in V.items()}; blank=cfg.pad_token_id; sp=V.get("|",V.get(" "))
VOW=set("aăâeêioôơuưyáàảãạắằẳẵặấầẩẫậéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ")
def words(b): return re.sub(r"[^\w\s]","",(L[b][1]+" "+L[b+1][1]).lower()).split()
out=json.load(open("align.json")) if os.path.exists("align.json") else {}
for f in sorted(glob.glob("r/[0-9]*.wav")):
    k=os.path.basename(f)[:-4]
    if k in out: continue
    b=int(k.split("-")[0]); x,_=librosa.load(f,sr=16000); W=words(b)
    with torch.no_grad(): lp=m(torch.tensor((x-x.mean())/(x.std()+1e-7))[None]).logits.log_softmax(-1)
    ids=[];own=[]
    for i,w in enumerate(W):
        if i: ids.append(sp); own.append((-1,""))
        for ch in w:
            if ch in V: ids.append(V[ch]); own.append((i,ch))
    a,s=AF.forced_align(lp,torch.tensor([ids]),blank=blank); sp_=AF.merge_tokens(a[0],s[0],blank=blank)
    fr=len(x)/16000/lp.shape[1]; R=[dict(w=w,s=None,v=None,e=None,p=[]) for w in W]
    for (i,ch),q in zip(own,sp_):
        if i<0: continue
        z=R[i]; z["s"]=q.start*fr if z["s"] is None else z["s"]; z["e"]=q.end*fr; z["p"].append(q.score)
        if z["v"] is None and ch in VOW: z["v"]=q.start*fr
    for z in R: z["p"]=round(float(np.mean(np.exp(z["p"]))),2); z["v"]=z["v"] or z["s"]
    g=[];l=-1
    for q in lp[0].argmax(-1).tolist():
        if q!=l and q!=blank: g.append(" " if q==sp else inv[q])
        l=q
    out[k]=dict(dur=len(x)/16000,words=R,heard="".join(g)); json.dump(out,open("align.json","w"),ensure_ascii=False)
    print(k,"%.1fs"%(len(x)/16000),"mean %.2f"%np.mean([z["p"] for z in R]),"low:",[z["w"] for z in R if z["p"]<.45],"|","".join(g))
