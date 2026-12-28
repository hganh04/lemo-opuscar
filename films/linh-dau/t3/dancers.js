// dancers.js — Linh and Khoa as they see themselves in the commercial: the same two faces, drawn as dancers (episode 3, caphe.js). A figure of its own, not the rig of the series:
// five heads tall, a waist, a neck, hands with slender fingers, eyes with a colour. Linh: black hair that ends in milk, a gown of milk, two ribbons of milk from her wrists. Khoa: a long coat of coffee whose tails run out into coffee.
// Origin at the hips, y down. Units: a head is 200 high before HS; upper body 172, legs 300.
import * as Q from '../engine/kit.js'; import { solveArm, limb, HANDS, solveLeg, foot } from '../engine/chars.js';
const { clamp, lerp, ss, hash, TAU, Tn, INK, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, arc, rr, rect, noodle, quad, dot, st, flat, sp, group, alpha, hand, PI } = Q;
export const HS = .74;   // the head against the body: smaller than in the series, so that arms and skirt can dance
const WH = '#fffdf7', WH2 = '#f3e6cd', WH3 = '#e3cfab', HAIR = '#2b2440', HAIR2 = '#544a80', CF = '#4a2413', CF2 = '#30140a', CF3 = '#7a4423', CARA = '#d79a52', SK = '#ffd8b8', SKs = '#f2b48e', KK = '#f0bd90', KKs = '#d2946a';
// a band along a path, w0 → w1, with a belly
export const ribbon = (P, w0, w1, bulge = 0) => { const n = P.length, a = [], b = []; P.forEach((p, i) => { const q = P[Math.min(n - 1, i + 1)], o = P[Math.max(0, i - 1)], dx = q[0] - o[0], dy = q[1] - o[1], l = Math.hypot(dx, dy) || 1, k = i / (n - 1), w = (lerp(w0, w1, k) + bulge * Math.sin(k * PI)) / 2; a.push([p[0] - dy / l * w, p[1] + dx / l * w]); b.push([p[0] + dy / l * w, p[1] - dx / l * w]); }); return [...a, ...b.reverse()]; };
const path = (n, f) => Array.from({ length: n + 1 }, (_, i) => f(i / n));
export const drop = (x, y, r, a, col, lw = 4.5) => r < 13 ? (dot(x, y, r + 1.6, INK), dot(x, y, Math.max(1, r - 1.6), col)) : group(x, y, a, r, r, () => shape(sp([[1.25, 0], [.35, .8], [-.7, .55], [-1.05, 0], [-.7, -.55], [.35, -.8]], true, 4), { fill: col, lw }));
// a dancer's hand: long fingers, nearly together, the little one a little apart
const PL = r => sp([[-.95, -.34], [-.3, -.5], [.4, -.52], [.62, -.3], [.62, .16], [.44, .46], [-.2, .5], [-.95, .34]].map(([x, y]) => [x * r, y * r]), true, 5);
HANDS.grace = { solid: r => [PL(r), noodle([.3 * r, -.34 * r], [1.62 * r, -.66 * r], .05 * r, .36 * r, .24 * r), noodle([.34 * r, -.1 * r], [1.92 * r, -.22 * r], .03 * r, .37 * r, .24 * r), noodle([.32 * r, .12 * r], [1.82 * r, .14 * r], 0, .35 * r, .23 * r), noodle([.24 * r, .32 * r], [1.44 * r, .56 * r], -.03 * r, .32 * r, .21 * r), noodle([-.42 * r, -.2 * r], [.5 * r, -1.0 * r], .12 * r, .4 * r, .27 * r)], lines: [], thumb: null };
HANDS.hold = { solid: r => [sp([[-.95, -.34], [-.3, -.54], [.36, -.62], [.86, -.44], [.98, 0], [.84, .46], [.34, .64], [-.3, .52], [-.95, .34]].map(([x, y]) => [x * r, y * r]), true, 5), noodle([-.3 * r, -.3 * r], [.6 * r, -.8 * r], -.05 * r, .4 * r, .3 * r)], lines: [[[.42, -.26], [.72, -.28], [.96, -.24]], [[.42, .02], [.74, .02], [1, .04]], [[.4, .3], [.7, .32], [.9, .34]]], thumb: null };

