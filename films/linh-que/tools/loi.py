"""loi.py: the posting texts of episodes 15 to 20 -> tNN/loi-dang.md (YouTube, TikTok, Facebook, the pinned comment)"""
from pathlib import Path
B = Path(__file__).resolve().parents[1]
E = {
 "t15": dict(n=15, term="Skeleton argument", film="The Shining", yt="Sếp bắt nộp BỘ XƯƠNG trước 8 giờ sáng?!", tt="Sếp giao “skeleton argument”, Linh đi kiếm… bộ xương thật 💀 Ai dè bộ xương biết cãi!", s="Vụ kiện Đế Chế Trân Châu bắt đầu. Chị Vy cần một bản “skeleton argument” trước 8 giờ sáng, và nửa đêm có ai đó tới gõ cửa… bằng rìu.", m="“Skeleton argument” là bản tóm tắt lập luận nộp cho tòa đọc trước phiên xử, thường gặp ở Anh và một số nước theo thông luật. Chữ “skeleton” là bộ khung: chỉ giữ phần xương, bỏ hết phần mỡ. Ở Việt Nam, giấy tờ gần nghĩa nhất là bản luận cứ của luật sư.", tag="#skeletonargument #theshining", pin="Đố bạn: hồi hôm Khoa ngủ quên, vậy ai gửi bộ xương tới? 💀 Xem lại tấm ảnh trên tường ở giây đầu nha.", mu="Nhạc viết riêng: đàn harpsichord, theremin, trống swing."),
 "t16": dict(n=16, term="Under duress", film="The Godfather (Bố Già)", yt="Linh chui xuống VÁY CÔ DÂU tìm bằng chứng?!", tt="Ông Trùm đưa một lời đề nghị không thể từ chối. Linh: “Dạ thôi, em từ chối ạ.” 😇", s="Ông Trùm ép chú Tư bán quán. Chị Vy bảo tìm bằng chứng chú ký “under duress”, còn Linh nghe thành… “under the dress”.", m="“Under duress” là bị đe dọa, bị ép buộc. Theo Bộ luật Dân sự 2015, giao dịch xác lập do bị đe dọa, cưỡng ép có thể bị yêu cầu tòa tuyên vô hiệu, và quyền yêu cầu đó có thời hiệu hai năm. Vì vậy có chữ ký thật chưa chắc đã là tự nguyện.", tag="#underduress #thegodfather #bogia", pin="Câu “em từ chối” của Linh, bạn đã dám nói với sếp chưa? 😅", mu="Nhạc viết riêng: điệu valse mandolin kiểu Sicily, rồi drill 140."),
 "t17": dict(n=17, term="Red herring", film="Thám tử lừng danh Conan", yt="THỬ THÁCH: đếm xem có mấy con cá trong 5 giây!", tt="Thử thách 5 giây: đếm xem có mấy con cá 🐟 Đếm đúng rồi mà vẫn bị lừa!", s="Bạn đếm đúng số cá chưa? Khoan đã… có chuyện vừa xảy ra ngay trước mắt bạn mà bạn không thấy.", m="“Red herring” (nghĩa đen: cá trích đỏ) là dấu vết giả, làm người ta nhìn sai chỗ. Trong đề thi luật, đó là chi tiết đưa vào để đánh lạc hướng; trong tranh luận, đó là chuyện lạc đề để lái người nghe đi chỗ khác.", tag="#redherring #conan #thuthach", pin="Thật lòng đi: lần đầu xem, bạn có thấy anh shipper không? 👀 Có thấy chị Vy nhìn bạn không?", mu="Nhạc viết riêng: jazz fusion, kèn, bass vỗ, guitar wah."),
 "t18": dict(n=18, term="Time-barred", film="Interstellar", yt="Uống 3 ly trà sữa, mất 3 NĂM cuộc đời?!", tt="Vô quán bar tính giờ, uống có ba ly mà mất ba năm 🥤⏳ Đoạn Khoa ngồi chờ… thương quá trời.", s="Hôm nay phải nộp đơn. Linh ghé “quán bar tính giờ” uống ba ly miễn phí. Một ly bằng một năm…", m="“Time-barred” là hết thời hiệu: để quá lâu thì mất quyền yêu cầu tòa giải quyết. Theo Bộ luật Dân sự 2015, thời hiệu yêu cầu tòa tuyên giao dịch vô hiệu do bị đe dọa, cưỡng ép là hai năm. Có lý mà nộp trễ thì vẫn có thể thua.", tag="#timebarred #interstellar", pin="Nếu gửi được một tin cho mình của ba năm trước, bạn sẽ viết gì? 📚", mu="Nhạc viết riêng: đàn ống nhà thờ, tiếng tích tắc, piano."),
 "t19": dict(n=19, term="Survival clause", film="Squid Game (Trò chơi con mực)", yt="Hợp đồng CHẾT rồi, điều khoản này vẫn SỐNG?!", tt="Trò chơi sinh tồn phiên bản hợp đồng: điều khoản nào nhúc nhích là bị loại 🔺⚪🟥", s="Ông Trùm chấm dứt hợp đồng để lấy công thức của chú Tư. Các điều khoản phải chơi một trò chơi sinh tồn. Ai còn đứng tới cuối?", m="“Survival clause” là điều khoản vẫn còn hiệu lực sau khi hợp đồng chấm dứt, thường gặp ở bảo mật, bồi thường, giải quyết tranh chấp. Hợp đồng hết, nhưng lời hứa giữ bí mật có thể vẫn còn.", tag="#survivalclause #squidgame", pin="Linh nghe giọng Ông Trùm thấy quen quá. Bạn đoán ra ai chưa? 🎤 (Gợi ý: xem lại cuối tập 15, 16, 17, 18.)", mu="Nhạc viết riêng: sáo recorder lệch tông, hard techno 150, hộp nhạc."),
 "t20": dict(n=20, term="Class action", film="Avengers: Endgame", yt="Có 5 NGHÌN thôi mà kéo cả thành phố đi kiện!", tt="Bị ăn gian có 5 nghìn, ai mà đi kiện? Búng tay một cái, ai cũng bỏ cuộc… trừ Linh 🫰 Tập cuối mùa!", s="Mỗi ly ăn gian năm nghìn, bốn mươi ngàn người. “Ai mà đi kiện vì năm nghìn?” Tập cuối mùa, và Ông Trùm là ai?", m="“Class action” là vụ kiện tập thể: nhiều người bị thiệt giống nhau, cùng kiện chung một vụ. Cơ chế này nổi tiếng ở Mỹ. Ở Việt Nam, nhiều nguyên đơn có thể cùng khởi kiện, và tổ chức bảo vệ người tiêu dùng có thể khởi kiện vì lợi ích chung.", tag="#classaction #avengers #endgame", pin="Hai mươi tập, có ai để ý là chú ấy chưa từng được mời một ly không? 🧋 Bạn nhận ra giọng Ông Trùm từ tập mấy?", mu="Nhạc viết riêng: dàn nhạc kiểu phim bom tấn, rồi vinahouse 140."),
}
for k, e in E.items():
    t = f"Tập {e['n']}: {e['term']}"; hs = f"#linhdithuctap #tienganhphaply #hocluat #trasua {e['tag']} #hoathinh #phimhai"
    piano = "\n🎹 Piano: Salamander Grand Piano V3, Alexander Holm, CC BY 3.0" if "Salamander" in ((B/k/"nguon.txt").read_text("utf-8") if (B/k/"nguon.txt").exists() else "") else ""
    nhai = f"Tập này nhại vui phim {e['film']}. Mọi hình vẽ, lời thoại và nhạc đều tự làm, không dùng hình, tiếng hay nhạc của phim gốc; mình không liên quan tới hãng phim."
    (B/k/"loi-dang.md").write_text(f"""# Lời đăng · {t}

## YouTube

**Tiêu đề:** {e['yt']} | Linh đi thực tập, tập {e['n']}

**Mô tả:**

{e['s']}
Linh đi thực tập, tập {e['n']}: {e['term']}

{e['m']}

📌 Phim hư cấu
Nhân vật, tên quán, tên công ty và mọi tình huống trong phim đều là tưởng tượng, nếu trùng với ai ngoài đời thì chỉ là ngẫu nhiên. Nội dung để học và tham khảo, không phải tư vấn pháp lý. Giọng nói là giọng AI, không nhái giọng của ai.

🎬 Phim nhại
{nhai}

🏫 Về nhà trường
Mình là sinh viên Trường Đại học Kinh tế - Đại học Đà Nẵng (DUE). Áo đồng phục Khoa Luật trong phim được vẽ lại chỉ để cho biết Linh và các bạn cũng là sinh viên của trường, và thuộc về Nhà trường. Đây là sản phẩm cá nhân, không phải video chính thức và không đại diện cho Trường. Nếu có chỗ nào chưa phù hợp, xin nhắn mình qua kênh này, mình sẽ sửa hoặc gỡ ngay ạ.

©️ Bản quyền
Video do Trà Sữa Đổi Bổ Sung thực hiện, có dùng công cụ AI để dựng hình và lồng tiếng. Bạn cứ chia sẻ link thoải mái, còn muốn đăng lại hoặc cắt ghép thì nhắn mình qua kênh này trước nha.

🎵 Âm thanh
{e['mu']}
{{SFX}}

{hs}

## TikTok

{e['tt']}
Linh đi thực tập, tập {e['n']}: {e['term']}

📌 Phim hư cấu, nhại vui phim {e['film']}; hình, tiếng, nhạc đều tự làm. Để học và tham khảo, không phải tư vấn pháp lý. Giọng nói là giọng AI.
🏫 Mình là sinh viên DUE. Áo Khoa Luật được vẽ lại và thuộc về Nhà trường. Sản phẩm cá nhân, không phải video của Trường.
©️ Trà Sữa Đổi Bổ Sung. Muốn đăng lại thì nhắn mình trước nha.{piano}

{hs}

## Facebook

{e['s']} 🧋
Linh đi thực tập, tập {e['n']}: {e['term']}. Phim hư cấu, giọng AI, không phải tư vấn pháp lý.{piano}
{hs}

## Bình luận ghim

{e['pin']}
""".replace("{SFX}", (B/k/"nguon.txt").read_text("utf-8").strip() if (B/k/"nguon.txt").exists() else "Hiệu ứng âm thanh: xem file CREDITS."), "utf-8")
