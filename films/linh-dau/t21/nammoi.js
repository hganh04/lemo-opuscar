// nammoi.js — New Year round the world: shells of six kinds, clocks that put their hands up, the duck in flight, the globe with its line of midnight, five cities
import { Tn, F, clamp, lerp, hash, vnoise, ss, eo, ei, eio, seg, back, TAU, W, H, INK, S, push, pop, translate, rotate, scale, reset, shape, fillOnly, stroke, ell, arc, rr, rect, noodle, quad, dot, text, st, flat, sp, group, alpha, C, hand, person, fig, BG, BA, VT, no, PI, milktea } from '../engine/kit.js';
import { eye, mouth } from '../engine/chars.js'; import { grab } from '../engine/sets7.js'; import { stars, skyBands, water } from '../engine/sets10.js';
const raw = c => { c.setTransform(...(Tn.BASE.m || [1, 0, 0, 1, 0, 0])); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.filter = 'none'; return c; };
export const cl = clamp, full = c => { reset(); fillOnly(rect(-5, -5, W + 10, H + 10), c, no); };
export const bands = (cols, y0, y1, x0 = -40, w = W + 80) => { cols.forEach((c, i) => fillOnly(rect(x0, lerp(y0, y1, i / cols.length), w, (y1 - y0) / cols.length + 3), c, no)); };
// what fn draws, seen by a camera at (cx, cy), z times larger
export const view = (cx, cy, z = 1, rot = 0) => { Tn.BASE.m = null; reset(); if (cx == null) return; translate(W / 2, H / 2); scale(z); rotate(rot); translate(-cx, -cy); Tn.BASE.m = Tn.getM(); reset(); };