// ———————————————— faces ————————————————
// an eye with a colour: white, iris, light in it, a heavy upper lid with a wing. o 1 open … 0 closed
function eyeB(x, y, w, h, s, { look = [0, 0], o = 1, smile = 0, iris = ['#4a2a1a', '#a4683a'], lash = 1, far = 1 } = {}) {
  w *= far; if (o < .12) { stroke(quad([x - w, y + (smile ? 6 : -2)], [x, y + (smile ? -h * .62 : h * .5)], [x + w, y + (smile ? 6 : -2)], 14), 6.5); if (lash) for (const [u, l] of [[.55, 12], [.86, 14]]) { const px = x + s * w * u, py = smile ? y - h * .12 + (u > .7 ? 6 : 0) : y + h * .16; st([[px, py], [px + s * l * .8, py + (smile ? -l * .5 : l * .55)]], INK, 4.5); } return; }
  const up = h * (.45 + .55 * o), P = sp([[x - w, y + 3], [x - w * .62, y - up * .72], [x + s * w * .05, y - up], [x + w * .66, y - up * .74], [x + w, y + 3], [x + w * .6, y + h * .62], [x, y + h * .78], [x - w * .6, y + h * .62]], true, 6);
  shape(P, { fill: '#fff', lw: 3.4, line: '#6a4a4a', shade: () => { const ix = x + look[0] * w * .38, iy = y + look[1] * h * .3 - 1, r = h * .7; flat(ell(ix, iy, r * .86, r, 26), iris[0], { boil: 0 }); flat(ell(ix, iy + r * .34, r * .62, r * .54, 20), iris[1], { boil: 0 }); dot(ix, iy, r * .4, '#1b0f14'); flat(ell(ix - r * .3, iy - r * .4, r * .3, r * .34, 14), '#fff', { boil: 0 }); flat(ell(ix + r * .34, iy + r * .34, r * .14, r * .15, 10), '#fff', { boil: 0 }); flat([[x - w * 1.2, y - h * 1.4], [x + w * 1.2, y - h * 1.4], [x + w * 1.2, y - up * .66], [x - w * 1.2, y - up * .66]], 'rgba(80,40,60,.18)', { boil: 0 }); } });
  const L = sp([[x - s * w * 1.0, y + 1], [x - s * w * .62, y - up * .76], [x + s * w * .05, y - up * 1.02], [x + s * w * .7, y - up * .76], [x + s * w * 1.06, y - 1]], false, 6); st(L, INK, lash ? 8.5 : 7); if (lash) { st(quad([x + s * w * .98, y - 2], [x + s * w * 1.22, y - 6], [x + s * w * 1.44, y - 17], 6), INK, 6); st([[x + s * w * .74, y - up * .72], [x + s * w * 1.1, y - up * 1.06]], INK, 4.5); }
}
const eyes2 = (P, fx, y, gap, w, h, o) => { const tn = P.turn ?? 0, bl = P.blink ? 0 : P.open ?? 1; for (const s of (tn > 0 ? [1, -1] : [-1, 1])) { const far = s * tn > 0 ? 1 - .42 * Math.min(1, Math.abs(tn)) : 1; eyeB(fx + s * gap * (.72 + .28 * far) + (s * tn > 0 ? -s * 5 * Math.abs(tn) : 0), y, w, h, s, { look: P.look, o: bl, smile: P.smile, far, ...o }); } };
const lips = (x, y, w, sm, o, col, colD) => { if (o > .15) { shape(sp([[x - w * .5, y - 2], [x, y - 1 + sm * 2], [x + w * .5, y - 2], [x + w * .34, y + 13 * o + 5], [x, y + 20 * o + 5], [x - w * .34, y + 13 * o + 5]], true, 5), { fill: '#7a2436', lw: 4.5, shade: () => { flat(rect(x - w, y - 14, w * 2, 18), '#fff'); flat(ell(x, y + 20 * o + 6, w * .3, 8, 12), '#ee7a86'); } }); return; }
  if (col) { flat(sp([[x - w * .3, y + sm * 2], [x - w * .1, y - 4], [x + 1, y - 1], [x + w * .12, y - 4], [x + w * .32, y + sm * 2], [x + w * .14, y + 8], [x - w * .12, y + 8]], true, 4), col, { boil: 0 }); } st(quad([x - w * .5, y - sm * 6], [x, y + sm * 7], [x + w * .5, y - sm * 6], 12), colD, 5); };

