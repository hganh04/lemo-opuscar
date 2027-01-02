# Tiến độ sửa tay chân toàn loạt phim (đêm 25 rạng 26/12/2026)

Yêu cầu của người dùng: sửa mọi lỗi tay chân ở TẤT CẢ các tập (kể cả ngoại truyện), gom video vào một nơi, gom mô tả vào một chỗ. Hai ảnh gửi kèm (tập ngoại truyện Remedy, tập 9 Quiet enjoyment) chỉ là ví dụ.

**Khung chung**: `films/linh-series/engine` (rig 3 lấy từ `films/linh-dau`, cộng phần thêm của các tập). Sửa ở đây rồi chạy `films/linh-series/tools/sync.sh [tập…]` để chép sang từng tập. Không sửa thẳng trong `films/linh-X/engine`.
Phần thêm đêm nay trong `chars.js`: `bigArm`, `sleevedArm` (tay lớn có tay áo), `fingerAt` (ngón tay bấm trúng điểm), `holdBig` (bàn tay cầm điện thoại, vẽ hai lượt), `holdSheet` (hai tay cầm mép giấy, bảng), `prone` (nằm chống cằm), `skinCol`, tay giơ cao đi bên ngoài mái tóc, tay cầm đồ thì ngón nằm trên đồ, vai áo vest liền thân.

**Dựng lại một tập**: âm thanh `bash` theo `films/X/build.sh` (events → score → mix), hình `core/render/video.mjs`, rồi `films/linh-silent/tools/master.sh`. Ảnh soi lỗi: `films/linh-series/tools/big.sh X <đầu tên ảnh> .55 9 216`.

| Tập | Lỗi đã thấy và sửa | Trạng thái |
|---|---|---|
| 1 Execute | từ điển không tay cầm, ngón tay che chữ "quyết", vệt tô nổi lệch dòng, thẻ cuối đè phụ đề; 26/12: thêm cảnh trại vịt (`farm`, `ask`) vì người dùng thấy khó hiểu ai bấm nhận tiền, cánh vịt bấm nút nay là của chính con vịt trong khung; câu đố từng đọc "execute the agreement" hai lần, đã cắt còn một | xong, rà bản cuối sạch |
| 2 Without prejudice | đơn đòi bồi thường không tay giữ, tay đè lên chữ trên khiên, ngón tay rời đánh móng đỏ, tay cầm ly không có cánh tay, thẻ cuối đè phụ đề | xong, rà bản cuối sạch |
| 3 Time is of the essence | thẻ cuối đè phụ đề; tay chân đã dựng bằng rig 3 | xong, rà bản cuối sạch |
| 4 Consideration | dựng lại ngày 26/12 ở `films/linh-dau/t4` bằng bộ máy của tập 1 đến 3 (ánh sáng, ống kính, phụ đề, câu đố, nhạc mới); môn học đổi thành Luật Thương mại 2 (cả câu của Thầy cuối tập 3) | xem `linh-dau/t4` |
| 5 Act of God | ngón tay rời quanh điện thoại (2 cảnh), tay cụt cầm cuộn giấy, tay và tay áo trong cảnh góc máy 2, tay cầm bút, tờ giấy và bảng tên không ai cầm, tay áo Ông Trời | xong, rà bản cuối sạch |
| 6 Jointly and severally | ngón tay rời quanh điện thoại, tay cầm bút, Khoa ba tay trong kho, giấy của Minh, ví của Thầy, heo đất lơ lửng, tay cô Vy, ghế trạm xe cắt ngang người Linh | xong, rà bản cuối sạch |
| 7 Power of attorney | tay cầm bút (2 cảnh), tay đưa giấy, ngón bấm nút, tay thừa trên tay lái xe, kính lúp không ai cầm | xong, rà bản cuối sạch |
| 8 Liquidated damages | tay cầm bút hở cổ tay, cánh tay thò vào khung, Khoa mất tay khi gãi đầu | xong, rà bản cuối sạch |
| 9 Quiet enjoyment | cảnh ảnh 2 (tay Linh, tay Khoa cầm snack), ngón tay rời (5 cảnh), Linh nằm chống cằm, giấy 1996 | xong, rà bản cuối sạch |
| 10 Grace period | tay áo Ông Trời, bàn tay Ba cầm pin, Linh ôm nón bảo hiểm, tay lái xe máy, tay xé lịch, tay lắp pin, cây pháo Tết bị che; câu kết đổi từ "Hẹn bạn ở mùa sau" thành "Hẹn bạn ở tập sau", thẻ "Xem ở tập 11 nhé!" (26/12, người dùng chọn) | xong, rà bản cuối sạch |
| 11 Golden parachute | tay Sếp Tài cầm quyết định, tay xách cặp, Ba mất chân, bàn tay "đưa mẹ giữ cho", tay Ba trên ghế đá | xong, rà bản cuối sạch |
| 12 Blind trust | hai mẹ con nắm tay, tay mở hộp bánh, ly trà của Yên, máy tính của Minh không tay cầm, hộp bánh lơ lửng dưới tay cô Vy | xong, rà bản cuối sạch |
| 13 Silent partner | tay Yên đỡ ly, tay Thầy cầm ly, tay bé Na cầm máy quay | xong, rà bản cuối sạch |
| 14 Cooling-off period | tiền bán xe không sang tay Yên, lá thư chưa rời tay cô Vy đã nằm ở tay Thầy, tay Thầy không chạm ghi-đông, chữ điện thoại bị ngón tay che, bóng Yên trong vũng nước bị cắt đầu | xong, rà bản cuối sạch |
| Ngoại truyện (7) | cảnh ảnh 1 (Remedy) hết lỗi khi thay khung; hóa đơn ở Invitation to treat, ngón bấm nút và tay cầm điện thoại ở Default, tay chắp khấn ở Good faith. Invitation to treat (26/12, người dùng góp ý): bụng no vẽ lại liền thân áo, có ở mọi cảnh sau khi uống; "mời chị ra giá" đổi thành "mời chị hỏi mua" | xong, rà bản cuối sạch |

