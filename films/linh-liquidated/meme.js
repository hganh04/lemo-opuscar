// meme.js — two shots of episode 8 that the owner asked for (27 December 2026): Khoa looks through 14.000.605 futures, then lifts one finger.
// It is the way he tells it: Linh has asked why he keeps making her late, he closes his eyes, a red cloth goes over the picture, and afterwards they stand in the street again (D.ask, D.real in main.js).
// The poses and their timing follow two well-known reaction pictures; the ruins, the clock, the green cup of tea and the numbers are ours. Used by D.scan and D.one in main.js
import { clamp, lerp, seg, ss, eo, ei, eio, back, hash, vnoise, TAU } from '/core/lib.js';
import * as Tn from './engine/toon.js'; import * as F from './engine/film.js'; import * as Y from './engine/sets8.js'; import * as K from './engine/core.js';
import { person, HEAD, HANDS, DIM, limb, foot, milktea, C } from './engine/chars.js';
const { W, H, INK, push, pop, translate, rotate, scale, reset, shape, fillOnly, stroke, ell, arc, rr, rect, noodle, quad, dot, text, st, flat, sp, group, alpha } = Tn, { X, q, fig, popS, BG } = K, PI = Math.PI, no = { stroke: false, boil: 0 };
const RED = '#c4262f', REDS = '#8f1a26', REDI = '#6d1220', GOLD = '#e8b23a', GRN = '#27d873', LITE = '#c9ffdf';

// ———————————————— the hand with one finger up ————————————————
// Seen from the side of the thumb: the first finger stands, the other three are curled in a loose stack, the thumb stands off. up 0 … 1: how far the finger has opened
let UP = 1; const P_ = (p, r) => sp(p.map(([x, y]) => [x * r, y * r]));
HANDS.one = {
  solid: r => [P_([[-.98, -.42], [-.5, -.62], [.1, -.66], [.52, -.5], [.6, .1], [.5, .62], [0, .78], [-.56, .66], [-.98, .42]], r),
    noodle([.2 * r, -.34 * r], [lerp(.72, 2.22, UP) * r, lerp(-.3, -.46, UP) * r], .05 * r, .56 * r, .45 * r),
    noodle([.42 * r, .74 * r], [.4 * r, -.12 * r], -.05 * r, .5 * r, .46 * r), noodle([.0 * r, .82 * r], [-.02 * r, -.16 * r], -.04 * r, .48 * r, .44 * r), noodle([-.4 * r, .74 * r], [-.42 * r, -.08 * r], -.03 * r, .43 * r, .39 * r),
    noodle([-.64 * r, -.3 * r], [.34 * r, -1.08 * r], .16 * r, .54 * r, .42 * r)],
  lines: [], thumb: null };
// thumb and first finger make a ring, the other three stand
HANDS.mudra = { solid: r => [P_([[-.98, -.42], [-.4, -.66], [.28, -.72], [.62, -.4], [.66, .1], [.54, .62], [-.06, .72], [-.56, .62], [-.98, .42]], r), noodle([.36 * r, -.12 * r], [1.72 * r, -.02 * r], -.05 * r, .48 * r, .4 * r), noodle([.32 * r, .2 * r], [1.62 * r, .42 * r], 0, .47 * r, .39 * r), noodle([.24 * r, .5 * r], [1.24 * r, .92 * r], .04 * r, .43 * r, .35 * r), noodle([.34 * r, -.5 * r], [1.06 * r, -1.2 * r], .26 * r, .46 * r, .36 * r), noodle([-.44 * r, -.36 * r], [.98 * r, -1.26 * r], -.34 * r, .5 * r, .38 * r)], lines: [[[.1, .3], [-.08, .04], [-.02, -.3]]], thumb: null };
// what lies over the solids: the ends of the curled fingers, the creases, a nail
const oneLines = (r, lw) => {
  const l = (a, w = 1) => stroke(P2(a, r), lw * w, { boil: .3 }), P2 = (a, r) => sp(a.map(([x, y]) => [x * r, y * r]), false);
  l([[.2, .98], [.2, .4], [.2, -.1], [.3, -.32], [.5, -.34], [.62, -.2]]); l([[-.2, 1.0], [-.21, .4], [-.21, -.14], [-.12, -.36], [.06, -.38], [.17, -.26]]); l([[-.62, .84], [-.62, .3], [-.6, -.1], [-.5, -.26], [-.34, -.26], [-.24, -.16]]);
  if (UP > .6) { l([[1.18, -.2], [1.22, -.36], [1.2, -.52]], .6); l([[1.64, -.24], [1.68, -.38], [1.66, -.54]], .6); }
};