// ———————————————— fireworks ————————————————
export const FC = [['#ffd23f', '#fff3b0'], ['#ff4f7b', '#ffc6d6'], ['#4fe3d2', '#dcfff9'], ['#ff8f33', '#ffe3bd'], ['#b58bff', '#efe2ff'], ['#8df062', '#e6ffd4'], ['#5ab8ff', '#dcf0ff'], ['#ff6ad5', '#ffd6f4']];
const LIFE = { mum: 2.1, willow: 3.3, ring: 1.9, heart: 2.4, palm: 2.6, crackle: 2.5, two: 2.2 };
// one shell. u: seconds since it opened, r: radius in pixels
export function shell(kind, x, y, r, u, c = 0, sd = 1) {
  const life = LIFE[kind] ?? 2.1; if (u < 0 || u > life) return; const g = Tn.g, k = u / life, [c1, c2] = FC[c % FC.length], c3 = FC[(c + 2) % FC.length]; g.save(); raw(g); g.lineCap = 'round'; g.lineJoin = 'round';
  if (u < .55) { const q = 1 - u / .55; for (const [m, a] of [[1.25, .10], [.72, .14]]) { g.globalAlpha = a * q; g.fillStyle = c2; g.beginPath(); g.arc(x, y, r * m, 0, TAU); g.fill(); } }
  const e = 1 - Math.pow(1 - Math.min(1, u / (kind === 'willow' ? 1.1 : .8)), 3), fade = clamp(1.55 - k * 1.55), grav = { willow: 1.15, palm: .8, mum: .34, ring: .22, heart: .14, crackle: .3, two: .34 }[kind] * r * k * k * (kind === 'willow' ? 1.5 : 1);
  const ray = (an, R, w, col, tip, tail) => { const D = d => [x + Math.cos(an) * R * d, y + Math.sin(an) * R * d + grav * Math.sqrt(Math.max(0, d))], d1 = e, d0 = Math.max(0, e - tail); g.globalAlpha = fade; g.strokeStyle = col; g.lineWidth = Math.max(1.6, w * (1 - k * .55)); g.beginPath(); for (let i = 0; i <= 5; i++) { const p = D(lerp(d0, d1, i / 5)); i ? g.lineTo(...p) : g.moveTo(...p); } g.stroke(); const p = D(d1); if (k < .72 || Math.sin(u * 44 + an * 9) > 0) { g.fillStyle = k > .5 ? '#ffffff' : tip; g.beginPath(); g.arc(p[0], p[1], Math.max(1.8, w * 1.05 * (1.1 - k * .55)), 0, TAU); g.fill(); } };
  if (kind === 'mum' || kind === 'two') { const n = r > 260 ? 40 : 30; for (let i = 0; i < n; i++) ray(i / n * TAU + hash(sd) * 3, r * (.9 + .16 * hash(i * 3.3 + sd)), r * .027, c1, c2, .3 + .34 * (1 - k)); for (let i = 0; i < n * .55; i++) ray(i / (n * .55) * TAU + hash(sd + 5) * 3, r * .56, r * .023, kind === 'two' ? c3[0] : c2, '#fff', .34); }
  if (kind === 'willow') for (let i = 0; i < 30; i++) ray(i / 30 * TAU + hash(sd) * 3, r * (.8 + .3 * hash(i * 1.7 + sd)), r * .021, i % 3 ? '#ffcf5a' : '#ff9d3a', '#fff3b0', .75);
  if (kind === 'palm') for (let i = 0; i < 11; i++) ray(-PI / 2 + (i / 10 - .5) * 4.4 + .1 * hash(i + sd), r * (.85 + .25 * hash(i * 5 + sd)), r * .052, c1, c2, .62);
  if (kind === 'ring') { for (let i = 0; i < 26; i++) { const an = i / 26 * TAU, d = r * e, px = x + Math.cos(an) * d, py = y + Math.sin(an) * d * .42 + Math.cos(an) * d * .22 + grav; g.globalAlpha = fade; g.fillStyle = i % 2 ? c1 : '#fff'; g.beginPath(); g.arc(px, py, Math.max(2, r * .036 * (1 - k * .5)), 0, TAU); g.fill(); } for (let i = 0; i < 16; i++) ray(i / 16 * TAU + 1, r * .52, r * .022, c3[0], c3[1], .4); }
  if (kind === 'heart') for (let i = 0; i < 34; i++) { const a = i / 34 * TAU, hx = 16 * Math.sin(a) ** 3 / 17, hy = -(13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a)) / 17, an = Math.atan2(hy, hx); ray(an, r * Math.hypot(hx, hy), r * .04, c1, '#fff', .2); }
  if (kind === 'crackle') { for (let i = 0; i < 20; i++) ray(i / 20 * TAU, r * .72, r * .014, c1, c2, .3); for (let i = 0; i < 70; i++) { const an = hash(i * 3.7 + sd) * TAU, d = r * (.35 + .75 * hash(i * 9.1 + sd)) * e, on = Math.sin(u * 30 + i * 7) > .1 && k > .18; if (!on) continue; const px = x + Math.cos(an) * d, py = y + Math.sin(an) * d + grav, z = r * .035 * (1 - k * .6); g.globalAlpha = fade; g.strokeStyle = i % 3 ? '#fff' : c1; g.lineWidth = Math.max(1.5, z * .5); g.beginPath(); g.moveTo(px - z, py); g.lineTo(px + z, py); g.moveTo(px, py - z); g.lineTo(px, py + z); g.stroke(); } }
  if (u < .12) { g.globalAlpha = 1; g.fillStyle = '#fff'; g.beginPath(); g.arc(x, y, r * .11 * (1 - u / .12) + 5, 0, TAU); g.fill(); } g.restore();
}
export function comet(x0, y0, x1, y1, u, d = .75, col = '#ffe9a8') { if (u < 0 || u > d) return; const g = Tn.g, k = eo(u / d), P = q => [lerp(x0, x1, q) + Math.sin(q * 26 + x0) * 3, lerp(y0, y1, q)]; g.save(); raw(g); g.lineCap = 'round'; for (let i = 0; i < 6; i++) { const a = P(Math.max(0, k - .02 * i * (1 - k * .6) * 2)), b = P(Math.max(0, k - .02 * (i + 1) * (1 - k * .6) * 2)); g.globalAlpha = .9 - i * .14; g.strokeStyle = i < 2 ? '#fff' : col; g.lineWidth = 8 - i; g.beginPath(); g.moveTo(...a); g.lineTo(...b); g.stroke(); } g.restore(); }
// list: [time it opens, kind, x, y, r, colour]; base: the height the shells are fired from
export const show = (t, list, base = 1400) => { list.forEach(([t0, k, x, y, r, c], i) => { if (t < t0 - .8 || t > t0 + 3.4) return; if (base) comet(x + (hash(i * 3) - .5) * 160, base, x, y, t - t0 + .75); shell(k, x, y, r, t - t0, c, i * 3.7 + 1); }); };
// a programme: n shells from t0 to t1 over the box [x0, y0, x1, y1]; r between ra and rb
const KINDS = ['mum', 'two', 'willow', 'ring', 'crackle', 'palm', 'mum', 'heart'];
export const programme = (sd, t0, t1, n, [x0, y0, x1, y1], ra = 170, rb = 330, cols = null) => [...Array(n)].map((_, i) => [lerp(t0, t1, (i + .5 * hash(i + sd)) / n), KINDS[Math.floor(hash(i * 5.3 + sd) * KINDS.length)], lerp(x0, x1, (i * .618 + hash(sd)) % 1), lerp(y0, y1, hash(i * 7.9 + sd)), lerp(ra, rb, hash(i * 2.3 + sd)), cols ? cols[i % cols.length] : Math.floor(hash(i * 9.7 + sd) * FC.length)]);
export const lightOf = (t, list) => { let a = 0, c = '#ffd23f', b = 0; for (const [t0, , , , r, k] of list) { const u = t - t0; if (u >= 0 && u < 1) { const v = (1 - u) * Math.min(1, r / 260); a += v; if (v > b) { b = v; c = FC[k % FC.length][0]; } } } return [Math.min(1, a), c]; };
export const litBy = (t, list, base = '#ffd9a0') => { const [a, c] = lightOf(t, list); return { shade: 'rgba(16,14,60,.34)', dir: 1, from: .45, to: 1.05, rim: { col: a > .12 ? c : base, w: 9 } }; };