**Âm thanh.** Khi dựng lại đêm 26/12, tiếng đám đông của tập 4, 5, 6, 7, 9, 10, 11, 12, 13 bị câm vì bản thu gốc không có trong git. Đã thu lại đúng lời, đúng giọng mẫu, đúng hạt giống, cất ở `crowd/` của từng tập và thay tiếng cho cả 9 tập (hình không nén lại). Bản tập 9 và 11 gửi trong đoạn chat lúc nửa đêm là bản thiếu tiếng, đừng dùng.

**Cách rà.** Mỗi bản cuối: một ảnh mỗi nửa giây (bản dựng lại lần hai: một ảnh mỗi giây), phóng to các tay đáng nghi, tìm khớp nhảy bằng `bones.mjs`, đo −14 LUFS, so độ dài hình và tiếng. Rà bằng ảnh tách từ phim, chưa có người xem liền mạch từ đầu tới cuối.

**Trang quản lý**: `trang/`, bản riêng tư trên claude.ai "Linh đi thực tập". 20 phim gốc tải từ trang khớp từng byte với bản cuối. Dung lượng hiện tại: xem mục con vịt bên dưới.

**Con vịt ở cuối mỗi phim (26/12, người dùng yêu cầu).** Cả 20 phim có vịt với một thẻ riêng; bảng thẻ ở `GUIDE.md`, mã ở `engine/sign.js`. Nhánh `claude/eager-goodall-1wek7k` đã gộp `claude/youthful-dirac-i2aczm` (tập 1 có trại vịt), `claude/bold-newton-eagl8h` (Invitation to treat) và `claude/loving-franklin-dcz7ft` (tập 3, tập 4 mới ở `linh-dau/t4`). Cả 20 phim đã dựng lại và thay trên trang; mỗi phim được đo độ dài, −14 LUFS, và soi 14 khung cả phim cùng 7 khung ở đoạn cuối. Trang dùng 938 trong 1.074 MB; thêm tập 14 (120 MB) thì còn trống khoảng 15 MB, nên tập 15 cần dọn chỗ trước.

**Còn để bạn quyết**: các điều luật trong phim chưa so với văn bản gốc; logo DUE ở tập 3 chờ trường trả lời.

**Áo Khoa Luật ở mọi tập (26/12, người dùng yêu cầu).** Tập nào cũng có người mặc áo Khoa, xen với áo trường tùy cảnh; bảng phân áo là dòng `wardrobe(...)` đầu `main.js` của từng phim, cách làm ở mục "The shirts" trong `GUIDE.md`. Bản thử đầu ở tập 4 bị chê logo ngực áo "cứng cứng": chữ nay là nét vẽ cong theo ngực, rung cùng nét, kéo theo tay, có nếp vải. Góp ý tiếp theo cùng ngày: ở cảnh xa hai dòng "Trường Đại học Kinh tế", "Đại học Đà Nẵng" từng bị thay bằng nét gạch, nay luôn hiện đủ ba dòng, chữ to hơn; thẻ thực tập, ống nghe, miếng vá, vết trà sữa đều dời khỏi chữ. Thoại, nhạc, độ dài không đổi (events.json giống hệt). Riêng tập 4, cảnh lau bảng mở đầu sát huy hiệu sau lưng.

**Áo Khoa Luật may lại (27/12, người dùng chê bản đầu "nhìn xấu quá", chọn phương án A).** Vẫn trắng viền xanh, chữ bên ngực trái. Chữ dùng kiểu hẹp có sẵn nên không bị bóp méo, không chạy vào dưới tay áo; cổ, nẹp cúc, đường may vai, lai áo vẽ lại. Thẻ thực tập đeo dây hai bên và nằm dưới chữ, bảng tên LINH, ống nghe, miếng vá, vết trà sữa, tờ hợp đồng thuê ở tập 9 đều dời khỏi chữ; phụ đề hạ xuống dưới chữ ở 45 cảnh (đo bằng `tools/seen.mjs`). Cả 21 phim dựng lại; thoại, nhạc, độ dài không đổi. Phim nằm ở trang thứ ba "Linh đi thực tập: áo Khoa Luật mới", hai trang cũ giữ nguyên.