export const oneMarks = (x, y, a, r, lw) => { push(); translate(x, y); rotate(a); oneLines(r, lw); pop(); };

// ———————————————— his outfit: a red cloak with a tall collar and a small beard; the hair stays his own ————————————————
export const cloak = (P, D) => {
  const y = -(D.leg + D.tor), t = P.t || 0, w = (a, b = 1) => Math.sin(t * 3.1 + a) * 11 * b;
  shape(sp([[-50, y + 2], [-104, y + 34], [-150 + w(0, .5), y + 140], [-204 + w(1), y + 262], [-176 + w(1.6), y + 338], [-104 + w(2.2), y + 306], [-36 + w(3), y + 344], [34 + w(3.7), y + 308], [108 + w(4.4), y + 340], [186 + w(5), y + 322], [206 + w(5.6), y + 250], [152 + w(6, .5), y + 138], [106, y + 34], [54, y + 2]]), { fill: RED, shade: () => {
    flat(sp([[-60, y], [-96, y + 120], [-120 + w(2), y + 360], [-30 + w(3), y + 360], [34 + w(3.7), y + 330], [110 + w(4.4), y + 360], [120, y + 120], [70, y]]), REDS); for (const [a, b, k] of [[-150, -178, 1.2], [152, 180, 5.2]]) st(sp([[a * .62, y + 60], [a * .86, y + 180], [b * .96 + w(k), y + 316]], false), REDI, 6); } });
  for (const s of [-1, 1]) shape(sp([[s * 24, y + 12], [s * 74, y + 24], [s * 122, y + 2], [s * 137, y - 58], [s * 124, y - 96], [s * 98, y - 62], [s * 56, y - 20]]), { fill: RED, shade: () => flat(sp([[s * 20, y + 10], [s * 70, y + 8], [s * 104, y - 18], [s * 118, y - 84], [s * 90, y - 90], [s * 30, y - 30]]), REDI) });
};
const straps = (P, D) => { const y = -(D.leg + D.tor); for (const s of [-1, 1]) { shape(sp([[s * 30, y - 6], [s * 58, y - 2], [s * 86, y + 16], [s * 84, y + 40], [s * 62, y + 38], [s * 48, y + 24]]), { fill: RED, lw: 5.5, shade: () => flat(sp([[s * 80, y - 4], [s * 100, y + 10], [s * 90, y + 50], [s * 72, y + 40]]), REDS) }); shape(ell(s * 57, y + 21, 8.5, 8.5, 14), { fill: GOLD, lw: 4.5 }); } };
export const strange = P => {   // in the space of the head
  const fx = (P.turn ?? .35) * 22, m = fx + 4, hc = C.hairK, o = P.mouth?.o || 0;
  flat(ell(m + 52, 34, 17, 10, 14), 'rgba(84,42,20,.24)');
  group(m + 47, -69, .32, 1, 1, () => { shape(rr(-23, -8.5, 46, 17, 8), { fill: '#f6d3ad', lw: 4 }); flat(rect(-8, -7, 16, 14), '#e2a97c'); });
  for (const s of [-1, 1]) flat(sp([[m, 45], [m + s * 15, 45.5], [m + s * 33, 54], [m + s * 39, 68], [m + s * 33, 69], [m + s * 25, 58], [m + s * 5, 52.5]]), hc);
  const d = Math.max(0, o - .3) * 16; flat(sp([[m - 15, 87 + d], [m - 5, 84 + d], [m, 80 + d], [m + 5, 84 + d], [m + 15, 87 + d], [m + 13, 100 + d * .4], [m + 1, 109 + d * .4], [m - 11, 100 + d * .4]]), hc); for (const s of [-1, 1]) st(sp([[m + s * 37, 66], [m + s * 33, 82 + d * .5], [m + s * 14, 96 + d * .5]], false), hc, 6.5 * Tn.zoom() / 1.7);
  if (P.wet) for (const s of [-1, 1]) { const ex = m - 1 + s * 31; st(arc(ex, 1, 24, 25, PI * .22, PI * .78, 10), 'rgba(150,214,255,.95)', 6, { boil: .3 }); dot(ex + (P.look?.[0] || 0) * 16 - 3, (P.look?.[1] || 0) * 16 - 3, 1.9, '#fff'); }
};
export const DRESS = { cape: cloak, emblem: straps, hat: strange };

