# Tiến độ sửa tay chân toàn loạt phim (đêm 25 rạng 26/12/2026)

Yêu cầu của người dùng: sửa mọi lỗi tay chân ở TẤT CẢ các tập (kể cả ngoại truyện), gom video vào một nơi, gom mô tả vào một chỗ. Hai ảnh gửi kèm (tập ngoại truyện Remedy, tập 9 Quiet enjoyment) chỉ là ví dụ.

**Khung chung**: `films/linh-series/engine` (rig 3 lấy từ `films/linh-dau`, cộng phần thêm của các tập). Sửa ở đây rồi chạy `films/linh-series/tools/sync.sh [tập…]` để chép sang từng tập. Không sửa thẳng trong `films/linh-X/engine`.
Phần thêm đêm nay trong `chars.js`: `bigArm`, `sleevedArm` (tay lớn có tay áo), `fingerAt` (ngón tay bấm trúng điểm), `holdBig` (bàn tay cầm điện thoại, vẽ hai lượt), `holdSheet` (hai tay cầm mép giấy, bảng), `prone` (nằm chống cằm), `skinCol`, tay giơ cao đi bên ngoài mái tóc, tay cầm đồ thì ngón nằm trên đồ, vai áo vest liền thân.

**Dựng lại một tập**: âm thanh `bash` theo `films/X/build.sh` (events → score → mix), hình `core/render/video.mjs`, rồi `films/linh-silent/tools/master.sh`. Ảnh soi lỗi: `films/linh-series/tools/big.sh X <đầu tên ảnh> .55 9 216`.

| Tập | Lỗi đã thấy và sửa | Trạng thái |
|---|---|---|
| 1 Execute | từ điển không tay cầm, ngón tay che chữ "quyết", vệt tô nổi lệch dòng, thẻ cuối đè phụ đề; 26/12: thêm cảnh trại vịt (`farm`, `ask`) vì người dùng thấy khó hiểu ai bấm nhận tiền, cánh vịt bấm nút nay là của chính con vịt trong khung | xong, rà bản cuối sạch |
| 2 Without prejudice | đơn đòi bồi thường không tay giữ, tay đè lên chữ trên khiên, ngón tay rời đánh móng đỏ, tay cầm ly không có cánh tay, thẻ cuối đè phụ đề | xong, rà bản cuối sạch |
| 3 Time is of the essence | thẻ cuối đè phụ đề; tay chân đã dựng bằng rig 3 | xong, rà bản cuối sạch |
| 4 Consideration | bàn tay cầm hạt tiêu, hai cánh tay trao đổi, tay người ngoài hành tinh, bàn tay cầm điện thoại, mảng đen sau lâu đài; người chuyển động 24 hình/giây | xong, rà bản cuối sạch |
| 5 Act of God | ngón tay rời quanh điện thoại (2 cảnh), tay cụt cầm cuộn giấy, tay và tay áo trong cảnh góc máy 2, tay cầm bút, tờ giấy và bảng tên không ai cầm, tay áo Ông Trời | xong, rà bản cuối sạch |
| 6 Jointly and severally | ngón tay rời quanh điện thoại, tay cầm bút, Khoa ba tay trong kho, giấy của Minh, ví của Thầy, heo đất lơ lửng, tay cô Vy, ghế trạm xe cắt ngang người Linh | xong, rà bản cuối sạch |
| 7 Power of attorney | tay cầm bút (2 cảnh), tay đưa giấy, ngón bấm nút, tay thừa trên tay lái xe, kính lúp không ai cầm | xong, rà bản cuối sạch |
| 8 Liquidated damages | tay cầm bút hở cổ tay, cánh tay thò vào khung, Khoa mất tay khi gãi đầu | xong, rà bản cuối sạch |
| 9 Quiet enjoyment | cảnh ảnh 2 (tay Linh, tay Khoa cầm snack), ngón tay rời (5 cảnh), Linh nằm chống cằm, giấy 1996 | xong, rà bản cuối sạch |
| 10 Grace period | tay áo Ông Trời, bàn tay Ba cầm pin, Linh ôm nón bảo hiểm, tay lái xe máy, tay xé lịch, tay lắp pin, cây pháo Tết bị che; câu kết đổi từ "Hẹn bạn ở mùa sau" thành "Hẹn bạn ở tập sau", thẻ "Xem ở tập 11 nhé!" (26/12, người dùng chọn) | xong, rà bản cuối sạch |
| 11 Golden parachute | tay Sếp Tài cầm quyết định, tay xách cặp, Ba mất chân, bàn tay "đưa mẹ giữ cho", tay Ba trên ghế đá | xong, rà bản cuối sạch |
| 12 Blind trust | hai mẹ con nắm tay, tay mở hộp bánh, ly trà của Yên, máy tính của Minh không tay cầm, hộp bánh lơ lửng dưới tay cô Vy | xong, rà bản cuối sạch |
| 13 Silent partner | tay Yên đỡ ly, tay Thầy cầm ly, tay bé Na cầm máy quay | xong, rà bản cuối sạch |
| Ngoại truyện (7) | cảnh ảnh 1 (Remedy) hết lỗi khi thay khung; hóa đơn ở Invitation to treat, ngón bấm nút và tay cầm điện thoại ở Default, tay chắp khấn ở Good faith. Invitation to treat (26/12, người dùng góp ý): bụng no vẽ lại liền thân áo, có ở mọi cảnh sau khi uống; "mời chị ra giá" đổi thành "mời chị hỏi mua" | xong, rà bản cuối sạch |

**Âm thanh.** Khi dựng lại đêm 26/12, tiếng đám đông của tập 4, 5, 6, 7, 9, 10, 11, 12, 13 bị câm vì bản thu gốc không có trong git. Đã thu lại đúng lời, đúng giọng mẫu, đúng hạt giống, cất ở `crowd/` của từng tập và thay tiếng cho cả 9 tập (hình không nén lại). Bản tập 9 và 11 gửi trong đoạn chat lúc nửa đêm là bản thiếu tiếng, đừng dùng.

**Cách rà.** Mỗi bản cuối: một ảnh mỗi nửa giây (bản dựng lại lần hai: một ảnh mỗi giây), phóng to các tay đáng nghi, tìm khớp nhảy bằng `bones.mjs`, đo −14 LUFS, so độ dài hình và tiếng. Rà bằng ảnh tách từ phim, chưa có người xem liền mạch từ đầu tới cuối.

**Trang quản lý**: `trang/`, bản riêng tư trên claude.ai "Linh đi thực tập". 20 phim gốc tải từ trang khớp từng byte với bản cuối. Trang đang dùng 1.035 trong 1.074 MB, nên tập 14 chỉ vừa khi bỏ bớt bản xem thử hoặc nén lại các tập cũ.

**Con vịt ở cuối mỗi phim (26/12, người dùng yêu cầu).** Cả 20 phim có vịt với một thẻ riêng; bảng thẻ ở `GUIDE.md`, mã ở `engine/sign.js`. Đã gộp cả bản tập 1 có cảnh trại vịt (`claude/youthful-dirac-i2aczm`) và bản sửa Invitation to treat (`claude/bold-newton-eagl8h`). Hình và tiếng phải dựng lại cả 20 phim; trang quản lý chưa thay phim.

**Còn để bạn quyết**: các điều luật trong phim chưa so với văn bản gốc; logo DUE ở tập 3 chờ trường trả lời.