| Tập | Ai mặc áo Khoa | Ai mặc áo trường |
|---|---|---|
| 1, 2 | Linh (thẻ thực tập nằm dưới chữ) | |
| 3 | Linh ở xưởng, bãi biển, lớp; Khoa ở bệnh viện và lớp | Khoa, Minh ở xưởng và bãi biển; Linh ở bệnh viện (có logo DUE) |
| 4, 5 | Linh, Khoa, nửa lớp | Minh, nửa lớp |
| 6 | Khoa; Minh từ hôm sau; Linh ở sân | Linh từ hôm sau; Minh ở sân |
| 7 | Linh, Khoa, nửa lớp | Linh ở trạm xe buýt và lúc bị giật dây, Minh, cô Vy mười năm trước |
| 8 | Linh, Khoa | |
| 9 | Linh, Khoa | Minh |
| 10 | Minh | Khoa |
| 11 | Linh trên trời (kéo cắt dù, tấm dù mười lăm năm) | |
| 12 | Linh lúc giải nghĩa (buông tay hai bên cho lộ chữ trên ngực), Khoa ở cảnh gọi điện | Minh ở cảnh gọi điện |
| 13 | Khoa ở quầy trà sữa, sáu học trò trong 31 em | sáu học trò |
| 14 | Linh, Khoa ở quán | |
| Ngoại truyện | Invitation to treat, Third party, Remedy, Fair wear and tear: Linh (và Khoa); Frustration: Khoa, nửa lớp; Default: Khoa, Minh; Good faith: Khoa | Frustration, Default: Linh; Good faith: Minh |

## 27/12, buổi chiều: sửa theo lời người dùng sau khi xem lại cả loạt

Nhánh `claude/eloquent-galileo-swhcev` (nối tiếp `claude/modest-cannon-stis8u`).

| Tập | Người dùng thấy | Đã làm |
|---|---|---|
| 13 | "phần bắt đầu vẫn còn lộn xộn", kịch bản "không có logic ở nhiều chỗ" | Viết lại lần ba: việc gì cũng có nguyên nhân người xem đã thấy, mỗi lúc chỉ một câu hỏi. Thầy rót ly thứ hai trước mặt mọi người và nói để dành cho silent partner; thầy đi cắt bánh tét nên mới quay lại bắt gặp; ly trà tự vơi; cuốn sổ do Minh thấy cạnh ly; "góp vốn, chia lời" có hình; bỏ ý "ai quay phim"; thời gian chỉ đi một chiều sáng, chiều, tối. Bảng câu hỏi và chỗ trả lời: mục 8 trong `linh-silent/TREATMENT.md` |
| 23 tháng Chạp | "Thiếu ngoại truyện 23 Tết" | Phim mới `linh-ngan/t231`: Non-disclosure agreement, thẻ vịt KÍN MỎ, đăng thứ Bảy 30/1/2027 |
| 10, 11 | Sếp ở hai tập khác nhau | Cảnh cuối tập 10 dùng đúng Sếp Tài và chiếc dù vòm vàng "9999" của đầu tập 11 |
| 10 | Đoạn thầy trả lời mẹ Linh chưa hợp | Mẹ Linh mời thầy; hiện lên mẹ thầy năm đó: "Con ơi! Vào ăn đi con!"; rồi thầy mới "Dạ… con vô liền." |
| 9 | Một số cảnh chưa hoàn thiện | Cảnh ngã, dưới gầm giường, trượt chân, thìa rơi, vòi nước, kéo khóa, tia sáng: vẽ đủ người, đủ sàn, đủ đồ; đèn và cửa phòng vẽ lại. Lời và nhạc giữ nguyên |
| 5 | Dáng người kỳ | Người đúng tỉ lệ ở cảnh mở đầu, chân thẳng, tay thầy buông thẳng, tay cầm ly là tay của chính Khoa (từng dư một cánh tay), tay cầm điện thoại đủ hai tay. Lời và nhạc giữ nguyên |
| 6 | Sau "chị chọn thầy" bị cắt ngang | Thêm ba cảnh: thầy chạy trong hành lang, "Nhưng tôi… chọn thầy.", ứng dụng ngân hàng trừ 120 triệu, ĐÃ TRẢ ĐỦ |
| 8 | Chưa thấy người bí ẩn cứu Linh | Người bịt mặt có mặt từ vòng lặp đầu, đồng hồ rơi xuống chỗ trống; Linh hỏi thẳng ai trả giùm; Khoa nói ba câu ngắn theo thứ tự; cảnh mới TRỄ 1 PHÚT = CÒN SỐNG; cuối phim Linh nắm tay kéo Khoa |

