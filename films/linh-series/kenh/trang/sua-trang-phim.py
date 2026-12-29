#!/usr/bin/env python3
# sua-trang-phim.py [--ap file.html …]: the text changes that the page with the films ("Linh đi thực tập: áo Khoa Luật mới") needs for the channel:
# its name filled in, a title for YouTube, a text and a "posted" button for Facebook, the letter moved to the kit page. Films, KHO and dates stay as they are.
# Without --ap it prints the edits as JSON for the artifact tool edit_version; with it, it changes a finished index.html in place. ghep.py of the page calls it last.
import json, sys
KIT = 'https://claude.ai/artifact/GaKmgXmUdTZWRbe5bwvgzj'
T = {1:'Execute là… xử tử khách hàng?!',2:'Xóa đúng hai chữ, mất toi 5 tỷ?',2.1:'Linh bỏ trà sữa, cả thế giới phải bỏ theo!',3:'Trễ đúng một ngày, mất 300 áo!',4:'Thầy hứa bao trà sữa rồi đổi ý, kiện được không?',4.1:'Uống 12 ly vì tưởng quán mời',5:'Linh kiện Ông Trời!',5.1:'Hợp đồng này đang… bực bội?',6:'Ba người ký, một mình Linh trả 120 triệu?',6.1:'Tới hạn trả nợ là Khoa… đứng hình',7:'Linh về nhà, gặp một Linh khác!',7.1:'Bữa tiệc thứ ba trong hợp đồng?',8:'Trễ một phút, đền một ly trà sữa',8.1:'Lấy hợp đồng ra… chữa bệnh?',8.2:'Bắt Ông Táo ký cam kết giữ bí mật!',9:'Phòng trọ này ồn một cái là NÓ về',9.1:'Mặc áo cho tới rách mới đúng hợp đồng?',10:'Năm nay làm gì có 30 Tết!',10.1:'Khấn thật quá, bạn thân nghe hết',11:'Bị đuổi việc mà mừng hết lớn?!',12:'Tiền lì xì mẹ giữ 21 năm giờ ở đâu?',13:'31 em im lặng trong sổ của thầy',14:'Vì sao Yên thành ma?'}
td = ','.join(f"{k}:{json.dumps(v, ensure_ascii=False)}" for k, v in T.items())
E = [
 ('đánh dấu đã đăng YouTube hay TikTok, rồi chép mô tả, chú thích và bình luận ghim.', 'đánh dấu đã đăng YouTube, TikTok hay Facebook, rồi chép tiêu đề, mô tả, chú thích, bài Facebook và bình luận ghim.'),
 ('\n  <article class="box"><div class="head"><h3>Gửi email hoặc fanpage của trường và của Khoa Luật</h3><button class="copy" data-for="thu">Chép</button></div><pre id="thu"></pre></article>', ''),
 ('<nav class="nav"><a href="#lich">Lịch đăng</a><a href="#thu-xin-phep">Thư xin phép trường</a>', f'<nav class="nav"><a href="#lich">Lịch đăng</a><a href="{KIT}">Bộ mở kênh và thư xin phép</a>'),
 ('<button class="phu" id="datt" aria-pressed="false">Đã đăng TikTok</button></div>', '<button class="phu" id="datt" aria-pressed="false">Đã đăng TikTok</button><button class="phu" id="dafb" aria-pressed="false">Đã đăng Facebook</button></div>'),
 ('.dang{display:grid;grid-template-columns:1fr 1fr;gap:10px}', '.dang{display:grid;gap:10px}'),
 ('<label for="kenh">Tên kênh (bỏ trống cũng được)', '<label for="kenh">Tên kênh'),
 ('<article class="box"><div class="head"><h3>Mô tả YouTube</h3>', '<div class="stack"><article class="box"><div class="head"><h3>Tiêu đề YouTube</h3><small id="n-td"></small><button class="copy" data-for="td">Chép</button></div><pre id="td"></pre></article>\n    <article class="box"><div class="head"><h3>Mô tả YouTube</h3>'),
 ('<pre id="yt"></pre></article>', '<pre id="yt"></pre></article></div>'),
 ('<article class="box"><div class="head"><h3>Bình luận ghim</h3>', '<article class="box"><div class="head"><h3>Bài đăng Facebook</h3><small id="n-fb"></small><button class="copy" data-for="fb">Chép</button></div><pre id="fb"></pre></article>\n      <article class="box"><div class="head"><h3>Bình luận ghim</h3>'),
 ('<strong>19:30</strong>, YouTube và TikTok cùng giờ.', '<strong>19:30</strong>, YouTube, TikTok và Facebook cùng giờ.'),
 ('gửi thư xin phép trường và Khoa Luật, kèm video tập 1 và tập 3.', f'gửi <a href="{KIT}">thư xin phép</a> trường và Khoa Luật, kèm avatar, ảnh bìa, tập 1 và tập 3.'),
 ('<p class="muted">Điền chỗ chấm rồi gửi kèm video tập 1 và tập 3.</p>', f'<p>Bản mới nhất, có tên kênh và ô điền họ tên, nằm ở <a href="{KIT}">trang mở kênh</a>. Gửi bản đó nha.</p>'),
 ('<li><strong>YouTube:</strong> phim hoạt hình', '<li><strong>Facebook:</strong> bật nhãn nội dung AI. Phim hoạt hình được miễn, nhưng giọng nói giống thật tạo bằng AI thì phải khai.</li>\n    <li><strong>YouTube:</strong> phim hoạt hình'),
 ("const tags='#linhdithuctap #tienganhphaply #hocluat #tienganh';", "const tags='#trasuadoibosung #linhdithuctap #tienganhphaply #hocluat #tienganh';\nconst TD={" + td + "};   // tiêu đề YouTube, tối đa 100 ký tự kể cả đuôi"),
 ('  return{yt,tt,bl:e.bl};', '''  const fb=`${e.hook}

Linh đi thực tập, ${goi(e.n).toLowerCase()}: ${e.term}

${e.sum}

💬 ${e.bl.replace(/^Phim hư cấu[^!.]*[!.] ?/,'').replace(/ ?Nguồn nhạc ở phần mô tả ạ\\.?/,'')}

📌 Phim hư cấu, để học và tham khảo, không phải tư vấn pháp lý. Giọng nói là giọng AI.${e.fic?' '+e.fic:''}

${sh}🎵 ${e.music}

${tags}${e.tg||''}`;
  return{td:`${TD[e.n]||e.term} | ${e.term} | Linh đi thực tập${e.n%1?'':', tập '+e.n}`,yt,tt,fb,bl:e.bl};'''),
 ("for(const i of['yt','tt','bl']){$(i).textContent", "for(const i of['td','yt','tt','fb','bl']){$(i).textContent"),
 ("$('thu').textContent=letter(k,lh);", "if($('thu'))$('thu').textContent=letter(k,lh);"),
 ("[['dayt','yt'],['datt','tt']]", "[['dayt','yt'],['datt','tt'],['dafb','fb']]"),
 ("(x.tt?'<b>TT</b>':'')", "(x.tt?'<b>TT</b>':'')+(x.fb?'<b>FB</b>':'')"),
 ("tt:!!DADANG[id]?.tt};d[k]", "tt:!!DADANG[id]?.tt,fb:!!DADANG[id]?.fb};d[k]"),
 ("$('kenh').value=s.k||'';", "$('kenh').value=s.k||'Trà Sữa Đổi Bổ Sung';"),
 ("$('datt').addEventListener('click',()=>doiDang('tt'));", "$('datt').addEventListener('click',()=>doiDang('tt'));$('dafb').addEventListener('click',()=>doiDang('fb'));"),
]
if __name__ == '__main__':
    if '--ap' in sys.argv:
        for f in sys.argv[sys.argv.index('--ap') + 1:]:
            s = open(f, encoding='utf8').read()
            for a, b in E:
                if s.count(a) != 1: sys.exit(f'{f}: {s.count(a)} × {a[:80]}')
                s = s.replace(a, b)
            open(f, 'w', encoding='utf8').write(s); print(f, 'ok')
    else: print(json.dumps([{'old_text': a, 'new_text': b} for a, b in E], ensure_ascii=False))
