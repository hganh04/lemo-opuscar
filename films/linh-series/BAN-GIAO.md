# Bàn giao: làm tiếp "Linh đi thực tập" trên tài khoản hay máy mới

Bản này viết cho Claude ở một phiên mới, không có bộ nhớ và không thấy các đoạn chat cũ. Mọi thứ cần để làm phim như cũ nằm trong repo này. Ngày viết: 29/12/2026.

## 1. Bắt đầu

1. **Có đủ mã chưa?** Phải có `films/linh-series/GUIDE.md` và 29 phim trong `kiem/phim.txt`. Nếu phiên mở ở nhánh khác: `git fetch origin claude/dazzling-planck-n0amjq && git merge FETCH_HEAD`. Nhánh này gộp đủ mọi nhánh trước 29/12/2026; các nhánh `claude/…` cũ hơn chỉ để xem lại.
2. **Cài máy** (chạy nền): `bash films/linh-series/tools/moi.sh`. Lần thử 29/12/2026 trên máy trắng mất khoảng 5 phút, dùng 16 GB. Ngoài GitHub, PyPI và npm, môi trường phải cho phép `huggingface.co` và `us.aws.cdn.hf.co`. Xong thì in `MACHINE-READY`.
3. **Tự kiểm**: `bash films/linh-series/tools/kiem.sh`, khoảng 2 phút. Vẽ một khung của từng phim, dựng lại tiếng của từng phim rồi so với mẫu. Phải ra `ALL-SAME`. Chưa ra thì tìm lý do trước, đừng làm phim mới.
4. **Đọc** theo thứ tự: [`YEU-CAU.md`](YEU-CAU.md) (người dùng muốn gì, đã chê gì) → [`GUIDE.md`](GUIDE.md) (một tập được làm thế nào) → [`engine/RIG.md`](engine/RIG.md) (nhân vật) → [`TIENDO.md`](TIENDO.md) (lỗi đã gặp ở từng tập) → `styles/scifi-toon/STYLE.md` và `DIRECTOR.md`. Làm tập mới thì đọc thêm `films/linh-que/TREATMENT.md` (mùa "Đồng bào", tập 15 đến 20 viết lại ngày 2/1/2027; `films/linh-phim` là bản cũ nhại phim, người dùng đã bỏ).

Bằng chứng dựng lại được: ngày 29/12/2026, từ một máy trắng, phim Default (`linh-ngan/t61`) dựng lại từ mã nguồn trùng với bản đang đăng (SSIM 0,994, khung thấp nhất 0,983; tiếng trùng hoàn toàn), và giọng Linh thu câu mới được máy nghe lại đúng.

## 2. Làm một tập mới

Theo `GUIDE.md` mục 1 đến 6. Thứ tự: chọn từ (câu Linh đoán sai ở cuối tập trước) → `FACTS.md` → `TREATMENT.md` với ba cấu trúc → chép `films/linh-que/t17` (hoặc cả mùa) rồi `tools/sync.sh` → `lines.json`, thu giọng, nghe lại → `story.js`, `main.js` → soi từng cảnh (`look.sh`, `strip.sh`) → nhạc, tiếng, trộn → dựng → soi bản cuối mỗi nửa giây → giao phim, phụ đề, ảnh bìa, lời đăng → ghi `TIENDO.md`, bảng nhạc và bảng thẻ vịt trong `GUIDE.md` → thêm phim vào `kiem/phim.txt`, chạy `tools/kiem.sh --mau <phim>`.

- **Không bao giờ** vẽ nhân vật kiểu khác hay thiết kế giọng khác cho người đã có: hình ở `engine/`, giọng mẫu ở `cast/` của các tập.
- `films/` bị git bỏ qua: `git add -f`, không thêm `out/` và file mp4. Commit và push sau mỗi phần xong, vì máy ảo bị xóa khi phiên kết thúc.

## 3. Loạt phim đang ở đâu

Xong 20 tập và 9 ngoại truyện (Resolution và 8 phim trong `linh-ngan`), đều dùng khung nhân vật 4. Tập 15 đến 20 là mùa "Đồng bào" ở `films/linh-que/t15` … `t20` (viết lại ngày 2/1/2027, nhánh `claude/trusting-curie-e4snhx`); bản nhại phim ở `films/linh-phim` không dùng nữa. Nhạc, thế giới và thẻ vịt của từng phim: bảng trong `GUIDE.md`.