**Công cụ mới.** `tools/addvoice.py <film> [id …]`: thu thêm vài câu cho một tập cũ (bản thu cũ không nằm trong git nên không chạy lại `voice.py` cho cả tập được). `tools/sfxfrom.py <film>`: tập dùng một tiếng lần đầu thì chép bản thu và nguồn từ tập khác.

**Ý để dành cho ngoại truyện Third party (người dùng, 27/12):** có thể dùng nhạc trend với meme để gây hài.

**Kiểm và giao (27/12).** Bảy phim dựng xong, mỗi phim soi một ảnh mỗi giây, đo độ dài hình và tiếng, đo −14 LUFS, cho máy nghe lại các câu mới trong bản trộn: tập 5 (135 giây), 6 (133), 8 (171), 9 (154), 10 (193), 13 (173), ngoại truyện 23 tháng Chạp (49). Chưa có người xem liền mạch từ đầu tới cuối. Ngoại truyện đã lên trang quản lý, lịch 30/1/2027; sáu tập còn lại trên trang vẫn là bản cũ, chờ người dùng đồng ý cho xóa file cũ (cách thay: mục "Waiting" trong `trang/README.md`).

**Cần người biết luật xem lại**: khoản 2 Điều 387 Bộ luật Dân sự 2015 trong ngoại truyện mới (đọc qua kết quả tìm kiếm, chưa so văn bản gốc).

**Sửa lần hai cùng ngày (27/12, người dùng xem xong và góp ý):**
- Tập 8: lúc đồng hồ rơi trúng Khoa, Linh hét "KHOAAAAA!" (cảnh mới `scream`).
- Tập 10: thầy đáp "Dạ… con vô liền!" (câu cũ "con về liền" sai ngữ cảnh, vì mẹ gọi vào ăn).
- Tập 5: "Act of God" từng mất chữ "Act" ở câu của Linh và Ông Trời, đã thu lại; thêm cảnh chạy về lớp hỏi "Thầy ơi! Sao thầy hủy đơn của tụi em?", thầy giả bộ "Hủy… đơn nào ta?" rồi mới bị vạch ra.
- Công cụ mới: `tools/enhead.py` thay riêng cụm tiếng Anh ở đầu một câu cũ khi bản thu gốc không còn.

**Khung nhân vật 4 (27/12, tối; người dùng: "nhìn cái tay méo cái người chán luôn").** Ở khung cũ, khi thân xoay từ .6 tới 1 thì hai vai trượt vào giữa ngực rồi đi qua nhau, nên cả hai tay mọc ra giữa áo và che chữ Khoa Luật. Nay vai là hai điểm trên một lồng ngực xoay thật. Đã chép vào mọi tập bằng `sync.sh`, soi một khung mỗi cảnh ở đủ 14 tập và 8 ngoại truyện. Cách thử: `test.html?v=10` và `?v=11`, ghi ở `engine/RIG.md`.

**Tập 9, sửa theo góp ý cùng lúc:**
- "Im lặng như vậy, đủ rồi nha!" bị đọc thành "I am lặng". Đổi thành "Nãy giờ im lặng đủ rồi nha!". Đừng để câu nào bắt đầu bằng chữ "Im".
- Cô Sáu đổi thành **cô Ba** (tên cũ trùng tên người thật ở Khoa). Trong mã vẫn là `sau`. Răng vàng nay là một chiếc trong hàm, không phải miếng vuông đè lên miệng.
- Bỏ phần "thi nốt câu cuối": không khớp với chuyện của Yên ở tập 13 và 14. Thay bằng cô Ba cãi "Quiet gì đó… là cấm ồn!", Yên "Cô hiểu sai rồi cô ơi.", và thầy hỏi "Ba chục năm qua, cậu chờ ai vậy?", Yên "Chờ một người tới trễ. Mà… tới rồi."
- Vali để cạnh chân; ngón tay "suỵt" đặt đúng môi.
- Tập 14, cảnh 00:00: tay thầy nắm đúng ghi đông.

**Dựng lại cả loạt (27/12, đêm).** Cả 14 tập và 8 ngoại truyện đã dựng lại với khung nhân vật 4 và gửi người dùng. Mỗi phim đo độ dài hình và tiếng, âm lượng khoảng −14 LUFS, và soi ảnh rải đều cả phim. Các câu mới ở tập 5 và 10 được máy nghe lại trong bản trộn. Tiếng hét ở tập 8 là giọng máy kéo dài, cần tai người nghe. Trên trang quản lý vẫn là phim cũ: cách thay ở `trang/README.md`.

## 27 và 28/12/2026: tập 8, Khoa kể lại

