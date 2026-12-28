// meme.js — the laughing toad of episode 5, asked for by the owner (28 December 2026).
// Linh boasts at the gate that the toad of the folk tale won his case against the Sky. The toad himself stands beside her, looks at her for a second and a bit, and laughs in her face.
// The timing follows a well-known reaction clip (sits and stares, grins, rears up at the lens, throws its head back, slides out of the picture); toad, planks, leaves and the laugh are ours. Used by D.meme, D.flat, D.allies, D.brave, D.meme2 and D.end in main.js
import { clamp, lerp, seg, ss, eo, ei, eio, back, hash, vnoise, TAU } from '/core/lib.js';
import * as Tn from './engine/toon.js'; import * as F from './engine/film.js'; import * as Z from './engine/sets5.js'; import * as K from './engine/core.js';
import { eye, solveArm } from './engine/chars.js'; import { mixP, EASE } from './engine/act.js'; import { HA, ENV } from './ha.js'; export { HA };
const { W, H, INK, push, pop, translate, rotate, scale, reset, shape, fillOnly, stroke, ell, arc, rr, rect, noodle, quad, dot, text, st, flat, sp, group, alpha } = Tn, { q, popS, BG } = K, PI = Math.PI, no = { stroke: false, boil: 0 };
const SK = '#8f8a3d', SS = '#6b6828', SL = '#a8a24c', BE = '#efe8b4', BS = '#d3c98a', MI = '#6a2f63', MD = '#4a1f47', TG = '#f08aa0', RD = '#d5382c', RS = '#a3241d';

// one silhouette out of several pieces: inked together, then painted together, so no line crosses where they meet
const one = (Q, col, lw = 7, shade) => { for (const p of Q) shape(p, { fill: col, lw: lw * 2, boil: .4 }); for (const p of Q) fillOnly(p, col, { boil: .4, shade }); };
const toes = (x, y, a, r) => [-.62, -.2, .22, .66].map((d, i) => { const l = r * [1.25, 1.55, 1.5, 1.15][i]; return [noodle([x, y], [x + Math.cos(a + d) * l, y + Math.sin(a + d) * l], 0, r * .62, r * .42), ell(x + Math.cos(a + d) * l, y + Math.sin(a + d) * l, r * .3, r * .3, 14)]; }).flat();
const arm = (s, sh, h, { a, r = 24, l = 96, w = 46 } = {}) => { const { E, H: P } = solveArm(sh, h, l, l, s), an = a ?? Math.atan2(P[1] - E[1], P[0] - E[0]); one([noodle(sh, E, 0, w, w * .84), noodle(E, P, 0, w * .84, w * .66), ...toes(P[0], P[1], an, r)], SK, 6.5); fillOnly(ell(sh[0] - s * w * .34, sh[1] + w * .04, w * .56, w * .74, 24), SK, no); return P; };   // the last piece takes the line away where the arm grows out of the body
const mixA = (a, b, k) => a.map((v, i) => Array.isArray(v) ? mixA(v, b[i], k) : lerp(v, b[i], k));
const SIT = [[0, -176], [52, -172], [100, -148], [130, -108], [146, -62], [136, -16], [78, 8], [0, 12], [-78, 8], [-136, -16], [-146, -62], [-130, -108], [-100, -148], [-52, -172]];
const UP = [[0, -528], [82, -512], [130, -452], [124, -372], [146, -262], [160, -146], [112, -50], [0, -28], [-112, -50], [-160, -146], [-146, -262], [-124, -372], [-130, -452], [-82, -512]];
const BEL0 = [[0, -72], [64, -62], [100, -28], [70, 6], [0, 12], [-70, 6], [-100, -28], [-64, -62]], BEL1 = [[-14, -350], [66, -318], [96, -180], [72, -66], [-10, -36], [-104, -70], [-134, -190], [-96, -318]];

