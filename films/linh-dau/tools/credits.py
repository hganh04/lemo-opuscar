"""CREDITS from what the mix really used. credits.py "<title>" """
import sys
from pathlib import Path
import os; B = Path(__file__).resolve().parents[1]; H = Path(os.environ["FILM"]).resolve(); r = lambda p: (H/p).read_text("utf-8").strip() if (H/p).exists() else ""
(H/"CREDITS").write_text(f"""LINH ĐI THỰC TẬP · {sys.argv[1]}
Phim hoạt hình dựng hoàn toàn bằng mã. Nhạc viết riêng cho tập này. / Animated entirely in code. Original score, written for this episode.

Giọng nói / Voices
- VoxCPM2 (openbmb/VoxCPM2), Apache-2.0 · https://huggingface.co/openbmb/VoxCPM2
  Mọi giọng đều là giọng nhân tạo, tạo từ mô tả bằng chữ (cast/cast.json), không nhái giọng người thật.
  All voices are synthetic, designed from written descriptions; none imitates a real person.
- Từ tiếng Anh: đọc bằng giọng Mỹ, rồi đổi sang chất giọng nhân vật bằng OpenVoice V2 (MIT). / English terms: read in an American voice, converted to each character's timbre with OpenVoice V2 (MIT) · https://github.com/myshell-ai/OpenVoice

Nhạc cụ lấy mẫu / Sampled instruments
{r("out/instr_credits.txt")}
  Đàn dây gảy và hộp nhạc (nếu có), trầm 808, chuông, tiếng quét: tổng hợp bằng numpy. / Physical-model plucks, 808, bells and sweeps synthesised with numpy.

Hiệu ứng thu thật, trộn với tiếng tổng hợp / Recorded effects, layered with synthesis
{r("out/sfx_credits.txt")}

Phông chữ / Fonts (SIL Open Font License 1.1, Google Fonts)
- Baloo 2 (Ek Type) · https://github.com/google/fonts/tree/main/ofl/baloo2
- Bungee (David Jonathan Ross) · https://github.com/google/fonts/tree/main/ofl/bungee
- VT323 (Peter Hull) · https://github.com/google/fonts/tree/main/ofl/vt323

Bộ vẽ / Drawing engine
- engine/toon.js chỉnh từ styles/scifi-toon của thư viện Lemo-Opuscar (xem LICENSE của thư viện) · MIT License, Copyright (c) 2026 SecondFirst Pty Ltd

Nguồn nội dung pháp lý / Legal sources: FACTS.md
""", "utf-8")