Nhánh `claude/serene-gauss-9wv381` (gộp `claude/eloquent-galileo-swhcev`, khung nhân vật 4). Theo lời người dùng, Khoa diễn hai ảnh phản ứng quen thuộc (soi 14.000.605 tương lai, rồi giơ một ngón tay), tóc để bình thường, và đoạn này phải hợp logic. Trong kịch bản mới nó trả lời câu "sao phải làm Linh trễ?": bốn cảnh `ask`, `scan`, `one`, `real` sau `deal`, bốn câu mới m1 đến m4. Bảng TRỄ 1 PHÚT = CÒN SỐNG chuyển vào cảnh `one`; cảnh `saves` và câu f5 "Tao thử một nghìn lần…" được thay, câu f2 về lại trên nền một nghìn buổi sáng (`thousand`) để phim không quá 3 phút (YouTube Shorts). Hình vẽ ở `films/linh-liquidated/meme.js`.

## 28/12/2026: tập 1, mở đầu mới và meme

Nhánh `claude/charming-cannon-y0locj` (nối tiếp `claude/serene-gauss-9wv381`). Người dùng muốn tập 1 mở đầu thật ấn tượng vì là phim đầu của cả chuỗi, và thêm meme hài cả trong hình lẫn trong lời.
- Mở đầu mới (`t1/open.js`): mặt anh khách trong lưỡi rìu, rìu chém xuống thì phim đứng hình, Linh tự giới thiệu, 11 cảnh của tập 2 đến 12 cắt theo nhịp trống, tên phim. Thay hai cảnh `block`, `hood`.
- Meme (`t1/meme.js`): EXE + CUTE (`math`), "Đọc STK đây" (`call`), máy quay giật ba nấc vào mặt vịt (`ask`), vịt đeo kính đen khiêng "sự nghiệp của Linh" (`coffin`), "Mọi thứ vẫn ổn" (`fine`). Mọi hình đều tự vẽ, nhạc tự viết, không dùng clip hay nhạc gốc. Bảng lý do từng meme: `linh-dau/TREATMENT.md`.
- Khung hình của các tập khác trong đoạn giới thiệu nằm ở `t1/clips/`; tập nào vẽ lại cảnh đó thì chạy lại `t1/clips.sh`. Tham số mới `?nocap=1` tắt phụ đề khi xuất ảnh.
- Phim dài 175,75 giây, vẫn dưới 3 phút của YouTube Shorts.

## 28/12: tập 3 có cảnh múa sữa và cà phê

Người dùng gửi quảng cáo Sữa Đặc Ngôi Sao Phương Nam và nhờ thêm vào đoạn "thời gian là tinh hoa": Linh thay cô gái sữa, Khoa thay chàng cà phê, nhạc của quảng cáo, rồi "dj tắt" và quay lại chủ đề. Bốn cảnh mới giữa `perfume` và `typo`: `sniff`, `dance`, `dj`, `awk` (`linh-dau/t3/caphe.js`); hai câu mới k1 (Khoa), k2 (Minh); bỏ cái hắt xì của Khoa vì giờ con vịt tắt nhạc đã đánh thức hai bạn.

- **Sửa lần hai (28/12, người dùng xem xong góp ý "tạo hình của linh và khoa đoạn đó xấu", "linh và khoa nắm tay thôi", "nhạc không lời nhưng vẫn nhạc đó")**: hai bạn có dáng múa riêng ở `linh-dau/t3/dancers.js` (váy sữa, áo choàng cà phê, mắt có màu, tay thon; ảnh mẫu `t3/mau.html`); bỏ cảnh ôm, cả trong mơ lẫn ở xưởng chỉ nắm tay; bỏ lời hát và phụ đề lời; giọng hát tách ra bằng `linh-dau/tools/tachloi.py`, giai điệu do violin và sáo chơi.
- **Bản quyền**: nhạc nền vẫn là của quảng cáo, chưa có phép. Bản thu không đưa lên git (`linh-dau/t3/out/nen.wav`, thiếu thì `score.py` báo cách làm lại). Lời đăng tập 3 trong `trang/goc.html` đã ghi nguồn, đã có trên trang.
- Khung chung: `C.hairLd` (màu tối phía trong tóc Linh) để đổi màu tóc trong một cảnh; `addvoice.py` chạy được cho các tập trong `linh-dau`; `credits.py` thêm phần ghi trong `CREDITS.them`.
- Trang quản lý: đã thay tập 3 mới ngày 28/12, theo lời người dùng (phim, bản xem thử, ảnh bìa, nguồn nhạc).

## 28/12/2026: tập 5, Cóc cười vào mặt Linh

Nhánh `claude/awesome-rubin-opc65l` (nối tiếp `claude/serene-gauss-9wv381`). Người dùng gửi clip con cóc ngồi lì rồi phá lên cười và nhờ thêm vào "tập cóc kiện trời". Làm ba bản:

| Bản | Người dùng nói | Bài học |
|---|---|---|
| 1. Mượn nhịp, tự chế thêm cảnh đùa | "phải tái tạo như video chứ làm này miễn cưỡng quá" | Giữ đúng động tác, bối cảnh, góc máy, độ dài, nhịp tiếng của clip |
| 2. Đồ từng nét theo clip | "tạo hình cóc xấu dữ", và muốn giữ câu "Còn ngươi, có ai?" | Động tác lấy của clip, còn nhân vật phải vẽ cho đẹp: mắt to luôn thấy, màu tươi, tay chân tròn |
| 3. Cóc thiết kế lại (`linh-act-of-god/coc.js`) diễn đúng động tác clip; trả lại cảnh `allies` với câu của Cóc | bản giao | Vẽ bảng tạo hình (`test-coc.html`) trước khi đưa vào phim |

