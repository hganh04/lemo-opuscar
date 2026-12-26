// uniform.js — what the students wear. Two shirts, and in every film somebody (Linh, nearly always) wears the first:
//   luat  the shirt of the Faculty of Law: white polo, one blue line round the collar and the sleeves, KHOA LUẬT on the wearer's left chest, the round emblem on the back
//   cam   the shirt of the university: white polo, orange sleeves with a green cuff, blue collar
// Who wears which: `ao` on the person ('luat' | 'cam'), else what the film says in wardrobe(), else DAY below. index.html?ao=luat | cam puts everybody into one shirt.
// A costume (tunic, sleeve, cuff) wins over both. Drawing: person() in chars.js asks shirtOf(P) for colours and calls placket, chest, back.
import * as T from './toon.js'; import { clamp, lerp, ss, hash, vnoise, TAU } from '/core/lib.js'; import LET from './print.js';
const NAVY = '#1d3676', LINE = '#2459ad', SEAM = '#8791ab', FOLD = '#bcc7e0';
export const SETS = {
  cam: { id: 'cam', shirt: '#fdfcf7', shirtS: '#d9dfea', sleeve: '#f47a20', cuff: '#0e9f4f', collar: '#2b3f9b', slv: ['#f47a20', '#cf5d10', '#0e9f4f'], icon: '#f47a20' },
  luat: { id: 'luat', shirt: '#ffffff', shirtS: '#d3dbec', sleeve: '#ffffff', sleeveS: '#d3dbec', cuff: '#ffffff', stripe: LINE, collar: '#ffffff', slv: ['#ffffff', '#d3dbec', '#ffffff'], icon: LINE, placket, chest, back },
};
// The second cut of the faculty's shirt, four proposals (26 December 2026): index.html?kieu=a | b | c | d shows one in the place of `luat`; without it nothing changes.
//   a  the real shirt, better sewn: white, blue line on collar and sleeves, print on the left chest    b  blue collar, placket and cuffs, print across the chest
//   c  blue sleeves, the twin of the university's orange ones, print across the chest                  d  the whole shirt blue, print white
const BLUE = '#2459ad', BLUES = '#1b4486', cut2 = { id: 'luat', shirt: '#ffffff', shirtS: '#d6deef', sleeve: '#ffffff', sleeveS: '#d6deef', cuff: '#ffffff', collar: '#ffffff', seam: '#8fa0c4', ink: NAVY, icon: LINE, button: LINE, placket: placket2, chest: chest2, back, neck, hem };
const LEFT = { x: -.4, w: .94, y: 74 }, WIDE = { x: -.62, w: 1.24, y: 73, mid: true };
export const KIEU = {
  a: { ...cut2, stripe: LINE, slv: ['#ffffff', '#d6deef', '#ffffff'], print: LEFT },
  b: { ...cut2, collar: BLUE, collarLine: '#ffffff', cuff: BLUE, cuffW: 13, strap: BLUE, button: '#ffffff', slv: ['#ffffff', '#d6deef', BLUE], print: WIDE },
  c: { ...cut2, collar: BLUE, collarLine: '#ffffff', sleeve: BLUE, sleeveS: BLUES, cuff: '#ffffff', cuffW: 9, strap: '#ffffff', button: BLUE, seam: BLUES, slv: [BLUE, BLUES, '#ffffff'], print: WIDE },
  d: { ...cut2, shirt: '#2f66ba', shirtS: '#234f96', sleeve: '#2f66ba', sleeveS: '#234f96', cuff: '#ffffff', cuffW: 9, collar: '#ffffff', collarLine: LINE, strap: '#2f66ba', button: '#ffffff', seam: '#1b3f7c', ink: '#ffffff', slv: ['#2f66ba', '#234f96', '#ffffff'], print: WIDE },
};
// —— the wardrobe ——
// wardrobe({ linh: 'luat', khoa: 'cam', extra: .5, in: { rew: { linh: 'cam' } } }): one line per film. extra: how many of the class wear the faculty's shirt (0 … 1); `in`: another day, by shot or by world
const ASK = new URLSearchParams(location.search), FORCE = ASK.get('ao'), CUT = KIEU[ASK.get('kieu')], DAY = { linh: 'luat', khoa: 'luat', minh: 'cam', extra: .5 }; let WEAR = DAY, SHOT = null;
export const wardrobe = o => { WEAR = { ...DAY, ...o }; }, nowIn = s => { SHOT = s; };
export function shirtOf(P) {
  const k = P.who, day = SHOT && WEAR.in ? { ...WEAR.in[SHOT.world], ...WEAR.in[SHOT.id] } : {}; let w = P.ao ?? FORCE ?? day[k] ?? WEAR[k] ?? 'cam'; if (typeof w === 'number') w = hash((P.seed ?? 0) * 7.31 + 2.7) < w ? 'luat' : 'cam'; const u = SETS[w] ?? SETS.luat; return CUT && u.id === 'luat' ? { ...CUT, ...(P.cut2 ?? {}) } : u;
}
export const sleeveOf = who => { const u = shirtOf({ who }); return { fill: u.slv[0], shade: u.slv[1], cuff: u.slv[2], stripe: u.stripe }; };   // for a loose arm in a close-up

