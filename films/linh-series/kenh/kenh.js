// the channel "Sai Một Ly": its pictures. node ve.mjs <view> <out.png> <w> <h>   views: logo, chu (the name, transparent), bia (the cover, 2560 × 1440; &khung=1 shows what each screen keeps)
import { TAU, lerp, hash } from '/core/lib.js'; import * as Tn from '../engine/toon.js'; import { ly, pen, rays, C, eye, BLUE, BLUE2, NAVY, YEL, YELS, CREAM, RED } from './ly.js'; import { person, CUPS } from './nguoi.js'; import { vit } from '../engine/cast1.js';
const { INK, S, shape, flat, sp, st, group, ell, arc, rr, rect, dot, text, stroke, push, pop, translate, rotate, scale, reset, alpha } = Tn, PI = Math.PI, Q = new URLSearchParams(location.search), v = Q.get('v'), W = +Q.get('w'), H = +Q.get('h');
const cv = document.getElementById('c'); cv.width = W; cv.height = H; const g = Tn.init(cv); for (const f of ['400 80px Bungee', '800 60px "Baloo 2"', '700 60px "Baloo 2"']) await document.fonts.load(f, 'Ắếợ§');
const start = (k, amp = 1.3) => { Tn.frame(.1, { amp: amp * k }); S.lwScale = k; reset(); scale(k); }, BG = z => `400 ${z}px Bungee`, BA = z => `800 ${z}px "Baloo 2"`;

// ———— the sign: a cup of milk tea that is its own pen, and has just signed ————
function look(L = [-.72, .95], r = 0) {   // eyes on the nib, a mouth that has seen what it signed
  push(); rotate(r); for (const s of [-1, 1]) eye(s * 70, -34, 70, 78, { look: L, pupil: 20, lw: 15, skin: '#f4f7fb' });
  if (!r) { st([[-128, -140], [-62, -158]], INK, 17); st([[58, -158], [126, -140]], INK, 17); }
  shape(sp([[-66, 114], [-38, 82], [0, 72], [40, 82], [68, 114], [40, 126], [0, 119], [-40, 126]]), { fill: '#4a1426', lw: 13, shade: () => { flat(rect(-42, 64, 84, 26), '#fff'); flat(ell(6, 126, 34, 16), '#f07a8c'); } }); pop();
}
const NAME = sp([[-318, -8], [-262, -52], [-216, -130], [-236, -166], [-268, -120], [-270, -30], [-246, 2], [-206, -6], [-178, -58], [-168, -62], [-172, -18], [-146, -6], [-114, -34], [-102, -62], [-112, 10], [-140, 74], [-172, 66], [-150, 22], [-84, -8], [0, 0]], false, 8);
function signed(ink) { st(NAME, INK, 42, { boil: .4 }); st(NAME, ink, 21, { boil: .4 }); }
function kyTen(a, { bar = '#3f63d6', barS = BLUE, ink = RED } = {}) {   // 0,0 = the tip of the nib
  push(); scale(.9); signed(ink); pop(); group(0, 0, a, 1, 1, () => { push(); rotate(-PI / 2); pen(920, 92, { col: bar, colS: barS }); pop(); push(); translate(0, -394); ly(a, { own: 0, face: look, pearls: 7 }); pop(); });
}

// ———— the name: every letter by itself, one of them a hair's breadth off ————
const OFF = { 1: [0, -7, -.085], 8: [2, 0, 0] };
function name(x, y, z, { ex = 11, ow = 30 } = {}) {   // x: the middle, y: the middle of the letters. The dot under Ộ is a pearl
  const s = 'SAI MÔT LY'; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.font = BG(z); const w = t => g.measureText(t).width, L = [...s].map((c, i) => [c, w(s.slice(0, i + 1)) - w(c) / 2, i]), full = w(s); g.restore();
  const sz = i => i > 7 ? 1.16 : 1, at = ([c, cx, i]) => { const [dx, dy, r] = OFF[i] || [0, 0, 0]; return [cx - full / 2 + x + dx * z / 100 + (i > 7 ? z * .1 + (i - 8) * z * .2 : 0) - z * .08, y + dy * z / 100 - (i > 7 ? z * .05 : 0), r]; };
  const dotAt = () => { const [px, py] = at(L[5]); return [px, py + z * .545]; }, [px, py] = dotAt(), R = z * .118;
  const lay = (dy, fill, o) => { for (const l of L) if (l[0] !== ' ') { const [a, b, r] = at(l); push(); translate(a, b + dy); rotate(r); text(l[0], 0, 0, { font: BG(z * sz(l[2])), fill: fill(l[2]), outlineW: o }); pop(); } };
  for (const d of [ex, ex * .5]) { lay(d, () => INK, ow); shape(ell(px, py + d, R, R, 30), { fill: INK, lw: ow * .62, boil: 0 }); }
  lay(0, i => i > 7 ? YEL : '#ffffff', ow); lay(0, i => i > 7 ? YEL : '#ffffff', 0); shape(ell(px, py, R, R, 30), { fill: '#c98850', stroke: false, boil: 0, shade: () => flat(ell(px + R * .3, py + R * .36, R, R, 30), '#8f5630', { boil: 0 }) }); flat(ell(px - R * .34, py - R * .38, R * .3, R * .22, 12), '#fff', { boil: 0 });
}
function slogan(x, y, z) { const A = [['Sai một ly, ', '#fff'], ['Law', '#7fe9ff'], [' mười dặm', '#fff']]; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.font = BA(z); const w = A.map(a => g.measureText(a[0]).width), full = w.reduce((a, b) => a + b); g.restore(); for (const o of [z * .3, 0]) { let u = x - full / 2; A.forEach(([s, c], i) => { text(s, u, y, { font: BA(z), fill: c, align: 'left', outlineW: o }); u += w[i]; }); } }