- Cảnh mới: `meme` (clip), `allies` (cọp, gấu, ong), `flat` (Linh liếc Khoa, Khoa giơ tay). Cuối phim cóc thấy thẻ của vịt rồi cười lại.
- Tiếng cười: hai lượt thu giọng máy, ghép theo nhịp và cao độ của clip (`audio/cuoi.py`); giọng Cóc: `coc` trong `cast/`. Không dùng hình hay tiếng của clip.
- Phim dài 153,3 giây, −14,3 LUFS. Người dùng đã duyệt; tập 5 trên trang quản lý đã thay bằng bản này, kèm ảnh bìa mới.

## 28/12/2026: tập 4, thử meme "dự án ma"

Người dùng hỏi cách đưa meme vào phim, rồi chọn làm thử ở tập 4. Câu của Linh "Tức là trà sữa… vẫn chưa có." đổi thành "Tức là trà sữa của thầy… là dự án ma!" (thu lại, câu h5 và h6). Hai cảnh mới: `ma` (khu đất trống, biển DỰ ÁN MA, con ma trà sữa) và `caught` (về lớp, thầy đang hút thì cả lớp nhìn); con ma bay qua cửa sổ ở cảnh `window`. Hình ở `films/linh-dau/t4/ma.js`, nhạc ở mục 7 của `t4/score.py`. Phim dài 150 giây. Nhánh `claude/relaxed-babbage-kl4yo8`. Người dùng xem bản thử rồi bảo thay: phim đã nằm trên trang "áo Khoa Luật mới" từ 28/12, 4 giờ 31 UTC.

## 28/12/2026: ngoại truyện Tết dương của tập 2, Resolution (đăng 1/1/2027)

Nhánh `claude/bold-ritchie-tllnka`: gộp đủ các nhánh tập 1 (`charming-cannon`), 3 (`dazzling-einstein`), 4 (`relaxed-babbage`), 5 (`awesome-rubin`) và kênh (`epic-meitner`), rồi thêm phim mới ở `linh-dau/t21`. Bốn tập đó chưa dựng lại sau khi gộp; phần gộp chỉ đụng khung chung `chars.js` (ly cầm cạnh người, dùng cho logo kênh).

- Người dùng chọn từ Resolution nhưng thấy ý đầu (nghị quyết công ty) "hơi nặng nề ở cái làm việc"; muốn không khí năm mới, pháo hoa ở Big Ben, quảng trường ở Mỹ, cuối phim có ý nghĩa rồi dẫn qua tập 3, dưới 3 phút.
- Chuyện: Linh viết "Năm mới, mình bỏ trà sữa"; lá thư hiểu "mình" là cả thế giới, đem đi biểu quyết. Đúng 0 giờ đồng hồ nào cũng giơ tay. Linh cưỡi con vịt đuổi theo nửa đêm từ Đà Nẵng tới New York, quên mất Khoa đang chờ với hai ly trà sữa. Ý nghĩa: "Giao thừa lỡ ở đây thì còn chỗ khác. Còn người chờ mình, thì chỉ có một thôi."
- Dẫn sang tập 3: Mr Carter nhắc giao 300 áo thứ Hai 8 giờ, "Time is of the essence".
- Manh mối: hai ly của Khoa, vết trà sữa trên áo Khoa (do Linh phun), điện thoại có cuộc gọi nhỡ của Khoa và tin của MẸ (tập 10), Mr Carter ở quảng trường.
- **Sửa cùng ngày**: bản đầu Linh cưỡi rồng của Cầu Rồng. Người dùng: "cưỡi con khác đi vì cầu rồng ở đà nẵng là biểu tượng linh thiêng nên xây dựng tập này nó nghiêm chút thôi". Nay con vịt uống trà sữa rồi lớn lên chở Linh; rồng nằm yên trên cầu, phun lửa lúc giao thừa, Linh cúi đầu chào khi bay qua. Câu g2 thu lại: "Vịt ơi! Đi New York!".
- **Mắt rồng** (cùng ngày): người dùng: "mắt rồng không có tim - fix xong tự cập nhật vào". Mắt Cầu Rồng thật có hình trái tim. Cầu Rồng nay là một bộ vẽ chung, `engine/caurong.js`: cả con mắt là một trái tim, thấy rõ cả khi nhìn xa. Tập 1 (cảnh `fly`, cửa sổ văn phòng, trại vịt) thay con rồng ngộ nghĩnh mắt tròn bằng bộ vẽ này, cầu liền từ bờ này sang bờ kia, bỏ hiệu ứng giật hình khi rồng phun lửa. Cả tập 1 lẫn Resolution dựng lại.
- Trang quản lý có đủ phim (bản nén 37 MB), lời đăng, ảnh bìa và lịch của phim này (mã 2-1) từ 14:17 UTC.

