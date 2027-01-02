// sets5.js — Heaven (gate and court), the neon alley, the three gates, the yard of four thousand cups; Ông Trời, the toad, props
import { clamp, lerp, hash, vnoise, seg, ss, eo, back, TAU } from '/core/lib.js';
import { W, H, INK, S, g, push, pop, translate, rotate, scale, reset, shape, fillOnly, stroke, ell, arc, spline, rr, rect, noodle, quad, dot, text, st, flat, sp, weight, group, alpha, screenRect, zoom } from './toon.js';
import * as Tn from './toon.js';
import { solveArm, C, hand, eye, mouth, milktea, snail, person } from './chars.js';
import * as R from './room.js';
const { face, box, seg3, plane, put, putFn, decal, P3, depth, shadow } = R;
const no = { stroke: false, boil: 0 };

// ———————————————— clouds: a flat-bottomed bank with carved curls, as on old temple reliefs ————————————————
export const CL = { a: '#f2f0ff', b: '#c9c6f2', c: '#9f9be0', line: '#3a2f7a' };
export function cloud(w, h, sd = 1, col = CL, o = {}) {   // origin: middle of the base
  const n = Math.max(4, Math.round(w / h * 2.2)), up = [[-w / 2, 0], [-w / 2 - h * .12, -h * .2]];
  for (let i = 0; i < n; i++) { const u = (i + .5) / n, e = Math.sin(u * Math.PI) ** .7, y = -h * (.34 + .66 * e * (.72 + .28 * hash(sd * 3.1 + i))), x = lerp(-w / 2, w / 2, u), r = w / n * .56; for (let j = 0; j <= 5; j++) { const a = Math.PI + j / 5 * Math.PI; up.push([x + Math.cos(a) * r, y + r * .7 + Math.sin(a) * r]); } }
  up.push([w / 2 + h * .12, -h * .2], [w / 2, 0]);
  shape(sp(up, true, 3), { fill: col.a, line: o.line ?? INK, lw: o.lw ?? 6, shade: () => {
    flat([[-w, -h * .2], [w, -h * .3], [w, h], [-w, h]], col.b);
    for (let i = 0; i < Math.max(2, n / 2); i++) { const x = lerp(-w * .36, w * .36, (i + .5) / Math.max(2, n / 2)) + (hash(sd + i) - .5) * 40, y = -h * (.3 + .3 * hash(sd * 2 + i)), r = h * (.16 + .08 * hash(sd * 5 + i)), P = []; for (let j = 0; j <= 22; j++) { const u = j / 22, a = u * 3.4 * Math.PI + (i % 2 ? Math.PI : 0); P.push([x + (i % 2 ? -1 : 1) * Math.cos(a) * r * (1 - u * .85), y + Math.sin(a) * r * (1 - u * .85)]); } st(P, col.c, o.curl ?? 6); }
  } });
}
export const cloudAt = (x, y, z, w, h, sd, col, o = {}) => ({ x, z, dy: y, bias: o.bias, draw: () => putFn(x, y, z, () => cloud(w * R.U, h * R.U, sd, col, o)) });
// zig-zag of lightning from a to b on the screen
export function bolt(x0, y0, x1, y1, sd, w = 26, col = '#fff6c9') {
  const L = [], n = 7; for (let i = 0; i <= n; i++) { const u = i / n; L.push([lerp(x0, x1, u) + (i % n ? (hash(sd + i * 3.3) - .5) * 190 : 0), lerp(y0, y1, u) + (i % n ? (hash(sd + i * 7.7) - .5) * 60 : 0)]); }
  const A = L.map(([x, y], i) => [x - w * (1 - i / n) - 3, y]), B = L.map(([x, y], i) => [x + w * (1 - i / n) + 3, y]).reverse(); reset(); shape([...A, ...B], { fill: col, line: INK, lw: 9, boil: .5 }); fillOnly([...L.map(([x, y], i) => [x - w * .4 * (1 - i / n), y]), ...L.map(([x, y], i) => [x + w * .4 * (1 - i / n), y]).reverse()], '#ffffff', { boil: .3 });
}
export function sky(cols, horizon) {   // flat bands from the top of the picture down to the horizon line
  reset(); const n = cols.length, y0 = -300, y1 = horizon; for (let i = 0; i < n; i++) fillOnly(rect(-200, lerp(y0, y1, i / n), W + 400, (y1 - y0) / n + 3), cols[i], no); fillOnly(rect(-200, y1, W + 400, H + 900), cols[n - 1], no);
}
export const HEAVEN = ['#10103f', '#17175a', '#202078', '#2d2b98', '#4a3db4', '#7a55c4'];
export function stars(t, k = 1, n = 60) { reset(); const L = R.lens(), ox = (Math.atan2(L.sy, -L.cy)) * 900, oy = L.sp * 1100; for (let i = 0; i < n; i++) { const x = ((hash(i * 2.1) * 2200 - ox) % 2200 + 2200) % 2200 - 500, y = ((hash(i * 4.7) * 2600 + oy) % 2600 + 2600) % 2600 - 300; dot(x, y, (1.6 + hash(i) * 3) * k, Math.sin(t * 4 + i * 2) > .75 ? '#ffffff' : '#aeb1f0'); } }