// k 0 … 1: the cloth comes in from the right; at 1 it covers everything. Below 0 (−1 … 0) it goes off to the left
export function cloth(k, t) {
  const x0 = k >= 0 ? lerp(1300, -330, k) : -900, x1 = k >= 0 ? 2100 : lerp(-260, 1500, -k > 1 ? 0 : 1 + k), e = (x, a) => { const o = []; for (let i = 0; i <= 10; i++) o.push([x + 70 * Math.sin(i * .9 + t * 13 + a) + 46 * Math.sin(i * 2.1 + a), -60 + i * 204]); return sp(o, false, 6); }, L = e(x0, 0), R = e(x1, 2); reset();
  shape([...L, ...R.reverse()], { fill: RED, lw: 13, shade: () => { for (let i = 0; i < 9; i++) { const x = lerp(x0, x1, (i + .4) / 9), a = e(x, i), b = e(x + 66 + 40 * hash(i), i + .6); flat([...a, ...b.reverse()], i % 3 ? REDS : REDI); } } });
}

// ———————————————— the ruins: the street after a thousand clocks ————————————————
const SLAB = (x, y, a, w, h, c, cs) => group(x, y, a, 1, 1, () => { shape([[-w / 2, -h / 2], [w * .2, -h * .56], [w / 2, -h * .3], [w * .46, h / 2], [-w * .44, h * .46]], { fill: c, lw: 8, shade: () => flat([[-w, h * .08], [w, -h * .04], [w, h], [-w, h]], cs) }); });
const cloud = (t, x, y, r, c, k = 1) => { for (let i = 0; i < 6; i++) fillOnly(ell(x + Math.cos(i * 2.1) * r * .7 + Math.sin(t * .5 * k + i) * 12, y + Math.sin(i * 1.7) * r * .34, r * (.5 + .22 * hash(i + x)), r * (.36 + .16 * hash(i * 3 + x)), 26), c, no); };
export function blast(t, x, y, r) {   // the white light behind it all
  const p = (k, n, a) => { const o = []; for (let i = 0; i < n; i++) { const b = i / n * TAU + .2, f = Math.floor(t * 12); o.push([x + Math.cos(b) * r * k * (1 + a * (vnoise(i * 1.7 + f * .8) - .3)), y + Math.sin(b) * r * k * .86 * (1 + a * (vnoise(i * 2.3 + f * .7 + 9) - .3))]); } return sp(o); };
  fillOnly(p(1.45, 13, .5), '#e8835a', no); fillOnly(p(1.18, 13, .5), '#ffc07a', no); fillOnly(p(.95, 13, .45), '#fff3cf', no); for (let i = 0; i < 16; i++) { const v = (t * (.35 + .3 * hash(i)) + hash(i * 3)) % 1, a = hash(i * 7) * TAU; fillOnly(ell(x + Math.cos(a) * r * (1 + v * 1.1), y + Math.sin(a) * r * (.9 + v), 12 * (1 - v) + 3, 12 * (1 - v) + 3, 10), v < .5 ? '#fff3cf' : '#ffb765', no); }
}
export function ruins(t, { px = 0, lit = 1 } = {}) {
  reset(); for (const [y, c] of [[0, '#2f2440'], [330, '#43304c'], [620, '#5f3e53'], [880, '#8a5153'], [1080, '#b96c50']]) fillOnly(rect(-60, y, 1200, 900), c, no);
  cloud(t, 200 + px * .2, 300, 250, '#3a2b49'); cloud(t, 640 + px * .2, 170, 260, '#3a2b49'); cloud(t, 90 + px * .2, 700, 230, '#6d4657'); if (lit) blast(t, 850 + px * .3, 610, 250);
  push(); translate(px * .5, 0); shape([[-80, 1300], [-80, 830], [60, 800], [80, 880], [150, 860], [170, 990], [250, 1010], [260, 1300]], { fill: '#4b3650', lw: 8 }); shape([[760, 1320], [770, 1060], [850, 1030], [880, 930], [960, 960], [990, 820], [1160, 850], [1160, 1320]], { fill: '#4b3650', lw: 8 }); for (const [x, y] of [[-20, 930], [60, 960], [-20, 1050], [70, 1080], [1010, 960], [1060, 1080], [930, 1090]]) flat(rect(x, y, 46, 60), hash(x) > .5 ? '#d9824f' : '#2c2038'); pop();
  push(); translate(px * .8, 0); fillOnly(sp([[-100, 1330], [200, 1210], [520, 1250], [840, 1200], [1200, 1300], [1200, 2100], [-100, 2100]]), '#6b4a55', no); stroke(sp([[-100, 1330], [200, 1210], [520, 1250], [840, 1200], [1200, 1300]], false), 8);
  push(); translate(150, 1275); rotate(-.38); scale(.62, .6); Y.clockFace(300, [8, 0, 0], { crack: 1 }); pop(); SLAB(60, 1420, .16, 330, 130, '#7c5a62', '#573c4a'); SLAB(960, 1330, -.34, 330, 120, '#8a6468', '#5f4350');
  group(905, 1235, -.3, 1, 1, () => { shape(rr(-175, -46, 350, 92, 12), { fill: '#2a1d3a', lw: 8 }); text('LUẬT SƯ VY', 0, 4, { font: BG(46), fill: '#ffd23f' }); }); SLAB(820, 1460, .12, 420, 150, '#7c5a62', '#573c4a'); SLAB(330, 1560, -.08, 360, 130, '#6f505c', '#4b3444');
  for (const [x, y, a] of [[250, 1395, -.6], [740, 1375, .5]]) { st([[x, y], [x + 60 * Math.sin(a), y - 120]], INK, 13); st([[x, y], [x + 60 * Math.sin(a), y - 120]], '#a2683f', 6); } pop();
}
export const embers = (t, n = 22, a = .9, off, col = ['#ffb765', '#ff7a45', '#fff0c0']) => {   // off: the box of the print on the shirt, where none may fly
  reset(); for (let i = 0; i < n; i++) { const v = (t * (.16 + .2 * hash(i)) + hash(i * 3.1)) % 1, x = hash(i * 5.3) * 1180 - 50 + Math.sin(t * 1.3 + i) * 40, y = 1900 - v * 1950; if (off && x > off[0] && x < off[2] && y > off[1] && y < off[3]) continue; alpha(a * Math.sin(v * PI), () => fillOnly(ell(x, y, 4 + 6 * hash(i * 9), 4 + 6 * hash(i * 9), 8), col[i % 3], no)); } };