## 28/12: thay 17 phim còn lại trên trang quản lý

Người dùng nhờ "Cập nhật dùm tôi nhé". Dựng lại từ mã nguồn khung nhân vật 4 và thay trên trang: tập 2, 6, 7, 9, 10, 11, 12, 13, 14 và 8 ngoại truyện, kèm ảnh bìa, câu đố tập 13, "cô Ba" ở bình luận ghim tập 9, độ dài phim trong lịch. Mỗi phim soi 60 ảnh rải đều, đo độ dài hình và tiếng, âm lượng −14,0 tới −14,7 LUFS; file trên trang khớp từng byte với bản dựng. Chưa có người xem và nghe liền mạch. Tập 2 dựng thêm một lần vì cửa sổ văn phòng còn Cầu Rồng kiểu cũ (mắt tròn). Trên trang không còn phim cũ nào.

## 29/12/2026: gom về một nhánh để chuyển sang tài khoản mới

Nhánh `claude/dazzling-planck-n0amjq` gộp ba nhánh mới nhất (`claude/bold-ritchie-tllnka`, `claude/wonderful-knuth-d6oocn`, `claude/epic-meitner-uqct6v`), trong đó có đủ mọi nhánh trước. Khung chung đã chép lại vào mọi tập (chỉ có phần thêm, hình không đổi).

- Mới: `BAN-GIAO.md`, `YEU-CAU.md`, `tools/moi.sh` (cài máy bằng một lệnh), `tools/kiem.sh` (so một khung hình và mức âm thanh của cả 23 phim với mẫu trong `kiem/`).
- Đã thử trên máy trắng: dựng lại trọn phim Default, so với file đang trên trang: SSIM 0,994, tiếng trùng hoàn toàn. 22 phim còn lại: vẽ một khung mỗi phim, dựng lại tiếng (trừ tập 3, thiếu `nen.wav`), chưa dựng trọn phim.

## 29/12: mùa điện ảnh, tập 15 đến 20 (`films/linh-phim`, nhánh `claude/vibrant-cori-26j03z`)

Người dùng: "làm đến tập 20 luôn", "kịch bản phải có logic để hút người xem hơn nữa", "làm meme với các reference ở các movie nổi tiếng", vì các tập đã đăng "có 2K view tiktok, quá thảm hại". Cách làm mới ghi ở `GUIDE.md` (mục 1, "From episode 15 on") và `linh-phim/TREATMENT.md`.

**Lỗi đã thấy và sửa trước khi giao**

| Tập | Lỗi | Sửa |
|---|---|---|
| tất cả | phụ đề ở nhiều cảnh nằm dưới y 1600, TikTok viết tên và mô tả đè lên | `A.tikTok()` giữ phụ đề trên y 1600; người và vịt dời lên; đo bằng `tools/dung.mjs` |
| tất cả | chữ đang nói phồng to đè chữ bên cạnh | `pop_`, `gap` trong `captions()` |
| tất cả | ảnh bìa: lưới trang cá nhân TikTok cắt 3:4 mất dòng đầu | chữ dời vào khoảng y 240 đến 1680 |
| 15 | cảnh 47 trang bắt đầu bằng nền trống | trang 47 có ngay từ đầu |
| 16 | "Váy nào" đọc thành một từ không hay; "Ba ép" thành "Bà ép"; "Tới con" thành "Tới còn" | viết lại câu, thu lại |
| 17 | câu mở đầu "Trong năm giây, đếm xem" không nghe ra | "Đố bạn, đếm được mấy con cá! Năm giây, bắt đầu!" |
| 18 | "Ly thứ ba" không nghe ra | "Uống hết ly thứ ba." |
| 19 | anh Bảo Mật có ba cánh tay lúc chụp cổ áo Linh | bỏ cánh tay vẽ rời, dùng tay của chính anh |
| 20 | cảnh xông trận chậm, đứng yên hai giây | ba nhịp: lao về phía mình, robot lao tới, hai bên đâm vào nhau |

**Kinh nghiệm thu giọng.** Tiếng Việt miền Nam của VoxCPM2 hay lệch dấu ở chữ đầu câu và câu dưới ba chữ. Cho máy nghe lại mọi câu (`hear.py`), câu nào sai nghĩa thì viết lại dài hơn một chút, đổi chữ đầu câu, rồi mới thu hạt giống khác. Đừng chạy việc nặng khác lúc đang thu: bốn luồng của mô hình phải chờ nhau, chậm đi mười lần.