export function headL(P) {   // Linh: her fringe and her black hair, only longer
  const tn = P.turn ?? 0, fx = tn * 25 + 2, f0 = tn * 13, t = P.t || 0;
  if (P.back) { shape(sp([[-88, 70], [-104, -10], [-90, -84], [-44, -126], [6, -134], [58, -124], [98, -80], [108, -8], [90, 74], [44, 118], [-40, 118]], true, 7), { fill: HAIR, lw: 6.5, shade: () => { flat(sp([[30, -150], [130, -100], [130, 130], [50, 130], [76, 20]]), '#211b34'); } }); st(sp([[-56, -84], [-10, -104], [44, -96]], false), HAIR2, 9); for (const x of [-46, -8, 36]) st(quad([x, -40], [x - 6, 30], [x + 4, 104], 9), HAIR2, 4.5); tiara(0, -104, t, 1); return; }
  shape(sp([[-94, 30], [-106, -20], [-92, -86], [-46, -126], [8, -134], [62, -124], [100, -82], [110, -16], [98, 34], [40, 60], [-40, 60]], true, 7), { fill: HAIR, lw: 6.5 });
  shape(sp([[-76 + f0 * .4, -40], [-80 + f0 * .5, 12], [-64 + f0 * .7, 52], [-34 + f0 * .9, 82], [4 + f0, 97], [40 + f0 * .9, 82], [70 + f0 * .7, 52], [86 + f0 * .5, 12], [82 + f0 * .4, -40], [4, -104]], true, 7), { fill: SK, lw: 6, shade: () => { flat(sp([[-110, -60], [-62 + f0, -46], [-68 + f0, 18], [-46 + f0, 66], [-10 + f0, 104], [-110, 110]]), SKs); flat(sp([[-90, -60], [100, -60], [96, -26], [56, -38], [10, -44], [-40, -28], [-86, -14]]), 'rgba(226,142,110,.4)'); } });
  for (const s of [-1, 1]) if (s * tn < .8) { flat(ell(fx + s * 51, 40, 17, 10, 16), 'rgba(255,120,120,.5)'); }
  eyes2(P, fx + 2, 6, 37, 23, 27, {});
  for (const s of [-1, 1]) if (s * tn < .9) st(quad([fx + 2 + s * 20, -36 - (P.browUp || 0) * 6], [fx + 2 + s * 40, -45 - (P.browUp || 0) * 7], [fx + 2 + s * 58, -34 - (P.browUp || 0) * 6], 8), HAIR, 5.5);
  st(quad([fx + 4 + tn * 4, 36], [fx + 9 + tn * 8, 42], [fx + 2 + tn * 4, 45], 6), '#d8875f', 4.5); lips(fx + 3 + tn * 3, 63, 36, P.sm ?? 1, P.o ?? 0, '#ec6a7a', '#a83a4c');
  // the fringe of the series, parted, and a lock on either side of the face
  shape(sp([[-92, 34], [-108, -34], [-84, -100], [-30, -132], [22, -134], [78, -112], [110, -54], [104, 30], [92, 6], [86, -34], [64, -64], [36, -88], [22, -70], [-10, -52], [-48, -44], [-76, -30], [-84, 0]], true, 6), { fill: HAIR, lw: 6 });
  st(sp([[-72, -78], [-34, -102], [12, -110]], false), HAIR2, 9); st(sp([[52, -98], [76, -78], [90, -50]], false), HAIR2, 7);
  for (const [s, L] of [[-1, 96], [1, 84]]) { const w = Math.sin(t * 5 + s) * 7 + (P.flow || 0) * 16, x0 = s < 0 ? -92 : 100; shape(sp(ribbon(path(6, u => [x0 + s * 4 * Math.sin(u * 4) + w * u * u, 8 + L * u]), 24, 5, 6), true, 3), { fill: HAIR, lw: 5.5 }); }
  for (const [s, x] of [[-1, -84], [1, 92]]) if (s * tn < .6) { dot(x, 66, 9.5, INK); dot(x, 66, 6.5, WH); }
  tiara(4, -112, t, 0);
}
// a drop has just fallen into milk: three small points and the drop itself, above the parting
const tiara = (x, y, t, bk) => { group(x, y, 0, 1, 1, () => { for (const [u, h] of [[-1, 22], [1, 22], [0, 36]]) shape(sp([[u * 30 - 12, 8], [u * 34 - 3, -h], [u * 34 + 3, -h], [u * 30 + 12, 8]], true, 3), { fill: WH, lw: 5 }); shape(sp([[-58, 14], [-30, 0], [0, -5], [30, 0], [58, 14], [30, 12], [0, 8], [-30, 12]], true, 4), { fill: WH, lw: 5 }); if (!bk) { shape(ell(0, -54 - 4 * Math.sin(t * 5), 8, 10, 14), { fill: WH, lw: 4.5 }); } }); };