const rocks = (t, k) => { for (const [x, y, z, a] of [[165, 1090, 1.1, .4], [905, 1010, 1.3, 2], [250, 1500, .8, 1.1], [850, 1545, .9, 3], [330, 800, .55, 5], [775, 850, .5, 4]]) { reset(); group(x + Math.sin(t * 1.1 + a) * 8, y - 60 * k + Math.sin(t * 1.7 + a) * 16, a + t * .5 * (x < 540 ? 1 : -1), z, z, () => shape([[-40, 14], [-26, -28], [12, -36], [42, -8], [28, 30], [-14, 34]], { fill: '#8a6468', lw: 7, shade: () => flat([[-60, 6], [60, 0], [60, 60], [-60, 60]], '#5f4350') })); } };

// ———————————————— time, in green ————————————————
const glow = (fn, b = 16, a = .95) => { F.sheet(fn, { blur: b, alpha: a, mode: 'screen' }); F.sheet(fn, { mode: 'screen' }); };
const EL = (x, y, a, rx, ry, n = 60) => { const o = [], c = Math.cos(a), s = Math.sin(a); for (let i = 0; i <= n; i++) { const b = i / n * TAU, u = Math.cos(b) * rx, v = Math.sin(b) * ry; o.push([x + u * c - v * s, y + u * s + v * c]); } return o; };
const band = (x, y, a, rx, ry, t, v, n = 12) => { const o = EL(x, y, a, rx, ry), i = EL(x, y, a, rx * .84, ry * .78); st(o, GRN, 9, { boil: .4 }); st(o, LITE, 3.5, { boil: .4 }); st(i, GRN, 5, { boil: .4 }); for (let j = 0; j < n; j++) { const k = Math.floor((((j / n + t * v) % 1) + 1) % 1 * 60); st([i[k], o[k]], j % 3 ? GRN : LITE, j % 3 ? 5 : 8, { boil: 0 }); } };
const dial = (t, x, y, r, k, sp_) => { if (k <= 0) return; push(); translate(x, y); scale(back(clamp(k), 1.3)); for (const [q_, w] of [[1, 8], [.9, 4], [.56, 4]]) st(ell(0, 0, r * q_, r * q_, 80), GRN, w, { boil: .4 }); for (let i = 0; i < 60; i++) { const a = i / 60 * TAU + t * .25 * sp_, b = i % 5 ? .95 : .82; st([[Math.cos(a) * r * b, Math.sin(a) * r * b], [Math.cos(a) * r, Math.sin(a) * r]], i % 5 ? GRN : LITE, i % 5 ? 4 : 9, { boil: 0 }); } for (const [l, v, w] of [[.5, .5, 13], [.76, 3.1, 8]]) { const a = -PI / 2 - t * v * 5 * sp_; st([[0, 0], [Math.cos(a) * r * l, Math.sin(a) * r * l]], LITE, w, { boil: 0 }); } pop(); };
const matcha = (x, y, s, a) => { const o = [C.tea, C.teaS, C.pearl]; C.tea = '#4fdc82'; C.teaS = '#2bb765'; C.pearl = '#17553a'; milktea(x, y, s, { level: .8, a }); [C.tea, C.teaS, C.pearl] = o; };

