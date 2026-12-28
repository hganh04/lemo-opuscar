// coc.js — the toad of episode 5, third design (28 December 2026). The owner found the traced one ugly ("tạo hình cóc xấu dữ"): this one keeps the clip's acting and gives him a face one likes to look at:
// a round body, big eyes that stay in the picture while he laughs, warm greens, cream belly, blushing cheeks, chubby arms with round finger tips, his red bow tie. Flat paint and ink like everybody else in the film.
import { clamp, lerp, seg, ss, eo, ei, eio, back, hash, vnoise, TAU } from '/core/lib.js';
import { track } from '/core/lib.js';
import * as Tn from './engine/toon.js'; import { solveArm } from './engine/chars.js'; import { ENV } from './ha.js';
const { INK, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, arc, rr, rect, noodle, quad, dot, st, flat, sp, group, alpha } = Tn, PI = Math.PI, no = { stroke: false, boil: 0 };
export const G = '#a2b84a', GS = '#7a9036', GL = '#c9dc7c', SPT = '#86993a', CR = '#fff1cb', CRS = '#f1d9a2', CHK = '#f4967c', MO = '#8a2744', MD = '#5a1531', TG = '#ff8f9f', TL = '#ffb9c1', RD = '#e23b2e', RS = '#ab241c', LID = '#8ea43e';
const mix = (a, b, k) => a.map((v, i) => Array.isArray(v) ? mix(v, b[i], k) : lerp(v, b[i], k));
const mirror = P => [...P, ...P.slice(1, -1).reverse().map(([x, y]) => [-x, y])];
// one silhouette out of several pieces: inked together, painted together
const one = (Q, col, lw, shade) => { for (const p of Q) shape(p, { fill: col, lw: lw * 2, boil: .4 }); for (const p of Q) fillOnly(p, col, { boil: .4, shade }); };
const SIT = mirror([[0, -190], [70, -190], [130, -172], [164, -128], [172, -72], [152, -18], [86, 8], [0, 12]]), UP = mirror([[0, -524], [92, -522], [162, -486], [180, -410], [170, -310], [186, -180], [142, -58], [0, -26]]);
const BEL = [mirror([[0, -84], [66, -78], [106, -46], [84, -4], [0, 14]]), mirror([[0, -352], [84, -326], [126, -190], [98, -66], [0, -30]])];
// four fingers with round tips; spread 0 … 1
const paw = (x, y, a, r, k = .5) => [-1.5, -.5, .5, 1.5].flatMap((d, i) => { const b = a + d * lerp(.24, .5, k), l = r * [1.45, 1.86, 1.84, 1.42][i], X = x + Math.cos(b) * l, Y = y + Math.sin(b) * l; return [noodle([x, y], [X, Y], 0, r * .7, r * .5), ell(X, Y, r * .37, r * .37, 16)]; });
const limb = (s, sh, h, { a, r = 27, l = 98, w0 = 60, w1 = 42, k, lw = 7, col = G } = {}) => {
  const { E, H } = solveArm(sh, h, l, l, s), an = a ?? Math.atan2(H[1] - E[1], H[0] - E[0]); one([noodle(sh, E, 0, w0, lerp(w0, w1, .5)), noodle(E, H, 0, lerp(w0, w1, .5), w1), ell(H[0], H[1], r * .86, r * .8, 20), ...paw(H[0], H[1], an, r, k)], col, lw);
  return { E, H };
};
// up 0 sits … 1 stands (about 560 tall). mood: grump | grin | laugh | talk. o: mouth. turn −1 … 1: where he faces. head: throws it to one side. armL, armR: hands from the shoulders; legL, legR: feet
export function coc(P) {
  const { t = 0, up = 0, o = 0, mood = 'grump', look = [0, 0], lid = .4, blink = false, turn = -.35, head = 0, armL, armR, angL, angR, legL = [-104, 0], legR = [104, 0], tear = 0, spL, spR, wide = 1, kL = 1, kR = 1 } = P, u = clamp(up), b = Math.sin(t * 3.2) * 3.5 * (1 - u), W = wide;
  const lift = y => y < lerp(-70, -330, u) ? 1 : 0, hd = head * lerp(30, 74, u), jx = y => { const k = ss(clamp((lerp(-60, -300, u) - y) / lerp(110, 150, u))); return hd * k; };
  const O = mix(SIT, UP, u).map(([x, y]) => [x * W + jx(y), y - (y < -60 ? b : 0)]), B = mix(BEL[0], BEL[1], u).map(([x, y]) => [x * W + turn * lerp(14, 26, u) + jx(y) * .6, y]);
  const S0 = [lerp(-136, -146, u) * W, lerp(-66, -292, u)], S1 = [-S0[0], S0[1]], hy = lerp(-172, -514, u) - b, ex = hd + turn * lerp(16, 20, u), E = lerp(1, 1.12, u), jolly = mood === 'laugh';
  // hind legs
  for (const s of [-1, 1]) { const F = s < 0 ? legL : legR;
    if (u < .3) { const k = 1 - u / .3; one([sp([[s * 60, -12], [s * 122 * W, lerp(-44, -92, k)], [s * 172 * W, lerp(-24, -66, k)], [s * 178 * W, -16], [s * 140, 9], [s * 78, 10]]), ...paw(s * 150 * W, 0, s > 0 ? .08 : PI - .08, 23, .3)], GS, 7); }
    else { const hp = [s * 82 * W, lerp(-50, -92, u)], { E: K, H } = solveArm(hp, F, 70, 66, s); one([noodle(hp, K, 0, 92, 70), noodle(K, H, 0, 70, 46), ell(H[0] + s * 8, H[1] - 2, 27, 21, 18), ...paw(H[0] + s * 8, H[1], s > 0 ? .16 : PI - .16, 29, .25)], GS, 7); } }
  const armOf = (s, h, a, k, sp_) => { const S = s < 0 ? S0 : S1, d = [s * lerp(8, 24, u), lerp(68, 156, u)], v = h ?? d, r = limb(s, S, [S[0] + v[0], S[1] + v[1]], { a: a ?? (u < .5 ? PI / 2 - s * .45 : undefined), l: lerp(46, 100, u) * k, r: lerp(23, 31, u), w0: lerp(48, 70, u), w1: lerp(40, 46, u), k: sp_ ?? .35 }); fillOnly(ell(S[0] - s * lerp(12, 22, u), S[1] + lerp(3, 6, u), lerp(21, s < 0 ? 29 : 36, u), lerp(27, s < 0 ? 40 : 50, u), 26), G, no); return r; };
  // body and head: one pear
  shape(sp(O), { fill: G, lw: 8, shade: () => {
    flat(sp(mix([[-190, 30], [-190, -230], [-96, -230], [-118, -120], [-120, -40], [-92, 30]], [[-230, 10], [-230, -580], [-104, -580], [-112, -400], [-132, -210], [-104, 10]], u).map(([x, y]) => [x * W + jx(y), y])), GS);
    if (u > .04) for (const S of [S0, S1]) fillOnly(ell(S[0], S[1] + 4, 40 * u + 26, 58 * u + 26, 26), S === S0 ? GS : G, no);
    shape(sp(B), { fill: CR, ...no, shade: () => flat(sp(mix([[-190, -100], [-70, -100], [-84, -40], [-60, 30], [-190, 30]], [[-230, -380], [-84, -380], [-104, -200], [-66, -10], [-230, -10]], u).map(([x, y]) => [x * W + turn * 20, y])), CRS) });
    // two soft folds on the belly
    for (const [a, w] of [[.42, .62], [.7, .56]]) { const y = lerp(B[0][1], B[4][1], a), x = lerp(100, 118, u) * w * W; st(quad([turn * 20 - x * .86, y - 5], [turn * 20, y + lerp(9, 16, u)], [turn * 20 + x, y - 5], 14), '#e8c98a', lerp(4, 6, u)); }
    // neat round spots, one patch of light
    for (const [a, r1, c, d, r2] of [[[104, -146], 13, 120, -452, 17], [[128, -112], 8, 134, -404, 11], [[-112, -142], 10, -118, -446, 13], [[136, -70], 10, 166, -210, 15], [[122, -34], 6, 158, -164, 9], [[-140, -76], 8, -162, -214, 13]]) { const x = lerp(a[0], c, u) * W, y = lerp(a[1], d, u); flat(ell(x + jx(y), y, lerp(r1, r2, u) * 1.15, lerp(r1, r2, u), 20), x > 0 ? SPT : '#657a2b'); }
    flat(sp(mix([[78, -178], [116, -160], [138, -128], [126, -124], [104, -148]], [[96, -506], [132, -470], [138, -424], [126, -424], [114, -466]], u).map(([x, y]) => [x * W + jx(y), y])), GL);
  } });
  // eyes: two domes on top of the head
  push(); translate(ex, hy); scale(E); const gap = lerp(68, 72, u);
  one([-1, 1].map(s => ell(s * gap, 0, s * turn < 0 ? 49 : 46, 46, 30)), G, 7.5, () => flat(ell(-gap - 34, 8, 26, 60, 20), GS)); fillOnly(sp([[-96, 14], [-60, 4], [0, 8], [60, 4], [100, 14], [92, 52], [0, 60], [-84, 52]], true, 6), G, no); fillOnly(sp([[-118, 16], [-86, 6], [-90, 34], [-108, 52]], true, 6), GS, no);
  flat(ell(gap + 20, -27, 13, 7, 14, 0), GL);
  for (const s of [-1, 1]) { const x = s * gap + turn * 5, r = 35;
    if (jolly) { stroke(arc(x, 13, 29, 30, PI * 1.07, PI * 1.93, 18), 11); st(arc(x, 24, 27, 9, PI * .16, PI * .84, 12), GS, 5); if (tear > 0) { const v = (t * 1.5 + (s > 0 ? .5 : 0)) % 1, X = x + s * (34 + v * 74), Y = 4 - Math.sin(v * PI) * 54 + v * 34; group(X, Y, s * (.5 + v), 1 - v * .4, 1 - v * .4, () => shape(sp([[0, -24], [13, 2], [0, 17], [-13, 2]]), { fill: '#8fe0ff', lw: 5, alpha: tear, shade: () => flat(ell(4, 6, 4, 6, 10), '#fff') })); } continue; }
    if (blink) { stroke(arc(x, -4, 30, 22, PI * .12, PI * .88, 16), 9); continue; }
    shape(ell(x, 0, r, r, 34), { fill: '#fffdf4', lw: 7, shade: () => { const lx = x + look[0] * 14, ly = look[1] * 13; dot(lx, ly, 15.5, INK); dot(lx + 5.5, ly - 6, 5, '#fff'); dot(lx - 5, ly + 6, 2.4, '#fff'); const L = mood === 'grump' ? lid : mood === 'talk' ? Math.min(lid, .24) : .04; if (L > .05) { const y = -r + L * 2 * r, k = mood === 'grump' ? s * -.26 : s * -.14; flat([[x - 60, -70], [x + 60, -70], [x + 60, y + k * -44], [x - 60, y + k * 44]], LID); stroke([[x - 44, y + k * 32], [x + 44, y - k * 32]], 7); } } }); }
  pop();
  // nostrils, cheeks
  const ny = hy + lerp(56, 62, u); for (const s of [-1, 1]) dot(ex + turn * 8 + s * 10, ny, 4, '#5d6f28');
  const my = lerp(-98 - b, -414, u), mx = ex + turn * 6, mw = lerp(172, 236, u) * W, big = o >= .08;
  for (const s of [-1, 1]) fillOnly(ell(mx + s * lerp(116, 148, u) * W, my + lerp(-14, -30, u), lerp(19, 20, u), lerp(12, 15, u), 22), CHK, { ...no, alpha: mood === 'grump' ? .55 : .95 });
  // mouth
  if (!big) { const c = mood === 'grump' ? -1 : 1, q_ = quad([mx - mw * .4, my - c * 12], [mx, my + c * 27], [mx + mw * .4, my - c * 12], 20); stroke(q_, 9); for (const s of [-1, 1]) stroke(c > 0 ? quad([mx + s * mw * .37, my - 23], [mx + s * mw * .43, my - 14], [mx + s * mw * .45, my - 4], 6) : [[mx + s * mw * .4, my + 12], [mx + s * mw * .44, my + 25]], 7); if (c < 0) st(quad([mx - 20, my + 22], [mx, my + 27], [mx + 20, my + 22], 8), GS, 5); }
  else { const h = lerp(84, 178, u) * clamp(o, 0, 1.25), w = mw * (.46 + .05 * o), y0 = my - h * lerp(.26, .42, u), M = sp([[mx - w, y0 + h * .1], [mx - w * .6, y0 + h * .02], [mx, y0 + h * .07], [mx + w * .6, y0 + h * .02], [mx + w, y0 + h * .1], [mx + w * .9, y0 + h * .55], [mx + w * .52, y0 + h * .94], [mx, y0 + h * 1.04], [mx - w * .52, y0 + h * .94], [mx - w * .9, y0 + h * .55]]);
    shape(M, { fill: MO, lw: 8.5, shade: () => { flat(ell(mx, y0 + h * .16, w * .86, h * .4, 34), MD); const ty = y0 + h * 1.04; flat(sp([[mx - w * .66, ty + 20], [mx - w * .56, ty - h * .26], [mx - w * .2, ty - h * .42], [mx, ty - h * .34], [mx + w * .2, ty - h * .42], [mx + w * .56, ty - h * .26], [mx + w * .66, ty + 20]]), TG); flat(ell(mx - w * .22, ty - h * .26, w * .16, h * .06, 16), TL); st([[mx, ty - h * .3], [mx, ty - h * .06]], '#d9637a', 5); } });
    st(quad([mx - w * .42, y0 + h * 1.12 + 6], [mx, y0 + h * 1.2 + 9], [mx + w * .42, y0 + h * 1.12 + 6], 14), GS, 6); for (const s of [-1, 1]) stroke(quad([mx + s * w * .96, y0 + h * .02 - 4], [mx + s * (w + 10), y0 + h * .08], [mx + s * (w + 8), y0 + h * .2], 6), 7); }
  // bow tie
  group(turn * lerp(10, 16, u) + jx(lerp(-40, -290, u)), lerp(-34, -284, u), 0, lerp(.82, 1.3, u), lerp(.82, 1.3, u), () => { for (const s of [-1, 1]) shape(sp([[s * 4, 0], [s * 20, -13], [s * 45, -23], [s * 52, 0], [s * 45, 23], [s * 20, 13]]), { fill: RD, lw: 6, shade: () => { flat(rect(s > 0 ? 0 : -60, 6, 60, 30), RS); st([[s * 14, -2], [s * 32, -6]], RS, 4); } }); shape(rr(-12, -13, 24, 26, 9), { fill: RD, lw: 6, shade: () => flat(rect(-14, 3, 28, 14), RS) }); });
  armOf(-1, armL, angL, kL, spL); armOf(1, armR, angR, kR, spR);
}