// the toad, seen from the front. Origin: the ground between its feet. up 0 sits … 1 stands on its hind legs (about 540 tall)
// mood: 'grump' | 'grin' | 'laugh' | 'talk'; o: mouth; armL / armR: hands, measured from the shoulders; legL / legR: feet
export function coc(P) {
  const { t = 0, up = 0, o = 0, mood = 'grump', look = [0, 0], brow = 0, lid = .42, blink = false, head = 0, armL, armR, angL, angR, legL = [-96, 0], legR = [96, 0], tear = 0, backArm = false } = P, u = clamp(up), b = Math.sin(t * 3.2) * 3 * (1 - u), body = mixA(SIT, UP, u), bel = mixA(BEL0, BEL1, u);
  const S0 = [lerp(-104, -122, u), lerp(-70, -306, u)], S1 = [-S0[0], S0[1]], hy = lerp(-168 - b, -512, u);
  // hind legs: folded lumps at the sides, or two real legs with a knee
  for (const s of [-1, 1]) { const F_ = s < 0 ? legL : legR;
    if (u < .35) { const k = 1 - u / .35; one([sp([[s * 58, -10], [s * 116, lerp(-40, -84, k)], [s * 158, lerp(-20, -58, k)], [s * 164, -14], [s * 128, 8], [s * 74, 10]]), ...toes(s * 140, 2, s > 0 ? .1 : PI - .1, 20)], SK, 6.5); }
    else { const hp = [s * 70, lerp(-40, -96, u)], { E, H: Q } = solveArm(hp, F_, 74, 74, s); one([noodle(hp, E, 0, 74, 56), noodle(E, Q, 0, 56, 36), ...toes(Q[0], Q[1], s > 0 ? .22 : PI - .22, 25)], SK, 6.5); } }
  if (armL && backArm) arm(-1, S0, [S0[0] + armL[0], S0[1] + armL[1]], { a: angL });
  // body and head are one pear
  shape(sp(body.map(([x, y]) => [x + (y < lerp(-120, -340, u) ? head * lerp(40, 70, u) : 0), y - (y < -60 ? b : 0)])), { fill: SK, lw: 8, shade: () => {
    flat(sp(mixA([[-160, 20], [-160, -190], [-88, -190], [-104, -60], [-92, 20]], [[-190, 0], [-190, -560], [-92, -560], [-104, -330], [-120, -20]], u)), SS); flat(sp(bel), BE); flat(sp(bel.map(([x, y]) => [x - lerp(120, 150, u), y + 6])), BS);
    if (u > .05) for (const S of [S0, S1]) flat(ell(S[0], S[1], 50 * u + 20, 70 * u + 20, 26), SK); flat(sp(mixA([[60, -176], [110, -150], [128, -110], [96, -120]], [[112, -330], [152, -240], [160, -130], [120, -190]], u)), SL);
    for (const [a, r, c, d] of [[-98, 8, -118, -352], [96, 7, 116, -336], [118, 6, 130, -262], [-116, 6, -130, -300], [84, 6, 138, -160], [-84, 6, -126, -330]]) dot(lerp(a, c, u), lerp(-108 + r * 3, d, u), r, SS); } });
  // eyes on two lumps
  const hx = head * lerp(40, 70, u), lump = lerp(1, 1.16, u); push(); translate(hx, hy); scale(lump);
  one([-1, 1].map(s => ell(s * 58, 2, 40, 37, 26)), SK, 7); fillOnly(ell(0, 34, 104, 36, 30), SK, no); for (const s of [-1, 1]) dot(s * 12, 27, 5, SS);
  const jolly = mood === 'laugh';
  for (const s of [-1, 1]) { eye(s * 58, 0, 28, 27, { look, pupil: 7, skin: SK, lid: mood === 'grump' ? lid : .06, closed: blink, happy: jolly, lw: jolly ? 9 : 6 }); if (tear > 0 && jolly) { const v = (t * 1.7 + (s > 0 ? .5 : 0)) % 1; shape(sp([[s * (92 + v * 70), -6 - Math.sin(v * PI) * 46], [s * (104 + v * 70), 12 - Math.sin(v * PI) * 46], [s * (90 + v * 70), 22 - Math.sin(v * PI) * 46], [s * (80 + v * 70), 10 - Math.sin(v * PI) * 46]]), { fill: '#8fe0ff', lw: 4.5, alpha: tear }); } }
  if (!jolly && (mood === 'grump' || brow)) for (const s of [-1, 1]) one([noodle([s * 22, lerp(-20, -6, clamp(-brow))], [s * 92, lerp(-24, -34, clamp(-brow))], s * -5, 17, 13)], SS, 5);
  pop();
  // mouth: a line, a grin, a cave
  const my = lerp(-112 - b, -424, u), mw = lerp(150, 210, u);
  if (o < .08) { const c = mood === 'grump' ? -1 : 1; stroke(quad([hx - mw * .42, my - c * 10], [hx, my + c * lerp(26, 34, u)], [hx + mw * .42, my - c * 10], 18), 8); if (c < 0) for (const s of [-1, 1]) stroke([[hx + s * mw * .42, my + 10], [hx + s * mw * .47, my + 24]], 6); }
  else { const h = lerp(74, 168, u) * clamp(o, 0, 1.25), w = mw * (.52 + .04 * o), y0 = my - h * lerp(.2, .42, u); shape(sp([[hx - w, y0 + h * .16], [hx - w * .62, y0 - h * .02], [hx, y0 + h * .04], [hx + w * .62, y0 - h * .02], [hx + w, y0 + h * .16], [hx + w * .86, y0 + h * .62], [hx + w * .46, y0 + h * .96], [hx, y0 + h * 1.04], [hx - w * .46, y0 + h * .96], [hx - w * .86, y0 + h * .62]]), { fill: MI, lw: 8, shade: () => { flat(ell(hx, y0 + h * .2, w * .74, h * .36, 30), MD); flat(ell(hx + 6, y0 + h * 1.0, w * .6, h * .36, 30), TG); st([[hx + 6, y0 + h * .74], [hx + 6, y0 + h * .96]], '#c9607c', 5); } }); st(sp([[hx - w * .8, y0 + h * .74], [hx - w * .44, y0 + h * 1.07], [hx, y0 + h * 1.15], [hx + w * .44, y0 + h * 1.07], [hx + w * .8, y0 + h * .74]], false), SS, 5); }
  // the bow tie he wears in every scene
  const by = lerp(-54, -304, u), bk = lerp(.86, 1.25, u); group(lerp(0, -8, u), by, 0, bk, bk, () => { for (const s of [-1, 1]) shape(sp([[s * 5, 0], [s * 42, -20], [s * 47, 0], [s * 42, 20]]), { fill: RD, lw: 5.5, shade: () => flat(rect(s > 0 ? 4 : -50, 4, 46, 30), RS) }); shape(ell(0, 0, 11, 12, 14), { fill: RS, lw: 5.5 }); });
  // front legs
  const dn = s => [s * lerp(10, 26, u), lerp(74, 150, u)];
  if (!backArm) { const h = armL ?? dn(-1); arm(-1, S0, [S0[0] + h[0], S0[1] + h[1]], { a: angL ?? (u < .5 ? PI / 2 + .5 : undefined), l: lerp(48, 96, u), r: lerp(21, 25, u), w: lerp(42, 48, u) }); }
  { const h = armR ?? dn(1); arm(1, S1, [S1[0] + h[0], S1[1] + h[1]], { a: angR ?? (u < .5 ? PI / 2 - .5 : undefined), l: lerp(48, 96, u), r: lerp(21, 25, u), w: lerp(42, 48, u) }); }
}