const lotus = (P, D) => { const h = -D.leg, br = C.pants, bs = C.pantsS; foot(60, h + 74, 1, .8, .25, P, false); limb([24, h + 8], [122, h + 50], [-22, h + 84], 48, 46, 40, bs); foot(-62, h + 84, -1, .8, .2, P, false); limb([-24, h + 8], [-122, h + 52], [26, h + 92], 48, 46, 40, br); };
const FACES = [{ closed: true, brow: 1, mouth: { sm: -1, o: .3 } }, { eyeS: 1.24, pupil: 3.6, brow: 1, mouth: { sm: -.4, o: 1 } }, { happy: true, mouth: { sm: 1.2, o: .7 } }, { brow: -1, look: [.8, 0], mouth: { sm: -.8, o: 0 } }, { eyeS: 1.1, look: [-.8, -.6], brow: .8, mouth: { sm: -.9, w: .7, o: .2 } }, { lid: .5, look: [.6, .5], brow: 1, mouth: { sm: -1.1, o: 0 } }];

// ———————————————— 1 · fourteen million mornings ————————————————
export const LAST = 14000605, SCAN = { on: .1, go: .35, stop: 2.2 };   // seconds inside the shot
export const seen = u => { const v = clamp((u - SCAN.go + .1) / (SCAN.stop - SCAN.go + .1)); return v >= 1 ? LAST : Math.floor(LAST * Math.pow(v, 2.6)); };
export const HOME = { y: 1640, s: 1.72 };   // where his feet would be, and how large he is: the shot before ends in the same place
const dots = n => String(n).replace(/\B(?=(\d{3})+$)/g, '.');
export function plate(t, t0, n, ok, y = 172) {   // the only number that counts
  const a = popS(t, t0, .22); if (a <= 0) return; reset(); push(); translate(540, y); scale(a); rotate(-.015); shape(rr(-392, -70, 784, 140, 30), { fill: ok ? '#0e9f4f' : '#fff6dd', lw: 11 }); text('LINH AN TOÀN:', -66, 5, { font: BG(66), fill: ok ? '#fff' : INK }); text(String(n), 312, 5, { font: BG(98), fill: ok ? '#ffe14a' : '#e0341f' }); pop(); X.TX.push({ id: 'pl' + n, text: 'LINH AN TOÀN: ' + n, x0: 148, y0: y - 70, x1: 932, y1: y + 70 });
}
// what follows from it, in the same place: the sum of the whole episode
function sum(t, t0, y = 172) { const a = popS(t, t0, .2); reset(); push(); translate(540, y); scale(a); rotate(-.015); shape(rr(-468, -70, 936, 140, 30), { fill: '#0e9f4f', lw: 11 }); text('TRỄ 1 PHÚT =', -168, 5, { font: BG(66), fill: '#ffe14a' }); text('CÒN SỐNG', 246, 5, { font: BG(66), fill: '#fff' }); pop(); X.TX.push({ id: 'cs', text: 'TRỄ 1 PHÚT = CÒN SỐNG', x0: 72, y0: y - 70, x1: 1008, y1: y + 70 }); }
export function scan(tr, s, linh) {   // tr runs on inside one picture (four exposures); only the head uses it, so that the smear is his and the shirt and the number stay readable
  const t = clamp(Math.round(tr * 24) / 24, s.t0, s.t1), u = t - s.t0, on = seg(u, SCAN.on, SCAN.on + .4), run = ss(seg(u, SCAN.go - .1, SCAN.go + .5)) * (u < SCAN.stop ? 1 : 0), end = seg(u, SCAN.stop, SCAN.stop + .3), k = seg(u, 0, s.d), hh = F.hand(t, 1);
  ruins(t, { px: lerp(16, -16, k) }); F.blurSelf(5); const cy = HOME.y - 4 + Math.sin(t * 2.2) * 10 - 26 * ss(on) + 34 * eo(end), dk = on * (1 - end);
  F.sheet(() => { reset(); dial(t, 540, 1070, 420, on, 1 + 3 * run); if (end > 0 && end < 1) st(ell(540, 1070, 420 + 900 * eo(end), 420 + 900 * eo(end), 80), GRN, 26 * (1 - end), { boil: 0 }); }, { blur: 2, alpha: .5 * dk + (end > 0 && end < 1 ? .5 : 0), mode: 'screen' }); rocks(t, ss(on));
  // his head: it shakes faster than anyone can follow, and every time it is somebody else's morning
  const f = (n, o) => (vnoise(t * n + o) - .5) * 2, fr = (n, o) => (vnoise(tr * n + o) - .5) * 2, w = tr * TAU, hx = run * (30 * Math.sin(w * 4.7) + 16 * fr(17, 3)), hy = run * 9 * fr(15, 40), ht = run * (.3 * Math.sin(w * 4.7 + .5) + .14 * fr(13, 9)), tn = run * .85 * Math.sin(w * 4.7 + .2), gasp = eo(seg(u, SCAN.stop + .02, SCAN.stop + .14)), pant = Math.sin((u - SCAN.stop) * 15), marks = [];
  const face = u < SCAN.stop ? { closed: true, brow: lerp(.2, 1, run), mouth: { sm: lerp(.1, -.7, run), o: run > .5 ? .22 : 0, w: .9 } } : { closed: false, noBlink: true, eyeS: 1.22, pupil: 4, brow: 1, browUp: .5, sweat: t, look: [0, .15], mouth: { sm: -.5, o: .5 + .2 * pant, w: .8 } };
  const arm = sd => ({ h: [sd * (64 + 3 * f(9, sd * 5) * run), 30 + 4 * f(8, sd * 9) * run], e: [sd * 50, 72], exact: 1, s: 1.26, pose: 'mudra', ang: -PI / 2 + sd * .3 + .05 * f(10, sd) * run, flip: sd < 0 ? -1 : 1, hold: (x, y) => marks.push([...Tn.tx(x, y), sd]) });
  const ghosts = (D, list, n0 = 0) => { if (run < .12) return; const at = [5, -(D.leg + D.tor) - D.neck * D.head], T = Math.floor(t * 12); list.forEach(([sd, far, al], i) => { i += n0; const g_ = FACES[(T + i * 5 + Math.floor(hash(T * 1.3 + i) * 3)) % FACES.length], dx = sd * far * (112 + 34 * hash(T + i * 3)) * run, dy = (hash(T * 2 + i * 7) - .45) * 40 * run, a = sd * far * (.3 + .26 * hash(T * 3 + i)) * run;
    F.sheet(() => { push(); translate(at[0] + dx, at[1] + dy); rotate(a); scale(D.head); const R_ = { who: 'khoa', t, turn: sd * 1.0 * far, ...g_ }; HEAD.khoa(R_); strange(R_); pop(); }, { alpha: al * run, blur: 1.6 + 2.4 * far }); }); };
  const P = { ...fig('khoa', t, { stain: true, mute: true, noGest: true, turn: .02 + tn, body: 0, noLegs: true, shadow: false, ...face, headX: hx, headDy: hy - 10 * gasp * (1 - seg(u, SCAN.stop + .14, SCAN.stop + .5)), headTilt: ht, armL: arm(-1), armR: arm(1) }), ...DRESS, under: lotus, body: 0, turn: .02 + tn, x: 540 + 3 * run * f(21, 77), y: cy, s: 1.72,
    emblem: (Q, D) => { ghosts(D, [[-1, 1, .72], [1, 1, .72], [-1, .52, .8], [1, .5, .8]]); straps(Q, D); }, over: (Q, D) => ghosts(D, [[Math.floor(t * 12) % 2 ? 1 : -1, .34, .36]], 9) };
  F.lit(() => { reset(); person(P); }, { shade: 'rgba(40,10,60,.32)', dir: 1, from: .4, to: 1.1, rim: { col: '#ffe7b8', w: 10 } });
  reset(); const lev = Math.sin(t * 4) * 7, cx = 540, cyy = cy - 236 + lev; if (dk > 0) glow(() => { reset(); fillOnly(ell(cx, cyy, 74 + 8 * Math.sin(t * 19), 74 + 8 * Math.sin(t * 19), 30), 'rgba(39,216,115,.55)', no); }, 30, dk); reset(); matcha(cx, cyy, .85 * (1 + .06 * Math.sin(t * 13) * run), .07 * Math.sin(t * 9));
  if (dk > 0) glow(() => { reset(); for (const [x, y, sd] of marks) { const a = sd * -.5, r = back(clamp(on), 1.6) * (1 - end); band(x - sd * 6, y + 62, a, 82 * r, 34 * r, t, .55 * sd * (1 + run)); band(x - sd * 12, y + 96, a, 100 * r, 41 * r, t + .3, -.4 * sd * (1 + run), 9); if (run > .1) st(EL(x - sd * 8, y + 78, a + t * 2 * sd, 118 * r, 50 * r).slice(0, 34), GRN, 5, { boil: .5 }); } for (let i = 0; i < 10; i++) { const v = (t * (.7 + hash(i)) + hash(i * 3)) % 1, b = hash(i * 7) * TAU; fillOnly(ell(cx + Math.cos(b) * (60 + 260 * v), cyy + Math.sin(b) * (30 + 150 * v) - 80 * v, 6 * (1 - v) + 2, 6 * (1 - v) + 2, 8), LITE, no); } }, 14, .95);
  // somebody stands in front of us and watches
  F.sheet(() => F.lit(() => { reset(); person({ ...linh, back: true, x: 60 + hh.x * 300, y: 1850 + 368 * 2.9, s: 2.9 }); }, { tint: 'rgba(26,12,34,.7)' }), { blur: 13 }); embers(t, 16, .9, [450, 1100, 660, 1350]);
  F.grade({ mul: '#ffd0b0', mulA: .12, vig: .55 }); if (run > 0) F.grade({ scr: '#0d5a34', scrA: .15 * run }); if (end > 0) F.flash('#d9ffe8', .75 * (1 - eo(end)));
  F.reframe({ z: lerp(1.02, 1.1, ss(k)) + .035 * gasp, rot: hh.roll * 1.4, x: hh.x * 500 + (run ? 5 * f(23, 8) * run : 0), y: hh.y * 500 + 5 * f(22, 19) * run, cy: 960 }); if (u < .3) cloth(-1 + 1 * (1 - eo(seg(u, 0, .28))), t);
  const n = seen(u), b = popS(t, s.t0 + SCAN.on, .22) * (u >= SCAN.stop ? 1 + .12 * Math.exp(-(u - SCAN.stop) * 9) : 1); reset(); push(); translate(540, 338); scale(b); text(dots(n), 0, 0, { font: BG(118), fill: '#fff6dd', outlineW: 30 }); text('TƯƠNG LAI ĐÃ XEM', 0, 98, { font: BG(52), fill: '#ffd23f', outlineW: 20 }); pop(); if (u > SCAN.on) X.TX.push({ id: 'sc', text: '14.000.605 TƯƠNG LAI ĐÃ XEM', x0: 80, y0: 270, x1: 1000, y1: 470 });
  plate(t, s.t0 + SCAN.go, 0, false); K.placeTag(t, s.t0 + .24, s.t1, 'KHOA KỂ LẠI', 'CÓ THÊM MẮM MUỐI', '#fff6dd', INK, { y: 1690, pass: true });
}