// —— printing on cloth ——
// Every point of a letter goes over the round of the chest (map), then through the wobble of the drawing. The wobble is a field, so the inside of an O moves with its outside
const wob = (x, y, a) => { const b = T.S.boil * 17.3; return [x + (vnoise(y / 13 + b) - .5) * a, y + (vnoise(x / 15 + b + 40) - .5) * a]; };
function ink(polys, map, { fill, line, lw = 0, open, cap = 99 } = {}) {   // cap: height of the letters on the screen; small letters wobble less, or nobody could read them
  const g = T.g, P = new Path2D(), a = Math.min(T.S.amp * 1.5, cap * .09); for (const c of polys) { let first = true; for (let i = 0; i < c.length; i += 2) { const p = T.tx(...map(c[i], c[i + 1])), q = wob(p[0], p[1], a); first ? P.moveTo(...q) : P.lineTo(...q); first = false; } open || P.closePath(); }
  g.setTransform(1, 0, 0, 1, 0, 0); g.lineJoin = g.lineCap = 'round'; if (fill) { g.fillStyle = fill; g.fill(P); } if (lw && line) { g.lineWidth = lw; g.strokeStyle = line; g.stroke(P); }
}
const flatten = pts => pts.flat(), arc_ = (cx, cy, r, a0, a1, n = 40, ry = r) => { const o = []; for (let i = 0; i <= n; i++) { const a = lerp(a0, a1, i / n); o.push(cx + Math.cos(a) * r, cy + Math.sin(a) * ry); } return o; };
// a line of letters, w wide with its middle at x, capitals `cap` high on the baseline y
const row = (L, x, y, w, cap) => { const kx = w / L.w, ky = cap / 700; return L.g.flatMap(([m, cs]) => cs.map(c => c.map((v, i) => i % 2 ? y + v * ky : x + (m - L.w / 2 + v) * kx))); };
// letters on a circle, from angle a0 to a1; dir 1 over the top, −1 along the bottom
const ring = (L, r, a0, a1, cap, dir) => { const span = Math.abs(a1 - a0) * (r + dir * cap * .5), k = Math.min(cap / 700, span / L.w), ky = cap / 700; return L.g.flatMap(([m, cs]) => { const a = lerp(a0, a1, m / L.w), c = Math.cos(a), s = Math.sin(a), t = a + dir * Math.PI / 2, C = Math.cos(t), Z = Math.sin(t); return cs.map(q => { const o = []; for (let i = 0; i < q.length; i += 2) { const u = q[i] * k, v = q[i + 1] * ky; o.push(c * r + u * C - v * Z, s * r + u * Z + v * C); } return o; }); }); };
const A3 = [arc_(0, 0, 99, 0, TAU, 60), arc_(0, 0, 74, 0, TAU, 50)], D2 = Math.PI / 180, bez = (p, u) => { const v = 1 - u, k = [v * v * v, 3 * v * v * u, 3 * v * u * u, u * u * u]; return [0, 1].map(d => p.reduce((s, q, i) => s + q[d] * k[i], 0)); };
const KHOA = row(LET.khoa, 50, 16.6, 100, 12.8), TRUONG = row(LET.truong, 50, 34, 100, 8.2), DN = row(LET.dn, 50, 46.6, 78, 8.2), star = (x, y, r) => { const o = []; for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, q = i % 2 ? r * .34 : r; o.push(x + Math.sin(a) * q, y - Math.cos(a) * q); } return o; };
// the wearer's left is on the right of the picture, also in a figure that is flipped. The print lies on the round of the chest: it narrows towards the ribs, slides round them when the body turns, and is pulled up by a raised arm
function chest(P, D, bx, v) {
  const q = T.mirrored() ? -1 : 1, R = (D.sh + 14) * lerp(1, .84, v.k), far = v.b * q, w = D.sh * .82, k = w / 100, y0 = -(D.leg + D.tor) + 62, th = Math.asin(clamp(q * bx / R, -.9, .9)) + 1.15 * ss(clamp((far - .4) / .8)); if (th > 1.5) return;
  const arm = (q > 0 ? P.armR : P.armL) || {}, up = ss(clamp((30 - (arm.h?.[1] ?? 140)) / 130)), t = P.t ?? 0, G = P.gait, br = Math.sin(t * 2.1) * .45 + (G ? Math.sin(2 * G.ph - .9) * 1.3 : 0), sway = G ? Math.sin(G.ph - .6) * .035 : 0;
  const map = (u, z) => { const s = u * k - D.sh * .14, a = clamp(s / R + th, -1.55, 1.55); return [q * R * Math.sin(a), y0 + br + z * k * (1 + .04 * up) + 17 * (Math.cos(a) - 1) - up * 6.5 * clamp(s / w) ** 1.6 + s * sway]; };
  // two soft folds: the cloth hangs from the armpit and gathers over the belt; a raised arm draws the upper one tight
  const fold = (pts, lw) => T.st(T.spline(pts.map(([u, y]) => [q * R * Math.sin(clamp(u / R + th, -1.55, 1.55)), y0 + br + y]), false), FOLD, lw, { boil: .4 }); fold([[lerp(50, 56, up), lerp(26, 2, up)], [lerp(38, 44, up), lerp(33, 21, up)], [lerp(20, 34, up), lerp(35, 42, up)]], 3.4); fold([[-54, 58], [-40, 63], [-22, 62]], 3.2);
  const z = T.zoom() * k; ink(KHOA, map, { fill: NAVY, line: NAVY, lw: Math.max(.4, 1.1 * z), cap: 12.8 * z }); ink([[0, 22.8, 25, 22.8, 50, 22.8, 75, 22.8, 100, 22.8]], map, { line: NAVY, lw: Math.max(.8, 1.3 * z), open: true, cap: 12 * z });
  ink([...TRUONG, ...DN, star(4.5, 42.5, 4), star(95.5, 42.5, 4)], map, { fill: NAVY, line: NAVY, lw: Math.max(.25, .4 * z), cap: 8.2 * z });
}
// the emblem of the back: its outer circle has a radius of 100, the motto runs outside it (up to 120)
const LEAF = (x, y, a, l) => { const c = Math.cos(a), s = Math.sin(a), o = []; for (const [u, v] of [[0, 0], [.22, -.17], [.5, -.23], [.78, -.15], [1, 0], [.78, .15], [.5, .23], [.22, .17]]) o.push(x + (u * c - v * s) * l, y + (u * s + v * c) * l); return o; };
const EMB = { motto: ring(LET.motto, 106, -163 * D2, -17 * D2, 14.4, 1), uni: ring(LET.uni, 80.5, -160 * D2, -20 * D2, 11.2, 1), law: ring(LET.law, 92.5, 131 * D2, 49 * D2, 11.8, -1), udn: row(LET.udn, 0, 47.6, 20, 6.8), band: [...arc_(0, 0, 100, 8 * D2, 172 * D2, 34), ...arc_(0, 0, 73, 172 * D2, 8 * D2, 30)], solid: [], thin: [] };
for (const s of [-1, 1]) {
  const B = [[-15, 44], [-52, 30], [-62, -14], [-32, -44]].map(([x, y]) => [x * -s, y]), vine = []; for (let i = 0; i <= 14; i++) vine.push(...bez(B, i / 14)); EMB.thin.push(vine, [s * 18, -25, s * 8, 5], [s * 18, -25, s * 28, 5]);
  for (let i = 0; i < 8; i++) { const u = .1 + i * .118, [x, y] = bez(B, u), [x2, y2] = bez(B, u + .02), a = Math.atan2(y2 - y, x2 - x); for (const d of [-.75, .75]) EMB.solid.push(LEAF(x, y, a + d, 15 - i * .3)); } EMB.solid.push(LEAF(...bez(B, .98), -Math.PI / 2 - s * .55, 13), arc_(s * 18, 5, 10.8, 0, Math.PI, 12, 4.8));
}
EMB.solid.push(arc_(0, -29.5, 2.8, 0, TAU, 10), [-2.2, -27, 2.2, -27, 2.8, 6, 1.5, 16, 2.6, 24, 1, 33, -1, 33, -2.6, 24, -1.5, 16, -2.8, 6], flatten(T.rr(-18.5, 32, 37, 26, 4)));
function back(P, D, U = {}) {
  const N = U.ink ?? NAVY, C = U.shirt ?? '#fff';
  const R = D.sh + 14, r = D.sh * .76, k = r / 100, y0 = -(D.leg + D.tor) + 30 + r * 1.2, t = P.t ?? 0, lift = a => ss(clamp((30 - (a?.h?.[1] ?? 140)) / 130)), uL = lift(P.armL), uR = lift(P.armR), q = T.mirrored() ? -1 : 1, br = Math.sin(t * 2.1) * .4;
  const map = (x, y) => { const a = clamp(x * k / R, -1.5, 1.5), e = q * x / 120; return [q * R * Math.sin(a), y0 + br + y * k + 9 * (Math.cos(a) - 1) - 4 * ((q > 0 ? uR : uL) * clamp(q * e) ** 2 + (q > 0 ? uL : uR) * clamp(-q * e) ** 2)]; };
  const z = T.zoom() * k, w = f => Math.max(.7, f * z);
  ink(A3, map, { line: N, lw: w(2.4), open: true }); ink([EMB.band], map, { fill: N }); ink(EMB.thin, map, { line: N, lw: w(1.3), open: true }); ink(EMB.solid, map, { fill: N }); ink([[-25, -25, -12, -27, 0, -27.6, 12, -27, 25, -25]], map, { line: N, lw: w(2.8), open: true });
  ink(EMB.motto, map, { fill: N, line: N, lw: Math.max(.3, .5 * z), cap: 14.4 * z }); ink(EMB.uni, map, { fill: N, line: N, lw: Math.max(.2, .3 * z), cap: 11.2 * z }); ink(EMB.law, map, { fill: C, line: C, lw: Math.max(.2, .3 * z), cap: 11.8 * z });
  ink([[-13, 36, 0, 39.5, 13, 36, 13, 49, 0, 53.5, -13, 49]], map, { fill: C }); ink(EMB.udn, map, { fill: N, cap: 6.8 * z });
}
// —— the second cut ——
const K2 = row(LET.khoa2, 50, 0, 100, 17), T2 = row(LET.truong2, 50, 18.4, 100, 9.4), D2_ = row(LET.dn2, 50, 32.4, 80, 9.4), S2 = [star(3.6, 27.8, 3.6), star(96.4, 27.8, 3.6)];
// print: x left edge and w width, in half shoulders from the middle of the chest; y baseline of KHOA LUẬT below the shoulders. It never reaches under a sleeve that hangs
function chest2(P, D, bx, v) {
  const U = shirtOf(P), L = U.print, q = T.mirrored() ? -1 : 1, R = (D.sh + 14) * lerp(1, .84, v.k), far = v.b * q, w = D.sh * L.w, k = w / 100, y0 = -(D.leg + D.tor) + L.y + (D.tor - 150) * .3;
  const th = Math.asin(clamp(q * bx / R, -.9, .9)) + (L.mid ? .32 * Math.sign(far) * ss(clamp((Math.abs(far) - .4) / .8)) : 1.15 * ss(clamp((far - .4) / .8))); if (Math.abs(th) > 1.45) return;
  const lift = a => ss(clamp((30 - (a?.h?.[1] ?? 140)) / 130)), uR = lift(q > 0 ? P.armR : P.armL), uL = L.mid ? lift(q > 0 ? P.armL : P.armR) : 0, t = P.t ?? 0, G = P.gait, br = Math.sin(t * 2.1) * .45 + (G ? Math.sin(2 * G.ph - .9) * 1.3 : 0), sway = G ? Math.sin(G.ph - .6) * .03 : 0;
  const map = (u, z) => { const s = L.x * D.sh + u * k, a = clamp(s / R + th, -1.55, 1.55), e = (u - 50) / 50; return [q * R * Math.sin(a), y0 + br + z * k + 13 * (Math.cos(a) - 1) + (L.mid ? 2.2 * e * e : 0) - 5.5 * (uR * clamp(e) ** 1.6 + uL * clamp(-e) ** 1.6) + s * sway]; };
  // the cloth hangs from the armpits: a wedge of shade, no loose lines
  const wedge = pts => T.flat(T.sp(pts.map(([u, y]) => [q * R * Math.sin(clamp(u * D.sh / R + th * .3, -1.55, 1.55)), -(D.leg + D.tor) + y + br])), U.shirtS); wedge([[1.5, 84], [1.02, 118], [.5, 134], [1, 136], [1.5, 124]]);
  const z = T.zoom() * k, o = { fill: U.ink, line: U.ink }; ink(K2, map, { ...o, lw: Math.max(.3, .9 * z), cap: 17 * z }); ink([...T2, ...D2_, ...S2], map, { ...o, lw: Math.max(.2, .45 * z), cap: 9 * z });
}
function placket2(y, U) {   // sewn into the collar: its top goes under the flaps
  T.shape([[-7, y + 6], [15, y + 6], [15, y + 49], [-7, y + 49]], { fill: U.strap ?? '#fff', lw: 4 }); for (const d of [28, 40]) T.dot(4, y + d, 3.1, U.button);
}
function neck(y, U) {   // the collar: two flaps that meet over the placket
  for (const s of [-1, 1]) { const X = x => 4 + s * x, F = [[30, -14], [46, 2], [51, 17], [22, 43], [6, 16], [18, -8]].map(([a, b]) => [X(a), y + b]);
    T.shape(F, { fill: U.collar, lw: 5, shade: () => { const c = U.collarLine ?? U.stripe, a = [X(51), y + 17], b = [X(22), y + 43], l = Math.hypot(29, 26), n = [-s * 26 / l, -29 / l], e = (u, w) => [lerp(a[0], b[0], u) + n[0] * w, lerp(a[1], b[1], u) + n[1] * w], g0 = U.collarLine ? 5 : 4.5, g1 = U.collarLine ? 8 : 11; T.flat([e(-.6, g0), e(1.6, g0), e(1.6, g1), e(-.6, g1)], c); } }); }
}
function hem(P, D, hw, U) {   // the seam above the hem and the little slits at the sides
  const y = -D.leg; T.st(T.sp([[-(hw + 6), y + 9], [-hw * .5, y + 15.5], [0, y + 17], [hw * .5, y + 15.5], [hw + 6, y + 9]], false), U.seam, 3.2, { boil: .4 }); for (const s of [-1, 1]) T.st([[s * (hw - 9), y + 13], [s * (hw - 8), y + 30]], U.seam, 3.2, { boil: .3 });
}
function placket(y) { T.shape(T.rr(-6, y + 12, 19, 44, 3), { fill: '#fff', lw: 3.6, line: SEAM, boil: .5 }); for (const d of [30, 45]) { T.dot(3.5, y + d, 3.5, SEAM); T.dot(3.5, y + d, 2, '#fff'); } }