// ———————————————— Heaven: x across, z negative = deeper in (the throne stands at z = −26) ————————————————
const G_ = { red: '#d5382c', redS: '#a3241d', gold: '#f3bf3f', goldS: '#c98c1e', roof: '#1f8f86', roofS: '#156b66', jade: '#54c1a4' };
export function pillar(x, z, h = 9, r = .55) {
  return { x, z, dy: h / 2, draw: () => { const a = P3(x, 0, z), b = P3(x, h, z), w = r * a[2], w2 = r * b[2]; reset(); weight(clamp(a[2] / 200, .35, 1), () => {
    shape([[b[0] - w2, b[1]], [b[0] + w2, b[1]], [a[0] + w, a[1]], [a[0] - w, a[1]]], { fill: G_.red, lw: 7, shade: () => { flat([[b[0] - w2 * 1.2, b[1] - 50], [b[0] - w2 * .35, b[1] - 50], [a[0] - w * .35, a[1] + 50], [a[0] - w * 1.2, a[1] + 50]], G_.redS); for (let k = 0; k < 4; k++) { const u = .16 + k * .21, x_ = lerp(a[0], b[0], u), y_ = lerp(a[1], b[1], u), ww = lerp(w, w2, u); st(sp([[x_ - ww * 1.1, y_ + ww * .7], [x_ - ww * .3, y_ + ww * .2], [x_ + ww * .4, y_ - ww * .1], [x_ + ww * 1.1, y_ - ww * .8]], false), G_.gold, Math.max(3, ww * .26)); } } });
    for (const [q, s] of [[0, 1], [1, .9]]) { const p = q ? b : a, ww = (q ? w2 : w) * 1.35 * s; shape(rr(p[0] - ww, p[1] - (q ? 0 : ww * .55), ww * 2, ww * .55, ww * .12), { fill: G_.gold, lw: 6 }); }
  }); } };
}
// a long tiled roof with raised corners, drawn as a flat board at depth z
function roof(x, y, z, w, h) { decal(x, y, z, () => { const U = R.U, a = w / 2 * U, b = h * U; weight(1, () => {
  shape(sp([[-a * 1.16, -b * .12], [-a * 1.02, 0], [0, b * .05], [a * 1.02, 0], [a * 1.16, -b * .12], [a * 1.1, -b * .42], [a * .92, -b * .24], [a * .62, -b * .52], [a * .56, -b], [0, -b * .94], [-a * .56, -b], [-a * .62, -b * .52], [-a * .92, -b * .24], [-a * 1.1, -b * .42]], true, 5), { fill: G_.roof, lw: 7, shade: () => { flat([[-a * 1.3, -b * .2], [a * 1.3, -b * .2], [a * 1.3, b], [-a * 1.3, b]], G_.roofS); for (let i = -9; i <= 9; i++) st([[i * a * .058, -b], [i * a * .108, b * .1]], '#0f524e', 5); } });
  shape(rr(-a * .58, -b * 1.1, a * 1.16, b * .16, 10), { fill: G_.gold, lw: 6 }); shape(ell(0, -b * 1.22, b * .16, b * .16, 24), { fill: '#ff6b3d', lw: 6 }); for (const s of [-1, 1]) shape(sp([[s * a * .52, -b * 1.04], [s * a * .5, -b * 1.34], [s * a * .4, -b * 1.42], [s * a * .43, -b * 1.2], [s * a * .38, -b * 1.06]]), { fill: G_.gold, lw: 6 });
}); }); }
export function gateHeaven(z) {   // three doorways, two roofs
  return { x: 0, z, dy: 5, draw: () => {
    for (const s of [-1, 1]) { box(s * 4.6 - .42, s * 4.6 + .42, 0, 6.2, z - .4, z + .4, G_.gold, G_.redS, G_.red, { lw: 6 }); box(s * 1.9 - .42, s * 1.9 + .42, 0, 7.4, z - .4, z + .4, G_.gold, G_.redS, G_.red, { lw: 6 }); }
    box(-5.4, 5.4, 5.6, 6.3, z - .45, z + .45, G_.gold, G_.goldS, G_.gold, { lw: 6 }); box(-2.6, 2.6, 7.2, 7.9, z - .45, z + .45, G_.gold, G_.goldS, G_.gold, { lw: 6 });
    roof(-3.6, 6.3, z, 4.2, 1.3); roof(3.6, 6.3, z, 4.2, 1.3); roof(0, 7.9, z, 6.4, 1.9);
    decal(0, 6.55, z + .46, () => { const U = R.U; shape(rr(-1.75 * U, -.62 * U, 3.5 * U, 1.15 * U, 18), { fill: '#2a2f8a', lw: 8 }); shape(rr(-1.63 * U, -.52 * U, 3.26 * U, .95 * U, 12), { fill: null, line: G_.gold, lw: 6 }); text('CỔNG TRỜI', 0, -.03 * U, { font: `400 ${.52 * U}px Bungee`, fill: '#ffe27a' }); });
  } };
}
export function heavenFloor(z0 = 14, z1 = -60) {   // polished cloud-stone path with a gold border
  face([[-60, 0, z0], [60, 0, z0], [60, 0, z1], [-60, 0, z1]], '#8f86dc', no);
  face([[-3.4, .01, z0], [3.4, .01, z0], [3.4, .01, z1], [-3.4, .01, z1]], '#efe9ff', { lw: 5 }); face([[-2.9, .012, z0], [2.9, .012, z0], [2.9, .012, z1], [-2.9, .012, z1]], '#d8d0fa', { lw: 4 });
  for (let z = z0; z > z1; z -= 2.6) seg3([-2.9, .015, z], [2.9, .015, z], '#a9a0e6', 4); for (const s of [-1, 1]) seg3([s * 3.15, .015, z0], [s * 3.15, .015, z1], G_.gold, 8);
}
export const BANKS = (() => { const L = []; for (let i = 0; i < 26; i++) { const s = i % 2 ? 1 : -1; L.push([s * (4.6 + hash(i * 3.3) * 9), -.35, 10 - i * 2.2, 3 + hash(i) * 4, 1.1 + hash(i + 9) * 1.3, i + 1]); } return L; })();
export const bankItems = (t, from = 14, to = -60) => BANKS.filter(b => b[2] < from && b[2] > to).map(([x, y, z, w, h, sd]) => cloudAt(x + Math.sin(t * .3 + sd) * .25, y, z, w, h, sd));

