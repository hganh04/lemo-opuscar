// boards.js — the old boards and the dry leaves of the owner's clip, in the clip's own pixels (440 × 480, drawn on above and below); D.meme in main.js puts the camera over them
import { clamp, lerp, hash, vnoise, TAU } from '/core/lib.js';
import * as Tn from './engine/toon.js';
const { shape, fillOnly, stroke, ell, st, flat, sp, alpha, group } = Tn, no = { stroke: false, boil: 0 };
const soft = (r, f) => { const g = Tn.g, o = g.filter; g.filter = `blur(${(r * Tn.zoom()).toFixed(1)}px)`; f(); g.filter = o; };

// ———————————————— the boards and the leaves of the clip, in the same pixels ————————————————
const W1 = '#8f8a96', W2 = '#a5a0ad', W3 = '#7c7583', DKL = '#5b5264', LT = '#c3bfca', GAP = '#231a26', LVC = [['#e6b08c', '#c58763'], ['#d9956c', '#a9653f'], ['#efd0ae', '#cda27e'], ['#c98a63', '#8f5637'], ['#f0dfc0', '#d2b48f']];
export function boards(t) {
  const sl = .35, line = (y0, x, k = 0) => y0 + x * sl + Math.sin(x * .013 + k) * 3; fillOnly([[-320, -420], [760, -420], [760, 720], [-320, 720]], W1, no);
  const E_ = [-440, -330, -186, -36, 108, 253, 395, 530, 660, 790], X0 = -320, X1 = 760;
  for (let i = 0; i < E_.length - 1; i++) { const a = E_[i], b = E_[i + 1]; shape([[X0, line(a, X0)], [X1, line(a, X1)], [X1, line(b, X1)], [X0, line(b, X0)]], { fill: [W1, W2, W3, W1, W2, W1, W3, W2, W1][i], stroke: false, boil: 0, shade: () => {
    soft(8, () => { for (let k = 0; k < 7; k++) { const x = lerp(X0, X1, hash(i * 3 + k * 1.7)), y = lerp(a, b, hash(i * 5 + k * 2.9)); fillOnly([[-1, -.7], [1, -1], [1, .8], [-1, 1]].map(([u, v]) => { const xx = x + u * (90 + 90 * hash(k + i)); return [xx, line(y, xx) + v * (6 + 9 * hash(k * 3 + i))]; }), k % 2 ? '#d6d2da' : '#4d4458', { ...no, alpha: .42 }); } });
    for (let k = 0; k < 15; k++) { const y = lerp(a + 6, b - 6, (k + .5) / 15) + hash(i + k * 3) * 6, x0 = lerp(X0, X1, hash(i * 7 + k) * .7), l = 120 + hash(i * 2 + k * 5) * 330, P = []; for (let j = 0; j <= 6; j++) { const x = x0 + l * j / 6; P.push([x, line(y, x) + (vnoise(x * .02 + k * 9 + i * 31) - .5) * 9]); } st(sp(P, false, 4), k % 3 ? DKL : LT, 1.1 + hash(k + i * 4) * 1.6, { alpha: k % 3 ? .62 : .7, boil: .15 }); } } }); }
  E_.forEach((y, i) => { const w = i % 2 ? 4 : 17; if (w > 6) soft(4, () => st([[X0, line(y, X0) + 6], [X1, line(y, X1) + 6]], '#4a3f52', w + 12, { alpha: .6, boil: 0 })); st([[X0, line(y, X0)], [220, line(y, 220)], [X1, line(y, X1)]], GAP, w, { boil: .4 }); });
}
const MAPLE = [[0, -74], [9, -46], [16, -34], [40, -54], [38, -30], [44, -16], [78, -14], [56, 6], [42, 14], [52, 42], [28, 32], [12, 30], [6, 40], [-6, 40], [-12, 30], [-30, 36], [-50, 44], [-42, 14], [-56, 4], [-76, -12], [-46, -16], [-38, -32], [-42, -54], [-16, -36], [-9, -48]];
// x, y, size, turn, colour, curl 0…1 (how far one side is rolled over), seed
const dry = (x, y, k, a, c, curl, sd) => { const [hi, lo] = LVC[c], jt = (i, n) => (hash(sd * 7.3 + i * 2.1 + n) - .5) * 15, P = MAPLE.map(([u, v], i) => { let X = u + jt(i, 0), Y = v + jt(i, 5); if (X > 14) X = 14 + (X - 14) * (1 - curl * .75); return [X, Y + (X > 0 ? curl * X * .3 : 0)]; }); group(x, y, a, k, k, () => {
  stroke(sp([[0, 34], [5, 60], [-4 + jt(1, 2), 84]], false, 5), 4.2, { boil: .2 }); st(sp([[0, 34], [5, 60], [-4 + jt(1, 2), 84]], false, 5), lo, 2.4, { boil: .2 });
  shape(P, { fill: hi, lw: 2.2, boil: .25, shade: () => { flat([[2, -90], [90, -70], [90, 90], [-4, 90], [6, 20]], lo); soft(7, () => { fillOnly(ell(-26, -14, 20, 26, 20), '#fff0dc', { ...no, alpha: .4 }); fillOnly(ell(-10, 34, 40, 12, 20), lo, { ...no, alpha: .8 }); }); } });
  for (const [u, v] of [[0, -58], [-54, -12], [-34, 28], [-26, -38], [46 * (1 - curl * .7), -12 + curl * 12], [30, 28]]) st(sp([[0, 28], [u * .45, 28 + (v - 28) * .55 - 3], [u, v]], false, 5), u > 0 ? '#7d472c' : '#a86a47', 1.5, { boil: .2 });
  if (curl > .3) shape(sp([[14, -34], [30 - curl * 12, -26], [36 - curl * 14, 2], [26 - curl * 8, 26], [12, 24], [19, -4]], true, 5), { fill: hi, lw: 1.9, boil: .25, shade: () => soft(4, () => fillOnly(rect_(22, -40, 40, 90), lo, no)) }); }); };