// ———————————————— the ones he took with him: a tiger, a bear, bees; they rise out of the clouds as he names them ————————————————
const face3 = (col, s2, ear, f) => { for (const s of [-1, 1]) { shape(ell(s * 118, -118, ear, ear, 26), { fill: col, lw: 9, shade: () => flat(ell(s * 118, -108, ear * .55, ear * .55, 18), s2) }); } shape(sp([[0, -168], [104, -146], [172, -58], [168, 48], [104, 132], [0, 158], [-104, 132], [-168, 48], [-172, -58], [-104, -146]]), { fill: col, lw: 10, shade: f }); };
const glare = (y = -30) => { for (const s of [-1, 1]) { shape(sp([[s * 26, y + 4], [s * 58, y - 22], [s * 96, y - 24], [s * 90, y + 16], [s * 52, y + 24]]), { fill: '#fff6c9', lw: 7 }); dot(s * 58, y + 2, 9); fillOnly(noodle([s * 18, y - 14], [s * 108, y - 52], s * -6, 20, 14), INK, no); } };
const fangs = (y, w) => { shape(sp([[-w, y], [-w * .4, y - 12], [0, y - 4], [w * .4, y - 12], [w, y], [w * .7, y + 58], [0, y + 72], [-w * .7, y + 58]]), { fill: '#7c1712', lw: 8, shade: () => flat(ell(0, y + 74, w * .5, 28), TG) }); for (const s of [-1, 1]) { shape([[s * w * .74, y - 4], [s * w * .4, y - 6], [s * w * .56, y + 34]], { fill: '#fff', lw: 5 }); shape([[s * w * .56, y + 60], [s * w * .3, y + 66], [s * w * .42, y + 34]], { fill: '#fff', lw: 5 }); } };
export const ALLY = {
  tiger: () => { face3('#f08a2e', '#ffd9b8', 46, () => { flat(ell(0, 96, 108, 84, 30), '#fff3dc'); flat(ell(-150, 60, 60, 120), '#c9661a'); for (const s of [-1, 1]) for (const [a, b, c, d] of [[176, -40, 118, -22], [182, 14, 124, 18], [172, 66, 122, 56]]) st([[s * a, b], [s * c, d]], INK, 17); st([[0, -176], [0, -108]], INK, 17); for (const s of [-1, 1]) st([[s * 42, -168], [s * 32, -112]], INK, 14); }); glare(); shape(sp([[-24, 22], [24, 22], [0, 46]]), { fill: '#e0607a', lw: 6 }); fangs(64, 78); },
  bear: () => { face3('#8a5a3a', '#c99a72', 54, () => flat(ell(-150, 50, 70, 140), '#6b4228')); shape(ell(0, 62, 92, 74, 34), { fill: '#d9b08a', lw: 7 }); glare(-36); shape(ell(0, 22, 32, 22, 22), { fill: INK, lw: 5 }); fangs(62, 62); },
  bee: t => { for (const s of [-1, 1]) for (const k of [0, 1]) { const f = Math.sin(t * 70 + k) * .3; shape(ell(s * (46 + k * 6), -58 - k * 6 + f * 24, 34 - k * 8, 46 - k * 10, 20), { fill: '#e6f4ff', lw: 5, alpha: .85 }); } shape(ell(0, 0, 66, 54, 28), { fill: '#ffc93f', lw: 8, shade: () => { for (const x of [-2, 34]) flat(rect(x, -70, 17, 140), INK); } }); shape([[62, -10], [96, 2], [62, 14]], { fill: INK, lw: 5 }); shape(ell(-34, -10, 14, 16, 16), { fill: '#fff', lw: 5 }); dot(-38, -8, 6); st([[-56, -34], [-20, -26]], INK, 9); st(arc(-40, 14, 14, 9, .2, 2.6, 10), INK, 5); },
};