// ———————————————— Ông Trời: emerges from the clouds at the waist. Origin: middle of the waist; about 700 units tall ————————————————
export function troi(P) {
  const { t = 0, look = [0, 0], lid = .12, brow = 0, browUp = 0, tilt = 0, m = { o: 0, w: 1 }, angry = 0, armL = [-430, -60], armR = [430, -60], poseL = 'open', poseR = 'open', holdR, holdL, eyeS = 1, turn = 0, bend = 60 } = P, tq = Math.floor(t * 12) / 12, br = Math.sin(tq * 1.6) * 6, sw = Math.sin(tq * 1.1) * 10;
  // a real arm in a wide court sleeve: shoulder, elbow, wrist, hand; the fore-arm shows between the cuff and the hand
  const sleeve = (s, h, pose, hold) => { const sh = [s * 268, -286 + br], d0 = Math.hypot(h[0] - sh[0], h[1] - sh[1]), l = Math.max(168, d0 * .515), sk = '#e8a273'; const { E, H } = solveArm(sh, h, l, l, s), fx_ = H[0] - E[0], fy = H[1] - E[1], fl = Math.hypot(fx_, fy) || 1, ux = fx_ / fl, uy = fy / fl, ang = Math.atan2(fy, fx_), wr = [H[0] - ux * 52, H[1] - uy * 52], C_ = [E[0] + ux * (fl - 104), E[1] + uy * (fl - 104)], dn = uy > .5 ? 0 : 1, sd = ux * s >= 0 ? 1 : -1;
    const fore = noodle([C_[0] - ux * 6, C_[1] - uy * 6], wr, 0, 70, 62), up = noodle(sh, E, 0, 168, 150), wide = sp([[E[0] - uy * 74, E[1] + ux * 74], [C_[0] - uy * 92, C_[1] + ux * 92], [C_[0] - uy * 50 + ux * 12, C_[1] + ux * 50 + uy * 12], [C_[0] + uy * 50 + ux * 12, C_[1] - ux * 50 + uy * 12], [C_[0] + uy * 92, C_[1] - ux * 92], [E[0] + uy * 74, E[1] - ux * 74], [E[0] - ux * 70, E[1] - uy * 70]]);
    for (const q of [up, wide]) shape(q, { fill: '#d5382c', lw: 16, boil: .4 }); fillOnly(up, '#d5382c', { boil: .4 }); fillOnly(wide, '#d5382c', { boil: .4, shade: () => { const n = 34; flat([[C_[0] - uy * 160 - ux * n, C_[1] + ux * 160 - uy * n], [C_[0] + uy * 160 - ux * n, C_[1] - ux * 160 - uy * n], [C_[0] + uy * 160 + ux * 60, C_[1] - ux * 160 + uy * 60], [C_[0] - uy * 160 + ux * 60, C_[1] + ux * 160 + uy * 60]], '#f3bf3f'); } });
    push(); translate(C_[0] - ux * 4, C_[1] - uy * 4); rotate(ang); shape(ell(0, 0, 15, 66, 26), { fill: '#7c1712', lw: 6, boil: .4 }); pop();   // the mouth of the sleeve
    if (hold && pose === 'grip') hold(H[0], H[1]);
    hand(H[0], H[1], ang, 62, sk, pose, 8, s * Math.sin(ang) + Math.cos(ang) * .2 < 0 ? -s : s, { ink: () => shape(fore, { fill: sk, lw: 14, boil: .4 }), paint: () => fillOnly(fore, sk, { boil: .4 }) }); if (hold && pose !== 'grip') hold(H[0], H[1]); };
  // robe
  shape(sp([[-360, 60], [-372, -120], [-300, -330 + br], [-120, -398 + br], [120, -398 + br], [300, -330 + br], [372, -120], [360, 60]]), { fill: '#d5382c', lw: 9, shade: () => { flat(sp([[-420, 80], [-420, -380], [-190, -420], [-210, 80]]), '#a3241d'); flat([[-54, -420], [54, -420], [66, 100], [-66, 100]], '#f3bf3f'); for (let i = 0; i < 5; i++) st(arc(0, -250 + i * 80, 30, 30, 0, TAU, 20), '#c98c1e', 7); } });
  sleeve(-1, armL, poseL, holdL); sleeve(1, armR, poseR, holdR);
  push(); translate(turn * 14, -470 + br); rotate(tilt); const fx = turn * 34;
  for (const s of [-1, 1]) shape(sp([[s * 150, -40], [s * 196, -50], [s * 204, 20], [s * 178, 110], [s * 150, 70]]), { fill: '#e8a273', lw: 8 });
  shape(sp([[-160, -110], [0, -170], [160, -110], [172, 30], [120, 140], [0, 176], [-120, 140], [-172, 30]]), { fill: '#f0ae80', lw: 9, shade: () => { flat(sp([[-220, -180], [-116 + fx, -120], [-126 + fx, 60], [-60, 200], [-220, 200]]), '#cf8557'); flat(ell(fx - 98, 60, 30, 18), '#f08a6a'); flat(ell(fx + 104, 60, 30, 18), '#f08a6a'); } });
  // beard: three tiers of cloud
  const B = '#f4f2ff', Bs = '#c6c3ee'; for (const [w, h, y] of [[250, 330, 100], [310, 240, 96], [330, 130, 92]]) { const L = []; const n = 7; L.push([-w / 2, y]); for (let i = 0; i <= n; i++) { const u = i / n; L.push([lerp(-w / 2, w / 2, u) + sw * (h / 300), y + h * (Math.sin(u * Math.PI) ** .8) + (i % 2 ? 26 : -8)]); } L.push([w / 2, y]); shape(sp(L), { fill: B, lw: 8, shade: () => { for (const [a, b] of [[-w * .22, y + h * .5], [w * .2, y + h * .42]]) { const P_ = []; for (let j = 0; j <= 18; j++) { const u = j / 18, an = u * 9; P_.push([a + Math.cos(an) * h * .15 * (1 - u * .8), b + Math.sin(an) * h * .15 * (1 - u * .8)]); } st(P_, Bs, 8); } } }); }
  mouth(fx + 2, 98, 118 * (m.w ?? 1), { o: m.o * .95, sm: angry ? -.7 : -.1, lw: 7 });
  for (const s of [-1, 1]) shape(sp([[fx + s * 6, 66], [fx + s * 70, 50], [fx + s * 132, 74], [fx + s * 176, 150 + sw * .6], [fx + s * 120, 112], [fx + s * 50, 92]]), { fill: B, lw: 7 });
  for (const s of [-1, 1]) { const ex = fx + s * 58, lk = [look[0], look[1]]; if (angry > .4) { shape(ell(ex, -18, 50 * eyeS, 52 * eyeS, 34), { fill: '#fff6c9', lw: 8 }); dot(ex + lk[0] * 26, -18 + lk[1] * 24, 5); } else eye(ex, -18, 50 * eyeS, 52 * eyeS, { look: lk, lid, pupil: 10, skin: '#f0ae80', lw: 8 }); }
  shape(sp([[fx - 16, 10], [fx + 6, 6], [fx + 40, 52], [fx + 14, 72], [fx - 26, 62]]), { fill: '#e8955f', lw: 7 });
  for (const s of [-1, 1]) { const y = -96 - browUp * 34; shape(sp([[fx + s * 12, y + 16 - brow * 26], [fx + s * 60, y - 22], [fx + s * 128, y - 24 + brow * 10], [fx + s * 208, y - 66], [fx + s * 176, y + 6], [fx + s * 112, y + 18 + brow * 8], [fx + s * 52, y + 20]]), { fill: B, lw: 7 }); }
  // crown with a flat board and strings of beads
  shape(sp([[-150, -112], [-160, -196], [0, -226], [160, -196], [150, -112], [0, -148]]), { fill: '#f3bf3f', lw: 8, shade: () => flat(rect(-200, -240, 110, 160), '#c98c1e') }); shape(ell(0, -178, 26, 26, 20), { fill: '#54c1a4', lw: 7 });
  shape([[-236, -236], [236, -236], [206, -204], [-206, -204]], { fill: '#1d1a3a', lw: 8 }); shape([[-206, -204], [206, -204], [206, -192], [-206, -192]], { fill: '#f3bf3f', lw: 6 });
  for (const k of [-190, -160, 160, 190]) { const a = Math.sin(tq * 2.2 + k) * .06 - tilt * .8; push(); translate(k, -194); rotate(a); stroke([[0, 0], [0, 120]], 4); for (let i = 0; i < 5; i++) shape(ell(0, 18 + i * 25, 10, 10, 12), { fill: i % 2 ? '#54c1a4' : '#ff6b3d', lw: 4.5 }); pop(); }
  pop();
}
// the toad: uncle of the Sky. origin between the feet
export function toad(x, y, s, { t = 0, o = 0, look = [0, 0], blink = false, face: f = 1 } = {}) {
  group(x, y, 0, s * f, s, () => { const b = Math.sin(t * 3.2) * 3, sk = '#8f8a3d', sS = '#6b6828', bl = '#e6dfa0';
    for (const k of [-1, 1]) shape(sp([[k * 40, -4], [k * 96, -56], [k * 112, -18], [k * 128, 0], [k * 60, 2]]), { fill: sk, lw: 6 });
    shape(sp([[-86, -8], [-92, -70 - b], [-54, -118 - b], [54, -118 - b], [92, -70 - b], [86, -8], [0, 6]]), { fill: sk, lw: 7, shade: () => { flat(sp([[-120, 10], [-110, -130], [-50, -130], [-60, 10]]), sS); flat(ell(6, -10, 58, 50 + b), bl); for (const [a, c, r] of [[-66, -84, 8], [62, -92, 7], [74, -50, 6], [-74, -44, 6]]) dot(a, c, r, sS); } });
    for (const k of [-1, 1]) shape(noodle([k * 44, -40], [k * 40, -4], k * 8, 20, 24), { fill: sk, lw: 6 });
    for (const k of [-1, 1]) { shape(ell(k * 44, -122 - b, 30, 28, 22), { fill: sk, lw: 6 }); eye(k * 44, -124 - b, 22, 21, { look, pupil: 6, skin: sk, closed: blink }); }
    mouth(0, -82 - b, 118, { o, sm: .5, lw: 6, teeth: false }); if (o > .3) { reset; }
    shape([[-6, -56], [-42, -74], [-42, -36]], { fill: '#d5382c', lw: 5 }); shape([[6, -56], [42, -74], [42, -36]], { fill: '#d5382c', lw: 5 }); shape(ell(0, -55, 10, 10, 12), { fill: '#a3241d', lw: 5 });
  });
}
export function scroll(x, y, w, h, a, fn) { group(x, y, a, 1, 1, () => { shape(rect(-w / 2, 0, w, h), { fill: '#f6e8c0', lw: 8, shade: () => flat(rect(-w / 2, 0, w * .12, h), '#dcc48c') }); fn?.(); for (const k of [0, h]) { shape(rr(-w / 2 - 34, k - 24, w + 68, 48, 22), { fill: '#a3241d', lw: 8 }); for (const s of [-1, 1]) shape(ell(s * (w / 2 + 40), k, 22, 22, 16), { fill: '#f3bf3f', lw: 7 }); } }); }