const rect_ = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
export function leaves(t, kick = 0, moved = 0) {
  for (const a of [[-14, -120, .7, .4, 1, .3, 1], [104, -196, .62, 2.2, 3, .5, 2], [300, -150, .74, 1.1, 1, .2, 3], [392, -230, .8, .3, 0, .4, 4], [200, -290, .6, 4, 2, .6, 5], [-24, 6, .84, 2.6, 2, .4, 6], [14, 104, .56, 1.4, 1, .55, 7], [178, -14, .52, .9, 3, .2, 8], [262, -30, .5, 2.9, 4, .3, 9], [298, 24, .28, .8, 2, .2, 10],
    [430, 6, .95, 3.4, 3, .3, 11], [352, 34, .62, 2.2, 3, .5, 12], [438, 96, .8, 1.2, 1, .4, 13], [372, 112, .72, .2, 1, .6, 14], [398, 186, .66, 1.75, 0, .7, 15], [446, 214, .5, 2.4, 1, .3, 16], [428, 276, .36, .5, 2, .3, 17], [148, 172, .4, 4.4, 1, .55, 18], [342, 240, .5, 1.95, 0, .6, 19],
    [96, 454, .27, .3, 4, .1, 20], [388, 350, .56, 5.6, 0, .35, 21], [396, 456, .74, .5, 2, .5, 22], [-40, 336, .6, 1.9, 1, .4, 23], [326, 474, .5, 3.2, 4, .4, 25]]) dry(...a);
  dry(lerp(296, 318, moved), lerp(402, 424, moved) - 26 * kick, .78, lerp(5.7, 6.5, moved) + .4 * kick, 2, .3, 26); dry(lerp(250, 262, moved), lerp(404, 432, moved) - 60 * kick, .92, lerp(.35, .95, moved) + 1.1 * kick, 2, .5, 24);   // the two big ones before him: his foot sends them flying
}
