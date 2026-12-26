// uniform.js — what the students wear. Two shirts, and in every film somebody (Linh, nearly always) wears the first:
//   luat  the shirt of the Faculty of Law: white polo, one blue line round the collar and the sleeves, KHOA LUẬT on the wearer's left chest, the round emblem on the back
//   cam   the shirt of the university: white polo, orange sleeves with a green cuff, blue collar
// Who wears which: `ao` on the person ('luat' | 'cam'), else what the film says in wardrobe(), else DAY below. index.html?ao=luat | cam puts everybody into one shirt.
// A costume (tunic, sleeve, cuff) wins over both. Drawing: person() in chars.js asks shirtOf(P) for colours and calls placket, chest, back.
import * as T from './toon.js'; import { clamp, lerp, ss, hash, vnoise, TAU } from '/core/lib.js'; import LET from './print.js';
const NAVY = '#1d3676', LINE = '#2459ad', SEAM = '#8791ab', SOFT = '#7d8db6', FOLD = '#bcc7e0';
export const SETS = {
  cam: { id: 'cam', shirt: '#fdfcf7', shirtS: '#d9dfea', sleeve: '#f47a20', cuff: '#0e9f4f', collar: '#2b3f9b', slv: ['#f47a20', '#cf5d10', '#0e9f4f'], icon: '#f47a20' },
  luat: { id: 'luat', shirt: '#ffffff', shirtS: '#d3dbec', sleeve: '#ffffff', sleeveS: '#d3dbec', cuff: '#ffffff', stripe: LINE, collar: '#ffffff', slv: ['#ffffff', '#d3dbec', '#ffffff'], icon: LINE, placket, chest, back },
};
// —— the wardrobe ——
// wardrobe({ linh: 'luat', khoa: 'cam', extra: .5, in: { rew: { linh: 'cam' } } }): one line per film. extra: how many of the class wear the faculty's shirt (0 … 1); `in`: another day, by shot or by world
const FORCE = new URLSearchParams(location.search).get('ao'), DAY = { linh: 'luat', khoa: 'luat', minh: 'cam', extra: .5 }; let WEAR = DAY, SHOT = null;
export const wardrobe = o => { WEAR = { ...DAY, ...o }; }, nowIn = s => { SHOT = s; };
export function shirtOf(P) {
  const k = P.who, day = SHOT && WEAR.in ? { ...WEAR.in[SHOT.world], ...WEAR.in[SHOT.id] } : {}; let w = P.ao ?? FORCE ?? day[k] ?? WEAR[k] ?? 'cam'; if (typeof w === 'number') w = hash((P.seed ?? 0) * 7.31 + 2.7) < w ? 'luat' : 'cam'; return SETS[w] ?? SETS.luat;
}
export const sleeveOf = who => { const u = shirtOf({ who }); return { fill: u.slv[0], shade: u.slv[1], cuff: u.slv[2], stripe: u.stripe }; };   // for a loose arm in a close-up