// ———————————————— the alley: shop front on z = 0, the street comes towards us (+z) ————————————————
export const AL = { night: '#111a33', wall: '#1d2b4a', wallS: '#16223c', street: '#18233d', neon: '#ff7a2a', neon2: '#36e0d0', warm: '#ffb45e', wood: '#8a4a2a' };
export function rain(t, n = 90, a = .5, k = 1) { reset(); for (let i = 0; i < n; i++) { const z = .35 + hash(i * 3.7) * 1, v = 2600 * z, x = ((hash(i * 1.9) * 1500 - t * 240 * z) % 1500 + 1500) % 1500 - 200, y = ((hash(i * 5.3) * 2300 + t * v) % 2300) - 200; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a * (z - .2); g.strokeStyle = '#cfe6ff'; g.lineWidth = 3.4 * z * k; g.lineCap = 'round'; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 11 * z, y + 74 * z * k); g.stroke(); g.restore(); } }
export function alley(t, o = {}) {
  face([[-14, -.02, 16], [14, -.02, 16], [14, -.02, 0], [-14, -.02, 0]], AL.street, no); reset(); fillOnly(rect(-100, -900, W + 200, 900 + P3(0, 0, 0)[1]), AL.night, no);
  // reflections lie on the wet street as broken stripes
  for (const [x, w, c, a] of [[0, 3.1, AL.neon, .34], [-1.6, .9, AL.warm, .3], [1.7, .8, AL.warm, .26], [3.7, .7, AL.neon2, .3]]) for (let i = 0; i < 7; i++) { const z = .35 + i * .62, ww = w * (1 - i * .06) * (.8 + .2 * Math.sin(t * 5 + i * 2)); face([[x - ww / 2, 0, z], [x + ww / 2, 0, z], [x + ww / 2, 0, z + .2], [x - ww / 2, 0, z + .2]], c, { stroke: false, boil: .8, alpha: a * (1 - i * .1) }); }
  box(-14, 14, 0, 7, -.4, 0, AL.wall, AL.wallS, AL.wall, { lw: 5 }); for (let y = .5; y < 6.5; y += .5) seg3([-14, y, .01], [14, y, .01], AL.wallS, 3);
  // shop opening
  face([[-2.5, 0, .02], [2.5, 0, .02], [2.5, 2.7, .02], [-2.5, 2.7, .02]], '#ffd9a0', { lw: 7 }); face([[-2.5, 1.55, .025], [2.5, 1.55, .025], [2.5, 1.62, .025], [-2.5, 1.62, .025]], AL.wood, { lw: 4 }); face([[-2.5, 2.1, .025], [2.5, 2.1, .025], [2.5, 2.17, .025], [-2.5, 2.17, .025]], AL.wood, { lw: 4 });
  for (const [y, k] of [[1.62, 0], [2.17, 1]]) for (let i = 0; i < 11; i++) putFn(-2.25 + i * .45, y, .03, () => group(0, -44, 0, .72, .72, () => milktea(0, 0, 1, { level: .55 + hash(i + k * 20) * .35 })));
  box(-2.5, 2.5, 0, .95, .05, .7, '#ffcf8a', AL.wood, '#b5633a', { lw: 6 }); for (let i = 0; i < 6; i++) face([[-2.4 + i * .82, .1, .71], [-1.7 + i * .82, .1, .71], [-1.7 + i * .82, .82, .71], [-2.4 + i * .82, .82, .71]], '#a3552f', { lw: 4 });
  for (let i = 0; i < 5; i++) { const x = -2.7 + i * 1.08; face([[x, 2.72, .05], [x + 1.08, 2.72, .05], [x + 1.08, 2.35, .95], [x, 2.35, .95]], i % 2 ? '#fff3dc' : AL.neon, { lw: 6 }); }
  const fl = hash(Math.floor(t * 9)) > .08 ? 1 : .25; decal(0, 3.05, .3, () => { const U = R.U; shape(rr(-2.1 * U, -1.05 * U, 4.2 * U, 1.05 * U, 40), { fill: '#2a1020', lw: 9 }); shape(rr(-2.0 * U, -.96 * U, 4.0 * U, .87 * U, 32), { fill: null, line: AL.neon2, lw: 9, alpha: fl }); text('TRÀ SỮA 24H', 0, -.5 * U, { font: `400 ${.52 * U}px Bungee`, fill: fl > .5 ? '#ffd0a0' : '#7a4a34', outlineW: 26, outlineCol: fl > .5 ? AL.neon : '#5a2a1c' }); });
  face([[3.3, .2, .02], [4.2, .2, .02], [4.2, 1.9, .02], [3.3, 1.9, .02]], '#20405a', { lw: 6 }); decal(3.75, 1.5, .05, () => text('24/7', 0, 0, { font: '400 90px Bungee', fill: AL.neon2 }));
  const it = [...(o.items || [])]; R.sorted(it, o.dof);
  if (o.rain !== 0) { for (let i = 0; i < 14; i++) { const u = (t * 2.2 + hash(i * 3)) % 1, x = -4 + hash(i * 5 + Math.floor(t * 2.2 + hash(i * 3))) * 8, z = .9 + hash(i * 7 + Math.floor(t * 2.2 + hash(i * 3))) * 4; if (depth(x, 0, z) > .6) { const p = P3(x, 0, z), r = u * .16 * p[2]; reset(); st(ell(p[0], p[1], r, r * .32, 16), 'rgba(207,230,255,.6)', 3.5); } } rain(t, o.rainN ?? 90, o.rainA ?? .5); }
}
export function scooter(x, z, dir = 1) { return { x, z, dy: .5, draw: () => putFn(x, 0, z, () => group(0, 0, 0, 1.15 * dir, 1.15, () => { for (const k of [-150, 150]) { shape(ell(k, -46, 48, 48, 30), { fill: '#20222e', lw: 7 }); shape(ell(k, -46, 20, 20, 18), { fill: '#c9ced8', lw: 5 }); } shape(sp([[-190, -90], [-170, -170], [-40, -176], [-10, -90], [80, -86], [120, -230], [160, -236], [176, -90], [120, -60], [-120, -58]]), { fill: '#e0432f', lw: 8, shade: () => flat(rect(-220, -100, 440, 70), '#a92c1c') }); shape(rr(-176, -206, 150, 34, 14), { fill: '#2a2d3b', lw: 7 }); stroke([[134, -230], [118, -290], [80, -300]], 11); shape(rr(-214, -350, 170, 150, 14), { fill: '#f47a20', lw: 8, shade: () => flat(rect(-214, -350, 50, 150), '#c95a0c') }); text('24H', -122, -276, { font: '400 52px Bungee', fill: '#fff' }); shape(ell(166, -200, 20, 24, 18), { fill: '#fff6c9', lw: 6 }); })) }; }

