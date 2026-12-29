// test sheets of episodes 15 to 20: node films/linh-series/tools/snap.mjs "test15.html?v=0" out.png 1900 1500
import * as Q from './engine/kit.js'; import * as Z from './engine/cast15.js'; import { vit } from './engine/cast1.js'; import { truon } from './engine/truon.js';
const { Tn, person, fig } = Q, cv = document.getElementById('c'); cv.width = innerWidth; cv.height = innerHeight; const g = Tn.init(cv); for (const f of ['800 40px "Baloo 2"', '400 40px Bungee', '400 40px VT323']) await document.fonts.load(f, 'Ắế');
const v = +(new URLSearchParams(location.search).get('v') ?? 0), t = 1.3; Tn.frame(t); g.fillStyle = v === 1 ? '#d9cfe0' : '#a9c4cf'; g.fillRect(0, 0, cv.width, cv.height);
const at = (x, y, s, f) => { Tn.reset(); Tn.push(); Tn.translate(x, y); Tn.scale(s); f(); Tn.pop(); }, P = (who, o, dress, x, y, s) => { Tn.reset(); person({ ...fig(who, t, { mute: true, noGest: true, ...o }), ...dress, x, y, s }); };
if (v === 0) {   // the skeleton
  Z.xuong(200, 700, 1.25, { t, mute: 1 }); Z.xuong(620, 700, 1.25, { t, mute: 1, turn: .6, o: .8, brow: -.5, armR: { h: [60, -60], hold: (x, y, a) => Z.riu(x, y, .5, .9) }, armL: { h: [-70, 20], pose: 'open' } }); Z.xuong(1080, 700, 1.25, { t, mute: 1, sit: 1, turn: .3, headTilt: .1, look: [0, .4], armR: { h: [-30, 80], pose: 'relax' }, armL: { h: [30, 84] } }); Z.xuong(1500, 700, 1.25, { t, mute: 1, walk: 1.2, turn: .8, hat: true, wink: true, armR: { h: [80, 20], pose: 'point' } });
  Z.xuong(240, 1420, 1.25, { t, mute: 1, drop: .5 }); at(720, 1420, 1.25, () => Z.heap(t, { eyes: 0 })); at(1200, 1200, 1.9, () => Z.skull({ o: 1, brow: -.8, look: [.3, 0] })); at(1640, 1200, 1.9, () => Z.skull({ happy: true, o: .3 }));
}
if (v === 1) {   // Ông Trùm and who he is
  P('trum', { armR: { h: [40, 60], pose: 'grip', hold: (x, y) => Z.gayMic(x, y, 270) } }, Z.TRUM, 230, 720, 1.1); P('trum', { turn: 1.1, body: 1.1, mouth: { o: .7 } }, Z.TRUM, 640, 720, 1.1); P('trum', { mask: 'den' }, Z.TRUM19, 1060, 720, 1.1); P('trum', { mask: 'giap', mouth: { o: .6 }, armR: { h: [70, -60], pose: 'fist', hold: (x, y) => Z.gang(x, y + 40, .1, .8, { glow: 1 }), cover: true } }, Z.TRUM20, 1500, 720, 1.1);
  P('dan', { mouth: { sm: -.4 }, brow: .8 }, Z.DAN, 230, 1420, 1.1); P('dan', { happy: true, armR: Q.SIP({ level: .6 }) }, Z.DAN, 620, 1420, 1.1); at(1060, 1330, 1.5, () => Z.gang(0, 0, 0, 1.2, { snap: 1, n: 4 })); at(1450, 1330, 1.5, () => Z.gang(0, 0, 0, 1.2, { glow: 1 })); P('trum', { back: true }, Z.TRUM, 1720, 1420, .9);
}
if (v === 2) {
  P('tu', {}, Z.TU, 180, 700, 1.15); P('tu', { brow: 1, eyeS: 1.15, mouth: { o: .8 }, armL: { h: [-84, -92], pose: 'open' }, armR: { h: [84, -92], pose: 'open' } }, Z.TU, 560, 700, 1.15); P('dau', { mouth: { sm: .8 } }, Z.DAU, 960, 700, 1.15); P('dau', { turn: 1, body: 1, skirtUp: 1, ...Q.runP(1), armL: { h: [-40, 80], pose: 'fist' }, armR: { h: [40, 80], pose: 'fist' } }, Z.DAU, 1400, 700, 1.15); at(1760, 560, .8, () => Z.linhVat(0, 0, 1, { dead: 1 }));
  [0, .4, -.6, 1].forEach((b, i) => at(240 + i * 420, 900, .9, () => Z.ca(0, 0, 1, 0, { b, o: i / 3 }))); P('linh', {}, Z.TRACK('456', 'THỰC TẬP'), 180, 1440, 1.05); P('gac', { sym: 0 }, Z.GAC, 520, 1440, 1.05); P('gac', { sym: 1 }, Z.GAC, 820, 1440, 1.05); P('gac', { sym: 2, turn: -.7, body: -.7 }, Z.GAC, 1120, 1440, 1.05); P('mat', {}, Z.TRACK('199', 'BẢO MẬT'), 1430, 1440, 1.0); P('mat', {}, Z.GIAP, 1740, 1440, 1.0);
}
if (v === 3) { [0, .3, .5, .62, 1].forEach((a, i) => at(210 + i * 375, 1300, .74, () => Z.bup(0, 0, 1, { a, red: a === 1 ? 1 : 0, o: a === 1 ? .6 : 0 }))); }
window.READY = true;

if (v === 5 || v === 6) for (let i = 0; i < 9; i++) { Tn.reset(); truon({ ...fig(v === 5 ? 'linh' : 'khoa', t, { mute: true, noGest: true, turn: .85, look: [.5, 0] }) }, 260 + (i % 3) * 860, 560 + Math.floor(i / 3) * 660, 1.6, i / 9); Tn.reset(); Tn.text(String(i), 60 + (i % 3) * 860, 70 + Math.floor(i / 3) * 680, { font: '800 50px "Baloo 2"', fill: '#fff' }); }
