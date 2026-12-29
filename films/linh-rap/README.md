# Sai Một Ly: Linh rap, 58 giây

Lời mới, khớp flow đo từ 0:00–0:56 của một bài mẫu người dùng gửi (105 BPM, 16 ô nhịp, 11–14 tiếng mỗi ô, cứ hai ô đổi một bộ vần). Không có âm thanh nào của bài mẫu trong thư mục này. **Beat và nét giai điệu đánh lại theo bài mẫu**, nên muốn đăng công khai thì phải xin phép chủ bài hát hoặc viết giai điệu khác (`P`, `chord` trong `synth.py`).

- `lyr.py`: lời và lưới 16 nốt của từng ô. `synth.py`: beat (808, trống, tiếng lead) tạo bằng mã.
- `rec.py`, `rec2.py`: thu giọng Linh, Khoa bằng VoxCPM2 (Apache-2.0; `tts_common.py` và `cast/` của loạt phim ở nhánh claude/dazzling-planck-n0amjq). Lượt đã chọn ở `takes/` (đổi sang `r/*.wav` trước khi trộn), chọn trong `pick.json`, giọng đè trong `dbl.json`.
- `align.py` (thời điểm từng chữ) → `warp.py` + `psola.py` (đặt nguyên âm lên nốt, phụ âm giữ tốc độ) → `select_.py` (chấm độ rõ) → `mix.py` (ra `pre.wav`).

## Bản 2 (`v2/`): giọng rap lại bằng ACE-Step 1.5 XL turbo (MIT)

Người dùng chê bản 1 là tái tạo thất bại. Bản 2 dùng giọng bản 1 làm nháp: mô hình "cover" chỉ giọng (`srcB.wav`, không nhạc), `cover_noise_strength` 0,25 (tự nhiên, luyến gần bài mẫu) đến 0,36 (rõ chữ nhất). 0 thì nuốt chữ, 0,5 thì còn như máy đọc. Chọn lượt tốt nhất cho từng hai ô bằng `score.py`, trộn bằng `mix2.py`.
Trên máy 15 GB không có card: chạy bfloat16 (sửa `init_service_orchestrator.py`, dòng chọn dtype cho cpu), bản XL phải qua `half.py` trước; khoảng 3 phút cho 40 giây.
Nhạc nền bản 2 tách từ file người dùng gửi, **không nằm trong git** và chỉ để nghe riêng.