// ———————————————— the doorstep of Heaven: old planks, dry leaves, a little cloud ————————————————
const PL = { a: '#8a83a6', b: '#7a7398', c: '#968fb0', line: '#544c74', gap: '#2f2850' }, LV = ['#f0a878', '#e58a4e', '#f3c08e', '#d9713f'];
const LEAF = [[0, -70], [12, -34], [44, -52], [36, -18], [72, -8], [38, 14], [46, 44], [12, 30], [4, 62], [-8, 30], [-44, 46], [-34, 14], [-70, -4], [-36, -18], [-46, -50], [-12, -34]];
export const leaf = (x, y, a, k, c, fold = 0) => group(x, y, a, k, k * (1 - fold * .5), () => { shape(sp(LEAF, true, 3), { fill: LV[c % 4], lw: 6 / Math.max(.6, k), shade: () => flat(sp([[0, -80], [80, -60], [80, 70], [4, 70]]), LV[(c + 1) % 4]) }); st(sp([[2, 58], [0, 0], [0, -50]], false), '#a8532a', 4); st([[0, 6], [-34, -16]], '#a8532a', 3); st([[0, 6], [34, -14]], '#a8532a', 3); });
const LEAVES = (() => { const L = []; const add = (x, y, i) => L.push({ x, y, a: hash(i * 3.7) * TAU, k: 1.1 + hash(i * 1.9) * .75, c: i, f: hash(i * 5.1) }); let i = 1;
  for (const [x, y] of [[905, 120], [1010, 250], [890, 330], [1040, 430], [960, 520], [1050, 640], [700, 60], [560, -10], [60, 90], [180, 30], [30, 260], [610, 1500], [770, 1590], [540, 1680], [900, 1480], [980, 1660], [700, 1800], [860, 1830], [240, 1830], [80, 1700], [1040, 1180]]) add(x, y, i++); return L; })();
