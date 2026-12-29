import sys,os,time,json,shutil
sys.path.insert(0,"repo"); os.environ.setdefault("ACESTEP_CHECKPOINTS_DIR",os.path.abspath("ck")); os.environ["HF_HUB_OFFLINE"]="1"
from acestep.handler import AceStepHandler
from acestep.inference import GenerationParams,GenerationConfig,generate_music
h=AceStepHandler(); model=os.environ.get("DIT","acestep-v15-turbo")
print(h.initialize_service(project_root=os.path.abspath("."),config_path=model,device="cpu"),flush=True)
CAP="Vietnamese trap rap, young female rapper, clear crisp Vietnamese diction, fast confident flow, dry close vocal, heavy sliding 808 bass, sparse hi-hats, eerie synth lead, 105 bpm, minimal, studio quality"
os.makedirs("out",exist_ok=True)
for job in sys.argv[1:]:
    kw=json.loads(job); name=kw.pop("name"); t=time.time(); seed=kw.pop("seed",7); L=open(kw.pop("lyr","lyr.txt")).read()
    a=dict(task_type="cover",src_audio="src58.wav",caption=CAP,lyrics=L,vocal_language="vi",bpm=105,keyscale="Bb minor",timesignature="4",duration=58.4,inference_steps=8,audio_cover_strength=1.0,seed=seed,thinking=False); a.update(kw)
    r=generate_music(h,None,GenerationParams(**a),GenerationConfig(batch_size=1,use_random_seed=False,seeds=[seed],audio_format="wav"),save_dir="tmpout")
    if not r.success: print(name,"FAILED",r.error,flush=True); continue
    shutil.copy(r.audios[0]["path"],f"out/{name}.wav"); print("DONE",name,"%.0fs"%(time.time()-t),flush=True)