export function headK(P) {   // Khoa: his quiff, his thick brows
  const tn = P.turn ?? 0, fx = tn * 25 + 2, f0 = tn * 13, t = P.t || 0, w = Math.sin(t * 5) * 5 + (P.flow || 0) * 10, H1 = '#33272a', H2 = '#7a4a34';
  shape(sp([[-90, 6], [-102, -60], [-66, -122], [10, -138], [88, -120], [106, -60], [94, 6]], true, 6), { fill: '#241a1c', lw: 6 });
  for (const s of [-1, 1]) if (s * tn < .75) shape(ell(s * 85 - fx * .25, 14, 13, 20, 16), { fill: KK, lw: 5.5, shade: () => flat(ell(s * 85 - fx * .25, 17, 6, 11, 10), KKs) });
  shape(sp([[-80 + f0 * .4, -44], [-84 + f0 * .5, 16], [-72 + f0 * .7, 58], [-38 + f0 * .9, 92], [4 + f0, 101], [44 + f0 * .9, 92], [78 + f0 * .7, 58], [90 + f0 * .5, 16], [86 + f0 * .4, -44], [4, -104]], true, 7), { fill: KK, lw: 6, shade: () => { flat(sp([[-110, -60], [-64 + f0, -46], [-70 + f0, 22], [-50 + f0, 74], [-12 + f0, 110], [-110, 112]]), KKs); flat(sp([[-90, -70], [100, -70], [92, -34], [50, -52], [10, -58], [-50, -34], [-86, -22]]), 'rgba(196,120,80,.4)'); } });
  for (const s of [-1, 1]) if (s * tn < .8) flat(ell(fx + s * 54, 42, 14, 8, 14), 'rgba(236,120,90,.32)');
  eyes2(P, fx + 2, 6, 36, 21, 22, { lash: 0, iris: ['#2f1a12', '#7d4a28'] });
  for (const s of [-1, 1]) if (s * tn < .9) st(sp([[fx + 2 + s * 14, -29 - (P.browUp || 0) * 6], [fx + 2 + s * 36, -40 - (P.browUp || 0) * 7], [fx + 2 + s * 60, -30 - (P.browUp || 0) * 6]], false), H1, 8.5);
  st(quad([fx + 3 + tn * 5, 24], [fx + 14 + tn * 10, 40], [fx + 1 + tn * 5, 44], 8), '#b06f45', 5.5); lips(fx + 4 + tn * 3, 67, 42, P.sm ?? 1, P.o ?? 0, null, '#8a3a34');
  shape(sp([[-88, 10], [-104, -50], [-92, -108], [-50, -146], [2, -160], [46, -176 + w * .4], [94, -170 + w], [120, -138 + w], [108, -116], [112, -58], [94, 8], [88, -34], [72, -66], [40, -84], [0, -72], [-46, -58], [-78, -44], [-84, -16]], true, 6), { fill: H1, lw: 6 });
  st(sp([[-66, -98], [-24, -126], [26, -142], [76, -148 + w * .5]], false), H2, 9); st(sp([[-34, -84], [6, -102], [54, -110], [92, -122 + w * .5]], false), H2, 6); stroke(sp([[30, -88], [62, -112], [104, -120]], false), 4.5);
}

// ———————————————— arms ————————————————
// one piece from the shoulder to the finger tips: ink everything, then paint everything. slv: the colour of a long sleeve
function armB(S, h, side, { l1, l2, w = [25, 20, 14], col, colS, r = 19, pose = 'grace', ang, e, slv, slvS, cuff } = {}) {
  const T0 = [S[0] + h[0], S[1] + h[1]], { E, H } = solveArm(S, T0, l1, l2 + r * .9, side, e), a = ang ?? Math.atan2(H[1] - E[1], H[0] - E[0]), W0 = [H[0] - Math.cos(a) * r * .9, H[1] - Math.sin(a) * r * .9], tx = Math.sin(a), ty = -Math.cos(a), flip = -side * tx - ty * .6 >= 0 ? 1 : -1, c = slv ?? col, cs = slv ? slvS : colS, q1 = noodle(S, E, 0, w[0], w[1]), q2 = noodle(E, W0, 0, w[1], w[2]);
  const band = (A, B, w0, w1) => () => { if (!cs) return; const dx = B[0] - A[0], dy = B[1] - A[1], l = Math.hypot(dx, dy) || 1; let nx = -dy / l, ny = dx / l; if (nx * -.7 + ny * .7 < 0) { nx = -nx; ny = -ny; } flat([[A[0] + nx * w0 * .16, A[1] + ny * w0 * .16], [B[0] + nx * w1 * .16, B[1] + ny * w1 * .16], [B[0] + nx * w1, B[1] + ny * w1], [A[0] + nx * w0, A[1] + ny * w0]], cs, { boil: 0 }); };
  const ink = () => { for (const q of [q1, q2]) shape(q, { fill: c, lw: 11.5, boil: .4 }); }, paint = () => { fillOnly(q1, c, { boil: .4, shade: band(S, E, w[0], w[1]) }); fillOnly(q2, c, { boil: .4, shade: band(E, W0, w[1], w[2]) }); fillOnly(ell(E[0], E[1], w[1] * .42, w[1] * .42, 14), c, { boil: 0 }); };
  if (slv) { ink(); paint(); hand(H[0], H[1], a, r, col, pose, 5, flip); push(); translate(...W0); rotate(Math.atan2(W0[1] - E[1], W0[0] - E[0])); shape(rr(-10, -w[2] * .74, 17, w[2] * 1.48, 5), { fill: cuff, lw: 5, boil: .4 }); pop(); }
  else hand(H[0], H[1], a, r, col, pose, 5, flip, { ink, paint });
  return { E, H, W: W0, a };
}
// a silk of milk (or coffee) that follows a hand: t runs along it, d is where it is blown
const trail = (x, y, t, L, d, col, colS, w = 34, ph = 0, up = 0) => { const P = path(14, u => [x + d * L * (1 - .12 * u) * u + Math.sin(u * 4 - t * 5 + ph) * 26 * u, y + Math.sin(u * 5.4 - t * 6 + ph) * (12 + 62 * u) * Math.min(1, u * 3) + (up + 50 * u) * u]); shape(sp(ribbon(P, 9, 8, w), true, 2), { fill: col, lw: 5.5, shade: () => st(P.map(([a, b]) => [a, b + w * .22]), colS, w * .3) }); const e = P.at(-1); drop(e[0] + d * 22, e[1] + 8, 9, d > 0 ? PI : 0, col, 4.5); };