// ———————————————— 2 · one ————————————————
export const ONE = { lift: .04, up: .96 };
export const opened = k => { UP = k; };
export function one(t, s, say, late) {   // say, late: the moments of "một" and of "là lần mày tới trễ"
  const u = t - s.t0, k = seg(u, 0, s.d), hh = F.hand(t, 1.2), f = (n, o) => (vnoise(t * n + o) - .5) * 2, r = ss(seg(u, ONE.lift, ONE.up)), rise = r + .035 * Math.sin(seg(u, ONE.up - .1, ONE.up + .4) * PI), tr = lerp(.35, 1, r); UP = ss(seg(u, .4, .92));
  ruins(t, { px: 60, lit: 0 }); reset(); fillOnly(sp([[640, 300], [780, 210], [960, 250], [1130, 230], [1130, 520], [980, 470], [820, 480], [700, 420]]), '#e8622f', no); fillOnly(sp([[760, 320], [880, 270], [1010, 320], [1130, 310], [1130, 430], [960, 410], [840, 400]]), '#ffc06a', no); F.blurSelf(20); F.grade({ mul: '#7f7f96', mulA: .6 }); alpha(.5 + .22 * f(5, 3), () => {}); embers(t, 20, .8); F.blurSelf(3);
  const v = t - say, nod = .5 * (1 - Math.cos(TAU * seg(v, .1, .6))), br = Math.sin(t * 5.2), look = u < .5 ? [lerp(-.05, -.34, ss(seg(u, .12, .42))), lerp(.62, .04, ss(seg(u, .12, .42)))] : [-.34 + .03 * f(3, 1), .04 + .16 * nod], bl = Math.abs(u - .12) < .06 || Math.abs(v - 1.35) < .06;
  const P = { ...fig('khoa', t, { stain: true, noGest: true, noBlink: true, loud: .72, turn: -.16, body: 0, look, mouth: { o: 0, sm: -.35 + .08 * f(6, 6), w: .76 } }), ...DRESS, wet: 1, blink: bl, turn: -.16 + .02 * f(1.3, 5), body: 0, shadow: false, lid: .09 + .05 * nod, eyeS: 1.06, pupil: 5, brow: .7 + .1 * f(2.2, 7), browUp: .1, headTilt: -.035 + .012 * f(2.4, 2) + .02 * nod, headX: 1.2 * f(7, 4), headDy: 7 * nod + 1.4 * br * .4, x: 398, y: 884 + 408 * 3.2, s: 3.2, sq: 1 + .004 * br,
    armR: { h: [lerp(40, 66, r) + 46 * Math.sin(r * PI) + 1.5 * f(11, 21) * tr, lerp(150, -52, rise) + 1.7 * f(12.5, 33) * tr], pose: 'one', ang: lerp(1.3, -PI / 2 + .08, r) + .032 * f(10.5, 50) * tr, flip: 1, s: 1.62, front: true, exact: 1, e: [lerp(40, 84, r), lerp(76, 72, r)], hold: (x, y, a) => { push(); translate(x, y); rotate(a); oneLines(25 * 1.62, 5); pop(); } } };
  F.lit(() => { reset(); person(P); }, { shade: 'rgba(20,14,54,.42)', dir: 1, from: .35, to: 1.05, rim: { col: '#ffb27a', w: 11 } });
  F.sheet(() => { reset(); fillOnly(sp([[-120, 1900], [-60, 1850], [120, 1872], [300, 1840], [420, 1880], [640, 1856], [800, 1890], [960, 1830], [1200, 1862], [1240, 2100], [-120, 2100]]), '#1d1428', no); }, { blur: 12 }); embers(t + 5, 9, 1, [270, 1330, 600, 1640]); F.grade({ sat: .86, mul: '#c9b8c8', mulA: .3, vig: .62 }); F.reframe({ z: lerp(1.0, 1.06, ss(k)), rot: hh.roll * 1.2, x: hh.x * 420, y: hh.y * 420, cx: 520, cy: 960 }); if (u < .1) F.flash('#d9ffe8', .4 * (1 - u / .1));
  t < say ? plate(t, s.t0 - 1, 0, false) : t < late ? plate(t, say, 1, true) : sum(t, late);
}
