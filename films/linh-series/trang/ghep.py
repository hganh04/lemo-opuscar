"""ghep.py: puts the store of films (kho.json, from the uploads) into the page of descriptions. goc.html -> index.html"""
import json, re, pathlib
H = pathlib.Path(__file__).parent; s = (H/"goc.html").read_text("utf-8"); K = json.loads((H/"kho.json").read_text("utf-8")) if (H/"kho.json").exists() else {}
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90]); s = s.replace(a, b)
rep("<title>Mô tả Linh đi thực tập</title>", "<title>Linh đi thực tập: áo Khoa Luật mới</title>")
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Kho phim và lời đăng của loạt hoạt hình Linh đi thực tập: 14 tập và 8 ngoại truyện. Bấm ảnh bìa để xem thử, tải phim gốc và ảnh bìa, đánh dấu đã đăng YouTube hay TikTok, rồi chép mô tả, chú thích và bình luận ghim. Có lịch đăng tháng 1 và 2/2027 cùng thư xin phép trường. Nền xanh dương, nút cam.">', s, count=1)
rep(".top a{color:#fff;font-weight:600;padding:10px 0;justify-self:start}", """.top a{color:#fff;font-weight:600;padding:10px 0}
.nav{display:flex;flex-wrap:wrap;gap:4px 22px}
.eps{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:12px}
.eps button{position:relative;display:grid;gap:5px;align-content:start;padding:5px;background:none;text-align:left;font-size:14px;line-height:1.2;border-radius:14px}
.eps img{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:10px;display:block;background:#ffffff22}
.eps button span{padding:0 2px 3px}
.eps small{display:block;font-size:13px;font-weight:600;opacity:.85}
.eps button i{position:absolute;top:11px;left:11px;display:flex;gap:4px;font-style:normal}
.eps button i b{background:#0a7a3c;color:#fff;border-radius:7px;padding:3px 6px;font-size:13px;line-height:1}
.phim{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:24px;align-items:start}
.xem{display:grid;gap:12px}
video{width:100%;aspect-ratio:9/16;border-radius:16px;background:#0b1026;display:block}
.nut{display:grid;gap:10px}
.tai{background:var(--hot);color:#fff;font-variant-numeric:tabular-nums}
.phu{background:var(--panel);color:var(--ink);border:1px solid var(--line)}
.dang{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.dang button[aria-pressed=true]{background:var(--ok);color:#fff;border-color:transparent}
.loi{display:grid;gap:20px}
.phim .grid{grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr))}
.phim label{color:var(--ink)}
.phim input[type=text]{border:1px solid var(--line)}
@media(max-width:660px){.phim{grid-template-columns:minmax(0,1fr)}.xem{max-width:330px;width:100%;margin:auto}}""")
i = s.index('  <h1>Mô tả cho “Linh đi thực tập”</h1>'); j = s.index('</div></header>', i)
s = s[:i] + """  <h1>Linh đi thực tập</h1>
  <p>Đủ 14 tập và 9 ngoại truyện, bản áo Khoa Luật may lại ngày 27/12. Bấm một tập để xem, tải phim và chép lời đăng.</p>
  <nav class="nav"><a href="#lich">Lịch đăng</a><a href="#thu-xin-phep">Thư xin phép trường</a><a href="#khi-dang">Khi bấm đăng</a></nav>
  <div class="eps" id="eps" role="group" aria-label="Chọn tập"></div>
""" + s[j:]
rep("""  <div class="grid">
    <article class="box"><div class="head"><h3>Mô tả YouTube</h3>""", """  <div class="phim"><div class="xem">
    <video id="v" controls playsinline preload="none"></video>
    <div class="nut"><button class="tai" id="taiphim"></button><button class="phu" id="taibia">Tải ảnh bìa</button>
    <div class="dang"><button class="phu" id="dayt" aria-pressed="false">Đã đăng YouTube</button><button class="phu" id="datt" aria-pressed="false">Đã đăng TikTok</button></div></div>
    <p class="muted" id="bao" role="status"></p>
  </div><div class="loi">
  <div class="fields">
    <label for="kenh">Tên kênh (bỏ trống cũng được)<input type="text" id="kenh" autocomplete="off"></label>
    <label for="lienhe">Email hoặc Facebook để người ta liên hệ<input type="text" id="lienhe" autocomplete="off"></label>
  </div>
  <label class="check" for="dongy"><input type="checkbox" id="dongy"> Trường đã trả lời đồng ý (chỉ bật khi có thật)</label>
  <div class="grid">
    <article class="box"><div class="head"><h3>Mô tả YouTube</h3>""")