// —— printing on cloth ——
// Every point of a letter goes over the round of the chest (map), then through the wobble of the drawing. The wobble is a field, so the inside of an O moves with its outside
const wob = (x, y, a) => { const b = T.S.boil * 17.3; return [x + (vnoise(y / 13 + b) - .5) * a, y + (vnoise(x / 15 + b + 40) - .5) * a]; };
function ink(polys, map, { fill, line, lw = 0, open } = {}) {
  const g = T.g, P = new Path2D(), a = T.S.amp * 1.5; for (const c of polys) { let first = true; for (let i = 0; i < c.length; i += 2) { const p = T.tx(...map(c[i], c[i + 1])), q = wob(p[0], p[1], a); first ? P.moveTo(...q) : P.lineTo(...q); first = false; } open || P.closePath(); }
  g.setTransform(1, 0, 0, 1, 0, 0); g.lineJoin = g.lineCap = 'round'; if (fill) { g.fillStyle = fill; g.fill(P); } if (lw && line) { g.lineWidth = lw; g.strokeStyle = line; g.stroke(P); }
}
const flatten = pts => pts.flat(), arc_ = (cx, cy, r, a0, a1, n = 40, ry = r) => { const o = []; for (let i = 0; i <= n; i++) { const a = lerp(a0, a1, i / n); o.push(cx + Math.cos(a) * r, cy + Math.sin(a) * ry); } return o; };
// a line of letters, w wide with its middle at x, capitals `cap` high on the baseline y
const row = (L, x, y, w, cap) => { const kx = w / L.w, ky = cap / 700; return L.g.flatMap(([m, cs]) => cs.map(c => c.map((v, i) => i % 2 ? y + v * ky : x + (m - L.w / 2 + v) * kx))); };
// letters on a circle, from angle a0 to a1; dir 1 over the top, −1 along the bottom
const ring = (L, r, a0, a1, cap, dir) => { const span = Math.abs(a1 - a0) * (r + dir * cap * .5), k = Math.min(cap / 700, span / L.w), ky = cap / 700; return L.g.flatMap(([m, cs]) => { const a = lerp(a0, a1, m / L.w), c = Math.cos(a), s = Math.sin(a), t = a + dir * Math.PI / 2, C = Math.cos(t), Z = Math.sin(t); return cs.map(q => { const o = []; for (let i = 0; i < q.length; i += 2) { const u = q[i] * k, v = q[i + 1] * ky; o.push(c * r + u * C - v * Z, s * r + u * Z + v * C); } return o; }); }); };
const see = (cap, a = 5, b = 6.8) => 2 * ss(clamp((cap * T.zoom() - a) / (b - a))) - 1;   // −1: letters too small to read, a soft stroke stands for them … 1: every letter. The stroke has gone before the letters come
const A3 = [arc_(0, 0, 99, 0, TAU, 60), arc_(0, 0, 74, 0, TAU, 50)], D2 = Math.PI / 180, bez = (p, u) => { const v = 1 - u, k = [v * v * v, 3 * v * v * u, 3 * v * u * u, u * u * u]; return [0, 1].map(d => p.reduce((s, q, i) => s + q[d] * k[i], 0)); };
const KHOA = row(LET.khoa, 50, 16.6, 100, 12.8), TRUONG = row(LET.truong, 50, 33.4, 100, 6.8), DN = row(LET.dn, 50, 43.8, 70, 6.8), star = (x, y, r) => { const o = []; for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, q = i % 2 ? r * .34 : r; o.push(x + Math.sin(a) * q, y - Math.cos(a) * q); } return o; };
// the wearer's left is on the right of the picture, also in a figure that is flipped. The print lies on the round of the chest: it narrows towards the ribs, slides round them when the body turns, and is pulled up by a raised arm
function chest(P, D, bx, v) {
  const q = T.mirrored() ? -1 : 1, R = (D.sh + 14) * lerp(1, .84, v.k), far = v.b * q, w = D.sh * .64, k = w / 100, y0 = -(D.leg + D.tor) + 64, th = Math.asin(clamp(q * bx / R, -.9, .9)) + 1.15 * ss(clamp((far - .4) / .8)); if (th > 1.5) return;
  const arm = (q > 0 ? P.armR : P.armL) || {}, up = ss(clamp((30 - (arm.h?.[1] ?? 140)) / 130)), t = P.t ?? 0, G = P.gait, br = Math.sin(t * 2.1) * .45 + (G ? Math.sin(2 * G.ph - .9) * 1.3 : 0), sway = G ? Math.sin(G.ph - .6) * .035 : 0;
  const map = (u, z) => { const s = u * k, a = clamp(s / R + th, -1.55, 1.55); return [q * R * Math.sin(a), y0 + br + z * k * (1 + .04 * up) + 17 * (Math.cos(a) - 1) - up * 6.5 * (s / w) ** 1.6 + s * sway]; };
  // two soft folds: the cloth hangs from the armpit and gathers over the belt; a raised arm draws the upper one tight
  const fold = (pts, lw) => T.st(T.spline(pts.map(([u, y]) => [q * R * Math.sin(clamp(u / R + th, -1.55, 1.55)), y0 + br + y]), false), FOLD, lw, { boil: .4 }); fold([[lerp(50, 56, up), lerp(26, 2, up)], [lerp(38, 44, up), lerp(33, 21, up)], [lerp(20, 34, up), lerp(35, 42, up)]], 3.4); fold([[-54, 58], [-40, 63], [-22, 62]], 3.2);
  const z = T.zoom() * k, l = see(6.8 * k); ink(KHOA, map, { fill: NAVY, line: NAVY, lw: Math.max(.5, 1.1 * z) }); ink([[0, 23.4, 25, 23.4, 50, 23.4, 75, 23.4, 100, 23.4]], map, { line: NAVY, lw: Math.max(1, 1.3 * z), open: true });
  if (l > 0) T.alpha(l, () => ink([...TRUONG, ...DN, star(7, 40.4, 4), star(93, 40.4, 4)], map, { fill: NAVY, line: NAVY, lw: .35 * z }));
  if (l < 0) T.alpha(-l, () => ink([[1, 30.6, 34, 30.6, 66, 30.6, 99, 30.6], [17, 40.6, 40, 40.6, 60, 40.6, 83, 40.6]], map, { line: SOFT, lw: Math.max(1.2, 4.4 * z), open: true }));
}
// the emblem of the back: its outer circle has a radius of 100, the motto runs outside it (up to 120)
const LEAF = (x, y, a, l) => { const c = Math.cos(a), s = Math.sin(a), o = []; for (const [u, v] of [[0, 0], [.22, -.17], [.5, -.23], [.78, -.15], [1, 0], [.78, .15], [.5, .23], [.22, .17]]) o.push(x + (u * c - v * s) * l, y + (u * s + v * c) * l); return o; };
const EMB = { motto: ring(LET.motto, 106, -163 * D2, -17 * D2, 14.4, 1), uni: ring(LET.uni, 80.5, -160 * D2, -20 * D2, 11.2, 1), law: ring(LET.law, 92.5, 131 * D2, 49 * D2, 11.8, -1), udn: row(LET.udn, 0, 47.6, 20, 6.8), band: [...arc_(0, 0, 100, 8 * D2, 172 * D2, 34), ...arc_(0, 0, 73, 172 * D2, 8 * D2, 30)], solid: [], thin: [] };
for (const s of [-1, 1]) {
  const B = [[-15, 44], [-52, 30], [-62, -14], [-32, -44]].map(([x, y]) => [x * -s, y]), vine = []; for (let i = 0; i <= 14; i++) vine.push(...bez(B, i / 14)); EMB.thin.push(vine, [s * 18, -25, s * 8, 5], [s * 18, -25, s * 28, 5]);
  for (let i = 0; i < 8; i++) { const u = .1 + i * .118, [x, y] = bez(B, u), [x2, y2] = bez(B, u + .02), a = Math.atan2(y2 - y, x2 - x); for (const d of [-.75, .75]) EMB.solid.push(LEAF(x, y, a + d, 15 - i * .3)); } EMB.solid.push(LEAF(...bez(B, .98), -Math.PI / 2 - s * .55, 13), arc_(s * 18, 5, 10.8, 0, Math.PI, 12, 4.8));
}
EMB.solid.push(arc_(0, -29.5, 2.8, 0, TAU, 10), [-2.2, -27, 2.2, -27, 2.8, 6, 1.5, 16, 2.6, 24, 1, 33, -1, 33, -2.6, 24, -1.5, 16, -2.8, 6], flatten(T.rr(-18.5, 32, 37, 26, 4)));
function back(P, D) {
  const R = D.sh + 14, r = D.sh * .76, k = r / 100, y0 = -(D.leg + D.tor) + 30 + r * 1.2, t = P.t ?? 0, lift = a => ss(clamp((30 - (a?.h?.[1] ?? 140)) / 130)), uL = lift(P.armL), uR = lift(P.armR), q = T.mirrored() ? -1 : 1, br = Math.sin(t * 2.1) * .4;
  const map = (x, y) => { const a = clamp(x * k / R, -1.5, 1.5), e = q * x / 120; return [q * R * Math.sin(a), y0 + br + y * k + 9 * (Math.cos(a) - 1) - 4 * ((q > 0 ? uR : uL) * clamp(q * e) ** 2 + (q > 0 ? uL : uR) * clamp(-q * e) ** 2)]; };
  const z = T.zoom() * k, w = f => Math.max(.7, f * z), lA = see(14.4 * k), lB = see(11.4 * k);
  ink(A3, map, { line: NAVY, lw: w(2.4), open: true }); ink([EMB.band], map, { fill: NAVY }); ink(EMB.thin, map, { line: NAVY, lw: w(1.3), open: true }); ink(EMB.solid, map, { fill: NAVY }); ink([[-25, -25, -12, -27, 0, -27.6, 12, -27, 25, -25]], map, { line: NAVY, lw: w(2.8), open: true });
  if (lA > 0) T.alpha(lA, () => ink(EMB.motto, map, { fill: NAVY, line: NAVY, lw: .5 * z })); if (lA < 0) T.alpha(-lA, () => ink([arc_(0, 0, 112, -163 * D2, -140 * D2, 8), arc_(0, 0, 112, -128 * D2, -60 * D2, 16), arc_(0, 0, 112, -48 * D2, -17 * D2, 8)], map, { line: SOFT, lw: w(9), open: true }));
  if (lB > 0) T.alpha(lB, () => { ink(EMB.uni, map, { fill: NAVY, line: NAVY, lw: .3 * z }); ink(EMB.law, map, { fill: '#fff', line: '#fff', lw: .3 * z }); }); if (lB < 0) T.alpha(-lB, () => { ink([arc_(0, 0, 86, -158 * D2, -22 * D2, 24)], map, { line: SOFT, lw: w(6), open: true }); ink([arc_(0, 0, 87, 126 * D2, 54 * D2, 14)], map, { line: '#aebbdc', lw: w(6), open: true }); });
  ink([[-13, 36, 0, 39.5, 13, 36, 13, 49, 0, 53.5, -13, 49]], map, { fill: '#fff' }); if (lB > 0) T.alpha(lB, () => ink(EMB.udn, map, { fill: NAVY }));
}
function placket(y) { T.shape(T.rr(-6, y + 12, 19, 44, 3), { fill: '#fff', lw: 3.6, line: SEAM, boil: .5 }); for (const d of [30, 45]) { T.dot(3.5, y + d, 3.5, SEAM); T.dot(3.5, y + d, 2, '#fff'); } }