export function deck(t, { hop = 0, z = 1, dx = 0, dy = 0, rot = 0, front = false } = {}) {   // hop: how high the leaves are thrown just now. front: only the leaves that lie before the toad
  const at = f => { reset(); translate(540 + dx, 960 + dy); rotate(rot); scale(z); translate(-540, -960); f(); };
  if (!front) at(() => { fillOnly(rect(-900, -900, 2900, 3700), PL.gap, no); translate(540, 960); rotate(.3); for (let i = -5; i <= 5; i++) { const y = i * 312 + 40, c = [PL.a, PL.b, PL.c][(i + 6) % 3]; shape(rect(-1700, y, 3400, 292), { fill: c, lw: 9, boil: .3, shade: () => { flat(rect(-1700, y + 246, 3400, 60), 'rgba(60,48,100,.28)'); for (let k = 0; k < 9; k++) { const yy = y + 22 + k * 30 + hash(i * 9 + k) * 12, x0 = -1500 + hash(i * 5 + k * 3) * 900, l = 700 + hash(i + k * 7) * 1300; st(sp([[x0, yy], [x0 + l * .3, yy + (hash(k + i) - .5) * 26], [x0 + l * .7, yy + (hash(k * 3 + i) - .5) * 26], [x0 + l, yy]], false), PL.line, 3.4, { alpha: .55 }); } if (i % 2) { const kx = (hash(i * 7) - .5) * 1300; for (const r of [54, 34, 14]) st(ell(kx, y + 140, r * 1.7, r, 30).concat([[kx + r * 1.7, y + 140]]), PL.line, 4); } } }); for (const x of [-1100, -380, 420, 1150]) for (const v of [50, 240]) { dot(x + i * 60, y + v, 9, PL.gap); } } });
  at(() => LEAVES.forEach((l, i) => { if ((l.y > 1400) !== front) return; const h = hop * (60 + 90 * hash(i * 2.3)); leaf(l.x, l.y - h, l.a + hop * (hash(i) - .5) * 1.6 + Math.sin(t * 1.3 + i) * .03, l.k, l.c, l.f * .6); }));
}
export const wisps = (t, k = 1) => { for (const [x, y, w, sd] of [[60, 1900, 900, 51], [1040, 40, 760, 52]]) F.sheet(() => { reset(); translate(x + Math.sin(t * .8 + sd) * 18, y); Z.cloud(w, w * .34, sd); }, { blur: 9, alpha: k }); };

