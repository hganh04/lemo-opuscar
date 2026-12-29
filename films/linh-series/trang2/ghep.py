"""ghep.py: the second page (episodes 15 to 20) out of the first one (../trang/index.html: its look and its script), the posting texts of the season (linh-phim/tools/loi.py) and the uploaded files (kho.json) -> index.html"""
import ast, json, re; from pathlib import Path
H = Path(__file__).resolve().parent; s = (H/"../trang/index.html").read_text("utf-8"); K = json.loads((H/"kho.json").read_text("utf-8")) if (H/"kho.json").exists() else {}
src = (H/"../../linh-phim/tools/loi.py").read_text("utf-8"); T = next(n for n in ast.parse(src).body if isinstance(n, ast.Assign) and n.targets[0].id == "E"); L = {k.value: {w.arg: ast.literal_eval(w.value) for w in v.keywords} for k, v in zip(T.value.keys, T.value.values)}
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
def cut(a, b, new):   # everything from a up to b (b stays)
    global s
    i = s.index(a); j = s.index(b, i); s = s[:i]+new+s[j:]
J = lambda x: json.dumps(x, ensure_ascii=False)
rep("<title>Linh đi thực tập: áo Khoa Luật mới</title>", "<title>Linh đi thực tập: tập 15 đến 20</title>")
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Kho phim và lời đăng tập 15 đến 20 của loạt hoạt hình Linh đi thực tập, mỗi tập nhại một phim nổi tiếng. Bấm ảnh bìa để xem thử, tải phim gốc và ảnh bìa, đánh dấu đã đăng YouTube, TikTok hay Facebook, rồi chép tiêu đề, mô tả, chú thích, bài Facebook và bình luận ghim. Có lịch đăng đề xuất. Nền xanh dương, nút cam.">', s)
rep("<h1>Linh đi thực tập</h1>", "<h1>Linh đi thực tập, tập 15 đến 20</h1>")
rep("<p>Đủ 14 tập và 9 ngoại truyện, bản áo Khoa Luật may lại ngày 27/12. Bấm một tập để xem, tải phim và chép lời đăng.</p>", "<p>Mùa điện ảnh: một vụ kiện, sáu tập, mỗi tập nhại một phim nổi tiếng. Bấm một tập để xem, tải phim và chép lời đăng.</p>")
rep('<a href="https://claude.ai/artifact/TvJSjeSY22HLHXpWfjbAdw">Tập 15 đến 20</a>', '<a href="https://claude.ai/artifact/EhVSvy221nyNQg7CMGazx7">Tập 1 đến 14 và ngoại truyện</a>')
# the timetable: the owner has not chosen the days
cut('  <p>Đăng lúc <strong>19:30</strong>', '  <ol id="lichds">', '  <p>Đây là <strong>lịch đề xuất</strong>, nối theo nhịp cũ: thứ Ba và thứ Sáu, 19:30, sau tập 14. Tập nào người lạ xem cũng hiểu nên có thể đăng sớm hơn, miễn giữ đúng thứ tự 15 đến 20. Bấm tên tập để lấy lời đăng.</p>\n')
cut('    <p><strong>Thứ Hai 28/12:</strong>', '  </div>\n</div></section>\n\n<section class="band" id="thu-xin-phep">', """    <p><strong>Trước khi đăng tập 15:</strong> xem trọn cả sáu tập một lần, có bật tiếng. Nhờ giảng viên soát các điều luật dùng trong phim và lời đăng: Điều 127, 132, 150 và 427 Bộ luật Dân sự 2015, Điều 188 Bộ luật Tố tụng dân sự 2015.</p>
    <p><strong>Trước mỗi tập 2 ngày:</strong> tải lên YouTube ở chế độ riêng tư, xem mục bản quyền có báo gì không, rồi hẹn giờ.</p>
    <p><strong>Tối đăng:</strong> ghim bình luận ngay, trả lời bình luận trong giờ đầu.</p>
    <p><strong>Sau tập 16:</strong> chụp biểu đồ giữ chân người xem của TikTok để biết người ta lướt đi ở giây nào.</p>
""")
cut('    <li><strong>Chỉ đăng phim tải từ trang này.</strong>', '    <li><strong>TikTok:</strong>', """    <li><strong>Chỉ đăng phim tải từ trang này.</strong> Đây là bản ngày 29/12 có bảng tên tập. Các file cũ hơn trong đoạn chat thì bỏ.</li>
    <li><strong>Tập 18 và 20 bắt buộc giữ dòng nguồn đàn piano</strong> trong lời đăng. Tác giả cho dùng miễn phí với điều kiện ghi tên.</li>
    <li><strong>Đăng đúng thứ tự.</strong> Tập 19 kết bằng câu “giọng này nghe quen quá”, tập 20 mới cho biết là ai.</li>
""")
s = re.sub(r"    <li><strong>Tập 10 nên đăng trước giao thừa</strong>.*?</li>\n", "", s)
# the films
FILM = {15: "The Shining", 16: "The Godfather (Bố Già)", 17: "Thám tử lừng danh Conan", 18: "Interstellar", 19: "Squid Game (Trò chơi con mực)", 20: "Avengers: Endgame"}; assert all(L[f"t{n}"]["film"].startswith(v[:9]) for n, v in FILM.items())
E = [f"{{n:{e['n']},term:{J(e['term'])},hook:{J(e['s'])},tthook:{J(e['tt'])},\n sum:{J(e['m'])},\n fic:{J(f'''Tập này nhại vui phim {e['film']}: hình vẽ, lời thoại và nhạc đều tự làm, không dùng hình, tiếng hay nhạc của phim gốc, và không liên quan tới hãng phim.''')},\n school:'ao',music:{J(e['mu'])}+' '+{'PIANO' if e['n'] in (18, 20) else 'CC0'}.replace(OWN+' ',''),tg:{J(' #trasua '+e['tag'])},\n bl:{J(e['pin'])}}}" for e in L.values()]
cut("const E=[", "];", "const E=[\n"+",\n".join(E)+"\n"); s = re.sub(r"(?m)^const TD=\{.*$", lambda m: "const TD="+J({e["n"]: e["yt"] for e in L.values()})+";", s, count=1)
rep("let cur=1;", "let cur=15;"); NGAY = [(2, 16), (2, 19), (2, 23), (2, 26), (3, 2), (3, 5)]
cut("const LICH=[", "];", "const LICH=[\n"+",\n".join(f"[[2027,{m},{d}],{e['n']},'',{J('Nhại '+e['film']+'.')}]" for (m, d), e in zip(NGAY, L.values()))+"\n")
cut("const KHO={", "const O=id", "const KHO="+json.dumps(K, ensure_ascii=False, separators=(",", ":")).replace("},", "},\n")+";\n")
rep("  const tt=`${e.hook}\n", "  const tt=`${e.tthook||e.hook}\n")
rep(".eps{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr))", ".eps{display:grid;grid-template-columns:repeat(auto-fit,minmax(96px,1fr))"); rep("`Ngày đăng: ${", "`Ngày đề xuất: ${")
(H/"index.html").write_text(s, "utf-8"); print(len(s), "bytes", len(K), "films")