// ———————————————— clocks. At midnight both hands point up: every clock on earth has its hands in the air ————————————————
// up: 0 … 1, how far the hands have come to the top; m0: where the minute hand waits before that (radians from 12)
export function clockMan(x, y, r, t, { up = 0, rim = '#f3bf3f', face = '#fffaf0', col = '#2b2440', o = 0, sm = .7, m0 = -.42, h0 = -1.0, happy = 0, look = [0, 0], glove = '#ffffff' } = {}) {
  group(x, y, 0, r / 100, r / 100, () => {
    shape(ell(0, 0, 116, 116, 50), { fill: rim, lw: 9 }); shape(ell(0, 0, 100, 100, 46), { fill: face, lw: 7, shade: () => flat(ell(-24, 34, 130, 120, 40), face) });
    for (let i = 0; i < 12; i++) { const a = i / 12 * TAU, l = i % 3 ? 8 : 15; st([[Math.sin(a) * (92 - l), -Math.cos(a) * (92 - l)], [Math.sin(a) * 91, -Math.cos(a) * 91]], col, i % 3 ? 5 : 8); }
    for (const k of [-1, 1]) { if (happy) stroke(arc(k * 36, 8, 17, 16, PI * 1.06, PI * 1.94, 12), 7); else eye(k * 36, 4, 21, 24, { look, pupil: 5.5, skin: face, lw: 5 }); flat(ell(k * 62, 34, 13, 8, 12), '#f7a48f'); } mouth(0, 44, 46, { o, sm });
    const w = up >= 1 ? .07 * Math.sin(t * 13) : 0; for (const [a0, a1, l, z, lw] of [[h0, -.26, 62, 17, 15], [m0, .26, 92, 19, 13]]) { const a = lerp(a0, a1, up) + w, X = Math.sin(a), Y = -Math.cos(a); stroke([[0, 0], [X * l, Y * l]], lw + 9); st([[0, 0], [X * l, Y * l]], col, lw); hand(X * (l + z * .4), Y * (l + z * .4), Math.atan2(Y, X), z, glove, up > .6 ? 'open' : 'fist', 5); } shape(ell(0, 0, 11, 11, 16), { fill: rim, lw: 5 });
  });
}

export { bridge } from '../engine/caurong.js';

