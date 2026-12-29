import json, re
from pathlib import Path
B = Path(__file__).resolve().parents[1]
# id | who | caption (| splits) || spoken (optional) || style (optional); {en:Term} inside spoken = an English part
T = {}
T["t15"] = """
a1 xuong XƯƠNG TỚI RỒI ĐÂY! || Xương tới rồi đây! || (gleeful, mischievous shouting, playful villain)
a2 linh Ủa? Có chuông cửa mà? || Ủa, có chuông cửa mà? || (deadpan, puzzled, calm)
n0 narrator Linh đi thực tập, tập 15: Skeleton argument! || Linh đi thực tập! Tập mười lăm! {en:Skeleton argument} || (bright, playful show announcer)
b1 vy Quán trà sữa kiện Đế Chế Trân Châu. | Viết skeleton argument. | 8 giờ sáng mai nộp! || Quán trà sữa kiện Đế Chế Trân Châu. Viết cho tôi bản {en:Skeleton argument} Tám giờ sáng mai nộp!
b2 vy Sai là khỏi thực tập nữa. || Viết sai, là khỏi thực tập nữa. || (cold, sharp, threatening)
b3 linh Bộ xương… cộng cãi lộn… | Là phải cãi lộn với bộ xương hả?! || Bộ xương, cộng cãi lộn. Là phải cãi lộn với bộ xương hả?
b4 linh Khoa ơi! Kiếm cho Linh | một bộ xương. Gấp! || Khoa ơi! Kiếm cho Linh một bộ xương. Gấp! || (urgent, on the phone, bright)
b5 khoa Hả?! Ờ… để Khoa lo! || Hả? Ờ, để Khoa lo cho! || (sleepy, confused, then brave)
c2 linh Đang chạy deadline! | Không chơi! || Đang chạy đét lai! Không chơi đâu! || (annoyed, busy, loud)
d1 linh Khoa kiếm đồ xịn ghê! | Có gắn pin luôn! || Khoa kiếm đồ xịn ghê! Có gắn pin luôn! || (impressed, cheerful)
d2 linh Cãi nè! Trang 1… trên 47! || Cãi nè! Trang một, trên bốn mươi bảy trang! || (determined, energetic)
d3 linh Kính thưa quý tòa! | Từ thuở khai thiên lập địa… || Kính thưa quý tòa! Từ thuở khai thiên lập địa! || (pompous, reading a long speech)
d4 linh Ủa? Hết pin rồi hả? || Ủa, hết pin rồi hả ta? || (puzzled)
e1 xuong Cô bé… Hồi còn thịt, | tôi cũng là luật sư. || Cô bé ơi. Hồi còn thịt, tôi cũng là luật sư. || (weary, amused old man)
e2 xuong Tôi cãi dài quá. Tòa ngủ. | Tôi vẫn cãi tiếp. || Tôi cãi dài quá. Tòa ngủ. Tôi vẫn cãi tiếp.
e3 xuong Cãi tới khi… còn nhiêu đây nè. || Cãi tới khi, còn có nhiêu đây nè. || (dry, deadpan, self-mocking)
f1 xuong Trang 2: “Kính thưa quý tòa.” | Trang 3: “Kính thưa quý tòa.” | Trang 47… CŨNG VẬY?! || Trang hai, kính thưa quý tòa. Trang ba, kính thưa quý tòa. Trang bốn mươi bảy, cũng vậy luôn!
f2 linh Dạ… viết vậy cho nó dày. || Dạ, viết vậy cho nó dày ạ. || (embarrassed, small voice)
g1 xuong Mỡ! Thịt! Nước mắt! | Bỏ hết! || Mỡ nè! Thịt nè! Nước mắt nè! Bỏ hết! || (shouting with joy, chopping with an axe)
g2 xuong Chừa lại ba khúc xương thôi. || Chỉ chừa lại ba khúc xương thôi.
g3 linh Một, có hợp đồng. | Hai, họ giao trễ. | Ba, họ phải đền! || Một, có hợp đồng. Hai, họ giao trễ. Ba, họ phải đền! || (discovering, getting excited)
g4 linh Có ba câu… mà đứng nổi hả ông? || Có ba câu, mà đứng nổi hả ông?
g5 xuong Tôi đứng hơn trăm năm rồi, con. || Tôi đứng hơn trăm năm nay rồi đó con. || (proud, warm, dry humour)
h1 narrator Skeleton argument: | bản tóm tắt lập luận, | nộp cho tòa đọc trước. || {en:Skeleton argument} là bản tóm tắt lập luận, nộp cho tòa đọc trước.
i1 vy Đúng một trang. | Tòa thích lắm đó. || Đúng một trang. Tòa thích lắm đó.
i2 vy Mà… ai dạy em vậy? || Mà, ai dạy cho em vậy?
i3 linh Dạ, bộ xương Khoa gửi tới á chị! || Dạ, bộ xương mà Khoa gửi tới á chị! || (proud, cheerful)
i4 khoa Linh ơi, xin lỗi nha! | Hôm qua Khoa ngủ quên. | Khoa… chưa gửi gì hết á! || Linh ơi, xin lỗi nha! Hôm qua Khoa ngủ quên. Khoa chưa có gửi gì hết á! || (sleepy, apologetic, on the phone)
j1 linh Vậy… cái ông hồi hôm… là ai? || Vậy, cái ông hồi hôm, là ai vậy? || (whispering, terrified, trembling)
j2 vy À. Ông cố của tôi đó. | Mất ngay giữa phiên tòa. || À. Ông cố của tôi đó. Mất ngay giữa phiên tòa. || (casual, deadpan, sipping tea)
k0 vy Vụ kế tiếp: chú Tư bán quán… | under duress. || Vụ kế tiếp nè. Chú Tư ký bán quán, {en:under duress}
k1 linh Under the dress? | Ở dưới cái váy hả chị?! || {en:Under the dress} hả? Ở dưới cái váy hả chị?
k2 narrator Đúng hay sai? | Xem tập 16 nhé! || Đúng hay sai? Xem tập mười sáu nhé!
k3 narrator Nói nãy giờ… khát nước ghê. || Nói nãy giờ, khát nước ghê. || (tired, muttering to himself, off the record)
"""
T["t16"] = """
a1 trum Tôi sẽ cho em một lời đề nghị… | mà em không thể từ chối. || Tôi sẽ cho em một lời đề nghị, mà em không thể từ chối. || (slow, hoarse, whispering, powerful old crime boss)
a2 linh Dạ, em từ chối ạ. || Dạ thôi, em từ chối ạ. || (polite, cheerful, innocent)
a3 trum Không. Ý tôi là… | KHÔNG THỂ từ chối. || Không phải. Ý tôi là, không thể từ chối. || (slow, hoarse, slightly irritated crime boss)
a4 linh Dạ, em hiểu rồi. | Em từ chối. || Dạ, em hiểu rồi ạ. Em từ chối. || (polite, sweet, firm)
n0 narrator Linh đi thực tập, tập 16: Under duress! || Linh đi thực tập! Tập mười sáu! {en:Under duress} || (bright, playful show announcer)
b1 trum Vậy thì chú Tư. Sáng nay… | chú nhận được quà của tôi chưa? || Vậy thì chú Tư. Sáng nay, chú nhận được quà của tôi chưa? || (slow, hoarse, sinister, quiet)
b2 tu Trời ơi! Cái đầu | linh vật của quán tôi! || Trời ơi! Cái đầu linh vật của quán tôi! || (screaming in horror)
b3 trum Quán đẹp quá ha. | Lỡ mà cháy… thì uổng lắm. || Quán đẹp quá ha. Lỡ mà cháy, thì uổng lắm. || (slow, hoarse, sinister, quiet)
b4 tu Để tôi ký! Tôi ký bán quán mà! || Dạ, để tôi ký! Để tôi ký bán quán mà! || (frightened, hurried)
b5 linh Khoan! Ký vậy đâu có tính! || Khoan đã! Ký vậy đâu có tính! || (protesting loudly)
b6 trum Chữ ký thật. Mực thật. | Ai làm chứng là tôi ép? || Chữ ký thật. Mực thật. Ai làm chứng là tôi ép? || (slow, hoarse, smug)
c1 vy Linh! Tìm bằng chứng đi! | Chú ấy ký under duress! || Linh! Tìm bằng chứng đi! Chú ấy ký {en:under duress}
c2 linh Under the dress? | Ở dưới cái VÁY hả chị?! || {en:Under the dress} hả? Ở dưới cái váy hả chị?
c3 khoa Cái váy nào mà | giấu nổi bằng chứng? || Cái váy nào, mà giấu nổi bằng chứng vậy ta?
d1 khoa Linh ơi… Tụi mình | đang làm cái gì vậy? || Linh ơi. Tụi mình đang làm cái gì vậy? || (whispering, worried)
d2 linh Đang đi thực tập. || Thì đang đi thực tập. || (whispering, deadpan)
e1 dau Hai bạn ơi… cứu mình với. || Hai bạn ơi, cứu mình với. || (whispering, desperate)
e2 linh Chị giấu bằng chứng | ở dưới này hả? || Chị giấu bằng chứng ở dưới này hả? || (whispering, curious)
e3 dau Không! Mình cũng bị ép. | Ba mình bắt cưới | để sáp nhập công ty! || Không! Mình cũng bị ép. Ba mình bắt cưới, để sáp nhập công ty! || (whispering, upset)
e4 linh Vậy under duress… | đâu phải dưới cái váy… || Vậy {en:under duress} đâu phải là dưới cái váy.
e5 linh Mà là người | ở TRONG cái váy! || Mà là người, ở trong cái váy! || (sudden realization, excited)
e6 narrator Under duress: | bị đe dọa, bị ép buộc. || {en:Under duress} là bị đe dọa, bị ép buộc.
f1 thay Có ai phản đối | đám cưới này không? || Có ai phản đối đám cưới này không? || (solemn, slow, wedding speech)
f2 linh EM PHẢN ĐỐI! || Em phản đối! Em phản đối! || (shouting at the top of her voice)
f3 trum Con gái tôi | hoàn toàn TỰ NGUYỆN! || Con gái tôi, hoàn toàn tự nguyện! || (furious, hoarse, loud)
f4 dau Con không có! | Ba nghe lại đi ba! || Con không có! Ba nghe lại đi ba! || (angry, brave, loud)
f5 ghiam “Quán đẹp quá ha. | Lỡ mà cháy… thì uổng lắm.” || =b3
g1 linh Ký vì bị đe dọa, | được yêu cầu tòa | tuyên VÔ HIỆU! || Ký vì bị đe dọa, thì được yêu cầu tòa, tuyên vô hiệu! || (triumphant, loud, clear)
g2 trum Cả con… cũng bỏ ta sao? || Cả con, mà cũng bỏ ta sao? || (heartbroken, hoarse whisper)
g3 dau Bắt lấy nè! || Bắt lấy nè hai bạn! || (laughing, running, shouting)
g4 linh Nhìn gì mà nhìn? Chạy! || Nhìn gì mà nhìn? Chạy đi! || (embarrassed, urgent)
h1 trum Cứ để tụi nó vui. || Cứ để tụi nó vui đi. || (slow, hoarse, sinister, quiet)
h2 trum Qua hai năm mà chưa nộp đơn… | thì quán đó vẫn là của ta. || Qua hai năm mà chưa nộp đơn, thì quán đó, vẫn là của ta. || (slow, hoarse, sinister, quiet)
i1 vy Coi chừng red herring đó. || Giữ bằng chứng cho kỹ. Coi chừng {en:red herring}
i2 linh Red herring? | Là con cá trích đỏ hả chị? || {en:Red herring} hả? Là con cá trích đỏ hả chị?
k2 narrator Đúng hay sai? | Xem tập 17 nhé! || Đúng hay sai? Xem tập mười bảy nhé!
k3 narrator Mà có ai… cho tôi | xin miếng nước không? || Mà có ai, cho tôi xin miếng nước không? || (tired, muttering to himself, off the record)
"""
T["t17"] = """
a1 narrator Đố bạn đếm được MẤY CON CÁ! | 5 giây, bắt đầu! || Đố bạn, đếm được mấy con cá! Năm giây, bắt đầu! || (fast, excited game show host)
a3 khoa Cá ở đâu ra vậy trời?! || Cá ở đâu ra mà nhiều vậy trời! || (panicking, shouting)
a2 narrator Bảy con! | Bạn đếm đúng không? || Bảy con! Bạn đếm đúng không? || (excited game show host)
b1 vy Khoan. Két sắt… trống trơn rồi. || Khoan đã. Két sắt, trống trơn rồi. || (cool, suspicious)
b2 khoa Bằng chứng để kiện Ông Trùm! | Mất hết rồi! || Bằng chứng, để kiện Ông Trùm! Mất hết rồi! || (panicking, loud)
n0 narrator Linh đi thực tập, tập 17: Red herring! || Linh đi thực tập! Tập mười bảy! {en:Red herring} || (bright, playful show announcer)
b3 linh Sự thật… chỉ có một! || Sự thật, chỉ có một! || (heroic detective, dramatic)
b4 linh Red herring là cá trích đỏ. | Vậy thủ phạm… | chính là CON CÁ NÀY! || {en:Red herring} là cá trích đỏ. Vậy thủ phạm, chính là con cá này! 
b5 minh Cá không có tay. | Mở két sao được? || Cá không có tay. Mở két sao được? || (flat, dry)
c1 thay Vụ gì mà ồn quá vậy? || Có vụ gì mà ồn quá vậy? 
c2 linh Có thầy ngủ là | vụ nào cũng xong! || Có thầy ngủ, là vụ nào cũng xong! || (whispering, cunning, giggling)
c3 thay Red herring không phải con cá. | Là dấu vết giả, để mọi người | nhìn SAI CHỖ. || {en:Red herring} không phải là con cá. Là dấu vết giả, để mọi người nhìn sai chỗ.
c4 linh Ủa? Em đã nói gì đâu? || Ủa, em đã nói gì đâu ta? || (shocked, whispering)
c5 thay Thầy tự nói. | Thầy có ngủ đâu. || Thầy tự nói đó. Thầy có ngủ đâu. || (deadpan)
d1 linh Lúc mọi người nhìn cá… | thì ai KHÔNG nhìn cá? || Lúc mọi người nhìn cá, thì ai không nhìn cá? || (thinking aloud, sudden suspicion)
d2 linh Tua lại 5 giây đầu coi! || Tua lại năm giây đầu coi! || (commanding, excited)
d3 khoa Trời đất ơi! | ANH SHIPPER?! || Trời đất ơi! Là anh shipper hả? || (shocked, loud)
d4 narrator Nãy giờ… | bạn có thấy không? || Nãy giờ, bạn có thấy không? || (teasing, smiling)
e1 ship Dạ alo! Đơn lấy hộ két sắt hả? | Em giao xong rồi á! || Dạ alo! Đơn lấy hộ két sắt hả? Em giao xong rồi á! || (cheerful, on the phone)
e2 linh Anh giao cho ai vậy?! || Trời ơi, anh giao cho ai vậy? || (panicking, loud)
e3 ship Dạ, người nhận ghi là… | Ông Trùm! || Dạ, người nhận ghi là, Ông Trùm! || (cheerful, reading a label)
f1 trum Hết bằng chứng. | Hết vụ kiện! || Hết bằng chứng. Hết vụ kiện! || (hoarse, slow, triumphant, evil laugh)
f2 trum CON CÁ NÀO NỮA ĐÂY?! || Con cá nào nữa đây! || (furious, shouting)
g1 vy Đồ thật… ai lại để trong két. || Đồ thật, ai lại để trong két. || (cool, amused, smug)
g2 linh Vậy cái trong két là… || Vậy, cái ở trong két là? || (amazed)
g3 vy Red herring… của tôi. || {en:Red herring} của tôi đó.
g4 narrator Coi lại đầu phim đi. | Chị Vy đang nhìn bạn đó. || Coi lại đầu phim đi. Chị Vy, đang nhìn bạn đó. || (teasing, whispering)
h1 vy Nộp đơn liền đi. | Để trễ là time-barred. || Đem nộp đơn liền đi. Để trễ, là {en:time-barred}
h2 linh Time-barred? | Là quán bar tính giờ hả? || {en:Time-barred} hả? Là quán ba tính tiền theo giờ hả chị?
k2 narrator Đúng hay sai? | Xem tập 18 nhé! || Đúng hay sai? Xem tập mười tám nhé!
k3 narrator Ủa… trà sữa | không có phần tôi hả? || Ủa, trà sữa, không có phần của tôi hả? || (sad, muttering to himself, off the record)
"""
T["t18"] = """
a1 khoa Linh ơi. Ba năm rồi. | Linh đang ở đâu vậy? || Linh ơi. Ba năm rồi. Linh đang ở đâu vậy? || (sad, tired, older man, soft voice) || old
a2 linh Linh mới uống | có ba ly thôi mà! || Linh mới uống, có ba ly thôi mà! || (sobbing, crying hard)
n0 narrator Linh đi thực tập, tập 18: Time-barred! || Linh đi thực tập! Tập mười tám! {en:Time-barred} || (bright, playful show announcer)
b1 vy Nộp đơn trong hôm nay! | Hết thời hiệu là time-barred! || Nộp đơn trong hôm nay nha! Hết thời hiệu, là {en:time-barred}
b2 linh Ủa? Sách rớt hoài vậy ta? || Ủa, sách ở đâu mà rớt hoài vậy ta? || (puzzled, half asleep)
c1 linh Time bar! Quán bar tính giờ… | có thiệt nè! || {en:Time bar} Quán ba tính giờ, có thiệt nè!
c2 trum Mời em. | Trà sữa miễn phí. || Mời em vô. Trà sữa miễn phí. || (slow, hoarse, sweet, sinister bartender)
c3 linh Miễn phí hả? | Cho em ba ly! || Miễn phí hả? Vậy cho em ba ly! || (delighted, greedy)
d1 narrator Ly thứ nhất. || Uống hết ly thứ nhất. || (calm, ominous)
d2 narrator Ly thứ hai. || Uống hết ly thứ hai. || (calm, ominous)
d3 narrator Ly thứ ba. || Uống hết ly thứ ba. || (calm, ominous)
e1 khoa Linh ơi, hôm nay nộp đơn mà. | Linh đâu rồi? || Linh ơi, hôm nay nộp đơn mà. Linh đâu rồi? || (worried, young man)
e2 khoa Khoa ra trường rồi nè. | Khoa vẫn chừa cho Linh một ly. || Khoa ra trường rồi nè. Khoa vẫn chừa cho Linh một ly. || (smiling, a little sad)
e3 khoa Quán chú Tư… | đóng cửa rồi, Linh ơi. || Quán chú Tư, đóng cửa rồi, Linh ơi. || (sad, tired, older man, soft voice) || old
f1 minh Đơn này… | hết thời hiệu rồi bạn. || Đơn này, hết thời hiệu rồi bạn. || (flat, tired clerk)
f2 linh Minh ơi! Linh mới đi | có mười phút à! || Minh ơi! Linh mới đi, có mười phút à! || (pleading, crying)
f3 minh Luật cho hai năm. | Linh đi tới ba năm lận. || Luật cho hai năm. Linh đi tới ba năm lận. || (flat, sad)
f4 narrator Time-barred: | hết thời hiệu, | mất quyền khởi kiện. || {en:Time-barred} là hết thời hiệu, mất quyền khởi kiện.
g1 linh Linh ơi! ĐỪNG UỐNG LY ĐÓ! || Linh ơi! Đừng uống ly đó! || (screaming, desperate, crying)
g2 linh Trời ơi! Sao hồi đó | mình LÌ quá vậy?! || Trời ơi! Sao hồi đó, mình lì quá vậy! || (furious at herself, crying)
g3 linh Vịt ơi! Giúp chị với! || Vịt ơi! Giúp chị với! || (urgent, hopeful)
h1 linh “Nộp đơn đi”? | Ờ ha. Nộp trước, uống sau! || Nộp đơn đi? Ờ ha. Nộp trước, uống sau! || (reading a sign, then cheerful)
h2 trum Em ơi? Miễn phí mà em? || Em ơi? Miễn phí mà em ơi? || (hoarse, pleading bartender)
h3 linh Dạ, hết thời hiệu rồi chú! || Dạ, hết thời hiệu rồi chú ơi! || (cheeky, running, bright)
i1 khoa Linh tới trễ | mười phút đó nha. || Linh tới trễ, mười phút đó nha. || (teasing, cheerful young man)
i2 linh Cảm ơn Khoa… | đã chờ Linh ba năm. || Cảm ơn Khoa. Đã chờ Linh ba năm. || (tearful, tender)
i3 khoa Ba năm nào? | Mới có mười phút à. || Ba năm nào? Mới có mười phút à. || (confused, shy)
j1 vy Ông Trùm chấm dứt hợp đồng rồi! | Đọc ngay phần survival clause! || Ông Trùm chấm dứt hợp đồng rồi! Em đọc ngay phần {en:survival clause}
j2 linh Survival clause? | Là trò chơi sinh tồn hả? || {en:Survival clause} hả? Là trò chơi sinh tồn hả chị?
k2 narrator Đúng hay sai? | Xem tập 19 nhé! || Đúng hay sai? Xem tập mười chín nhé!
k3 narrator Ba năm… | cũng không ai chừa tôi một ly. || Ba năm, cũng không ai chừa cho tôi một ly. || (sad, muttering to himself, off the record)
"""
T["t19"] = """
a1 bup Hợp đồng… chấm dứt! || Hợp đồng, chấm dứt! || (sing-song little girl, eerie, slow)
a2 linh Tôi chỉ đi thực tập thôi mà… || Tôi chỉ đi thực tập thôi mà. || (whispering through clenched teeth, terrified)
n0 narrator Linh đi thực tập, tập 19: Survival clause! || Linh đi thực tập! Tập mười chín! {en:Survival clause} || (bright, playful show announcer)
a3 trum Hợp đồng đã chết! | Điều khoản nào nhúc nhích… | cũng phải chết theo! || Hợp đồng đã chết! Điều khoản nào nhúc nhích, cũng phải chết theo! || (cold announcer, hoarse, through a loudspeaker) || horn
b1 trum Hết hợp đồng, hết bảo mật. | Công thức của chú Tư… | giờ là của ta! || Hết hợp đồng, là hết bảo mật. Công thức của chú Tư, giờ là của ta! || (triumphant, hoarse, greedy) || horn
b2 linh Không được! | Trả lại cho chú Tư! || Không được! Trả lại cho chú Tư! || (whispering angrily through clenched teeth)
c1 bup Hợp đồng… chấm dứt! || Hợp đồng, chấm dứt! || (sing-song little girl, eerie, faster) 
c2 linh Thôi xong rồi! Thôi xong rồi! || Thôi xong rồi! Thôi xong rồi! || (panicking, falling)
c3 linh Cảm ơn anh… | Anh số mấy vậy? || Cảm ơn anh. Anh số mấy vậy? || (whispering, relieved)
c4 mat Suỵt. Bí mật. || Chuyện đó. Là bí mật. || (deep husky whisper, cool)
d1 linh Ủa?! Sao anh | chưa bị loại?! || Ủa? Sao anh chưa bị loại? || (astonished, loud)
d2 mat Hợp đồng chết. | Còn tôi… thì không. || Hợp đồng chết. Còn tôi, thì không. || (deep, cool, heroic)
d3 narrator Survival clause: điều khoản | VẪN SỐNG, sau khi | hợp đồng chấm dứt. || {en:Survival clause} là điều khoản vẫn sống, sau khi hợp đồng chấm dứt.
e1 trum Không thể nào! | Hợp đồng chết rồi mà! || Không thể nào! Hợp đồng chết rồi mà! || (panicking, hoarse)
e2 linh Điều 15: bảo mật 5 năm, | kể cả khi hết hợp đồng. | Chú ký rồi đó! || Điều mười lăm. Bảo mật năm năm, kể cả khi hết hợp đồng. Chú ký rồi đó! || (confident, bright)
e3 linh Ký mà không đọc hả chú? || Ký mà không đọc hả chú? || (sweet, teasing)
f1 linh Một, trà. Hai, sữa. | Ba, trân châu… THẬT? || Một, trà. Hai, sữa. Ba, trân châu thật? || (reading aloud, then suspicious)
f2 linh Khoan. Vậy trân châu của chú… | làm bằng gì? || Khoan. Vậy trân châu của chú, làm bằng gì? || (suspicious, slow)
f3 trum Ờ… hết giờ rồi! Giải tán! || Ờ, hết giờ rồi! Giải tán, giải tán! || (nervous, hoarse, panicking)
g1 vy Trân châu NHỰA! | Bán cho 40.000 người! | Phải class action! || Trân châu nhựa! Bán cho bốn mươi ngàn người! Vụ này, phải {en:class action}
g2 linh Class action? | Cả lớp đóng phim hành động hả? || {en:Class action} hả? Là cả lớp đóng phim hành động hả?
k2 narrator Đúng hay sai? | Hẹn bạn ở… || Đúng hay sai? Hẹn bạn ở. 
k3 linh Khoan. Cái giọng này… | nghe quen quá. || Khoan. Cái giọng này, nghe quen quá. || (slow, suspicious, chilling whisper)
"""
T["t20"] = """
a1 trum Mỗi ly, ta ăn gian 5 nghìn. | Ai mà đi kiện… vì 5 nghìn? || Mỗi ly, ta ăn gian năm nghìn. Ai mà đi kiện, vì năm nghìn? || (slow, deep, calm supervillain)
a2 linh 40.000 người | sẽ cùng kiện! || Bốn mươi ngàn người, sẽ cùng kiện! || (brave, shouting)
n0 linh Ủa, hôm nay không ai | đọc tên tập hả? | Để em đọc! Tập 20: | CLASS ACTION! || Ủa, hôm nay không có ai đọc tên tập hả? Để em đọc! Tập hai mươi! {en:Class action} || (puzzled, looking around, then proud announcer)
a3 trum Vậy sao? || Vậy sao? Để coi. || (slow, deep, amused supervillain)
b1 khach Thôi bỏ đi. Có 5 nghìn à. || Thôi bỏ đi. Có năm nghìn à. || (shrugging, lazy)
b2 minh Thôi… mất công lắm. || Thôi, kiện mất công lắm. || (tired, giving up)
b3 khoa Linh ơi… | Khoa thấy hông ổn lắm. || Linh ơi. Khoa thấy, hông ổn lắm. || (weak, scared, fading away, crying)
b4 linh Khoa! Đừng bỏ cuộc mà! || Khoa ơi! Đừng bỏ cuộc mà! || (screaming, crying)
c1 linh 5 nghìn… | cũng là tiền của mình. || Năm nghìn, cũng là tiền của mình. || (exhausted, quiet, determined)
c2 khoa Linh… nghe rõ không? | Nhìn bên trái nè. || Linh ơi, nghe rõ không? Nhìn bên trái nè. || (calm, over a radio) || radio
c3 khoa Khoa nghĩ lại rồi. | 5 nghìn cũng là tiền! || Khoa nghĩ lại rồi. Năm nghìn cũng là tiền! || (confident, warm)
c4 thay Thầy uống một ngày ba ly. || Thầy uống, một ngày ba ly lận. || (deadpan, dry)
c5 me Mẹ giữ đủ hóa đơn nè con! || Mẹ giữ đủ hết hóa đơn nè con! || (proud, warm mother)
c6 xuong Nói ngắn gọn thôi: KIỆN! || Nói ngắn gọn thôi. Kiện! || (gleeful, theatrical old man)
c7 ship Nộp đơn hả? Để em giao! || Nộp đơn hả? Để em giao cho! || (cheerful, shouting)
d1 vy Hôm nay… đông đủ cả nhỉ? || Hôm nay, đông đủ cả nhỉ? || (cool, amused, elegant)
d2 linh Cả lớp… || Cả lớp ơi. || (low, intense, building up)
d3 linh CLASS ACTION!!! || {en:Class action!}
e1 thay Class action: nhiều người | bị thiệt giống nhau, | cùng kiện chung một vụ. || {en:Class action} là nhiều người bị thiệt giống nhau, cùng kiện chung một vụ.
f1 trum Ta là… điều tất yếu! || Ta là, điều tất yếu! || (slow, deep, triumphant supervillain)
f2 linh Còn em… là thực tập sinh. || Còn em, là thực tập sinh. || (calm, heroic, quiet)
g1 linh Người… dẫn chuyện?! || Là chú, người dẫn chuyện? || (shocked, whispering)
g2 narrator 20 tập. Tôi kể chuyện | cho mọi người suốt 20 tập. || Hai mươi tập. Tôi kể chuyện cho mọi người, suốt hai mươi tập. || (hurt, quiet, honest)
g3 narrator Có ai mời tôi… | một ly trà sữa chưa? || Có ai mời tôi, một ly trà sữa chưa? || (hurt, voice breaking, very quiet)
h1 linh Của chú nè. | Trân châu thật đó. || Của chú nè. Trân châu thật đó. || (gentle, kind, soft)
h2 narrator Ngon quá… Cảm ơn con. || Ngon quá. Cảm ơn con nha. || (crying with happiness, moved)
h3 linh Nhưng mà chú | vẫn phải đền nha. || Nhưng mà, chú vẫn phải đền nha. || (sweet, firm, teasing)
h4 linh Đúng hay sai? || Đúng hay sai nè? || (teasing, bright)
h5 narrator Đúng… || Dạ, đúng. || (small voice, ashamed, smiling)
i1 narrator Hẹn bạn… ở mùa sau! || Hẹn bạn, ở mùa sau nhé! || (warm, happy, relieved)
"""
who_ref = {}
for f, s in T.items():
    L = []
    for r in s.strip().splitlines():
        p = [x.strip() for x in r.split("||")]; m = re.match(r"(\w+) (\w+) (.*)", p[0]); i, w, cap = m.groups(); say = p[1] if len(p) > 1 and p[1] else cap.replace("|", " "); o = {"id": i, "who": w}
        if say.startswith("="): o["copy"] = say[1:]; o["say"] = ""
        elif "{en:" in say:
            parts = [x.strip() for x in re.split(r"\{en:(.*?)\}", say)]; o["parts"] = [("en3:" if k % 2 else "vi:")+x for k, x in enumerate(parts) if x]
        else: o["say"] = say
        o["cap"] = cap
        if len(p) > 2 and p[2]: o["style"] = p[2]
        if len(p) > 3 and p[3]: o["fx"] = p[3]
        if w == "ghiam": o["fx"] = "phone"
        L.append(o)
    json.dump(L, open(B/f/"lines.json", "w"), ensure_ascii=False, indent=0); print(f, len(L), "lines")
