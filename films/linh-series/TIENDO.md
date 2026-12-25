# Tiến độ sửa tay chân toàn loạt phim (đêm 25 rạng 26/12/2026)

Yêu cầu của người dùng: sửa mọi lỗi tay chân ở TẤT CẢ các tập (kể cả ngoại truyện), gom video vào một nơi, gom mô tả vào một chỗ. Hai ảnh gửi kèm (tập ngoại truyện Remedy, tập 9 Quiet enjoyment) chỉ là ví dụ.

**Khung chung**: `films/linh-series/engine` (rig 3 lấy từ `films/linh-dau`, cộng phần thêm của các tập). Sửa ở đây rồi chạy `films/linh-series/tools/sync.sh [tập…]` để chép sang từng tập. Không sửa thẳng trong `films/linh-X/engine`.
Phần thêm đêm nay trong `chars.js`: `bigArm`, `sleevedArm` (tay lớn có tay áo), `fingerAt` (ngón tay bấm trúng điểm), `holdBig` (bàn tay cầm điện thoại, vẽ hai lượt), `holdSheet` (hai tay cầm mép giấy, bảng), `prone` (nằm chống cằm), `skinCol`, tay giơ cao đi bên ngoài mái tóc, tay cầm đồ thì ngón nằm trên đồ, vai áo vest liền thân.

**Dựng lại một tập**: âm thanh `bash` theo `films/X/build.sh` (events → score → mix), hình `core/render/video.mjs`, rồi `films/linh-silent/tools/master.sh`. Ảnh soi lỗi: `films/linh-series/tools/big.sh X <đầu tên ảnh> .55 9 216`.

| Tập | Lỗi đã thấy và sửa | Trạng thái |
|---|---|---|
| 1, 2, 3 | Linh cầm từ điển bằng hai tay, Sếp giữ mép đơn đòi bồi thường; phần còn lại đã dựng bằng rig 3 từ trước | sửa xong, chờ dựng |
| 4 Consideration | bàn tay cầm hạt tiêu, hai cánh tay trao đổi, tay người ngoài hành tinh, bàn tay cầm điện thoại, mảng đen sau lâu đài; người chuyển động 24 hình/giây | dựng xong, rà bản cuối sạch |
| 5 Act of God | ngón tay rời quanh điện thoại (2 cảnh), tay cụt cầm cuộn giấy, tay trong cảnh góc máy 2, tay cầm bút, tờ giấy và bảng tên không ai cầm, tay áo Ông Trời | dựng lại lần 2 (tay áo cảnh góc máy 2) |
| 6 Jointly and severally | ngón tay rời quanh điện thoại, tay cầm bút, Khoa ba tay trong kho, giấy của Minh, ví của Thầy, heo đất lơ lửng, tay cô Vy, ghế trạm xe cắt ngang người Linh | dựng lại lần 2 (ghế trạm xe) |
| 7 Power of attorney | tay cầm bút (2 cảnh), tay đưa giấy, ngón bấm nút, tay thừa trên tay lái xe, kính lúp không ai cầm | dựng xong, rà bản cuối sạch |
| 8 Liquidated damages | tay cầm bút hở cổ tay, cánh tay thò vào khung, Khoa mất tay khi gãi đầu | dựng xong, rà bản cuối sạch |
| 9 Quiet enjoyment | cảnh ảnh 2 (tay Linh, tay Khoa cầm snack), ngón tay rời (5 cảnh), Linh nằm chống cằm, giấy 1996 | dựng xong, rà bản cuối sạch |
| 10 Grace period | tay áo Ông Trời, bàn tay Ba cầm pin, Linh ôm nón bảo hiểm, tay lái xe máy, tay xé lịch, tay lắp pin, cây pháo Tết bị che | dựng lại lần 2 (cây pháo) |
| 11 Golden parachute | tay Sếp Tài cầm quyết định, tay xách cặp, Ba mất chân, bàn tay "đưa mẹ giữ cho", tay Ba trên ghế đá | dựng xong, rà bản cuối sạch |
| 12 Blind trust | hai mẹ con nắm tay, tay mở hộp bánh, ly trà của Yên, máy tính của Minh không tay cầm, hộp bánh lơ lửng dưới tay cô Vy | dựng lại lần 2 (hai lỗi cuối) |
| 13 Silent partner | tay Yên đỡ ly, tay Thầy cầm ly, tay bé Na cầm máy quay | dựng lại lần 2 (tay bé Na) |
| Ngoại truyện (7) | cảnh ảnh 1 (Remedy) hết lỗi khi thay khung; hóa đơn ở Invitation to treat, ngón bấm nút và tay cầm điện thoại ở Default | sửa xong, chờ dựng |

Ảnh bìa: cả 20 bìa một kiểu (`tools/cover.sh`), bìa tập 4 đến 8 làm mới. Trang quản lý: `trang/` (xem `trang/README.md`), đăng bản riêng tư trên claude.ai.