// ———— the cover ————
const cloud = (x, y, s, c = '#ffffff', d = '#dcebf8') => group(x, y, 0, s, s, () => shape(sp([[-190, 20], [-206, -24], [-150, -58], [-104, -48], [-72, -112], [10, -128], [66, -76], [122, -92], [176, -46], [214, -26], [204, 22], [60, 30], [-80, 28]]), { fill: c, lw: 6, shade: () => flat(rect(-260, -6, 520, 80), d) }));
const wave = (y, a, l, ph, x0 = -40, x1 = 2620) => { const p = []; for (let x = x0; x <= x1; x += 20) { const u = (x / l + ph) % 1, k = u < 0 ? u + 1 : u; p.push([x, y - a * Math.pow(Math.abs(Math.sin(k * PI)), .7)]); } return p; };
function river(y, a, l, ph, fill, foam, lw = 7) { const p = wave(y, a, l, ph); shape([...p, [2660, 1500], [-60, 1500]], { fill, lw, shade: () => { st(p.map(([x, b]) => [x, b + 15]), foam, 18); for (let i = 0; i < 26; i++) { const x = hash(i * 5.3 + y) * 2560, b = y + 46 + hash(i * 2.9 + y) * 80, w = 30 + hash(i * 7.1 + y) * 70; st([[x - w, b], [x + w, b]], foam, 7); } } }); }
const pearl = (x, y, r) => { if (r < 20) { dot(x, y, r + 3, INK); dot(x, y, r, C.pearl); return dot(x - r * .3, y - r * .35, r * .2, '#fff'); } shape(ell(x, y, r, r, 28), { fill: C.pearl, lw: 6 }); flat(ell(x - r * .36, y - r * .4, r * .26, r * .18, 12), 'rgba(255,255,255,.75)'); };
const boatPaper = (x, y, s, a, str) => group(x, y, a, s, s, () => { shape([[-150, -30], [150, -30], [96, 40], [-96, 40]], { fill: '#fff', lw: 6, shade: () => flat(rect(0, -40, 200, 100), '#dfe5f2') }); shape([[0, -140], [86, -30], [-86, -30]], { fill: '#fff', lw: 6, shade: () => flat([[0, -140], [86, -30], [0, -30]], '#dfe5f2') }); text(str, 0, 6, { font: BG(26), fill: RED }); });
const stone = (x, y, s) => group(x, y, .035, s, s, () => {   // a Vietnamese kilometre stone
  shape([...arc(0, -196, 104, 96, PI, TAU, 26), [104, 60], [-104, 60]], { fill: '#fffdf4', lw: 7, shade: () => { flat(rect(-120, -320, 240, 138), RED); flat(rect(58, -320, 80, 400), 'rgba(40,30,90,.16)'); } }); st([[-104, -184], [104, -184]], INK, 6);
  text('LAW', 0, -226, { font: BG(74), fill: '#fff' }); text('10', 0, -112, { font: BG(98), fill: INK }); text('dặm', 0, -36, { font: BA(62), fill: INK });
});
const basket = (x, y, s, back) => group(x, y, 0, s, s, () => {   // the round basket boat of Đà Nẵng
  if (back) return shape(ell(0, 0, 190, 40, 50), { fill: '#7d4f22', lw: 7 });
  shape([...arc(0, 0, 190, 40, PI, 0, 40).map(([a, b]) => [a, -b]).reverse(), ...sp([[190, 0], [168, 78], [96, 128], [0, 140], [-96, 128], [-168, 78], [-190, 0]], false, 6)], { fill: '#d99a4a', lw: 7, shade: () => { for (let i = -9; i < 10; i++) { st([[i * 34 - 60, -20], [i * 34 + 60, 150]], '#b9772c', 6); st([[i * 34 + 60, -20], [i * 34 - 60, 150]], '#b9772c', 6); } flat([[90, -60], [260, -60], [260, 200], [40, 200]], 'rgba(90,40,20,.22)'); } });
  const rim = arc(0, 0, 190, 40, 0, PI, 40); st(rim, INK, 30); st(rim, '#f0bd6e', 17);
});
function surf(x, y, s, a) {   // the cup of the logo, lying down: the nib in front, the tea coming out behind
  Tn.weight(.46, () => group(x, y, 0, s, s, () => ly(-PI / 2 + a, { lid: false, face: () => look([-.1, -.9], PI / 2 - a), pearls: 6, level: .62, back: () => { push(); translate(0, 440); rotate(-PI / 2); pen(400, 92, { col: '#3f63d6', colS: BLUE }); pop(); } })));
}
const gush = () => {   // the tea leaves the cup and becomes the river
  shape(sp([[600, 812], [560, 800], [520, 812], [486, 850], [470, 900], [440, 960], [640, 960], [612, 930]], true, 6), { fill: '#e6b27c', lw: 7, shade: () => { st(sp([[604, 832], [560, 824], [524, 842], [500, 880], [488, 940]], false), '#f8d9b2', 16); st(sp([[606, 872], [570, 868], [546, 888], [534, 940]], false), '#d3965c', 10); } });
  for (const [x, y, r] of [[512, 772, 13], [548, 760, 8]]) pearl(x, y, r);
};
const at = (P, x, y, s) => { person({ ...P, x, y, s }); };
const V = {
  logo() { start(W / 1000); rays(500, 480, 800, YEL, '#ffdf6b', 12, .13); push(); translate(478, 822); scale(1.02); kyTen(.33); pop(); },
  chu() { start(W / 1600); name(768, 222, 230, { ex: 15, ow: 42 }); },
  bia() {
    start(W / 2560); ['#58b7ea', '#6cc2ee', '#84cef2', '#9fdaf5', '#bce6f8', '#d6f0fa'].forEach((c, i) => flat(rect(-10, i * 150 - 10, 2600, 1500), c, { boil: 0 }));
    alpha(.26, () => { for (let i = 0; i < 9; i++) { const c = PI + (i + .5) / 9 * PI, w = .07; flat([[1280, 900], [1280 + Math.cos(c - w) * 2200, 900 + Math.sin(c - w) * 2200], [1280 + Math.cos(c + w) * 2200, 900 + Math.sin(c + w) * 2200]], '#ffffff', { boil: 0 }); } });
    cloud(330, 330, 1.25); cloud(1010, 200, .9); cloud(2130, 300, 1.4); cloud(1640, 380, .62);
    // Đà Nẵng far away
    for (const [k, c, hh] of [[0, '#a7d3ec', 1.35], [1, '#8fc3e2', 1]]) for (let i = 0; i < 46; i++) { const u = hash(i * 3.1 + k * 40), x = i * 58 - 20 + u * 20, far = Math.abs(x - 1330) < 640 ? .42 : 1; flat(rect(x - 30, 850 - (70 + 200 * u) * hh * far, 56, 400), c, { boil: 0 }); }
    cloud(70, 556, .7); cloud(2486, 556, .7);
    river(872, 26, 210, .1, '#efc89c', '#fbe6c9');
    // what is left of the one cup
    at(CUPS.khoa, 138, 1050, .72); at(CUPS.minh, 404, 1046, .72);
    river(900, 24, 260, .45, '#e6b27c', '#f8d9b2');
    stone(1932, 912, .88); vit(1941, 660, .62, { a: -.42, tag: 'LẠC\nĐƯỜNG', look: [-.4, .1] });
    basket(2290, 850, 1.02, true); at(CUPS.thay, 2214, 1000, .66); at(CUPS.vy, 2394, 986, .66); basket(2290, 850, 1.02);
    gush(); surf(664, 868, .36, .1); at(CUPS.linh, 660, 818, .6);
    river(944, 22, 320, .2, '#dfa66d', '#f3cda1');
    [[90, 1010, 34], [820, 990, 26], [1130, 1030, 38], [1210, 1062, 26], [1700, 1010, 32], [2480, 1040, 36], [560, 1090, 30]].forEach(a => pearl(...a));
    river(1080, 26, 380, .6, '#d6995f', '#ecc193'); boatPaper(860, 1172, 1, -.06, 'EXECUTE'); boatPaper(1560, 1174, 1.05, .05, 'ACT OF GOD'); boatPaper(2160, 1178, .95, -.04, 'REMEDY'); boatPaper(300, 1178, .95, .06, 'DEFAULT');
    river(1230, 28, 440, .3, '#cc8c53', '#e4b483'); [[420, 1330, 46], [520, 1372, 34], [1280, 1330, 52], [1400, 1370, 38], [2040, 1340, 44], [2360, 1360, 50], [980, 1390, 36]].forEach(a => pearl(...a));
    name(1284, 634, 152, { ex: 10, ow: 30 }); slogan(1304, 799, 68);
    if (Q.get('khung')) { reset(); scale(W / 2560); for (const [x, y, w, h, c] of [[0, 508.5, 2560, 423, '#ff2bd6'], [352.5, 508.5, 1855, 423, '#ffffff'], [507, 508.5, 1546, 423, '#00ff6a']]) shape(rect(x, y, w, h), { line: c, lw: 6, boil: 0 }); }
  },
};
V[v](); window.READY = true;
