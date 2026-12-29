"""CREDITS from what the mix really used. credits.py "<title>" """
import sys
from pathlib import Path
import os; B = Path(__file__).resolve().parents[1]; H = Path(os.environ["FILM"]).resolve(); r = lambda p: (H/p).read_text("utf-8").strip() if (H/p).exists() else ""
def gop(tx):   # the same source comes from several foley files: one line each
    g = {}
    for l in tx.splitlines():
        if " sounds: " not in l: continue
        a, b = l.split(" sounds: ", 1); g.setdefault(a.rsplit(" · ", 1)[0], []).extend(x for x in b.replace(" …", "").split(", "))
    return "\n".join(f"{k} · {len(set(v))} sounds: {', '.join(sorted(set(v))[:12])}{' …' if len(set(v)) > 12 else ''}" for k, v in g.items())
(H/"CREDITS").write_text(f"""LINH ĐI THỰC TẬP · {sys.argv[1]}
Phim hoạt hình dựng hoàn toàn bằng mã. Nhạc viết riêng cho tập này. / Animated entirely in code. Original score, written for this episode.

{(r("CREDITS.them")+chr(10)*2) if r("CREDITS.them") else ""}Giọng nói / Voices
- VoxCPM2 (openbmb/VoxCPM2), Apache-2.0 · https://huggingface.co/openbmb/VoxCPM2
  Mọi giọng đều là giọng nhân tạo, tạo từ mô tả bằng chữ (cast/cast.json), không nhái giọng người thật.
  All voices are synthetic, designed from written descriptions; none imitates a real person.

Nhạc cụ lấy mẫu / Sampled instruments
{r("out/instr_credits.txt")}
  Đàn dây gảy và hộp nhạc (nếu có), trầm 808, chuông, tiếng quét: tổng hợp bằng numpy. / Physical-model plucks, 808, bells and sweeps synthesised with numpy.

Hiệu ứng thu thật, trộn với tiếng tổng hợp / Recorded effects, layered with synthesis
{gop(r("out/sfx_credits.txt"))}

Phông chữ / Fonts (SIL Open Font License 1.1, Google Fonts)
- Baloo 2 (Ek Type) · https://github.com/google/fonts/tree/main/ofl/baloo2
- Bungee (David Jonathan Ross) · https://github.com/google/fonts/tree/main/ofl/bungee
- VT323 (Peter Hull) · https://github.com/google/fonts/tree/main/ofl/vt323
- Montserrat (Julieta Ulanovsky, chữ trên áo Khoa Luật / the lettering of the shirt) · https://github.com/google/fonts/tree/main/ofl/montserrat

Bộ vẽ / Drawing engine
- engine/toon.js chỉnh từ styles/scifi-toon của thư viện Lemo-Opuscar (xem LICENSE của thư viện) · MIT License, Copyright (c) 2026 SecondFirst Pty Ltd

Nguồn nội dung pháp lý / Legal sources: FACTS.md
""", "utf-8")