| Việc kế tiếp | Ghi chú |
|---|---|
| Tập 21 trở đi (mùa mới) | tập 20 khép mùa ở mâm Giỗ Tổ, Linh đoán đúng lần đầu; câu đoán sai để dành: White knight = "bạch mã hoàng tử". Mùa sau nên chờ số liệu TikTok của tập 15 đến 20 (biểu đồ giữ chân người xem) rồi mới chọn cách mở |
| Ngoại truyện Third party | người dùng muốn thử nhạc trend với meme |
| Ý khác | bộ clip phản ứng nền xanh |

**Lịch đăng** (mảng `LICH` trong `trang/goc.html`), 19:30 nếu không ghi khác: tập 1 ngày 30/12/2026, tập 2 ngày 31/12, Resolution 12:00 trưa 1/1/2027, tập 3 ngày 12/1, tập 4 ngày 15/1, rồi hai tập một tuần xen ngoại truyện, tập 11, 12, 13 đúng Mùng 1, 2, 3 Tết (6, 7, 8/2), tập 14 ngày 14/2. Tập 15 đến 20 (đề xuất, người dùng chưa chốt): 17 đúng 8/3 (tình mẹ), 20 đúng Giỗ Tổ 16/4/2027; 15 và 16 trước 8/3, 18 và 19 ở giữa. Mỗi tập xem riêng vẫn hiểu.

**Câu hỏi còn chờ người dùng**
- Dời tập 3 lên 5/1 và tập 4 lên 8/1 cho kín chỗ trống sau 1/1?
- Tập 3 dùng 8 giây giai điệu quảng cáo: đổi sang giai điệu tự viết trước ngày đăng?
- Tập 3 có logo trường: chờ trường trả lời thư (mẫu thư ở `kenh/trang`).
- Các điều luật trong `FACTS.md` của từng tập chưa so với văn bản gốc.

## 4. Những thứ không nằm trong git

| Thứ | Ở đâu, làm sao |
|---|---|
| Phim mp4 đã xong | trên trang riêng tư của tài khoản cũ. Người dùng tải về máy bằng nút "Tải phim gốc", hoặc dựng lại: `tools/sound.sh <phim>` rồi `tools/queue.sh <phim>` (vài phút một phim) |
| Tiếng của tập 3 | cần `linh-dau/t3/out/nen.wav`, lấy từ file quảng cáo của người dùng bằng `linh-dau/tools/tachloi.py` (cách làm ở đầu file đó). Không có file này thì hình vẫn dựng được, tiếng thì không: dùng bản mp4 đã tải, hoặc viết giai điệu mới trong `t3/score.py` |
| Bản thu gốc từng câu (`out/takes`) | không giữ. Giọng đã cắt nằm ở `voice/` của từng phim. Thêm câu mới vào tập cũ: `tools/addvoice.py` |
| Mô hình giọng, bộ nghe lại, bộ đổi giọng | `tools/moi.sh` tải lại |
| Trang quản lý phim, trang mở kênh | của tài khoản cũ, tài khoản khác không mở được. Mã nguồn ở `trang/` và `kenh/trang/` |

**Tập 15 đến 20 nằm ở trang riêng tư thứ hai** (từ 29/12/2026, vì trang cũ đã đầy): mã ở `trang2/`, cách làm ở `trang2/README.md`. Hai trang có đường dẫn sang nhau. Tập 21 trở đi cũng để ở trang này.

**Dựng lại trang quản lý ở tài khoản mới**: tạo trang mới (đừng dùng slug cũ trong `trang/README.md`), đưa phim lên từng phần dưới 32 MB như `tools/publish.sh` cắt, lấy danh sách file đã lên, chạy `trang/kho.py <danh sách>` để ghi `kho.json` mới, rồi `trang/ghep.py`. Mã file trong `kho.json` hiện tại chỉ đúng với trang cũ. Địa chỉ trang mở kênh trong `kenh/trang/sua-trang-phim.py` cũng phải đổi.
