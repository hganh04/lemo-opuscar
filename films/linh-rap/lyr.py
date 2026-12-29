# bar -> (16-step grid measured from the sample, new words); 105 BPM, bar 9 starts at 20.636 s
B4=240/105; O=.065
L={9:("XX.X XXX. XX.X ..XX","Linh mới vào văn phòng luật, tay còn ly trà sữa"),
10:("XX.X XXX. XXX. X.XX","hợp đồng dày ba trăm trang, chị bảo ngồi dò và sửa"),
11:(".X.X X.XX XX.X XXXX","một dấu phẩy đi lạc là cả phòng run như cầy sấy"),
12:("XXX. XX.X .X.X X.X.","sếp liếc qua, hỏi ai đánh máy vậy, đứng dậy"),
13:("XXX. .XXX XX.X XX.X","khách bảo rằng đọc làm chi, cứ đặt bút mà ký đi"),
14:("X.XX .XXX .XXX .XXX","dạ cho em soi thật kỹ, kẻo mai mốt nghèo hết ví"),
15:(".X.X XX.X XXX. XXXX","hợp đồng mua với bán, phạt vi phạm quá tám phần trăm"),
16:(".XXX .XXX XX.X X.XX","thì phần dư coi như gió bay qua sông, khỏi hỏi thăm"),
17:(".XXX .XXX .X.X XX.X","nhìn qua Khoa mặt tỉnh queo mà tay đang viết thơ"),
18:("XXX. XXXX .X.X XX.X","Linh hỏi bài, nó ngước lên xong hỏi lại đang mấy giờ"),
19:("X.XX .X.X X.XX .XXX","Minh giao tới nguyên thùng, trà sữa ba mươi lăm cốc"),
20:(".XX. XXXX .XX. X.XX","hóa đơn tính ra bằng luôn tiền nhà, nghe mà sốc"),
21:("X.XX XXXX .XX. X.XX","ai đặt đây, không ai lên tiếng, vậy là liên đới chung"),
22:("X.X. XXX. XX.X .X.X","một đứa mà bỏ trốn là cả đám đền cùng"),
23:("XXXX .X.. XXXX XXX.","sai có một ly, lo đi cả mười dặm nhớ nghe cưng"),
24:("XXXX .XXX .... ....","đây là Trà Sữa Đổi Bổ Sung")}
if __name__=="__main__":
    for b,(g,t) in L.items(): print(b,g.count("X"),len(t.split()),"" if g.count("X")==len(t.split()) else "<<<<")
