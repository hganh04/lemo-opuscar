"""Subtitles from the page's own timing (events.json) -> subtitles_vi.srt (they are already burned into the picture)."""
import json, subprocess, sys
from pathlib import Path
import os; B = Path(__file__).resolve().parents[1]; H = Path(os.environ["FILM"]).resolve(); L = B.parents[1]; E = json.load(open(H/"events.json"))
subs = [{"t0": e["t"], "t1": e["t1"], "text": e["text"]} for e in E["ev"] if e["type"] == "sub"]
(H/"out/cues.json").write_text(json.dumps(subs, ensure_ascii=False), "utf-8"); subprocess.run([sys.executable, L/"core/render/srt.py", H/"out/cues.json", H/"subtitles_vi.srt"], check=True)
