# Sai Một Ly: Linh rap, 58 giây

Lời mới, khớp flow đo từ 0:00–0:56 của một bài mẫu người dùng gửi (105 BPM, 16 ô nhịp, 11–14 tiếng mỗi ô, cứ hai ô đổi một bộ vần). Không có âm thanh nào của bài mẫu trong thư mục này. **Beat và nét giai điệu đánh lại theo bài mẫu**, nên muốn đăng công khai thì phải xin phép chủ bài hát hoặc viết giai điệu khác (`P`, `chord` trong `synth.py`).

- `lyr.py`: lời và lưới 16 nốt của từng ô. `synth.py`: beat (808, trống, tiếng lead) tạo bằng mã.
- `rec.py`, `rec2.py`: thu giọng Linh, Khoa bằng VoxCPM2 (Apache-2.0; `tts_common.py` và `cast/` của loạt phim ở nhánh claude/dazzling-planck-n0amjq). Lượt đã chọn ở `takes/` (đổi sang `r/*.wav` trước khi trộn), chọn trong `pick.json`, giọng đè trong `dbl.json`.
- `align.py` (thời điểm từng chữ) → `warp.py` + `psola.py` (đặt nguyên âm lên nốt, phụ âm giữ tốc độ) → `select_.py` (chấm độ rõ) → `mix.py` (ra `pre.wav`).