// ———————————————— Linh, the milk ————————————————
// P: x, y, s (hips), rot, lean (upper body), body (−1 … 1), armL/armR: hand from its shoulder, tilt, turn, flare 0 … 1, swing (−1 … 1: where the skirt lags), flow (hair), rib (ribbons), back, front: 'L' | 'R' arm drawn over the body
export function linhD(P) {
  const t = P.t || 0, bd = P.body ?? 0, fl = P.flare ?? .5, sw = P.swing ?? 0, k = 1 - .3 * Math.abs(bd), fw = P.flow ?? .5, d = fw < 0 ? -1 : 1, m = Math.abs(fw), up = (a, f) => { push(); rotate(a); f(); pop(); }, lean = P.lean || 0, SX = 41 * k, SY = -146;
  push(); translate(P.x, P.y + (P.bob || 0)); if (P.rot) rotate(P.rot); scale(P.s ?? 1);
  // hair: long, black, and milk at the ends
  up(lean, () => { const hx = bd * 6, hy = SY - 98 * 1; for (let i = 0; i < 7; i++) { const L = 210 + 90 * hash(i * 3.1), Q_ = path(9, u => [hx + (i - 3) * 13 * (1 - u) + d * (18 + L * u * (.25 + .8 * m)), hy - 20 + i * 9 + u * (L * (1.05 - m) + 30 * (i - 3) * m) + Math.sin(u * 5.4 - t * 5.2 + i * .55) * 34 * u]); shape(sp(ribbon(Q_, 50, 9, 16), true, 3), { fill: i % 2 ? HAIR : '#241d38', lw: 6 }); const T_ = Q_.slice(4); fillOnly(sp(ribbon(T_, 3, 5, 25), true, 3), i % 2 ? WH : WH2, { boil: .4 }); fillOnly(sp(ribbon(Q_.slice(6), 19, 4, 3), true, 3), i % 2 ? WH : WH2, { boil: .4 }); st(Q_.slice(1, 6).map(([a, b]) => [a, b - 8]), HAIR2, 4); const e = Q_.at(-1); if (i % 2) drop(e[0] + d * 20 * m, e[1] + 20 * (1 - m), 7, d > 0 ? PI : 0, WH, 4); } });
  if (P.rib !== 0 && P.ribBack) P.ribBack();
  // the skirt: a circle of milk that opens when she turns; hem in lobes, folds from the waist
  const hem = (R, open, n, ph, a0 = 0) => path(n, u => { const a = lerp(-1, 1, u) * open + sw * -.34 + a0, rr_ = R * (1 + .05 * Math.sin(u * 19 + ph) + .03 * Math.sin(t * 6 + u * 9 + ph)) * (1 - .2 * fl * Math.cos(a) * (open > 1 ? 1 : .3)); return [Math.sin(a) * rr_, Math.cos(a) * rr_ * lerp(1, .74, fl) + Math.sin(u * 13 + t * 5 + ph) * 9]; });
  const op = lerp(.42, 1.32, fl), R = lerp(330, 372, fl), skirt = (R_, o_, ph, c, cs, a0) => { const h = hem(R_, o_, 20, ph, a0); shape(sp([[27 * k, -30], [44 * k, 16], ...[...h].reverse(), [-44 * k, 16], [-27 * k, -30]], true, 3), { fill: c, lw: 6.5, shade: () => { for (let i = 1; i < 20; i += 3) { const p = h[i], q = h[Math.min(20, i + 1)]; flat([[lerp(-22, 22, i / 20) * k, 10], [p[0], p[1] + 20], [q[0], q[1] + 20]], cs); } } }); return h; };
  const hb = skirt(R * 1.06, op * 1.08, 2.2, WH2, WH3, .05), hf = skirt(R * .93, op * .9, 0, WH, WH2, 0); for (let i = 2; i < 20; i += 4) { const p = hb[i], u = (t * 1.4 + hash(i * 3)) % 1; drop(p[0] * (1.03 + .2 * u), p[1] + 14 + 90 * u, 10 * (1 - u * .6), -PI / 2, WH, 4.5); } for (const i of [4, 9, 15]) st(quad([lerp(-20, 20, i / 20) * k, 14], [hf[i][0] * .42 - sw * 14, hf[i][1] * .5], [hf[i][0] * .94, hf[i][1] * .92], 12), WH3, 4.5);
  up(lean, () => {
    const S = s => [s * SX + bd * 4, SY + 13], A = { l1: 76, l2: 70, col: SK, colS: SKs, r: 17.5 }, aL = () => armB(S(-1), P.armL ?? [-20, 120], -1, { ...A, ...(P.oL || {}) }), aR = () => armB(S(1), P.armR ?? [20, 120], 1, { ...A, ...(P.oR || {}) }), far = P.far ?? '', got = {};
    const rib = (g_, s) => { if (P.rib === 0 || !g_ || P.ribs && !P.ribs.includes(s < 0 ? 'L' : 'R')) return; const dd = P.ribD?.[s < 0 ? 0 : 1] ?? s; trail(g_.W[0], g_.W[1], t, P.ribL ?? 290, dd, WH, WH2, 36, s * 1.7, P.ribUp ?? 0); };
    if (P.back || far.includes('L')) { got.L = aL(); } if (P.back || far.includes('R')) { got.R = aR(); }
    // neck, shoulders, bodice: skin first, then the gown up to a heart-shaped edge
    const nk = noodle([bd * 5, SY + 14], [bd * 8, SY - 34], 0, 27, 24), sh = sp([[-SX - 9, SY + 20], [-SX + 2, SY + 2], [-14, SY - 8], [14, SY - 8], [SX - 2, SY + 2], [SX + 9, SY + 20], [36 * k, SY + 52], [-36 * k, SY + 52]], true, 5); for (const q of [nk, sh]) shape(q, { fill: SK, lw: 11 }); fillOnly(nk, SK, { shade: () => flat(rect(-40, SY - 40, 80, 22), SKs) }); fillOnly(sh, SK, { boil: .5 });
    if (!P.back) { st(quad([-24 * k + bd * 5, SY + 14], [-8 + bd * 5, SY + 19], [0 + bd * 5, SY + 15], 6), SKs, 4); st(quad([24 * k + bd * 5, SY + 14], [10 + bd * 5, SY + 19], [4 + bd * 5, SY + 15], 6), SKs, 4); }
    const w1 = 25 * k, bx = bd * 7, B_ = P.back ? [[-SX - 2, SY + 30], [-14, SY + 74], [0, SY + 92], [14, SY + 74], [SX + 2, SY + 30]] : [[-SX - 2, SY + 34], [-24 * k + bx, SY + 23], [bx, SY + 40], [24 * k + bx, SY + 23], [SX + 2, SY + 34]];
    shape([...sp(B_, false, 6), ...sp([[SX + 2, SY + 34], [40 * k + 2, SY + 64], [w1 + 2, SY + 104], [30 * k + 3, SY + 134], [14 * k, SY + 152], [0, SY + 164], [-14 * k, SY + 152], [-30 * k - 3, SY + 134], [-w1 - 2, SY + 104], [-40 * k - 2, SY + 64], [-SX - 2, SY + 34]], false, 6)], { fill: WH, lw: 6, shade: () => { flat(sp([[-60, SY + 20], [-22 * k + bx * .5, SY + 30], [-12 * k, SY + 104], [-22 * k, SY + 160], [-70, SY + 160]]), WH2); if (!P.back) for (const s of [-1, 1]) st(quad([s * 26 * k + bx, SY + 62], [s * 14 * k + bx, SY + 90], [s * 12 * k, SY + 132], 8), WH3, 4); } });
    // off the shoulder: a fold of milk over both upper arms
    const drape = () => { const y = SY + 32, a = Math.sin(t * 5) * 3, b = Math.sin(t * 5 + 1.4) * 3; shape(sp([[-SX - 21, y - 4], [-SX - 2, y - 17], [-24 * k + bx, y - 5], [bx, y + 7], [24 * k + bx, y - 5], [SX + 2, y - 17], [SX + 21, y - 4], [SX + 23, y + 16 + a], [SX + 6, y + 25 + b], [SX - 12, y + 16], [20 * k + bx, y + 21 + a], [bx, y + 31], [-20 * k + bx, y + 21 + b], [-SX + 12, y + 16], [-SX - 6, y + 25 + a], [-SX - 23, y + 16 + b]], true, 5), { fill: WH, lw: 5.5, shade: () => { flat(sp([[-90, y + 30], [-SX - 4, y + 8], [-20, y + 9], [bx, y + 20], [22, y + 9], [SX + 4, y + 8], [90, y + 30], [0, y + 60]]), WH2); } }); };
    const front = [['L', aL], ['R', aR]].filter(([n]) => !got[n]); for (const [n, f] of front) got[n] = f(); if (!P.back) drape(); else { const y = SY + 34; for (const s of [-1, 1]) shape(sp([[s * (SX - 16), y - 8], [s * (SX + 17), y - 12], [s * (SX + 24), y + 8], [s * (SX + 2), y + 22], [s * (SX - 18), y + 14]], true, 5), { fill: WH, lw: 5.5 }); }
    rib(got.L, -1); rib(got.R, 1); if (P.got) P.got(got);
    push(); translate(bd * 9, SY - 84); rotate(P.tilt || 0); scale(HS); headL({ ...P, t, turn: P.turn ?? bd }); pop();
  }); pop();
}

