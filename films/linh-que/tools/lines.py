import json, re
from pathlib import Path
B = Path(__file__).resolve().parents[1]
# id | who | caption (| splits) || spoken (optional) || style (optional) || fx (optional); {en:Term} inside spoken = an English part; "=c1" = the same recording as c1
T = {}
T["t15"] = """
a1 linh Mình đang cãi lộn… | với một bộ xương. || Mình đang cãi lộn, với một bộ xương. || (whispering to the viewer, dead serious, secretive)
a2 linh Và mình… | đang thua. || Và mình, đang thua. || (whispering, embarrassed, deadpan)
n0 narrator Linh đi thực tập! | Tập 15: Skeleton argument! || Linh đi thực tập! Tập mười lăm! {en:Skeleton argument}
b1 vy Tối nay nộp chị | một bản Skeleton argument. || Mai ra tòa giả định rồi. Tối nay, nộp cho chị một bản {en:Skeleton argument}
b2 linh Dạ rõ! | Em đi kiếm bộ xương liền! || Dạ rõ! Em đi kiếm bộ xương liền! || (bright, confident, cheerful)
c1 ba Con ăn cơm chưa con? || Con ăn cơm chưa con? || (gentle, soft, a caring father on the phone) || phone
c2 linh Dạ con ăn rồi ba! || Dạ con ăn rồi ba! || (in a hurry, distracted)
c3 ba Con ăn cơm chưa con? || =c1 || || phone
c4 ba Con ăn cơm chưa con? || =c1 || || phone
c5 linh Ngày nào ba cũng hỏi | có đúng một câu! || Ngày nào ba cũng hỏi, có đúng một câu! || (annoyed, impatient)
c6 linh Ba đâu có biết | con đang làm gì đâu! || Ba đâu có biết con đang làm gì đâu! || (snapping, irritated, raising her voice)
c7 ba Ờ… | vậy thôi con làm đi. || Ờ, vậy thôi, con làm đi con. || (quiet, a little hurt, hiding it, slow) || phone
d1 ship Linh ơi! | Ở nhà gửi đồ ăn vô nè! || Linh ơi! Ở nhà gửi đồ ăn vô nè! || (cheerful, shouting from the door)
d2 khoa Ủa? Cái tấm đen thui này | là cái gì vậy? || Ủa? Cái tấm đen thui này, là cái gì vậy? || (curious, puzzled)
d3 linh Bộ xương! | Có bộ xương để cãi rồi! || Bộ xương! Có bộ xương để cãi rồi! || (overjoyed, shouting)
e1 linh Kính thưa quý tòa! | Bài của em… 47 trang! || Kính thưa quý tòa! Bài của em, bốn mươi bảy trang! || (solemn, loud, proud)
e2 xba Dài quá con ơi. | Nói khúc xương thôi. || Dài quá con ơi. Nói khúc xương thôi. || (tired, dry, kind) || bone
e3 linh Khúc xương… | là khúc nào ông? || Khúc xương, là khúc nào hả ông? || (confused, innocent)
e4 xba Bỏ mỡ. Bỏ da. | Cái gì đứng được… thì giữ. || Bỏ mỡ đi. Bỏ da đi. Cái gì đứng được, thì giữ lại. || (calm, slow, wise) || bone
q1 narrator Khoan! | Skeleton argument là gì? | Bạn có năm giây. || Khoan! {en:Skeleton argument} là gì? Bạn có năm giây.
q2 narrator Là bản tóm tắt những ý chính, | nộp cho tòa trước khi tranh luận. || Là bản tóm tắt những ý chính, nộp cho tòa trước khi tranh luận.
q3 narrator Việt Nam không bắt buộc. | Gần nhất là bản luận cứ của luật sư. || Việt Nam không bắt buộc. Gần nhất, là bản luận cứ của luật sư.
f1 linh Vậy ông cãi thử vụ này coi! | Ba con chỉ biết hỏi một câu. | Ba đâu có hiểu con! || Vậy ông cãi thử vụ này coi! Ba con, chỉ biết hỏi có một câu. Ba đâu có hiểu con! || (cheeky at first, then a little hurt)
f2 xba Vậy… | để tui cãi giùm ổng. || Vậy, để tui cãi giùm ổng. || (quiet, slow, gentle) || bone
g1 xba Xương vai này lệch. | Năm con bốn tuổi, | đòi ngồi cao coi múa lân. || Xương vai này, bị lệch. Năm con bốn tuổi, con đòi ngồi cao, coi múa lân. || (soft, slow, smiling, remembering) || bone
g2 xba Ngón tay này, kim đâm. | Bữa đó may áo | cho con vô lớp một. || Ngón tay này, kim đâm. Bữa đó, ngồi may áo cho con vô lớp một. || (soft, slow, smiling, remembering) || bone
g3 xba Còn cái lưng này… | cõng con qua nước lụt, | ba cây số. || Còn cái lưng này, cõng con qua nước lụt, ba cây số. || (soft, slow, tender, remembering) || bone
g4 linh Khoan đã… | sao ông biết mấy chuyện đó? || Khoan đã. Sao ông biết, mấy chuyện đó? || (suddenly frightened, quiet)
g5 linh Trần Văn Hai… | là tên của ba. || Trần Văn Hai. Là tên của ba. || (whispering, shocked, about to cry)
g6 ba Ba đâu có đau. | Ba… trượt tay thôi. || Ba đâu có đau. Ba, trượt tay thôi. || (gentle, smiling, reassuring, lying)
h1 ba Con ăn cơm chưa con? || =c1 || || phone
h2 linh Skeleton argument của ba… | bỏ hết, còn đúng một ý. || {en:Skeleton argument} của ba. Bỏ hết đi, còn đúng một ý thôi. || (crying softly, understanding)
h3 linh Dạ chưa… | Ba ăn với con nha ba. || Dạ chưa. Ba ăn với con nha ba. || (voice breaking, crying and smiling)
i1 linh Thưa ba… | con xin cãi ba ý. || Thưa ba, con xin cãi ba ý. || (trying to sound solemn, voice trembling)
i2 linh Một: con thấy tấm phim rồi. | Hai: mai con về, | chở ba đi khám. || Một. Con thấy tấm phim rồi. Hai. Mai con về, chở ba đi khám. || (firm, gentle, holding back tears)
i3 linh Ý thứ ba… | con thương BA. || Ý thứ ba. Con thương ba. || (very soft, tender, shy)
i4 ba Ờ… tại khói bếp | cay mắt thôi con. || Ờ, tại khói bếp, cay mắt thôi con. || (choked up, sniffing, pretending) || phone
i5 me Bếp ga mà khói gì ông! || Bếp ga, mà khói gì hả ông! || (teasing, laughing, calling from across the kitchen) || phone
j1 thay Mười điểm. | Không có nhưng! || Mười điểm. Không có nhưng! || (loud, proud, dry)
k1 narrator Ba mẹ bạn hay nhắn câu gì nhất? | Viết xuống đây. | Rồi trả lời họ đi. || Ba mẹ bạn, hay nhắn câu gì nhất? Viết xuống đây. Rồi trả lời họ đi. || (warm, gentle, soft)
l1 linh Under duress là… | dưới cái đầm ạ? || {en:Under duress} là, dưới cái đầm ạ?
l2 narrator Đúng hay sai? | Hẹn bạn ở tập sau! || Đúng hay sai? Hẹn bạn ở tập sau!
"""
T["t16"] = """
a1 can Em mà tắt máy… | là ba mẹ em đi tù. || Em mà tắt máy, là ba mẹ em đi tù. || (cold, low, threatening, slow) || phone
n0 narrator Linh đi thực tập! | Tập 16: Under duress! || Linh đi thực tập! Tập mười sáu! {en:Under duress}
b1 linh Under duress | là dưới cái đầm đó! || {en:Under duress} là dưới cái đầm đó! || (proud, sure of herself)
b2 minh Dưới cái đầm! | Câu này tao nhớ tới già! || Trời ơi, dưới cái đầm! Câu này tao nhớ tới già luôn! || (laughing out loud, can hardly breathe)
b3 khoa Trà sữa của Minh nè! | Ủa… Minh đâu rồi? || Trà sữa của Minh nè! Ủa, Minh đâu rồi? || (cheerful, then puzzled)
c1 minh “Tao về quê rồi. | Đừng tìm tao.” || Tao về quê rồi. Đừng tìm tao nữa. || (flat, empty, lifeless)
c2 khoa Ủa… | nó giận tụi mình hả? || Ủa, nó giận tụi mình hả? || (hurt, confused)
c3 sau Linh ơi! Phòng số 9 | lại có tiếng khóc nữa nè con! || Linh ơi! Phòng số chín, lại có tiếng khóc nữa nè con! || (panicking, scared, loud) || phone
c4 linh Ma thì kệ ma đi cô! | Tụi con đang kiếm người sống! || Ma thì kệ ma đi cô! Tụi con đang kiếm người sống! || (annoyed, in a hurry)
c5 minh “Cho tao mượn 50 triệu. | Gấp lắm.” || Cho tao mượn năm chục triệu. Gấp lắm. || (flat, empty, lifeless)
c6 khoa Năm chục triệu?! | Nick nó bị hack rồi! || Năm chục triệu? Nick của nó, bị hack rồi! || (shocked, loud)
d1 can Nhắn cho bạn em câu cuối. | Rồi cắt hết liên lạc. || Nhắn cho bạn em câu cuối đi. Rồi cắt hết liên lạc. || (cold, low, commanding) || phone
d2 minh Dạ… cho em giỡn một câu, | để tụi nó khỏi nghi. || Dạ, cho em giỡn một câu, để tụi nó khỏi nghi. || (trembling, scared, trying to sound normal)
d3 can Nhắn cái gì? | Đọc tôi nghe. || Nhắn cái gì? Đọc lên, tôi nghe. || (suspicious, cold, slow) || phone
d4 minh Nói với Linh… | tao đang ở dưới cái đầm. || Nói với Linh, tao đang ở dưới cái đầm. || (trembling, forcing a small laugh)
d5 can Nhảm nhí. | Gửi đi. || Nhảm nhí quá. Thôi, gửi đi. || (bored, contemptuous) || phone
e1 khoa Giờ này | mà nó còn giỡn được! || Giờ này, mà nó còn giỡn được! || (annoyed, hurt)
e2 linh Khoan. Dưới cái đầm… | Under the dress… | UNDER DURESS! || Khoan. Dưới cái đầm. {en:Under the dress} {en:Under duress}
e3 vy Under duress là bị ép buộc. | Bị đe dọa, nên phải làm | điều mình không muốn. || {en:Under duress} là bị ép buộc. Bị đe dọa, nên phải làm điều mình không muốn.
e4 linh Minh không có giỡn! | Minh đang kêu cứu! || Minh không có giỡn! Minh đang kêu cứu! || (shouting, urgent, frightened)
q1 narrator Khoan! Bị dọa nên ký giấy nợ 50 triệu. | Giấy đó tính sao? | Bạn có năm giây. || Khoan! Bị dọa, nên ký giấy nợ năm chục triệu. Giấy đó, tính sao? Bạn có năm giây.
q2 narrator Bị đe dọa mà ký, | bạn có quyền xin tòa tuyên vô hiệu. | Trong hai năm, kể từ lúc hết bị đe dọa. || Bị đe dọa mà ký, bạn có quyền xin tòa tuyên vô hiệu. Trong hai năm, kể từ lúc hết bị đe dọa.
f1 khoa Nhưng mà nó ở đâu | mới được chứ?! || Nhưng mà nó ở đâu, mới được chứ? || (desperate)
f2 linh Có tiếng khóc… | PHÒNG SỐ 9! || Có tiếng khóc. Phòng số chín! || (realising, then shouting)
f3 khoa Lỡ… ma thiệt thì sao? || Lỡ, ma thiệt thì sao hả Linh? || (scared, running, out of breath)
f4 linh Ma thì chào. | Bạn thì cứu! || Ma thì chào. Bạn thì cứu! || (fierce, determined, running)
g1 khoa Minh ơi! | Tụi tao tới rồi nè! || Minh ơi! Tụi tao tới rồi nè! || (shouting, bursting in)
g2 can Ai đó? Cản trở điều tra, | tôi bắt hết! || Ai đó? Cản trở điều tra, là tôi bắt hết! || (angry, loud, threatening) || phone
g3 linh Dạ chào anh. Công an | đâu có làm việc qua video call. || Dạ chào anh. Công an, đâu có làm việc qua vi đi ô côn. || (calm, polite, cold, deadpan)
g4 linh Với lại… cái tường | sau lưng anh sắp rớt kìa. || Với lại, cái tường sau lưng anh, sắp rớt kìa. || (calm, deadpan, sweet)
g5 can Em ơi… | cứu anh với. || Em ơi. Cứu anh với. || (whispering, terrified, about to cry) || phone
g6 can Anh cũng bị ép. | Ở đây có hai mươi người. || Anh cũng bị ép. Ở đây, có hai mươi người. || (whispering, crying, desperate) || phone
g7 minh Anh tên gì? | Nhà anh ở đâu? || Anh tên gì? Nhà anh ở đâu? || (soft, urgent, kind)
g8 can Anh tên Tuấn. Mẹ anh… | chắc đang chờ cơm. || Anh tên Tuấn. Mẹ anh, chắc đang chờ cơm. || (whispering, crying) || phone
h1 vy Số máy, giờ gọi, khuôn mặt. | Gửi hết cho công an THẬT. || Số máy, giờ gọi, khuôn mặt. Gửi hết, cho công an thật. || (firm, calm)
h2 me2 Ăn cơm chưa con? || Con ơi, ăn cơm chưa con? || (crying with relief, trembling, tender) || old
i1 linh Sao mày không nói | với tụi tao? || Sao mày không nói với tụi tao? || (hurt, gentle)
i2 minh Nó nói… nói ra | là tụi bây bị bắt chung. || Nó nói, nói ra, là tụi bây bị bắt chung. || (ashamed, quiet, sniffing)
i3 khoa Thì bắt chung! | Ký chung chịu chung mà! || Thì bắt chung! Ký chung, chịu chung mà! || (loud, warm, indignant)
i4 minh Câu đoán sai của Linh… | cứu mạng tao đó. || Câu đoán sai của Linh, cứu mạng tao đó. || (laughing and crying)
k1 narrator Chọn một câu thật kỳ cục, | làm mật khẩu với nhà mình. | Lúc nguy, người thương sẽ hiểu. || Chọn một câu thật kỳ cục, làm mật khẩu với nhà mình. Lúc nguy, người thương sẽ hiểu. || (warm, serious)
l1 linh Red herring là… | con cá trích đỏ ạ? || {en:Red herring} là, con cá trích đỏ ạ?
l2 narrator Đúng hay sai? | Hẹn bạn ở tập sau! || =t15/l2
"""
T["t17"] = """
a1 dn Tôi là mẹ của luật sư Vy! || Tôi là mẹ của luật sư Vy! || (loud, pushy, shouting)
a2 dn2 Tui mới là mẹ nó! || Tui nè, tui mới là mẹ nó! || (wailing, loud)
a3 dn3 Nói láo! Con tui mà! || Nói láo! Con của tui mà! || (shrill, angry, shouting)
a4 narrator Ba người mẹ. | Ai nói thật? || Ba người mẹ. Ai nói thật? || (low, mysterious)
n0 narrator Linh đi thực tập! | Tập 17: Red herring! || Linh đi thực tập! Tập mười bảy! {en:Red herring}
b1 vy Chị đăng tin tìm mẹ rồi. | Lụt năm 96… cái chậu đỏ. || Chị đăng tin tìm mẹ rồi. Trận lụt năm chín sáu, cái chậu đỏ. || (quiet, hiding her hope)
b2 linh Vụ này để em! Red herring, | là lần theo con cá trích đỏ! || Vụ này để em! {en:Red herring} là lần theo con cá trích đỏ!
b3 nam Cá trích tươi nè cô luật sư! | Cá ế thôi, cho cô ăn giùm. || Cá trích tươi nè, cô luật sư! Cá bán ế thôi, cho cô ăn giùm. || (shy, warm, cheerful)
b4 vy Dì Năm, mười năm rồi… | tuần nào cá cũng ế hả dì? || Dì Năm ơi, mười năm rồi, tuần nào cá cũng bán ế hả dì? || (amused, gentle)
b5 nam Thì… | tại tui bán dở quá mà. || Thì, tại tui bán dở quá mà. || (embarrassed, looking away, soft laugh)
c1 dn Cái chậu đây! | Tui giữ ba chục năm rồi! || Cái chậu đây nè! Tui giữ ba chục năm rồi! || (loud, triumphant)
c2 linh Còn nguyên tem nè cô. | Ba mươi chín ngàn. || Còn nguyên tem nè cô. Ba mươi chín ngàn. || (flat, deadpan)
c3 dn2 Con ơi là con! | Mẹ khóc ba chục năm rồi! || Con ơi là con! Mẹ khóc ba chục năm rồi! || (wailing, sobbing theatrically)
c4 khoa Ủa cô… | cô rớt củ hành nè. || Ủa cô ơi, cô làm rớt củ hành nè! || (innocent, helpful)
c5 dn3 Tui biết! Sau lưng nó | có nốt ruồi đen! || Tui biết! Sau lưng nó, có nốt ruồi đen! || (shrill, certain)
c6 minh Cái đó là | hột trân châu mà cô. || Cái đó, là hột trân châu mà cô. || (calm, deadpan)
c7 vy Chắc… không còn ai | chờ chị đâu. || Chắc là, không còn ai chờ chị đâu. || (quiet, sad, a tired smile)
q1 narrator Khoan! Vậy ai mới là mẹ thật? | Bạn có năm giây. || Khoan! Vậy ai, mới là mẹ thật? Bạn có năm giây.
q2 narrator Bạn đang nhìn ba người này, đúng không? | Vậy là bạn dính Red herring rồi! || Bạn đang nhìn ba người này, đúng không? Vậy là bạn dính {en:Red herring} rồi!
q3 narrator Là chi tiết đánh lạc hướng, | làm mình nhìn sai chỗ. | Coi lại đi. Trong hình còn ai? || Là chi tiết đánh lạc hướng, làm mình nhìn sai chỗ. Coi lại đi. Trong hình, còn ai?
d1 nam Trời mưa lớn. Mấy đứa ghé nhà dì, | ăn miếng cơm. || Trời mưa lớn quá. Mấy đứa ghé nhà dì, ăn miếng cơm. || (warm, inviting)
d2 nam Khúc này nhiều thịt nè. | Cô ăn đi. || Khúc này nhiều thịt nè. Cô ăn đi cô. || (tender, trying to sound casual)
d3 nam Còn tui… | tui thích ăn đầu cá. || Còn tui, tui thích ăn đầu cá. || (casual, smiling, lying)
d4 linh Khoan. Câu này… | mình nghe ở đâu rồi ta? || Khoan. Câu này, mình nghe ở đâu rồi ta? || (slow, suspicious)
d5 me Mẹ thích ăn đầu cá mà con! || Mẹ thích ăn đầu cá mà con! || (warm, cheerful) || phone
d6 mem Mẹ thích ăn đầu cá! || Ờ, mẹ thích ăn đầu cá mà! || (warm, casual, gentle) || phone
d7 bn Bà thích ăn đầu cá! || Bà thích ăn đầu cá lắm con! || (old, warm, laughing)
d8 linh Mẹ nào cũng nói dối | y chang nhau hết! || Mẹ nào cũng nói dối, y chang nhau hết! || (stunned, realising)
d9 linh Cái đầu cá… | mới là Red herring! || Cái đầu cá, mới là {en:Red herring}
e1 vy Dì Năm… | dì là ai vậy? || Dì Năm ơi. Dì là ai vậy dì? || (barely audible, trembling)
e2 nam Tui… tui bán cá mà. | Đâu có phải ai đâu. || Tui, tui bán cá mà. Đâu có phải ai đâu. || (frightened, stammering, denying)
e3 nam Nước cuốn đi. Lúc bơi về được… | con đâu còn ở đó nữa. || Nước cuốn đi. Lúc bơi về được, con đâu còn ở đó nữa. || (crying quietly, remembering)
e4 nam Tới hai năm sau mới kiếm ra. | Mà nhà người ta… | cho con ăn no, cho con đi học. || Tới hai năm sau, mới kiếm ra. Mà nhà người ta, cho con ăn no, cho con đi học. || (crying quietly, ashamed)
e5 nam Con mặc áo trắng đẹp quá. | Má… toàn mùi cá thôi. || Con mặc áo trắng, đẹp quá. Má, toàn mùi cá thôi. || (crying, smiling, ashamed)
e6 vy Con cũng thích | ăn đầu cá. || Con, cũng thích ăn đầu cá. || (crying, smiling, soft)
e7 nam Xạo! Hồi đó… | con đâu có răng! || Xạo! Hồi đó, con đâu có răng! || (laughing and crying at the same time)
f1 vy Điều 90. Con có quyền | nhận mẹ của mình. || Điều chín mươi. Con có quyền, nhận mẹ của mình. || (formal, voice breaking)
f2 nam Vậy mẹ… | có được nhận con không? || Vậy mẹ, có được nhận con không? || (timid, hopeful, whispering)
f3 vy Điều 91. | Được chứ… má. || Điều chín mươi mốt. Được chứ, má. || (crying, smiling, very soft)
g1 nam Bà con ơi! | Cá hôm nay hết ế rồi! || Bà con ơi! Cá hôm nay, hết ế rồi! || (joyful, shouting across the beach)
k1 narrator Mẹ bạn hay nói dối câu gì nhất? | Viết xuống đi. | Rồi gắp cho mẹ khúc ngon. || Mẹ bạn, hay nói dối câu gì nhất? Viết xuống đi. Rồi gắp cho mẹ, khúc ngon. || (warm, gentle, soft)
l1 linh Time-barred là… | quán bar tính giờ ạ? || {en:Time-barred} là, quán bar tính giờ ạ?
l2 narrator Đúng hay sai? | Hẹn bạn ở tập sau! || =t15/l2
"""
T["t18"] = """
a1 co Trần Khánh Linh? || Trần Khánh Linh? || (an old teacher calling the roll, clear, gentle)
a2 co Lại vắng nữa rồi. || Em Linh, lại vắng nữa rồi. || (gentle, a little sad)
a3 co Hôm nay… | lớp mình vắng hết. || Hôm nay, lớp mình vắng hết. || (quiet, lonely)
n0 narrator Linh đi thực tập! | Tập 18: Time-barred! || Linh đi thực tập! Tập mười tám! {en:Time-barred}
b1 linh Ở đó một ly trà sữa | là tính một giờ hả chị? || Ở quán bar đó, một ly trà sữa, là tính một giờ hả chị? || (dreamy, excited)
b2 vy Time-barred là hết thời hiệu. | Để quá lâu, thì hết quyền kiện. || {en:Time-barred} là hết thời hiệu. Để quá lâu, thì hết quyền kiện.
b3 linh Vậy… mười bốn năm | là quá lâu chưa chị? || Vậy, mười bốn năm, là quá lâu chưa chị? || (suddenly quiet, worried)
b4 khoa Ủa? | Linh thiếu nợ ai hả? || Ủa? Linh thiếu nợ ai hả? || (surprised)
b5 linh Mình thiếu… | một lời xin lỗi. || Mình thiếu, một lời xin lỗi. || (quiet, ashamed)
c1 co Ai làm bể | đồng hồ của cô? || Ai làm bể đồng hồ của cô? || (calm, serious)
c2 kid Chắc bạn An đó cô! || Chắc là bạn An làm đó cô! || (loud, accusing)
c3 co Thôi. Cô tự làm rớt. | Không phải bạn nào hết. || Thôi. Cô tự làm rớt đó. Không phải bạn nào hết. || (kind, calm, protective)
c4 linh Là mình làm. | Mà mình không dám nói. || Là mình làm. Mà mình, không dám nói. || (ashamed, quiet)
c5 linh Hè đó, nhà mình chuyển đi. | Vậy là… mười bốn năm. || Hè đó, nhà mình chuyển đi. Vậy là, mười bốn năm. || (quiet, sad)
q1 narrator Khoan! Tranh chấp hợp đồng, | bạn có mấy năm để kiện? | Bạn có năm giây. || Khoan! Tranh chấp hợp đồng, bạn có mấy năm để kiện? Bạn có năm giây.
q2 narrator Ba năm, tính từ ngày bạn biết | quyền lợi của mình bị xâm phạm. || Ba năm, tính từ ngày bạn biết, quyền lợi của mình bị xâm phạm.
d1 chu Trường dời lâu rồi con. | Cô quên hết mọi người rồi. || Trường dời lâu rồi con. Cô quên hết mọi người rồi. || (kind, sad, low)
d2 chu Mà sáng nào cô cũng ra đây… | điểm danh. || Mà sáng nào, cô cũng ra đây, điểm danh. || (quiet, sad)
d3 linh Cô ơi! | Em là Linh nè cô! || Cô ơi! Em là Linh nè cô! || (moved, hopeful)
d4 co Con nhầm rồi. | Linh của cô… nhỏ xíu à. || Con nhầm rồi. Em Linh của cô, nhỏ xíu à. || (polite, kind, confused, smiling)
d5 linh Trễ rồi thầy ơi. | Hết thời hiệu thiệt rồi. || Trễ rồi thầy ơi. Hết thời hiệu thiệt rồi. || (crying, defeated)
d6 thay Hết thời hiệu, | là không ai kiện em được nữa. || Hết thời hiệu, là không ai kiện em được nữa. || (calm, slow)
d7 thay Mà đâu có ai | cấm em trả. || Mà đâu có ai, cấm em trả. || (warm, slow, a small smile)
e1 linh Khoa! Minh! | Kiếm giùm tao 31 người! || Khoa ơi! Minh ơi! Kiếm giùm tao, ba mươi mốt người! || (excited, shouting, determined)
e2 ship An lớp 2B hả? | Anh nè! || An lớp hai bê hả? Anh nè! || (cheerful, surprised)
e3 linh Anh… học chung | với em hả?! || Anh, học chung với em hả? || (shocked, disbelief)
e4 ship Anh học lớp hai… | tới ba năm lận! || Anh học lớp hai, tới ba năm lận! || (proud, laughing)
f1 co Lê Văn An? || Lê Văn An? || (an old teacher calling the roll, gentle, tired)
f2 ship Dạ có! || Dạ có! Dạ có cô ơi! Dạ có! || (loud, clear, moved)
f3 co Nguyễn Thị Bông? || Nguyễn Thị Bông? || (surprised, trembling)
f4 bong Dạ có! || Dạ có! Dạ có cô ơi! Dạ có! || (bright, clear, happy)
f5 co Phạm Quốc Tí? || Phạm Quốc Tí? || (moved, voice trembling)
f6 ti Dạ có! Em đang ở Nhật | nè cô ơi! || Dạ có! Em đang ở Nhật nè cô ơi! || (shouting happily) || phone
f7 co Trần… Khánh Linh? || Trần Khánh Linh? || (very quiet, trembling, hopeful)
f8 linh Dạ… có. || Dạ, có ạ. || (crying, very soft)
f9 linh Thưa cô. Đồng hồ của cô… | là em làm bể. || Thưa cô. Đồng hồ của cô, là em làm bể. || (crying, brave)
f10 co Em trễ… | mười bốn năm. || Em trễ, mười bốn năm. || (soft, slow, a smile in the voice)
f11 co Cô biết là em lâu rồi. | Cô chờ em nói thôi. || Cô biết là em, lâu rồi. Cô chờ em nói thôi. || (tender, forgiving, old)
f12 co Vô chỗ ngồi đi em. | Hôm nay… lớp mình đủ rồi. || Vô chỗ ngồi đi em. Hôm nay, lớp mình đủ rồi. || (happy, moved, tender)
k1 narrator Thầy cô đầu tiên của bạn tên gì? | Điểm danh ở dưới đi. | Thầy cô vẫn đang chờ đó. || Thầy cô đầu tiên của bạn, tên gì? Điểm danh ở dưới đi. Thầy cô, vẫn đang chờ đó. || (warm, gentle, soft)
l1 linh Survival clause là… | trò chơi sinh tồn ạ? || {en:Survival clause} là, trò chơi sinh tồn ạ?
l2 narrator Đúng hay sai? | Hẹn bạn ở tập sau! || =t15/l2
"""
T["t19"] = """
a1 khoa Bà nội mình… | mất một năm rồi. || Bà nội của mình, mất một năm rồi. || (quiet, sincere)
a2 khoa Mà chiều nào… | cơm của bà cũng tới. || Mà chiều nào, cơm của bà cũng tới. || (quiet, mysterious)
n0 narrator Linh đi thực tập! | Tập 19: Survival clause! || Linh đi thực tập! Tập mười chín! {en:Survival clause}
b1 linh Ngày nào cũng tới hả?! | Ai đem vậy? || Ngày nào cũng tới hả? Ai đem tới vậy? || (astonished)
b2 khoa Khoa… chưa mở cửa coi | lần nào hết. || Khoa, chưa mở cửa coi lần nào hết. || (quiet, avoiding)
b3 minh 365 ngày | mà không coi?! || Ba trăm sáu mươi lăm ngày, mà không coi? || (shocked)
b4 khoa Lỡ coi… mà không phải bà nội. | Rồi sao? || Lỡ coi, mà không phải bà nội. Rồi sao? || (very quiet, sad)
b5 linh Vậy để tụi này canh! | Survival clause! | Trò chơi sinh tồn! || Vậy để tụi này canh! {en:Survival clause} Trò chơi sinh tồn!
b6 minh Luật chơi: ai ngủ trước, | người đó rửa chén. || Luật chơi nè. Ai ngủ trước, người đó rửa chén. || (serious, whispering)
c1 linh Đứng lại! | Ma hay là người?! || Đứng lại! Ma hay là người? || (shouting, scared and brave)
c2 tu Trời đất ơi! | Tui! Tui Tư hủ tiếu đây! || Trời đất ơi! Tui nè! Tui là Tư hủ tiếu đây! || (terrified, shouting)
c3 minh Vậy là chú nấu | cả năm nay luôn hả chú? || Vậy là chú nấu, cả năm nay luôn hả chú? || (amazed)
c4 tu Đâu có! Tui… | tui có thứ Hai à. || Đâu có! Tui, tui có thứ hai à. || (shy, embarrassed)
c5 linh Ủa? | Vậy còn thứ Ba? || Ủa? Vậy còn thứ ba? || (puzzled)
c6 dn Thứ Ba là tui! || Ngày thứ ba, là tới tui! || (cheerful, calling from a window)
c7 chu Thứ Tư nhà tui! || Thứ tư là nhà tui nè! || (cheerful, calling)
c8 tam Thứ Năm tới tui nè! || Ngày thứ năm, là tới phiên tui nè! || (booming, cheerful)
c9 sau Thứ Sáu là tui đó! || Thứ sáu là tui đó nghen! || (sweet, proud, calling)
c10 be Thứ Bảy nhà con! || Thứ bảy là nhà con nè! || (shy, proud child)
c11 dn2 Chủ Nhật nấu chung! || Chủ nhật, thì cả xóm nấu chung! || (cheerful, calling)
c12 linh Ai biểu cả xóm | nấu vậy chú? || Ai biểu cả xóm nấu vậy chú? || (stunned, moved)
c13 tu Thì… | bà nó chớ ai. || Thì, bà nội của nó chớ ai. || (quiet, warm)
d1 bn “Tui bán cháo thiếu cho cả xóm, | ba chục năm. Khỏi ai trả.” || Tui bán cháo thiếu cho cả xóm, ba chục năm. Khỏi ai trả hết. || (old, warm, slow)
d2 bn “Tui đi rồi, mỗi nhà nấu cho thằng Khoa | một bữa. Tới khi nó ra trường.” || Tui đi rồi, mỗi nhà nấu cho thằng Khoa một bữa. Tới khi nó ra trường. || (old, warm, slow, smiling)
q1 narrator Khoan! Nghỉ việc rồi, | điều khoản nào vẫn theo bạn? | Bạn có năm giây. || Khoan! Nghỉ việc rồi, điều khoản nào, vẫn còn theo bạn? Bạn có năm giây.
q2 narrator Giữ bí mật! Hợp đồng hết rồi, | mà điều khoản đó vẫn còn sống. | Đó là Survival clause. || Giữ bí mật! Hợp đồng hết rồi, mà điều khoản đó vẫn còn sống. Đó là {en:Survival clause}
e1 linh Đừng nói Khoa nha chú. | Nó tưởng… là bà nội. || Đừng nói Khoa nha chú. Nó tưởng, là bà nội. || (whispering, worried)
e2 khoa Khoa… nghe hết rồi. || Khoa, nghe hết rồi. || (quiet, numb)
e3 khoa Vậy là… | bà nội đi thiệt rồi hả? || Vậy là, bà nội đi thiệt rồi hả? || (voice breaking, like a little boy)
e4 tu Bà đi rồi con. | Mà lời bà dặn… thì vẫn còn. || Bà đi rồi con. Mà lời bà dặn, thì vẫn còn. || (gentle, moved)
e5 linh Hợp đồng hết rồi. Mà điều này… | vẫn còn sống đó Khoa. || Hợp đồng hết rồi. Mà điều này, vẫn còn sống đó Khoa. || (soft, tender)
f1 minh Khoan! Mặt sau… | còn một điều nữa. || Khoan! Mặt sau, còn một điều nữa nè. || (surprised, quiet)
f2 bn “Điều cuối. Khoa ơi, con ăn no rồi… | thì nấu cho người khác nghen.” || Điều cuối. Khoa ơi, con ăn no rồi, thì nấu cho người khác nghen. || (old, very tender, smiling)
g1 linh Mặn dữ vậy trời! || Trời ơi, mặn dữ vậy trời! || (choking, laughing)
g2 khoa Mặn… y chang | bà nội nấu luôn. || Mặn, y chang bà nội nấu luôn. || (laughing and crying)
h1 be Anh ơi… | sao anh nấu cho em? || Anh ơi, sao anh nấu cho em? || (shy, curious)
h2 khoa Tại vì… | anh có hợp đồng. || Tại vì, anh có hợp đồng. || (soft, warm, smiling through tears)
k1 narrator Ai từng nấu cho bạn một bữa, | mà không đòi trả? | Nhắc tên người đó đi. || Ai từng nấu cho bạn một bữa, mà không đòi trả? Nhắc tên người đó đi. || (warm, gentle, soft)
l1 linh Class action là… cả lớp | đóng phim hành động ạ? || {en:Class action} là, cả lớp đóng phim hành động ạ?
l2 narrator Đúng hay sai? | Hẹn bạn ở tập sau! || =t15/l2
"""
T["t20"] = """
a1 nam Xóa tên rồi… | thì làng tui tên gì? || Xóa tên rồi, thì làng tui, tên gì? || (stunned, hurt, quiet)
a2 ghe Tên này… | người ta mua mất rồi dì. || Cái tên này, người ta mua mất rồi dì ơi. || (ashamed, quiet)
n0 narrator Linh đi thực tập! | Tập 20: Class action! || Linh đi thực tập! Tập hai mươi! {en:Class action}
b1 vy Có công ty ở nước ngoài | đăng ký luôn cái tên Làng Cát. || Có công ty ở nước ngoài, đăng ký luôn cái tên Làng Cát. || (cold, angry, controlled)
b2 nam Mắm tui, làng tui… mà tui phải | trả tiền mới được ghi tên hả? || Mắm của tui, làng của tui, mà tui phải trả tiền, mới được ghi tên hả? || (hurt, angry)
b3 ghe Thôi, đóng cho rồi. | Mình nhỏ xíu, cãi ai nghe. || Thôi, đóng tiền cho rồi. Mình nhỏ xíu, cãi ai nghe. || (tired, defeated)
b4 linh Class action! Cả lớp | đóng phim hành động! || {en:Class action} Cả lớp đóng phim hành động!
b5 vy Class action là kiện tập thể. | Nhiều người cùng bị thiệt, | gộp lại thành một vụ. || {en:Class action} là kiện tập thể. Nhiều người cùng bị thiệt, gộp lại thành một vụ.
b6 linh Một người thì nhỏ… | mà gộp lại thì lớn! || Một người thì nhỏ. Mà gộp lại, thì lớn! || (realising, excited)
q1 narrator Khoan! Một ngàn người, | mỗi người mất 50 ngàn. Kiện sao cho đáng? | Bạn có năm giây. || Khoan! Một ngàn người, mỗi người mất năm chục ngàn. Kiện sao, cho đáng? Bạn có năm giây.
q2 narrator Gộp lại! Ở Mỹ, đó là Class action. | Ở Việt Nam, nhiều người | cũng được cùng khởi kiện một vụ. || Gộp lại! Ở Mỹ, đó là {en:Class action} Ở Việt Nam, nhiều người cũng được cùng khởi kiện một vụ.
c1 doi Làng Cát? Tên đó | do chúng tôi nghĩ ra. | Bà có giấy tờ gì không? || Làng Cát? Tên đó, do chúng tôi nghĩ ra. Bà có giấy tờ gì không? || (smooth, arrogant, mocking)
c2 nam Giấy tờ… trôi hết | trong trận lụt năm 96 rồi. || Giấy tờ, trôi hết trong trận lụt năm chín sáu rồi. || (quiet, helpless)
c3 toa Tám giờ sáng mai. | Tòa cần bằng chứng. || Tám giờ sáng mai. Tòa cần bằng chứng. || (formal, deep, neutral)
c4 doi Không có giấy tờ… | thì không có làng. || Không có giấy tờ, thì không có làng. || (cold, smiling, cruel)
d1 linh Nhà mình mất giấy. | Mà người khác… đâu có mất! || Nhà mình mất giấy. Mà người khác, đâu có mất! || (slow, then excited)
d2 khoa Ai mà giữ cái chai mắm | ba chục năm hả Linh? || Ai mà giữ cái chai mắm, ba chục năm hả Linh? || (tired, doubtful)
d3 bhn Bà còn giữ | cái chai đây cháu ơi! || Bà còn giữ cái chai đây, cháu ơi! || (warm, excited, old)
d4 kieu Ba tôi đem theo cái hũ này. | Bốn chục năm rồi, ở xứ tuyết. || Ba tôi đem theo cái hũ này. Bốn chục năm rồi, ở xứ tuyết. || (moved, nostalgic)
d5 ship Ủa gì đông vậy? | Concert quốc gia hả? || Ủa, gì mà đông vậy? Côn sớt quốc gia hả? || (excited, shouting, laughing)
e1 linh Họ đâu có quen mình. | Sao họ giúp dữ vậy thầy? || Họ đâu có quen mình. Sao họ giúp dữ vậy thầy? || (soft, moved, wondering)
e2 thay Em biết sao người mình | kêu nhau là đồng bào không? || Em biết sao, người mình kêu nhau là đồng bào không? || (calm, warm, slow)
e3 thay Một bọc, trăm trứng. | Nên đâu có ai… là người lạ. || Một bọc, trăm trứng. Nên đâu có ai, là người lạ. || (warm, slow, like telling a legend)
e4 thay Class action hả? | Mình có… mấy ngàn năm rồi. || {en:Class action} hả? Mình có, mấy ngàn năm rồi. || (dry, proud, smiling)
f1 toa Nguyên đơn… | là những ai? || Nguyên đơn, là những ai? || (formal, deep, neutral)
f2 co Để cô điểm danh. | Hà Nội? || Để cô điểm danh. Hà Nội? || (an old teacher calling the roll, clear, strong)
f3 bhn Dạ có! || Dạ có! Dạ có cô ơi! Dạ có! || (strong, clear, proud, old)
f4 co Huế? || Huế đâu rồi? || (an old teacher calling the roll, clear, strong)
f5 chu Dạ có! || Dạ có! Dạ có cô ơi! Dạ có! || (loud, clear, proud)
f6 co Sài Gòn? || Sài Gòn đâu? || (an old teacher calling the roll, clear, strong)
f7 bong Dạ có! || Dạ có! Dạ có cô ơi! Dạ có! || (loud, bright, proud)
f8 co Cần Thơ? || Cần Thơ đâu? || (an old teacher calling the roll, clear, strong)
f9 tam Dạ có! || Dạ có! Dạ có cô ơi! Dạ có! || (booming, loud, proud)
f10 co Người mình… | ở xa nhà? || Người mình, ở xa nhà? || (tender, clear)
f11 kieu Dạ có! || Dạ có! Dạ có cô ơi! Dạ có! || (moved, loud, proud)
f12 co Làng Cát? || Làng Cát đâu rồi? || (strong, moved, loud)
f13 phu Dạ… | em cũng có. || Dạ. Em cũng, có ạ. || (shy, brave, soft)
g1 toa Cái tên này… | thuộc về người của nó. || Cái tên này, thuộc về người của nó. || (formal, deep, a little moved)
g2 nam Làng mình… | có tên lại rồi bà con ơi! || Làng mình, có tên lại rồi bà con ơi! || (crying with joy, shouting)
h1 linh Em đoán đúng rồi nha! Class action… | là cả lớp hành động! || Em đoán đúng rồi nha! {en:Class action} là cả lớp hành động!
h2 thay Ừ. Lần này… | em đúng. || Ừ. Lần này, em đúng. || (soft, proud, smiling)
k1 narrator Một người thì nhỏ. | Đồng bào… thì chưa bao giờ nhỏ. | Bạn đang ở đâu? Điểm danh đi! || Một người, thì nhỏ. Đồng bào, thì chưa bao giờ nhỏ. Bạn đang ở đâu? Điểm danh đi! || (warm, proud, moving)
l1 linh White knight là… | bạch mã hoàng tử ạ? || {en:White knight} là, bạch mã hoàng tử ạ?
l2 narrator Đúng hay sai? | Hẹn bạn ở mùa sau! || Đúng hay sai? Hẹn bạn ở mùa sau nhé!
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
