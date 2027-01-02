"""loi.py: the posting texts of episodes 15 to 20 -> tNN/loi-dang.md (YouTube, TikTok, Facebook, the pinned comment)"""
from pathlib import Path
B = Path(__file__).resolve().parents[1]
E = {
 "t15": dict(n=15, term="Skeleton argument", yt="Ngày nào BA cũng chỉ hỏi MỘT câu. Mình dịch ra rồi…", tt="Mình cãi lộn với một bộ xương… và thua 💀 Vì bộ xương đó là của ba.", s="Ngày nào ba cũng gọi, và chỉ hỏi đúng một câu: “Con ăn cơm chưa con?” Linh tưởng ba không hiểu mình. Cho tới khi có một bộ xương đứng ra cãi giùm ba.", m="“Skeleton argument” là bản tóm tắt những ý chính, nộp cho tòa trước khi tranh luận, thường gặp ở Anh. Chữ “skeleton” là bộ khung: bỏ hết phần thừa, chỉ giữ khúc xương. Ở Việt Nam không bắt buộc; gần nghĩa nhất là bản luận cứ của luật sư.", tag="#skeletonargument #tinhcha #baoi", pin="Ba mẹ bạn hay nhắn câu gì nhất? Viết xuống đây, rồi trả lời họ đi. 🍚", mu="Nhạc viết riêng: bossa guitar nylon, mộc cầm gõ như tiếng xương, harmonica."),
 "t16": dict(n=16, term="Under duress", yt="Bạn tôi bị BẮT CÓC ONLINE, và câu này cứu mạng nó", tt="Bạn mình bị “bắt cóc online”. Nó chỉ được nhắn đúng một câu… 📵", s="Minh nghe một cuộc gọi lạ rồi biến mất. Tin nhắn cuối cùng gửi cho Linh là một câu giỡn: “Tao đang ở dưới cái đầm.” Chỉ có bạn thân mới hiểu câu đó.", m="“Under duress” là bị ép buộc, bị đe dọa nên phải làm điều mình không muốn. Theo Điều 127 Bộ luật Dân sự 2015, người bị đe dọa, cưỡng ép có quyền yêu cầu tòa tuyên giao dịch đó vô hiệu; thời hiệu là hai năm, kể từ ngày hết bị đe dọa (Điều 132).\n\n⚠️ Công an không làm việc qua video call, không bắt ai thuê phòng trọ, không bắt giữ máy suốt ngày, không bảo chuyển tiền. Gặp cuộc gọi như vậy: tắt máy, gọi người nhà, báo 113 hoặc công an phường nơi bạn ở.", tag="#underduress #batcoconline #canhbaoluadao", pin="Đặt một câu mật khẩu với nhà mình ngay hôm nay. Chọn câu thật kỳ cục vô. (Đừng viết câu thật xuống đây nha!) 🔐", mu="Nhạc viết riêng: trip-hop, đàn piano điện, tiếng chuông điện thoại."),
 "t17": dict(n=17, term="Red herring", yt="Ba người nhận là MẸ. Người thật thì chối.", tt="Ba người cùng hét: “Tôi là mẹ của cô ấy!” Bạn đoán ai? 👀 Coi chừng dính bẫy.", s="Luật sư Vy đăng tin tìm mẹ. Ba người tới nhận. Ai nói thật? Trước khi trả lời, nhìn lại cái hình đầu tiên một lần nữa đi.", m="“Red herring” là chi tiết đánh lạc hướng, làm mình nhìn sai chỗ. Hay gặp trong đề thi luật, truyện trinh thám và cả trong mâm cơm nhà bạn.\nTrong phim: con có quyền nhận cha, mẹ của mình, và cha, mẹ có quyền nhận con (Điều 90, Điều 91 Luật Hôn nhân và gia đình 2014). Muốn ghi vào giấy tờ thì còn phải làm thủ tục hộ tịch.", tag="#redherring #tinhme #83", pin="Mẹ bạn hay nói dối câu gì nhất? “Mẹ ăn rồi”? “Mẹ không mệt”? 🐟 Viết xuống đi, rồi tối nay gắp cho mẹ khúc ngon.", mu="Nhạc viết riêng: bolero thám tử với accordion, rồi đàn bầu và dàn dây."),
 "t18": dict(n=18, term="Time-barred", yt="Cô giáo già sáng nào cũng ĐIỂM DANH một lớp trống", tt="Cô quên hết mọi người, chỉ nhớ danh sách lớp. Sáng nào cũng điểm danh… không ai “Dạ có” 🥺", s="Mười bốn năm trước, Linh làm bể đồng hồ của cô mà không dám nhận. Bây giờ cô không nhớ Linh là ai nữa. Trễ rồi sao?", m="“Time-barred” là hết thời hiệu: để quá lâu thì có thể mất quyền khởi kiện. Ví dụ tranh chấp hợp đồng là ba năm, kể từ ngày biết quyền lợi của mình bị xâm phạm (Điều 429 Bộ luật Dân sự 2015). Nhưng hết thời hiệu chỉ là không ai kiện mình được nữa. Muốn trả thì vẫn trả được.", tag="#timebarred #thayco #nhoonthayco", pin="Thầy cô đầu tiên của bạn tên gì? Điểm danh ở đây đi: tên bạn, lớp, tên thầy cô. 🍎", mu="Nhạc viết riêng: điệu valse piano với tiếng tích tắc, kèn cor và dàn dây."),
 "t19": dict(n=19, term="Survival clause", yt="Bà mất MỘT NĂM rồi mà chiều nào cơm của bà cũng tới", tt="Bà mất một năm rồi, mà chiều nào cà mèn cơm của bà cũng nằm trước cửa. Ai đem tới? 🍲", s="Bà nội của Khoa mất một năm rồi. Mà chiều nào, cơm của bà cũng tới. Khoa chưa bao giờ dám mở cửa coi. Tối nay Linh, Minh và con vịt thức canh.", m="“Survival clause” là điều khoản vẫn còn hiệu lực sau khi hợp đồng đã kết thúc. Ví dụ quen nhất là giữ bí mật: nghỉ việc rồi vẫn không được kể. Hợp đồng hết, mà lời hứa thì còn sống.", tag="#survivalclause #tinhlangnghiaxom #comnha", pin="Ai từng nấu cho bạn một bữa mà không đòi trả? Nhắc tên người đó đi. 🍚", mu="Nhạc viết riêng: lo-fi với sáo trúc, trống tre, đàn tranh."),
 "t20": dict(n=20, term="Class action", yt="Cái làng bị MẤT TÊN, và cả nước “Dạ có!”", tt="Một công ty ở xa đăng ký mất tên của làng. Một người thì nhỏ… còn đồng bào thì sao? 🇻🇳", s="Làng mắm của dì Năm bị người ta đăng ký mất cái tên. Giấy tờ trôi hết trong trận lụt. Tám giờ sáng mai tòa cần bằng chứng. Linh hỏi cả nước đúng một câu.", m="“Class action” là kiện tập thể: nhiều người cùng bị thiệt, gộp lại thành một vụ. Cơ chế này nổi tiếng ở Mỹ. Ở Việt Nam, nhiều người cũng có thể cùng khởi kiện trong một vụ án.\n\nLàng Cát trong phim là tưởng tượng. Nhưng chuyện bị người khác đăng ký mất tên ở nước ngoài thì có thật: kẹo dừa Bến Tre, cà phê Buôn Ma Thuột, và đã đòi lại được.", tag="#classaction #dongbao #gioto #giotohungvuong", pin="Bạn đang ở đâu? Điểm danh đi: “Dạ có!” + tên tỉnh, thành phố hay nước bạn đang ở. 🇻🇳", mu="Nhạc viết riêng: trống cái, đàn tranh, đàn bầu, sáo trúc, dàn dây; cuối phim là vinahouse."),
}
for k, e in E.items():
    t = f"Tập {e['n']}: {e['term']}"; hs = f"#linhdithuctap #tienganhphaply #hocluat #trasua {e['tag']} #hoathinh #phimhai"
    piano = "\n🎹 Piano: Salamander Grand Piano V3, Alexander Holm, CC BY 3.0" if "Salamander" in ((B/k/"nguon.txt").read_text("utf-8") if (B/k/"nguon.txt").exists() else "") else ""
    (B/k/"loi-dang.md").write_text(f"""# Lời đăng · {t}

## YouTube

**Tiêu đề:** {e['yt']} | Linh đi thực tập, tập {e['n']}

**Mô tả:**

{e['s']}
Linh đi thực tập, tập {e['n']}: {e['term']}

{e['m']}

📌 Phim hư cấu
Nhân vật, tên quán, tên công ty và mọi tình huống trong phim đều là tưởng tượng, nếu trùng với ai ngoài đời thì chỉ là ngẫu nhiên. Nội dung để học và tham khảo, không phải tư vấn pháp lý. Giọng nói là giọng AI, không nhái giọng của ai.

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

📌 Phim hư cấu. Để học và tham khảo, không phải tư vấn pháp lý. Giọng nói là giọng AI.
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