// ———————————————— Khoa, the coffee ————————————————
// the same words; legL/legR: ankle from the hip; tails: how high the coat flies
export function khoaD(P) {
  const t = P.t || 0, bd = P.body ?? 0, k = 1 - .26 * Math.abs(bd), sw = P.swing ?? 0, fly = P.tails ?? .4, up = (a, f) => { push(); rotate(a); f(); pop(); }, lean = P.lean || 0, SX = 56 * k, SY = -166;
  push(); translate(P.x, P.y + (P.bob || 0)); if (P.rot) rotate(P.rot); scale(P.s ?? 1);
  // the skirts of the coat: a lining behind the legs, two panels before it, open at the front; the hem runs out in lobes of coffee
  const oc = lerp(.36, .98, fly), ic = .14 + .24 * fly, panel = (a0, a1, R, ph, c, cs, edge) => { const n = 11, h = path(n, u => { const a = lerp(a0, a1, u) - sw * .32, q = R * (1 + .07 * Math.sin(u * 13 + ph) + .03 * Math.sin(t * 6 + u * 8 + ph)); return [Math.sin(a) * q, 10 + Math.cos(a) * q * lerp(1, .8, fly) + Math.sin(u * 9 + t * 5 + ph) * 10]; }), x0 = clamp(a0 / oc, -1, 1) * 41 * k, x1 = clamp(a1 / oc, -1, 1) * 41 * k; shape(sp([[x1, -34], ...[...h].reverse(), [x0, -34]], true, 4), { fill: c, lw: 6.5, shade: () => { for (let i = 1; i < n; i += 3) flat([[lerp(x0, x1, i / n), -20], [h[i][0], h[i][1] + 30], [h[i + 1][0], h[i + 1][1] + 30]], cs); if (edge != null) { const e = h[edge ? n : 0], x = edge ? x1 : x0; st([[x, -34], [lerp(x, e[0], .5), lerp(-34, e[1], .5)], e], CARA, 15); } } }); for (let i = 1; i < n; i += 3) { const p = h[i], v = (t * 1.4 + hash(i * 3 + ph)) % 1; drop(p[0] * (1.02 + .2 * v), p[1] + 18 + 80 * v, 11 * (1 - v * .6), -PI / 2, c, 4.5); } };
  panel(-oc * .8, oc * .8, 285, 1, CF3, '#5f3218', null);
  // legs, slim trousers, boots
  const lg = (s, to) => { const A = [s * 19 * k, 6], B = [A[0] + to[0], A[1] + to[1]], { K, B: B2 } = solveLeg(A, B, 146, bd < 0 ? -1 : 1, Math.max(.35, Math.abs(bd)), s); limb(A, K, B2, 42, 35, 27, s < 0 ? '#241009' : '#2f150b'); const f = bd ? (bd < 0 ? -1 : 1) : s; foot(B2[0], B2[1] + 6, f, .7, (P.toe ?? .2), { boots: CF3 }, false); }; lg(-1, P.legL ?? [-10, 284]); lg(1, P.legR ?? [14, 284]); panel(-oc, -ic, 312, 0, CF, CF2, 1); panel(ic, oc, 312, 3, CF, CF2, 0);
  up(lean, () => {
    const S = s => [s * (SX - 5) + bd * 4, SY + 20], A = { l1: 84, l2: 74, w: [38, 32, 26], col: KK, colS: KKs, r: 20, slv: CF, slvS: CF2, cuff: CARA }, aL = () => armB(S(-1), P.armL ?? [-24, 130], -1, { ...A, ...(P.oL || {}) }), aR = () => armB(S(1), P.armR ?? [24, 130], 1, { ...A, ...(P.oR || {}) }), far = P.far ?? '', got = {}; if (far.includes('L')) got.L = aL(); if (far.includes('R')) got.R = aR();
    shape(noodle([bd * 5, SY + 16], [bd * 8, SY - 34], 0, 38, 36), { fill: KK, lw: 6, shade: () => flat(rect(-40, SY - 40, 80, 24), KKs) });
    const bx = bd * 9; shape(sp([[-SX - 8, SY + 26], [-SX + 4, SY + 2], [-18, SY - 7], [18, SY - 7], [SX - 4, SY + 2], [SX + 8, SY + 26], [SX - 2, SY + 74], [38 * k, SY + 122], [41 * k, SY + 146], [-41 * k, SY + 146], [-38 * k, SY + 122], [-SX + 2, SY + 74]], true, 6), { fill: CF, lw: 6.5, shade: () => { flat(sp([[-SX - 30, SY - 10], [-SX * .5, SY], [-SX * .42, SY + 100], [-30 * k, SY + 200], [-90, SY + 200]]), CF2); flat([[bx - 17, SY - 14], [bx + 17, SY - 14], [bx + 3, SY + 88], [bx - 3, SY + 88]], '#f3dcb4'); flat([[bx - 9, SY - 14], [bx + 9, SY - 14], [bx, SY + 34]], KK); } });
    for (const s of [-1, 1]) shape([[bx + s * 15, SY - 10], [bx + s * 34, SY + 6], [bx + s * 30, SY + 40], [bx + s * 21, SY + 44], [bx + s * 2, SY + 92]], { fill: CF3, lw: 5, shade: () => st([[bx + s * 28, SY + 8], [bx + s * 4, SY + 84]], CARA, 4) });
    shape(sp([[-39 * k, SY + 118], [0, SY + 124], [39 * k, SY + 118], [41 * k, SY + 136], [0, SY + 142], [-41 * k, SY + 136]], true, 5), { fill: CARA, lw: 5 }); st(quad([SX * .62, SY + 36], [SX * .5, SY + 70], [SX * .56, SY + 104], 8), CF3, 6);
    for (const [n, f] of [['L', aL], ['R', aR]]) if (!got[n]) got[n] = f(); for (const s of [-1, 1]) { const c = S(s); shape(sp([[c[0] - s * 23, c[1] - 1], [c[0] - s * 8, c[1] - 21], [c[0] + s * 16, c[1] - 14], [c[0] + s * 25, c[1] + 5], [c[0] + s * 4, c[1] + 2]], true, 5), { fill: CF3, lw: 5, shade: () => st(quad([c[0] - s * 14, c[1] - 4], [c[0], c[1] - 14], [c[0] + s * 18, c[1] - 2], 6), CARA, 4) }); }
    if (P.rib) for (const [n, s] of [['L', -1], ['R', 1]]) if (P.rib.includes(n)) trail(got[n].W[0], got[n].W[1], t, 240, P.ribD?.[s < 0 ? 0 : 1] ?? s, CF3, CARA, 34, s * 2);
    if (P.got) P.got(got); push(); translate(bd * 10, SY - 86); rotate(P.tilt || 0); scale(HS * 1.02); headK({ ...P, t, turn: P.turn ?? bd }); pop();
  }); pop();
}

// where a hand must go, from its shoulder, to be at a place on the screen: for two hands that hold each other. side −1 | 1
export const reach = (who, P, side, [wx, wy]) => { const s = P.s ?? 1, bd = P.body ?? 0, L = who === 'linh', sx = L ? 41 * (1 - .3 * Math.abs(bd)) : 56 * (1 - .26 * Math.abs(bd)) - 5, S = [side * sx + bd * 4, L ? -133 : -146]; let x = (wx - P.x) / s, y = (wy - P.y - (P.bob || 0)) / s; for (const a of [P.rot || 0, P.lean || 0]) { const c = Math.cos(-a), n = Math.sin(-a); [x, y] = [x * c - y * n, x * n + y * c]; } return [x - S[0], y - S[1]]; };