// ———————————————— the laugh, beat by beat ————————————————
// HA, ENV (ha.js): when each "ha" falls and how loud the laugh is, seconds after the burst, taken from the sound itself
export const ha = (u, k = 'a') => { const x = u * 24, i = Math.floor(x), E = ENV[k]; return u < 0 || i >= E.length - 1 ? 0 : lerp(E[i], E[i + 1], x - i); };
const run = (u, L) => { let P = L[0][1]; for (let i = 1; i < L.length; i++) { const [t0, N, d = .3, e = 'snap'] = L[i]; if (u < t0) break; P = mixP(P, { ...P, ...N }, EASE[e]((u - t0) / d)); } return P; };
// first time: it stares, the corner of the mouth goes up, it stands in our face, holds its head, and slides out below. b: the burst
export function laugh1(t, u, b) {
  const v = u - b, h = v > 0 ? ha(v) : 0, P = run(u, [[0, { x: 530, y: 1130, s: 2.05, rot: 0, up: 0, o: 0, mood: 'grump', head: 0, lid: .44, look: [0, .1], brow: -.8, armL: [-6, 74], armR: [6, 74], tear: 0 }],
    [b - .3, { mood: 'grin', brow: 0, lid: .06, y: 1138 }, .22, 'out'], [b, { mood: 'laugh', o: .7, y: 1150 }, .14, 'out'],
    [b + .13, { up: 1, s: 2.62, x: 520, y: 1815, rot: -.05, o: 1, tear: 1, armL: [-34, 118], armR: [30, 158] }, .46],
    [b + 1.15, { rot: .03, head: -.5, armL: [-40, 104], armR: [-58, 150], angR: PI * .86 }, .42], [b + 1.85, { rot: .1, head: .35, x: 440, armL: [-16, -132], angL: -.95, armR: [40, 150], angR: 1.2 }, .46], [b + 2.42, { y: 3000, x: 600, rot: .3 }, .75, 'in']]);
  const { x, y, s, rot, ...Q } = P; reset(); if (v < .3) { alpha(.32 * (1 - clamp(v / .3)), () => fillOnly(ell(x, y + 6, 175 * s, 34 * s, 40), '#1b1238', no)); } else alpha(.3, () => fillOnly(ell(x + 10, Math.min(y, 1900) + 4, 160 * s, 36 * s, 40), '#1b1238', no));
  group(x + (v > 0 ? Math.sin(v * 61) * 5 * h : 0), y - 40 * h * Q.up, rot + .02 * Math.sin(v * 15) * Q.up, s * (1 - .02 * h), s * (1 + .035 * h), () => coc({ t, ...Q, o: Q.o < .08 ? 0 : Q.o * (.72 + .4 * h), blink: v < -.3 && u > .5 && u < .6 }));
}
// second time: hardly a pause, then flat on its back, legs in the air, a fist on the planks
export function laugh2(t, u, b) {
  const v = u - b, h = v > 0 ? ha(v, 'b') : 0, w = Math.sin(v * 17), P = run(u, [[0, { x: 530, y: 1130, s: 2.05, rot: 0, up: 0, o: 0, mood: 'grump', lid: .3, look: [0, .1], brow: -.8, armL: [-6, 74], armR: [6, 74], tear: 0, legL: [-96, 0], legR: [96, 0] }], [b - .12, { mood: 'grin', brow: 0, lid: .06 }, .1, 'out'],
    [b, { mood: 'laugh', o: 1, up: .6, y: 1090, rot: -.2 }, .16, 'out'], [b + .14, { up: 1, x: 985, y: 1290, s: 1.62, rot: -1.4, tear: 1, armL: [-96, 40], armR: [60, 100] }, .4]]), { x, y, s, rot, ...Q } = P, on = clamp((v - .3) / .15);
  if (on > 0) { Q.legL = [-96 - 26 * on + 24 * w * on, -20 * on - 26 * on * (w > 0 ? w : 0)]; Q.legR = [96 + 10 * on - 30 * w * on, -10 * on + 26 * on * w]; Q.armL = [-84 - 26 * on * h, lerp(40, 96, h) * on + 40 * (1 - on)]; Q.armR = [lerp(60, -48, on), lerp(100, 136, on)]; Q.angR = lerp(1, 2.7, on); }
  reset(); alpha(.3, () => fillOnly(on > 0 ? ell(560, 1492, 520, 70, 50) : ell(x, y + 6, 175 * s, 34 * s, 40), '#1b1238', no));
  group(x, y - 26 * h * on, rot + .03 * w * on, s, s * (1 + .03 * h), () => coc({ t, ...Q, o: Q.o < .08 ? 0 : Q.o * (.74 + .38 * h) }));
}
// "HA" in fat letters, thrown out on every beat
export function haha(u, k, at, o = {}) { HA[k].forEach((h, i) => { const v = u - h; if (v < 0 || v > .62 || (o.to && h > o.to)) return; const s = i % 2 ? 1 : -1, [x, y] = at(i), z = (o.size ?? 150) * (.82 + .4 * hash(i * 3.3)), a = back(clamp(v / .13), 2); reset(); alpha(1 - clamp((v - .4) / .22), () => group(x + s * v * 90, y - v * 210, s * (.12 + .2 * hash(i)), a, a, () => text('HA', 0, 0, { font: BG(z), fill: i % 3 ? '#ffd23f' : '#ff7a4e', outlineW: 26 }))); }); }