rep("""<button class="copy" data-for="bl">Chép</button></div><pre id="bl"></pre></article>
    </div>
  </div>
</div></section>""", """<button class="copy" data-for="bl">Chép</button></div><pre id="bl"></pre></article>
    </div>
  </div></div></div>
</div></section>""")
rep('<section class="band"><div class="in">\n  <h2>Thư xin phép trường</h2>', '<section class="band" id="thu-xin-phep"><div class="in">\n  <h2>Thư xin phép trường</h2>')
rep('<section class="band" style="padding-top:0"><div class="in">\n  <h2>Khi bấm đăng</h2>\n  <ul>\n', '<section class="band" id="khi-dang" style="padding-top:0"><div class="in">\n  <h2>Khi bấm đăng</h2>\n  <ul>\n    <li><strong>Chỉ đăng phim tải từ trang này.</strong> Đây là bản mới nhất, áo Khoa Luật may lại. Các bản ở hai trang trước và trong những đoạn chat trước thì bỏ. Riêng ngoại truyện Resolution (Tết dương) trên trang đã nén thêm cho vừa chỗ, vẫn đăng được.</li>\n')
s = re.sub(r"    <li><strong>Tập 1, 2 và 3 dùng bản dựng lại</strong>.*?</li>\n", "", s); s = re.sub(r"    <li><strong>Tập 8 dùng bản mới nhất</strong>.*?</li>\n", "", s)
rep("Người theo dõi", "Người theo dõi"); rep("tải phim cùng ảnh bìa về máy, nhờ", "tải phim cùng ảnh bìa từ trang này về máy, nhờ")
# notes of the timetable that pointed at one version or another
for a, b in [("'Dùng bản đã sửa tay và ống hút.'", "''"), ("'Dùng bản kết bằng con mèo.'", "'Phim kết bằng con mèo.'")]: rep(a, b)
s = s.replace("'Dùng bản dựng lại.'", "''")
# the store
rep("const ma=n=>String(n).replace('.','-'); // 4.1 thành tap-4-1", "const ma=n=>String(n).replace('.','-'); // 4.1 thành tap-4-1\n// Kho phim: v xem thử, p các phần của phim gốc (ghép lại khi tải), cb số byte, mb cỡ phim, s số giây\nconst KHO=" + json.dumps(K, ensure_ascii=False, separators=(",", ":")).replace("},", "},\n") + ";\nconst O=id=>'/_blob/'+id, phut=x=>Math.floor(x/60)+':'+String(Math.round(x%60)).padStart(2,'0');\nlet DB=null,TAI=null;const DADANG={};let dangtai=false;")
rep("  $('ten').textContent=`${goi(e.n)}: ${e.term}`;", """  $('ten').textContent=`${goi(e.n)}: ${e.term}`;
  const f=KHO[ma(e.n)],v=$('v');if(f&&v.dataset.n!==String(e.n)){v.dataset.n=e.n;v.pause();v.poster=`bia/${ma(e.n)}.jpg`;v.src=O(f.v);v.load();if(!dangtai)$('bao').textContent=''}
  if(!dangtai)$('taiphim').textContent=f?`Tải phim gốc (${phut(f.s)}, ${f.mb} MB)`:`Phim nằm trong đoạn chat của ${goi(e.n).toLowerCase()} này`;$('taiphim').disabled=!f;
  if(!f&&v.dataset.n!==String(e.n)){v.dataset.n=e.n;v.pause();v.removeAttribute('src');v.load();v.poster=`bia/${ma(e.n)}.jpg`;if(!dangtai)$('bao').textContent=''}
  veDang();""")
