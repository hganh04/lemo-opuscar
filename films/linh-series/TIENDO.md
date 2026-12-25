# Tiến độ sửa tay chân toàn loạt phim (đêm 25 rạng 26/12/2026)

Yêu cầu của người dùng: sửa mọi lỗi tay chân ở TẤT CẢ các tập (kể cả ngoại truyện), gom video vào một nơi, gom mô tả vào một chỗ. Hai ảnh gửi kèm (tập ngoại truyện Remedy, tập 9 Quiet enjoyment) chỉ là ví dụ.

**Khung chung**: `films/linh-series/engine` (rig 3 lấy từ `films/linh-dau`, cộng phần thêm của các tập). Sửa ở đây rồi chạy `films/linh-series/tools/sync.sh [tập…]` để chép sang từng tập. Không sửa thẳng trong `films/linh-X/engine`.
Phần thêm đêm nay trong `chars.js`: `bigArm`, `sleevedArm` (tay lớn có tay áo), `fingerAt` (ngón tay bấm trúng điểm), `holdBig` (bàn tay cầm điện thoại, vẽ hai lượt), `holdSheet` (hai tay cầm mép giấy, bảng), `prone` (nằm chống cằm), `skinCol`, tay giơ cao đi bên ngoài mái tóc, tay cầm đồ thì ngón nằm trên đồ, vai áo vest liền thân.

**Dựng lại một tập**: âm thanh `bash` theo `films/X/build.sh` (events → score → mix), hình `core/render/video.mjs`, rồi `films/linh-silent/tools/master.sh`. Ảnh soi lỗi: `films/linh-series/tools/big.sh X <đầu tên ảnh> .55 9 216`.

| Tập | Lỗi đã thấy và sửa | Trạng thái |
|---|---|---|
| 4 Consideration | đang soi | |
| 5 Act of God | ngón tay rời quanh điện thoại (2 cảnh), tay cụt cầm cuộn giấy, tay trong phim góc máy 2, tay cầm bút, tờ giấy và bảng tên tự đứng, tay áo Ông Trời | sửa xong, chờ dựng |
| 6 Jointly and severally | ngón tay rời quanh điện thoại, tay cầm bút, Khoa ba tay trong kho, giấy của Minh, ví của Thầy, heo đất lơ lửng, tay cô Vy | sửa xong, chờ dựng |
| 7 Power of attorney | tay cầm bút (2 cảnh), tay đưa giấy, ngón bấm nút, tay thừa trên tay lái xe, kính lúp không ai cầm | sửa xong, chờ dựng |
| 8 Liquidated damages | tay cầm bút hở cổ tay, cánh tay thò vào khung, Khoa mất tay khi gãi đầu | sửa xong, chờ dựng |
| 9 Quiet enjoyment | cảnh ảnh 2 (tay Linh, tay Khoa cầm snack), ngón tay rời (5 cảnh), Linh nằm chống cằm, giấy 1996 | đã dựng |
| 10 Grace period | tay áo Ông Trời, bàn tay Ba cầm pin, Linh ôm nón bảo hiểm, tay lái xe máy, tay xé lịch, tay lắp pin | sửa xong, chờ dựng |
| 11 Golden parachute | tay Sếp Tài cầm quyết định, tay xách cặp, Ba mất chân, tay vẫy "đưa mẹ giữ cho" | sửa xong, đang dựng |
| 12 Blind trust | hai mẹ con nắm tay, tay mở hộp bánh, ly trà của Yên | sửa xong, đang dựng |
| 13 Silent partner | tay Yên đỡ ly, tay Thầy cầm ly, tay bé Na cầm máy quay | sửa xong, đang dựng |
| Ngoại truyện (7) | cảnh ảnh 1 (t81 Remedy) đã hết lỗi khi thay khung | chưa soi hết |
| 1, 2, 3 | dựng bằng rig 3 ở nhánh `claude/loving-franklin-dcz7ft` | chưa soi |
