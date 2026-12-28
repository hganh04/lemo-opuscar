// model sheets of t21: FILM=linh-dau node films/linh-dau/tools/snap.mjs "t21/thu.html?v=song&t=1.3" out.png 1080 1920
import * as Q from '../engine/kit.js'; import * as N from './nammoi.js'; import * as P from './tp.js'; const { Tn, person } = Q, PI = Math.PI, q = new URLSearchParams(location.search), v = q.get('v') || 'song', t = +(q.get('t') || 1.3);
const cv = document.getElementById('c'); Tn.init(cv); for (const f of ['800 40px "Baloo 2"', '400 40px Bungee', '400 40px VT323']) await document.fonts.load(f, 'Ắế'); Tn.frame(t);
const list = N.programme(4, .1, 2.6, 9, [140, 160, 960, 700], 190, 330);
({ song: () => { P.songHan(t, { list, up: 1, fire: q.get('f') ? 1 : 0 }); P.bank(t); }, trua: () => { P.songTrua(t); P.bank(t, { day: 1 }); P.stall(t, 40, 1560, 1, 1); },
  dubai: () => { P.dubai(t, { list }); N.clockMan(220, 520, 130, t, { up: 1, happy: 1 }); }, paris: () => { P.paris(t, { list }); N.clockMan(840, 640, 130, t, { up: .5 }); }, london: () => P.london(t, { list, up: 1, face: { happy: 1 } }),
  ben: () => { N.full('#125243'); P.bigBen(t, 540, 860, 450, { mh: +(q.get('m') || -.9), hh: +(q.get('h') || 1.3), ear: +(q.get('h') || 1.3) > 1, o: +(q.get('o') || .5) }); },
  square: () => P.square(t, { list, k: .6 }), above: () => { P.above(t, { list }); P.ball(t, 540, 1640, 470); }, globe: () => { P.space(t); P.globe(t, 540, 900, 430, +(q.get('l') || 80), { mid: +(q.get('l') || 80) - 5, sparks: 1, marks: [[108, 16, '#ffd23f'], [0, 51, '#4fe3d2']] }); },
  vit: () => { N.full('#4a63c8'); [0, .1, .2, .3].forEach((d, i) => { Tn.reset(); Tn.translate(300 + (i % 2) * 520, 480 + Math.floor(i / 2) * 520); Tn.scale(.86); N.vitBay(t + d, { o: i === 1 ? .8 : 0, happy: i === 2, glide: i === 3 ? 1 : 0 }); }); Tn.reset(); Tn.translate(540, 1500); Tn.scale(1.5); N.vitBay(t, {}); },
  rong: () => { N.full('#2a3488'); const pts = Tn.sp([[980, 1500], [860, 1300], [640, 1340], [420, 1240], [360, 1040], [500, 880], [620, 860]], false, 9); N.rongBody(pts, 50, 130, t, { legs: [[30], [44, -1]] }); Tn.push(); Tn.translate(620, 860); N.rongHead(1, t, { o: .6 }); Tn.pop(); },
  fw: () => { N.full('#0c1440'); ['mum', 'willow', 'ring', 'heart', 'palm', 'crackle', 'two'].forEach((k, i) => N.shell(k, 280 + (i % 2) * 520, 260 + Math.floor(i / 2) * 460, 220, t, i, i + 1)); } })[v]();
window.READY = true;