rep("  for(const b of $('eps').children)b.setAttribute('aria-pressed',+b.dataset.n===cur);\n}", """  for(const b of $('eps').children)b.setAttribute('aria-pressed',+b.dataset.n===cur);
}
// đã đăng ở đâu: lưu theo trang, mở máy nào cũng thấy
function veDang(){
  const d=DADANG[ma(cur)]||{};for(const [i,k] of[['dayt','yt'],['datt','tt']]){$(i).setAttribute('aria-pressed',!!d[k]);$(i).disabled=!DB}
  for(const b of $('eps').children){const x=DADANG[ma(b.dataset.n)]||{};b.querySelector('i').innerHTML=(x.yt?'<b>YT</b>':'')+(x.tt?'<b>TT</b>':'')}
}
async function doiDang(k){
  if(!DB)return;const id=ma(cur),d={tap:id,yt:!!DADANG[id]?.yt,tt:!!DADANG[id]?.tt};d[k]=!d[k];
  try{await DB.doc('dadang/tap-'+id).set(d);DADANG[id]=d;veDang()}catch{$('bao').textContent='Chưa lưu được dấu “đã đăng”. Bạn bấm lại giúp mình nha.'}
}
const saoKhongTai={declined:'Bạn đã bấm không lưu. Muốn tải thì bấm lại.',host_unavailable:'Ứng dụng này không lưu được file. Bạn mở trang bằng trình duyệt hoặc máy tính nha.',rate_limited:'Đang có một lần lưu khác. Chờ chút rồi bấm lại.'};
async function tai(ids,ten,tong,khiChay){
  const L=[];let co=0;for(const u of ids){const r=await fetch(u);if(!r.ok)throw new Error('mang');const d=r.body.getReader();for(;;){const{done,value}=await d.read();if(done)break;L.push(value);co+=value.length;khiChay?.(tong?Math.min(99,Math.round(co/tong*100)):0)}}
  await TAI.save({filename:ten,data:new Blob(L)});
}
async function bamTai(phim){
  const f=KHO[ma(cur)],nut=$('taiphim');if(phim&&!f||dangtai)return;
  if(!TAI){$('bao').textContent='Chỗ này không tải file được. Bạn mở trang trên claude.ai bằng trình duyệt nha.';return}
  dangtai=true;$('bao').textContent=phim?'Đang lấy phim, đừng đóng trang.':'';
  try{await tai(phim?f.p.map(O):[`bia/${ma(cur)}.jpg`],(f?.ten||'linh-bia-'+ma(cur))+(phim?'.mp4':'.jpg'),phim?f.cb:0,p=>{if(phim)nut.textContent=`Đang lấy phim: ${p}%`});$('bao').textContent=phim?'Đã lưu phim về máy.':'Đã lưu ảnh bìa về máy.'}
  catch(e){$('bao').textContent=saoKhongTai[e?.code]||'Tải chưa được. Bạn kiểm tra mạng rồi bấm lại nha.'}
  dangtai=false;draw();
}""")
rep("$('eps').innerHTML=E.map(e=>`<button data-n=\"${e.n}\">${goi(e.n)}${e.n%1?': '+e.term:''}</button>`).join('');", """$('eps').innerHTML=E.map(e=>{return`<button data-n="${e.n}"><img src="nho/${ma(e.n)}.jpg" alt="" loading="lazy"><i></i><span><small>${goi(e.n)}</small>${e.term}</span></button>`}).join('');
$('eps').addEventListener('click',()=>setTimeout(()=>{const y=$('ten').getBoundingClientRect().top;if(y<0||y>innerHeight*.6)$('ten').scrollIntoView({block:'start'})},60));
$('taiphim').addEventListener('click',()=>bamTai(true));$('taibia').addEventListener('click',()=>bamTai(false));
$('dayt').addEventListener('click',()=>doiDang('yt'));$('datt').addEventListener('click',()=>doiDang('tt'));""")
rep("route();\n}\n</script>", """route();
(async()=>{TAI=await window.claude?.use?.('downloads')??null})();
(async()=>{DB=await window.claude?.use?.('db')??null;if(!DB)return;DB.collection('dadang').onSnapshot(sn=>{for(const x of sn.docs){const d=x.data();if(d?.tap)DADANG[d.tap]=d}veDang()},()=>{});veDang()})();
}
</script>""")
(H/"index.html").write_text(s, "utf-8"); print(len(s), "bytes", len(K), "films")
# the channel "Trà Sữa Đổi Bổ Sung": a title for YouTube, a post and a button for Facebook, its name filled in
import subprocess, sys; subprocess.run([sys.executable, str(H.parent/"kenh/trang/sua-trang-phim.py"), "--ap", str(H/"index.html")], check=True)
# the way to the second page (../trang2): last, since the script above looks for the plain row of links
s = (H/"index.html").read_text("utf-8"); a = '<nav class="nav"><a href="#lich">'; assert s.count(a) == 1
(H/"index.html").write_text(s.replace(a, '<nav class="nav"><a href="https://claude.ai/artifact/TvJSjeSY22HLHXpWfjbAdw">Tập 15 đến 20</a><a href="#lich">'), "utf-8")
# the TikTok covers (bia-tiktok.json, tools/bia34.mjs): tiktok/ is what the 3:4 grid of a profile shows, tiktok-9x16/ the same words in the same place on a picture as tall as the film
s = (H/"index.html").read_text("utf-8")
for a, b in [("\n.dang{display:grid;gap:10px}", "\n.btt{display:grid;grid-template-columns:104px minmax(0,1fr);gap:10px}.btt img{width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:10px;display:block;background:var(--panel)}.btt div{display:grid;gap:8px}\n.dang{display:grid;gap:10px}"),
             ('<button class="phu" id="taibia">Tải ảnh bìa</button>', '<button class="phu" id="taibia">Tải bìa YouTube, Facebook</button>\n    <div class="btt"><img id="bt" alt="Bìa TikTok khổ 3:4"><div><button class="phu" id="taitt">Tải bìa TikTok 3:4</button><button class="phu" id="taitt9">Bìa TikTok cao 9:16</button></div></div>'),
             ("  $('ten').textContent=`${goi(e.n)}: ${e.term}`;", "  $('ten').textContent=`${goi(e.n)}: ${e.term}`;$('bt').src=`tiktok/${ma(e.n)}.jpg`;"),
             ("async function bamTai(phim){", "async function bamTai(phim,bia='bia'){"), ("[`bia/${ma(cur)}.jpg`],(f?.ten||'linh-bia-'+ma(cur))+(phim?'.mp4':'.jpg')", "[`${bia}/${ma(cur)}.jpg`],(f?.ten||'linh-bia-'+ma(cur))+(phim?'.mp4':bia==='bia'?'.jpg':`-${bia}.jpg`)"),
             ("$('taibia').addEventListener('click',()=>bamTai(false));", "$('taibia').addEventListener('click',()=>bamTai(false));$('taitt').addEventListener('click',()=>bamTai(false,'tiktok'));$('taitt9').addEventListener('click',()=>bamTai(false,'tiktok-9x16'));"),
             ("    <li><strong>TikTok:</strong> bật nhãn nội dung do AI tạo, vì giọng nói là giọng AI.</li>\n", "    <li><strong>TikTok:</strong> bật nhãn nội dung do AI tạo, vì giọng nói là giọng AI.</li>\n    <li><strong>Bìa TikTok:</strong> lưới trang cá nhân cắt bìa về khổ 3:4, nên dùng bìa TikTok, chữ đã nằm gọn trong khổ đó. Nếu ứng dụng đòi ảnh cao bằng phim thì lấy bản 9:16, chữ vẫn ở đúng chỗ.</li>\n")]:
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
(H/"index.html").write_text(s, "utf-8")