**Kiểm và giao (29/12).** Sáu phim: tập 15 (106 giây), 16 (110), 17 (87), 18 (95), 19 (79), 20 (100). Mỗi phim soi một ảnh mỗi nửa giây ở lượt dựng đầu, sửa, dựng lại rồi soi lại các cảnh đã sửa; độ dài hình và tiếng khớp, khoảng −14 LUFS, không có đoạn hình đứng quá 2,2 giây; máy nghe lại trọn sáu bản trộn và nhận ra gần hết lời. Đồ cầm trên tay đã dời khỏi chữ Khoa Luật. Chưa có người xem liền mạch từ đầu tới cuối, và chưa có tai người nghe nhạc. Phim, ảnh bìa, phụ đề, lời đăng đã gửi trong đoạn chat; chưa đưa lên trang quản lý (trang gần đầy, cần người dùng cho xóa file cũ).

**Cần người biết luật xem lại**: Điều 127, 132, 150, 427 Bộ luật Dân sự 2015 và Điều 188 Bộ luật Tố tụng dân sự 2015 (đọc qua kết quả tìm kiếm, chưa so văn bản gốc).

**Bản 2 của tập 15 đến 20 (29/12, theo lời người dùng).** Mỗi tập thêm cảnh `title` 3 đến 5 giây sau cảnh mở đầu: logo "LINH ĐI THỰC TẬP", số tập, thuật ngữ, giọng người dẫn đọc (tập 20: không ai đọc nên Linh tự đọc, Ông Trùm đứng sau huýt sáo). Tập 16: đoạn bò dưới tà váy vẽ lại bằng `engine/truon.js`, thêm bảng "CÒN 40 MÉT NỮA…". Các cảnh khác giữ nguyên hình cũ (`tools/chen.mjs`). Độ dài mới: 110, 115, 91, 99, 82, 105 giây.

**Đưa lên trang (29/12, 16 giờ UTC).** Người dùng nói "Đưa lên hết cho tôi". Trang cũ chỉ còn trống khoảng 0,9 MB nên sáu tập nằm ở trang riêng tư mới "Linh đi thực tập: tập 15 đến 20" (mã ở `trang2/`), không xóa gì ở trang cũ. Đã so từng byte: ghép các phần lại ra đúng sáu phim đã giao; đã bấm thử các nút xem, tải phim, đánh dấu trên bản chạy ở máy với đúng các file đó. Chưa bấm thử trên claude.ai bằng tài khoản người dùng.

**Ảnh bìa 15–20 vẽ lại (29/12, 17 giờ 52 UTC).** Người dùng thấy bìa mùa này khác 15 tập đầu. Lỗi: chữ bị kéo xuống, bảng tên nhỏ, thiếu thuật ngữ, mỗi tập một màu bảng. Nay `A.cover` vẽ y như `cover.html`, bảng xanh cho cả sáu; bìa TikTok của tập 16–20 cũng đổi sang bảng xanh; tập 17 lấy khung khác để thấy mặt Linh và chữ trên áo. Đã thay trên trang, phim không đổi (kiem.sh sáu tập ra ALL-SAME).

## 2/1/2027: tập 15 đến 20 viết lại, mùa "Đồng bào" (`films/linh-que`, nhánh `claude/trusting-curie-e4snhx`)

Người dùng bỏ mùa nhại phim (lời đầy đủ ở cuối `YEU-CAU.md`). Kịch bản, hình, nhạc, giọng làm mới hết; `films/linh-phim` chỉ còn để xem lại. Cách làm: `linh-que/TREATMENT.md` và mục "From episode 15 on" trong `GUIDE.md`.

**Lỗi đã thấy và sửa trước khi dựng**

| Tập | Lỗi | Sửa |
|---|---|---|
| tất cả | hai tay đặt trước bụng che chữ trên áo Khoa | tay chắp thấp, dưới dòng chữ cuối: `armL: { h: [46, 106] }, armR: { h: [-46, 102] }`. Đặt `h: [8, 104]` thì thành chống nạnh |
| 16, 18, 19 | điện thoại, sổ điểm danh, tờ giấy cầm ngay giữa: bàn tay như dán lên mặt trước, cánh tay bị che | vật dời lên để bàn tay nằm ở mép dưới, thấy cả cẳng tay |
| 15, 16 | điện thoại to lấp màn hình, phụ đề đè lên ô nhắn tin | máy nhỏ và cao hơn: đáy máy trên y 1510 |
| 15 | ba khúc xương "BA THƯƠNG CON" vẽ như cuộn giấy | xương thật bốn mấu, đủ rộng cho chữ (`xuongTo`) |
| 15 | tờ giấy của chị Vy bị cắt ở mép phải | chị Vy dời sang trái, giấy nhỏ lại |
| 18 | cô giáo năm 2013 tóc đã bạc, khó hiểu là chuyện cũ | `co0`: tóc đen |
| bìa | thẻ chữ của cảnh lộ ra sau tiêu đề | `K.card.off` khi vẽ bìa |

**Giọng.** "Con ăn cơm chưa con?" (câu chính của tập 15) bản đầu nghe thành "Còn này cung": thu bốn bản, chọn bản 4. "Ba" ở đầu câu hay thành "Bà". Câu nào sai nghĩa thì thu thêm hạt giống rồi cho máy nghe lại: danh sách đã chọn nằm ở `picks.json` của từng tập.