// ———————————————— the duck of the series in flight, seen from the side, looking to the right. Origin: the middle of its body ————————————————
export const BEAK = [330, -150];   // where its beak closes
export const DUCK = ['#fffdf4', '#d6dae8', '#ff9a2a', '#e26a1a'];
// under(): what is drawn behind the body but before the far side is covered (the rider); over(): her near leg; flap: wing beats a second
export function vitBay(t, { o = 0, look = [.4, 0], happy = false, closed = false, brow = 0, flap = 2.7, glide = 0, hat, goggles = 1, tired = 0, under, over, blink = true } = {}) {
  const [c, cS, b1, b2] = DUCK, ph = t * flap * TAU, w = Math.sin(ph), sy = lerp(lerp(-.62, 1.02, (w + 1) / 2), .5 + .1 * w, glide), lift = -8 * Math.cos(ph), bl = blink && !happy && !closed && (t * .7) % 1 > .955;
  const wing = (x, y, far) => { push(); translate(x, y); rotate((far ? .16 : -.05) + .12 * Math.cos(ph)); scale(far ? .86 : 1, Math.abs(sy) < .1 ? .1 * Math.sign(sy || 1) : sy); shape(sp([[-78, 8], [-150, -96], [-236, -196], [-262, -262], [-206, -252], [-198, -300], [-146, -276], [-122, -318], [-78, -280], [-44, -306], [-12, -250], [30, -150], [66, -40], [40, 16]], true, 6), { fill: far ? cS : c, lw: 9, shade: far ? undefined : () => { flat(sp([[-90, 20], [-150, -80], [-60, -70], [70, -30], [50, 30]]), cS); for (const [a, b_] of [[-186, -236], [-134, -262], [-68, -262]]) st(quad([a, b_], [a * .72, b_ * .62], [a * .3 - 20, b_ * .24], 10), cS, 7); } }); pop(); };
  push(); translate(0, lift); wing(20, -56, true);
  for (const k of [0, 1]) { const x = -84 - k * 26, y = 44 + k * 6; stroke([[x, y], [x - 66, y + 34]], 17); st([[x, y], [x - 66, y + 34]], b1, 8); shape(sp([[x - 58, y + 22], [x - 118, y + 26], [x - 132, y + 46], [x - 108, y + 52], [x - 60, y + 46]]), { fill: b1, lw: 6 }); }
  shape(sp([[-150, -34], [-214, -92], [-262, -112], [-244, -72], [-272, -44], [-222, -22], [-150, 26]]), { fill: c, lw: 9, shade: () => flat(sp([[-280, -40], [-150, -10], [-150, 40], [-280, 20]]), cS) });
  under?.();
  shape(noodle([112, -30], [214, -132], -26, 116, 82), { fill: c, lw: 9 });
  shape(sp([[-176, -8], [-140, -66], [-40, -92], [74, -84], [150, -40], [158, 14], [104, 56], [0, 74], [-104, 54]]), { fill: c, lw: 9, shade: () => flat(sp([[-190, 6], [-60, 38], [80, 30], [170, -10], [170, 90], [-190, 90]]), cS) });
  fillOnly(noodle([96, -26], [206, -124], -26, 98, 66), c, { boil: .5 });
  shape(ell(226, -164, 70, 64, 32), { fill: c, lw: 9, shade: () => flat(sp([[140, -140], [226, -112], [300, -140], [300, -80], [140, -80]]), cS) });
  st(quad([160, -122], [196, -86], [246, -104], 10), INK, 25); st(quad([160, -122], [196, -86], [246, -104], 10), '#e0341f', 14); { const f = k => 14 * Math.sin(t * 13 - k); shape(sp([[168, -112], [110, -120 + f(0)], [44, -146 + f(1.2)], [52, -118 + f(1.2)], [104, -92 + f(.4)], [166, -92]]), { fill: '#e0341f', lw: 6 }); }
  if (o > .08) shape(sp([[278, -138], [336, -134], [324, -122 + 34 * o], [284, -112 + 30 * o]], true, 5), { fill: b2, lw: 7 }); shape(sp([[276, -186], [304, -178], [346, -156], [350, -142], [330, -134], [278, -136]], true, 6), { fill: b1, lw: 8, shade: () => flat(sp([[270, -146], [360, -148], [360, -120], [270, -120]]), b2) }); dot(312, -160, 4.5);
  if (happy) stroke(arc(238, -172, 24, 20, PI * 1.05, PI * 1.95, 12), 9); else if (closed || bl) stroke(arc(238, -176, 23, 11, .3, PI - .3, 10), 8.5); else { eye(240, -176, 25, 28, { look, pupil: 8, lid: tired * .5, skin: c, lw: 6.5 }); if (brow) st([[212, -214 + brow * 8], [264, -214 - brow * 8]], INK, 8); }
  flat(ell(206, -140, 15, 10, 12), '#f9b59a');
  if (goggles) { st(arc(226, -164, 71, 65, -PI * .98, -PI * .3, 12), INK, 20); st(arc(226, -164, 71, 65, -PI * .98, -PI * .3, 12), '#7a4a2a', 11); shape(ell(262, -224, 27, 22, 18, 0), { fill: '#8fe0ff', lw: 8, shade: () => flat(ell(254, -230, 11, 8, 10), '#ffffff') }); }
  hat?.(214, -190); over?.(); wing(-34, -52, false); pop(); return lift;
}