// ———————————————— the three gates: a runway in the dark ————————————————
export const GT = [['KHÁCH QUAN', '#ff5a4e'], ['KHÔNG LƯỜNG TRƯỚC', '#ffb02e'], ['KHÔNG KHẮC PHỤC', '#36c9e0']];
export function runway(z0 = 8, z1 = -44) { reset(); fillOnly(rect(-50, -50, W + 100, H + 100), '#120e26', no); face([[-2.6, 0, z0], [2.6, 0, z0], [2.6, 0, z1], [-2.6, 0, z1]], '#2b2353', { lw: 6, line: '#6d5fc9' }); for (let z = z0; z > z1; z -= 1.5) seg3([-2.6, .01, z], [2.6, .01, z], '#43387e', 4); for (const s of [-1, 0, 1]) seg3([s * 1.3, .01, z0], [s * 1.3, .01, z1], '#43387e', 3); }
// k 0 open … 1 shut (a slab that falls); st 0..1 the verdict stamp
export function gate3(i, z, k, { seal = 0, side = 1, off = false } = {}) {
  const [nm, col] = GT[i], h = 3.9, w = 2.35; return { x: 0, z, dy: 1.6, draw: () => {
    const y0 = lerp(h, 0, k); if (k > 0) { box(-w, w, y0, y0 + h, z - .16, z + .16, '#5a4fa8', '#3a3180', '#4b409a', { lw: 7 }); for (const x of [-1.5, 0, 1.5]) face([[x - .55, y0 + .4, z + .17 * side], [x + .55, y0 + .4, z + .17 * side], [x + .55, y0 + h - .5, z + .17 * side], [x - .55, y0 + h - .5, z + .17 * side]], '#3f3589', { lw: 5 }); }
    for (const s of [-1, 1]) box(s * w - .3, s * w + .3, 0, h + .2, z - .3, z + .3, col, '#2a2150', col, { lw: 7 });
    box(-w - .5, w + .5, h, h + 1.0, z - .34, z + .34, '#fff', '#2a2150', '#fff6dd', { lw: 8 }); decal(0, h + .5, z + .36 * side, () => { const U = R.U, fs = i ? .4 : .56; text(nm, 0, 4, { font: `400 ${fs * U}px Bungee`, fill: INK }); shape(ell(-w * U - 10, -4, 74, 74, 30), { fill: col, lw: 8 }); text(String(i + 1), -w * U - 10, 2, { font: '400 90px Bungee', fill: '#fff' }); }, side);
    if (seal > 0) decal(0, 3.05, z + .2 * side, () => { const s = lerp(2.4, 1, eo(seal)); group(0, 0, -.12, s, s, () => { shape(rr(-330, -112, 660, 224, 26), { fill: '#fffaf0', line: '#e0341f', lw: 20 }); text('TRƯỢT', 0, 10, { font: '400 170px Bungee', fill: '#e0341f' }); }); }, side);
  } };
}
export function exitDoor(z, a = 1) { return { x: 0, z, dy: 1.5, draw: () => { face([[-1.5, 0, z], [1.5, 0, z], [1.5, 3.3, z], [-1.5, 3.3, z]], a > .5 ? '#fff6c9' : '#2a2150', { lw: 8 }); face([[-1.1, 0, z + .01], [1.1, 0, z + .01], [1.1, 2.9, z + .01], [-1.1, 2.9, z + .01]], a > .5 ? '#ffffff' : '#1c1638', no); face([[-1.5, .012, z], [1.5, .012, z], [2.4, .012, z + 6], [-2.4, .012, z + 6]], '#fff6c9', { stroke: false, alpha: .22 * a }); decal(0, 3.75, z, () => { shape(rr(-560, -86, 1120, 172, 24), { fill: a > .5 ? '#0e9f4f' : '#4a4460', lw: 9 }); text('MIỄN TRÁCH NHIỆM', 0, 8, { font: '400 92px Bungee', fill: '#fff' }); }); } }; }