// ———————————————— the ones he took with him: a tiger, a bear, bees; they rise out of the clouds as he names them ————————————————
const face3 = (col, s2, ear, f) => { for (const s of [-1, 1]) { shape(ell(s * 118, -118, ear, ear, 26), { fill: col, lw: 9, shade: () => flat(ell(s * 118, -108, ear * .55, ear * .55, 18), s2) }); } shape(sp([[0, -168], [104, -146], [172, -58], [168, 48], [104, 132], [0, 158], [-104, 132], [-168, 48], [-172, -58], [-104, -146]]), { fill: col, lw: 10, shade: f }); };
const glare = (y = -30) => { for (const s of [-1, 1]) { shape(sp([[s * 26, y + 4], [s * 58, y - 22], [s * 96, y - 24], [s * 90, y + 16], [s * 52, y + 24]]), { fill: '#fff6c9', lw: 7 }); dot(s * 58, y + 2, 9); one([noodle([s * 18, y - 14], [s * 108, y - 52], s * -6, 20, 14)], INK, 1); } };
const fangs = (y, w) => { shape(sp([[-w, y], [-w * .4, y - 12], [0, y - 4], [w * .4, y - 12], [w, y], [w * .7, y + 58], [0, y + 72], [-w * .7, y + 58]]), { fill: '#7c1712', lw: 8, shade: () => flat(ell(0, y + 74, w * .5, 28), TG) }); for (const s of [-1, 1]) { shape([[s * w * .74, y - 4], [s * w * .4, y - 6], [s * w * .56, y + 34]], { fill: '#fff', lw: 5 }); shape([[s * w * .56, y + 60], [s * w * .3, y + 66], [s * w * .42, y + 34]], { fill: '#fff', lw: 5 }); } };
export const ALLY = {
  tiger: () => { face3('#f08a2e', '#ffd9b8', 46, () => { flat(ell(0, 96, 108, 84, 30), '#fff3dc'); flat(ell(-150, 60, 60, 120), '#c9661a'); for (const s of [-1, 1]) for (const [a, b, c, d] of [[176, -40, 118, -22], [182, 14, 124, 18], [172, 66, 122, 56]]) st([[s * a, b], [s * c, d]], INK, 17); st([[0, -176], [0, -108]], INK, 17); for (const s of [-1, 1]) st([[s * 42, -168], [s * 32, -112]], INK, 14); }); glare(); shape(sp([[-24, 22], [24, 22], [0, 46]]), { fill: '#e0607a', lw: 6 }); fangs(64, 78); },
  bear: () => { face3('#8a5a3a', '#c99a72', 54, () => flat(ell(-150, 50, 70, 140), '#6b4228')); shape(ell(0, 62, 92, 74, 34), { fill: '#d9b08a', lw: 7 }); glare(-36); shape(ell(0, 22, 32, 22, 22), { fill: INK, lw: 5 }); fangs(62, 62); },
  bee: t => { for (const s of [-1, 1]) for (const k of [0, 1]) { const f = Math.sin(t * 70 + k) * .3; shape(ell(s * (46 + k * 6), -58 - k * 6 + f * 24, 34 - k * 8, 46 - k * 10, 20), { fill: '#e6f4ff', lw: 5, alpha: .85 }); } shape(ell(0, 0, 66, 54, 28), { fill: '#ffc93f', lw: 8, shade: () => { for (const x of [-2, 34]) flat(rect(x, -70, 17, 140), INK); } }); shape([[62, -10], [96, 2], [62, 14]], { fill: INK, lw: 5 }); shape(ell(-34, -10, 14, 16, 16), { fill: '#fff', lw: 5 }); dot(-38, -8, 6); st([[-56, -34], [-20, -26]], INK, 9); st(arc(-40, 14, 14, 9, .2, 2.6, 10), INK, 5); },
};
// from behind, in front of the lens: a back full of warts and two lumps
export const cocBack = t => { const b = Math.sin(t * 3.2) * 3; for (const s of [-1, 1]) shape(sp([[s * 58, -10], [s * 116, -84], [s * 158, -58], [s * 164, -14], [s * 128, 8], [s * 74, 10]]), { fill: SK, lw: 7 }); one([-1, 1].map(s => ell(s * 58, -168 - b, 40, 37, 24)), SK, 7); shape(sp(SIT.map(([x, y]) => [x, y - (y < -60 ? b : 0)])), { fill: SK, lw: 8, shade: () => { flat(sp([[-170, 20], [-170, -190], [-70, -190], [-96, -60], [-80, 20]]), SS); for (const [x, y, r] of [[-40, -120, 9], [30, -132, 8], [70, -90, 10], [6, -84, 8], [-64, -70, 8], [44, -44, 9], [96, -46, 7]]) dot(x, y, r, SS); } }); };