// ———————————————— the laugh of the clip, acted by him ————————————————
// how loud he laughs, u seconds after the gasp (ha.js, taken from the sound)
export const ha = u => { const x = u * 24, i = Math.floor(x); return u < 0 || i >= ENV.length - 1 ? 0 : lerp(ENV[i], ENV[i + 1], x - i); };
// c: seconds in the clip. Where he is, how big, how far up, how he leans, read off the clip drawing by drawing: he sits and stares, grins, opens his mouth, rears up into the lens with one arm out to the side,
// leans back with a hand on his chest and the other in the air, and slides out of the bottom of the picture. [x, y, size, up, lean, head, left hand x, y, right hand x, y]
const ACT = [[0, 610, 1345, 1.52, 0, 0, 0, -8, 68, 8, 68], [1.12, 610, 1345, 1.52, 0, 0, 0, -8, 68, 8, 68], [1.24, 610, 1352, 1.55, 0, 0, 0, -10, 66, 10, 66], [1.37, 606, 1350, 1.58, .06, -.02, 0, -30, 66, 14, 72], [1.5, 584, 1372, 1.68, .36, -.06, 0, -92, 58, 28, 96], [1.63, 556, 1418, 1.82, .72, -.07, 0, -146, 34, 40, 134], [1.8, 528, 1494, 1.98, .97, -.06, 0, -184, 2, 34, 158], [2.03, 508, 1568, 2.1, 1, -.04, 0, -188, -14, 18, 166], [2.3, 498, 1628, 2.18, 1, 0, .05, -184, -34, -34, 156], [2.5, 490, 1702, 2.22, 1, .08, .16, -150, -112, -104, 104], [2.67, 478, 1788, 2.24, 1, .16, .28, -104, -160, -132, 62], [2.87, 452, 1908, 2.25, 1, .26, .4, -86, -172, -136, 62], [3.1, 414, 2130, 2.25, 1, .37, .46, -72, -180, -138, 70], [3.33, 392, 2420, 2.25, 1, .44, .48, -62, -184, -138, 74], [3.53, 380, 2700, 2.25, 1, .5, .48, -52, -186, -138, 74], [3.75, 374, 2990, 2.25, 1, .54, .48, -44, -188, -138, 74], [4.05, 370, 3420, 2.25, 1, .56, .48, -40, -188, -138, 74]];
const actAt = track(ACT.map(([k, ...v]) => [k, v]));
export function laughing(c, t, BURST, { k = 1, from = [0, 0], to = [0, 0] } = {}) {   // k, from, to: the same act smaller and somewhere else (the last picture)
  const [x, y, s, up, rot, head, ax, ay, bx, by] = actAt(clamp(c, 0, 4.05)), h = ha(c - BURST), u = clamp(up), v = c - BURST, X = to[0] + (x - from[0]) * k, Y = to[1] + (y - from[1]) * k, sq = 1 - .09 * Math.sin(PI * seg(c, 1.2, 1.42)) + .05 * Math.sin(PI * seg(c, 1.45, 1.75));
  const mood = c < 1.02 ? 'grump' : c < 1.27 ? 'grin' : 'laugh', o = c < 1.13 ? 0 : c < 1.27 ? lerp(.12, .42, seg(c, 1.13, 1.27)) : clamp(lerp(.62, .86, u) + .34 * h, 0, 1.2);
  group(X + Math.sin(t * 47) * 4 * h * u * k, Y - 22 * h * u * k, rot + .018 * Math.sin(v * 13) * u, s * k * (2 - sq) * (1 - .012 * h), s * k * sq * (1 + .03 * h), () => coc({ t, up, mood, o, head, look: [-.1, .15], lid: .44, blink: c > .5 && c < .6, turn: -.35, armL: [ax, ay - 8 * h * u], armR: [bx, by + 6 * h * u], angL: u < .3 ? PI / 2 + .45 : undefined, angR: u < .3 ? PI / 2 - .45 : undefined, spL: lerp(.35, .8, u), spR: lerp(.35, 1, seg(c, 2.3, 2.6)), tear: seg(c, 1.5, 1.8), legL: [-104 - 10 * h * u, 0], legR: [104 + 10 * h * u, 0] }));
}
// his shadow on the boards
export const shade = c => { const [x, y, s, up] = actAt(clamp(c, 0, 4.05)); fillOnly(ell(x + 6, Math.min(y, 1960) + lerp(8, 4, up), lerp(182, 176, up) * s, lerp(26, 30, up) * s, 44), 'rgba(34,24,48,.42)', no); };