// ———————————————— the yard: building A, and cups to the horizon. Cups are inked once and stamped ————————————————
let CUPS = null;
function cupSheet() { if (CUPS) return; CUPS = [0, 1, 2].map(b => { const c = document.createElement('canvas'); c.width = 120; c.height = 260; const x = c.getContext('2d'), o = Tn.target(x), sb = S.boil, ls = S.lwScale; S.boil = b; S.lwScale = 1; push(); reset(); milktea(56, 170, 1); Tn.target(o); S.boil = sb; S.lwScale = ls; return c; }); }
export function cupField(rows) {   // rows: [{z, x0, x1, dx, y}]
  cupSheet(); const G = Tn.g; reset(); for (const { z, x0, x1, dx, y = 0, sc = 1 } of rows) { if (depth(0, y, z) < .5 && depth(x0, y, z) < .5) continue; for (let x = x0; x <= x1 + 1e-6; x += dx) { const d = depth(x, y, z); if (d < .5) continue; const jx = (hash(x * 3.1 + z * 7.7) - .5) * dx * .24, p = P3(x + jx, y, z), k = p[2] / R.U * 1.25 * sc; if (p[0] < -80 * k || p[0] > W + 80 * k || p[1] < -40 || p[1] > H + 260 * k) continue; G.save(); G.setTransform(1, 0, 0, 1, 0, 0); G.imageSmoothingQuality = 'medium'; G.drawImage(CUPS[(S.boil + Math.floor(Math.abs(x * 5 + z * 3))) % 3], p[0] - 56 * k, p[1] - 234 * k, 120 * k, 260 * k); G.restore(); } }
}
export function campus(t, o = {}) {   // the facade is on z = 0, the yard runs to +z
  sky(o.sky ?? ['#49b6e8', '#7accee', '#a9dff2', '#d6f1f6', '#fdf3d8'], P3(R.lens().x + R.lens().sy * 400, 0, R.lens().z - R.lens().cy * 400)[1]);
  face([[-80, 0, 0], [80, 0, 0], [80, 0, 160], [-80, 0, 160]], '#d9c7a4', no);
}
export function facade(t, o = {}) {   // building A
  box(-13, 13, 0, 13.4, -8, 0, '#d8e6e4', '#c9a56a', '#ffe9bd', { lw: 7 });
  for (let f = 0; f < 4; f++) { const y = f * 3.3; face([[-13, y + 3.05, .02], [13, y + 3.05, .02], [13, y + 3.3, .02], [-13, y + 3.3, .02]], '#e9793a', { lw: 5 }); for (let i = 0; i < 8; i++) { const x = -12.2 + i * 3.1; if (f === 0 && i === 4) continue; face([[x, y + .9, .02], [x + 2.4, y + .9, .02], [x + 2.4, y + 2.6, .02], [x, y + 2.6, .02]], o.flash ? '#fff' : '#7fd8d1', { lw: 5 }); seg3([x + 1.2, y + .9, .03], [x + 1.2, y + 2.6, .03], INK, 4); } }
  decal(0, 13.4, .05, () => { shape(rr(-1500, -640, 3000, 600, 40), { fill: '#2b3f9b', lw: 10 }); text('KHU A', 0, -330, { font: '800 460px "Baloo 2"', fill: '#fff' }); });
}