// the last picture: the duck hops in with its sign, he reads it, and there he goes again. b: the burst
export function laugh3(t, u, b, [x0, y0, k]) {
  const v = u - b, h = v > 0 ? ha(v, 'b') : 0; if (u < 0) return; const P = run(u, [[0, { y: y0 + 420, up: 0, o: 0, mood: 'grump', lid: .4, look: [0, -.1], brow: -.8, rot: 0, tear: 0, head: 0, armL: [-6, 74], armR: [6, 74] }], [.01, { y: y0 }, .4], [b - .5, { look: [-.95, .1], head: -.3 }, .2, 'out'], [b - .16, { mood: 'grin', brow: 0, lid: .06 }, .14, 'out'], [b, { mood: 'laugh', o: 1, up: 1, tear: 1, rot: .06, armL: [-70, 92], armR: [-56, 150] }, .42]]), { y, rot, ...Q } = P;
  reset(); alpha(.3 * clamp((u - .15) / .2), () => fillOnly(ell(x0, y0 + 6, 170 * k, 30 * k, 36), '#1b1238', no)); group(x0, y - 30 * h * Q.up, rot + .03 * Math.sin(v * 15) * Q.up, k, k * (1 + .04 * h), () => coc({ t, ...Q, o: Q.o < .08 ? 0 : Q.o * (.72 + .4 * h) }));
}
