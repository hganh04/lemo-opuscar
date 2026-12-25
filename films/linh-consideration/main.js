// Linh đi thực tập · Tập 4: Consideration — acting, cameras, titles, subtitles and sound events for every shot
import { clamp, lerp, seg, ss, eo, ei, eio, back, hash, TAU } from '/core/lib.js';
import { W, H, INK, S, init, frame, g, push, pop, translate, rotate, scale, reset, shape, fillOnly, stroke, ell, arc, spline, rr, rect, noodle, quad, dot, text, st, flat, sp, weight, group, alpha, screenRect } from './engine/toon.js';
import { person, snail, milktea, hand, C, DIMS } from './engine/chars.js';
import * as R from './engine/room.js';
import * as Wd from './engine/worlds.js';
import { q, PLAN, build, WIPES, TAGS } from './story.js';

init(document.getElementById('c'));
const J = async (f, d) => { try { const r = await fetch(f); if (r.ok) return await r.json(); } catch (e) { } return d; };
const LINES = await J('lines.json', []), LINE = Object.fromEntries(LINES.map(l => [l.id, l]));
const DURS = await J('voice/dur.json', {}), LIPS = await J('voice/lips.json', {});
const capOf = l => l.cap || l.say; for (const l of LINES) DURS[l.id] ??= +(capOf(l).length * .068 + .25).toFixed(2);
const { SH, VO, DUR } = build(DURS);
const vEnd = id => VO[id] + DURS[id], inV = (id, u) => VO[id] + DURS[id] * u;

// ———————————————— helpers ————————————————
function talk(who, t) {
  const tq = q(t);
  for (const [id, t0] of Object.entries(VO)) { const w = LINE[id].who; if (w !== who && !(who === 'thay' && w === 'vua')) continue;
    if (tq >= t0 - .02 && tq < t0 + DURS[id]) { const k = Math.max(0, Math.floor((tq - t0) * 24)), L = LIPS[id]; const av = (A, r) => { let s = 0, n = 0; for (let i = -r; i <= r; i++) { s += A[k + i] ?? 0; n++; } return s / n; };
      // four clean mouth shapes, chosen from the smoothed voice: a mouth that follows every wobble of the signal looks broken
      const v = L ? av(L.o, 1) : .5 + .5 * Math.sin(tq * 21), o = v < .13 ? 0 : v < .4 ? .3 : v < .72 ? .62 : 1, b = L ? av(L.b, 3) : .5; return { on: true, o, w: (b > .4 ? 1.1 : .84) - (o === 1 ? .06 : 0), t0, k: ss(clamp(Math.min((tq - t0) / .25, (t0 + DURS[id] - tq) / .25))) }; } }
  return { on: false, o: 0, w: 1 };
}
const blinkOf = (t, n, off = 0) => { const k = Math.floor(t * 12) + off; return k % n === 0 || (k % n === 1); };
const mix = (a, b, u) => a.map((x, i) => lerp(x, b[i], u));
// arm keyframes: [[time, [hx, hy, bend]], …] with eased in-betweens, stepped on twos
const armK = (t, keys, o = {}) => { const tq = q(t); let v = keys[0][1]; for (let i = 1; i < keys.length; i++) { const [a, A] = keys[i - 1], [b, B] = keys[i]; if (tq >= b) v = B; else if (tq > a) { v = mix(A, B, ss((tq - a) / (b - a))); break; } } return { h: [v[0], v[1]], bend: v[2], ...o }; };
// free hands move from pose to pose and rest there; they never wave about on a sine
const GEST = [[34, 92], [58, 34], [44, 70], [66, 8], [40, 84], [62, 46]];
function gesture(tq, t0, off, side, k) {
  const P = .82, i = Math.floor((tq - t0) / P), u = ss(clamp(((tq - t0) / P - i) / .34)), g_ = n => n < 0 ? [14, 140] : GEST[(n + off) % GEST.length], a = mix(g_(i - 1), g_(i), u), r = mix([14, 140], a, k); return { h: [side * r[0], r[1]], pose: k > .4 ? 'open' : 'relax' };
}
function base(who, t, n, off, o) {
  const m = o.noTalk ? { on: false, o: 0, w: 1 } : talk(who, t), tq = q(t), M = o.mouth || {};
  // a pose with sq: 1 is a deliberate freeze
  const still = o.sq === 1, live = still ? 0 : 1, G = m.on && !still && !o.back && !o.sit ? m.k : 0, P = { who, t, blink: !o.happy && !o.noBlink && blinkOf(t, n, off), sq: 1 + .006 * Math.sin(tq * 2.4 + off), ...o };
  if (G > 0 && !o.armL) P.armL = gesture(tq, m.t0, off, -1, G);
  if (G > 0 && !o.armR && !o.kneel) P.armR = gesture(tq, m.t0 - .3, off + 2, 1, G);
  return { ...P, lean: (o.lean || 0) + live * .01 * Math.sin(tq * 1.4 + off), turn: (o.turn ?? .35) + live * .04 * Math.sin(tq * .9 + off), headTilt: (o.headTilt || 0) + (m.on ? live * m.k * .022 * Math.sin(tq * 2.6 + off) : 0),
    mouth: m.on ? { o: Math.min(1.2, m.o * (o.loud ?? 1)), w: m.w * (M.w && M.w > 1 ? M.w : 1), sm: (M.sm ?? .3) * (m.o > .5 ? .5 : .8), skew: (M.skew || 0) * .5 } : M };
}
const Linh = (t, o = {}) => base('linh', t, 34, 3, { mouth: { sm: .6 }, ...o });
const Khoa = (t, o = {}) => base('khoa', t, 41, 17, { mouth: { sm: .5 }, ...o });
const Minh = (t, o = {}) => base('minh', t, 37, 26, { mouth: { sm: .6 }, ...o });
const Thay = (t, o = {}) => base('thay', t, 46, 9, { lid: .44, look: [.2, .1], ...o, mouth: { sm: -.3, ...(o.mouth || {}) } });
let LEVEL = .8;
// thầy's cup. k 0: in front of the chest, 1: the straw is between his lips (person() works out where that is)
const CUP = (o = {}) => ({ h: [0, 0], pose: 'grip', cup: { k: 0, level: LEVEL, ...o } });
const SIP = (o = {}) => CUP({ k: 1, suck: 1, ...o });
const cupArm = (t, a, b) => { const tq = q(t), k = ss(clamp((tq - a) / .42)) * (1 - ss(clamp((tq - b) / .42))); return { ...CUP({ k, suck: k > .97 ? clamp((tq - a - .42) / .25) : 0 }), k }; };
// arm that reaches a world point on the wall (3D room)
const reach = (who, x, z, wx, wy, side = 1, f = 1, o = {}) => { const D = DIMS[who], L = who === 'thay' ? 1.25 : 1, sx = side * D.sh * .92, sy = -(D.leg + D.tor) + 34; return { h: [((wx - x) * R.U * f - sx) / L, (-wy * R.U - sy) / L], bend: 0, ...o }; };
const touch = (who, x, z, y, face, pt, side, o = {}) => { const D = DIMS[who], L = who === 'thay' ? 1.25 : 1, a = R.P3(x, y, z), b = R.P3(...pt), s = a[2] / R.U; return { h: [((b[0] - a[0]) / s * face - side * D.sh * .92) / L, ((b[1] - a[1]) / s + D.leg + D.tor - 34) / L], ...o }; };
// both hands on the desk of somebody in the front row, seen from the front; dx: how far from the middle of the body, metres
const onDesk = (who, y, face, dx, o = {}, dz = 2.95) => { const [x, z] = R.SEAT(...R.MAIN[who]); return [-1, 1].map(side => touch(who, x, z, y, face, [x - side * face * dx, R.TB + .02, dz], side, o)); };
const mixArm = (a, b, u) => ({ ...b, h: mix(a.h, b.h, u) });
// chin on the fist, elbow towards the desk
const THINK = { h: [4, -16], e: [26, 50], pose: 'fist', ang: -1.5 }, THINKHEAD = { headDy: 34, headTilt: .1 };
const walk = (t, amp = 26, w = 11) => { const a = q(t) * w; return { legL: [Math.sin(a) * amp, -Math.max(0, Math.cos(a)) * 16], legR: [-Math.sin(a) * amp, -Math.max(0, -Math.cos(a)) * 16], bob: -Math.abs(Math.sin(a)) * 7 }; };
const landSq = (t, tl) => { const u = t - tl; return u < 0 || u > .6 ? 1 : 1 - .24 * Math.exp(-u * 8) * Math.cos(u * 27); };

// on-screen text registers itself for the reading-time check
let TX = [];
function lbl(id, str, x, y, o = {}) {
  const f = o.font || '800 50px "Baloo 2"'; g.setTransform(1, 0, 0, 1, 0, 0); g.font = f; const w = g.measureText(str).width, z = +f.match(/(\d+(?:\.\d+)?)px/)[1];
  text(o.show ?? str, x, y, { ...o, font: f }); const ax = o.align === 'left' ? 0 : -w / 2;
  if (id) TX.push({ id, text: str, x0: x + ax, y0: y - z / 2, x1: x + ax + w, y1: y + z / 2, ...(o.pass ? { pass: true } : {}) });
}
const BG = z => `400 ${z}px Bungee`, BA = z => `800 ${z}px "Baloo 2"`;
const popS = (t, t0, d = .24) => t < t0 ? 0 : back(clamp((q(t) - t0 + .083) / d), 2);

// ———————————————— the class ————————————————
const mood = {
  idle: t => n => ({ look: [Math.sin(q(t) * .7 + n) * .3, 0] }),
  gasp: (t, t0) => n => { const k = eo(seg(q(t), t0 + hash(n) * .12, t0 + .2 + hash(n) * .12)); return { eyeS: 1 + .2 * k, pupil: 5.5 - 1.5 * k, brow: k, browUp: k, mouth: { o: .75 * k, sm: -.2, w: .75 }, y: .05 * k * Math.exp(-seg(t, t0, t0 + 1) * 3), headTilt: (hash(n + 3) - .5) * .12 * k }; },
  laugh: t => n => { const a = Math.sin(q(t) * 17 + n * 2); return { happy: true, mouth: { o: .75 + .25 * a, sm: 1, w: 1.15 }, headTilt: Math.sin(q(t) * 5 + n) * .1, y: .018 * a, sq: 1 + .025 * a }; },
  cheer: t => n => { const a = Math.abs(Math.sin(q(t) * 8 + n)); return { happy: true, mouth: { o: 1, sm: 1, w: 1.2 }, y: .03 + a * .17, armR: { h: [98, -86 - a * 18], pose: hash(n) > .5 ? 'fist' : 'open' }, armL: { h: [-98, -92 - a * 14], pose: hash(n + 5) > .5 ? 'fist' : 'open' }, sq: 1 + a * .04 }; },
  storm: t => n => ({ brow: .8, eyeS: 1.06, look: [-.8, 0], mouth: { sm: -.5 } }),
};
// a student at the front desk; with arms on the table they are drawn over it
const seat = (who, P, { y = 0 } = {}) => { const [x, z] = R.SEAT(...R.MAIN[who]); const mk = { linh: Linh, khoa: Khoa, minh: Minh }[who]; const Q = mk(P.t, { sit: true, ...P }); return P.desk ? [R.actor(x, z, { ...Q, noArms: true }, y), { x, z: R.ROWS[0] + .1, draw: () => R.put(x, z, { ...Q, only: 'arms' }, y) }] : [R.actor(x, z, Q, y)]; };

const chalkCol = '#f2f7ee';
const L1 = 'No consideration,', L2 = 'no contract.';
let F1 = '700 45px "Baloo 2"';
function board(o = {}) {   // local units: 1 m = 100, the board is 420 × 150
  return () => {
    text('LUẬT HỢP ĐỒNG · BUỔI 4', 14, 16, { font: '700 15px "Baloo 2"', fill: '#a9d3c0', align: 'left' }); st([[14, 27], [178, 27]], '#a9d3c0', 2.5);
    const p = o.p ?? 1, n = Math.round(p * (L1.length + L2.length)), smudge = o.wiped ?? 0, fade = o.fade ?? 1;
    alpha(fade, () => { text(L1.slice(0, n), 16, 72, { font: F1, fill: chalkCol, align: 'left' }); if (n > L1.length) text(L2.slice(0, n - L1.length), 16, 117, { font: F1, fill: chalkCol, align: 'left' }); });
    if (p >= 1 && fade > .5) st(spline([[18, 140], [90, 137], [200, 142], [264, 138]], false), '#ffd36a', 5);
    if (o.residue) { const pts = []; for (let i = 0; i <= 90; i++) { const u = i / 90, a = u * 3.2 * TAU, r = 66 * (1 - u * .94); pts.push([210 + Math.cos(a) * r, 74 + Math.sin(a) * r]); } st(pts, 'rgba(236,240,235,.5)', 7); }
    if (smudge) { flat(rect(6, 36, Math.max(0, smudge - 6), 106), R.PALR.board); for (let i = 0; i < 7; i++) if (30 + i * 60 < smudge) st(quad([14 + i * 60, 50 + (i % 2) * 40], [40 + i * 60, 90], [30 + i * 60, 130 - (i % 2) * 30], 8), 'rgba(200,225,212,.18)', 26); }
    o.extra?.();
  };
}
const items = (...a) => a.flat();
const PC = [2.65, 1.76];   // centre of the chalk circle on the board

// ———————————————— shots ————————————————
const D_ = {};
D_.slam = (t, tq, s) => {
  const u = t - s.t0, hit = .17, k = eio(seg(u, .25, 1.6));
  R.cam3(2.81, lerp(1.16, 1.34, k), lerp(1.78, 1.4, k), Math.PI, lerp(-.02, -.11, k), 1380, { shake: u > hit ? 26 * Math.exp(-(u - hit) * 9) : 0, t });
  const up = u < hit ? 1 - ei(u / hit) : 0, jolt = u > hit ? Math.exp(-(u - hit) * 7) * .04 : 0;
  const dk = onDesk('linh', .1 + jolt, -1, .27, { pose: 'fist' }), arms = [-1, 1].map((sd, i) => mixArm(dk[i], { h: [sd * 88, -84], pose: 'fist' }, up));
  R.classroom(t, { rows: 3, extra: n => ({ ...(u > hit ? { eyeS: 1.12, look: [n % 2 ? .6 : -.6, 0], brow: .6 } : {}), y: jolt * hash(n) }), items: items(
    seat('linh', { t, desk: true, face: -1, turn: .1, brow: -1, lean: -.05, noBlink: true, loud: 1.45, mouth: { sm: -.3, o: .5 }, armR: arms[1], armL: arms[0], look: [0, 0] }, { y: .1 + jolt }),
    seat('khoa', { t, face: 1, look: [.6, 0], turn: .7, brow: .5, eyeS: 1.08 }, { y: jolt }), seat('minh', { t, face: -1, look: [.6, 0], turn: .7, brow: .5 }, { y: jolt })) });
};
D_.sip = (t, tq, s) => {
  const u = t - s.t0, k = ss(seg(u, 0, s.d)); R.cam3(3.05, 1.5, lerp(3.15, 2.8, k), 0, .015, 1450);
  LEVEL = lerp(.86, .78, seg(u, .1, .7));
  const a = cupArm(t, s.t0 - .5, s.t0 + .55), shrug = popS(t, inV('a2', .42), .3) * (1 - seg(tq, inV('a2', .95), vEnd('a2') + .2));
  R.classroom(t, { from: 1, rows: 1, board: board({ p: 0 }), items: [R.actor(3.05, 1.05, Thay(t, { face: 1, turn: .1, lid: a.k > .5 ? .62 : .46, look: [0, a.k > .5 ? .5 : 0], browUp: shrug * .7, armR: a, armL: { h: mix([-14, 150], [-70, 34], shrug), pose: shrug > .4 ? 'open' : 'relax' }, mouth: { sm: -.3 } }))] });
};
D_.gasp = (t, tq, s) => {
  const u = t - s.t0, k = eio(seg(u, 0, s.d)); R.cam3(lerp(4.9, 4.5, k), lerp(2.65, 2.1, k), .55, Math.PI, lerp(-.3, -.23, k), 900);
  const m = mood.gasp(t, s.t0 + .05), M = n => ({ ...m(n) });
  R.classroom(t, { extra: m, items: items(seat('linh', { t, ...M(1), y: 0 }), seat('khoa', { t, ...M(2), y: 0 }), seat('minh', { t, ...M(3), y: 0 }), R.actor(5.2, 2.05, Thay(t, { back: true, armR: CUP() }))) });
};
D_.sue = (t, tq, s) => {
  const u = t - s.t0, hit = VO.a3 + .1; R.cam3(2.81, 1.36, lerp(1.7, 1.5, eo(seg(u, 0, .3))), Math.PI, -.05, 1500, { shake: t > hit ? 12 * Math.exp(-(t - hit) * 3) : 0, t });
  const arm = armK(t, [[s.t0, [20, 60, 20]], [s.t0 + .1, [10, 20, 30]], [s.t0 + .28, [132, -44]], [s.t1, [136, -48]]], { pose: 'point' });
  R.classroom(t, { rows: 3, extra: mood.gasp(t, s.t0 - 1), items: items(seat('linh', { t, face: -1, turn: -.05, brow: -1, noBlink: true, loud: 1.6, eyeS: 1.08, headTilt: -.05, mouth: { sm: -.4 }, armR: arm, armL: { h: [-26, 118], pose: 'fist' } }, { y: .14 }), seat('khoa', { t, face: 1, turn: .8, look: [.8, 0], brow: 1, mouth: { o: .4, w: .6 } }), seat('minh', { t, face: -1, turn: .8, look: [.8, 0], brow: 1, mouth: { o: .4, w: .6 } })) });
};
D_.calm = (t, tq, s) => {
  const u = t - s.t0; R.cam3(3.1, 1.63, 2.5, 0, .02, 1700); const lift = popS(t, inV('a4', .55), .3);
  R.classroom(t, { from: 1, rows: 1, board: board({ p: 0 }), items: [R.actor(3.1, 1.05, Thay(t, { turn: .15, lid: .52, browUp: lift * .6, headTilt: -.04, armL: CUP(), armR: { h: mix([14, 130], [44, -30], lift), pose: 'grip', behind: (x, y) => { push(); translate(x + 4, y); rotate(.25); shape(rr(-6, -62, 12, 60, 4), { fill: '#fff', lw: 4.5 }); pop(); } }, mouth: { sm: .25, skew: .5 } }))] });
};
const chalkX = p => { const n = p * (L1.length + L2.length); return n < L1.length ? 16 + n * 21.4 : 16 + (n - L1.length) * 21.6; }, chalkY = p => p * (L1.length + L2.length) < L1.length - .01 ? 72 : 117;
D_.write = (t, tq, s) => {
  const p0 = L1.length / (L1.length + L2.length), w_ = clamp((tq - s.t0 - .1) / (vEnd('a5') - s.t0 - .1)), p = lerp(p0, 1, w_), k = eio(seg(t, vEnd('a5') - .35, vEnd('a5') + .55)), cx = R.BOARD.x0 + chalkX(p) / 100, cy = R.BOARD.y1 - chalkY(p) / 100;
  R.cam3(lerp(lerp(1.75, 3.35, w_), 2.86, k), lerp(1.66, 2.14, eo(k * 1.6)), lerp(3.0, 5.7, k), 0, lerp(.02, -.055, k), lerp(1300, 1220, k));
  const tip = 0, done = tq > vEnd('a5') + .12, wob = Math.sin(tq * 38) * .03, tx = done ? lerp(cx + .8, 4.92, ss(seg(tq, vEnd('a5') + .1, vEnd('a5') + .6))) : cx + .56;
  R.classroom(t, { board: board({ p }), from: 0, rows: 1, extra: n => (n % 8 < 5 ? null : mood.idle(t)(n)), items: items(seat('linh', { t, back: true }), seat('khoa', { t, back: true }), seat('minh', { t, back: true }),
    R.actor(tx, .62, done ? Thay(t, { face: -1, turn: .1, armR: { h: [78, -34], pose: 'point' }, armL: CUP(), mouth: { sm: .2, skew: .4 } }) : Thay(t, { back: true, ...(w_ > .02 && w_ < .97 ? walk(t, 16, 10) : {}), bob: 0, armL: reach('thay', tx, .62, cx + .05, cy - tip - .03 + wob, -1, 1, { pose: 'grip', behind: (x, y) => { push(); translate(x - 6, y - 8); rotate(-.6); shape(rr(-6, -30, 12, 40, 4), { fill: '#fff', lw: 4.5 }); pop(); } }), armR: CUP() }), done ? 0 : tip)) });
};
D_.guess = (t, tq, s) => {
  const u = t - s.t0, k = ss(seg(u, 0, s.d)); R.cam3(2.81, 1.36, lerp(1.62, 1.42, k), Math.PI, -.04, 1650);
  const smug = tq > inV('a6', .55);
  R.classroom(t, { rows: 3, extra: n => n === 10 ? null : ({ look: [n % 2 ? .5 : -.5, 0] }), items: items(seat('linh', { t, face: -1, turn: lerp(.5, 0, k), ...THINKHEAD, headTilt: lerp(.12, .04, smug ? 1 : 0), look: smug ? [0, 0] : [.5, -.8], brow: smug ? .3 : .6, browUp: .5, mouth: { sm: smug ? .9 : .2 }, armR: THINK, armL: { h: [-22, 96], pose: 'relax' } }), seat('khoa', { t, face: 1, turn: .8, look: [.8, 0], lid: .35, mouth: { sm: -.3 } }), seat('minh', { t, face: -1, turn: .8, look: [.8, 0], brow: .7, mouth: { sm: -.7, w: .8 } })) });
  for (let i = 0; i < 3; i++) { const v = seg(u, .05 + i * .16, .4 + i * .16); if (v > 0 && !smug) { reset(); group(250 + i * 290, 420 - i % 2 * 90 - v * 20, (i - 1) * .16, back(v, 2), null, () => text('?', 0, 0, { font: BG(130), fill: '#ffd36a', outlineW: 18 })); } }
};
D_.title = (t, tq, s) => {
  const u = t - s.t0, k = eio(seg(u, 0, 1.4)); R.cam3(lerp(2.9, 4.4, k), lerp(1.5, 2.45, k), lerp(1.3, .4, k), Math.PI, lerp(-.1, -.34, k), lerp(1300, 880, k));
  const m = mood.laugh(t); R.classroom(t, { extra: m, items: items(seat('linh', { t, turn: .1, brow: 1, low: .1, sweat: t, mouth: { sm: -.9, w: .8 }, look: [Math.sin(tq * 6) * .7, .1], sq: .97 }), seat('khoa', { t, ...m(2), y: 0, headTilt: -.2 }), seat('minh', { t, ...m(5), y: 0, headTilt: .2 })) });
  titleArt(t, s.t0 + .28, 1 - ei(seg(t, s.t1 - .2, s.t1)));
};
function titleArt(t, t0, out = 1) {
  if (t < t0) return; const a = popS(t, t0, .25), b = popS(t, t0 + .3, .25); reset(); translate(540, 470); scale(out, out); push(); scale(a); rotate(-.045);
  const pl = sp([[-470, -170], [-300, -206], [0, -190], [320, -214], [474, -160], [488, 20], [462, 160], [200, 176], [-120, 164], [-440, 184], [-486, 40]]);
  push(); translate(14, 18); fillOnly(pl, INK); pop(); shape(pl, { fill: '#2b3f9b', lw: 11 });
  for (const [dx, dy, f, o] of [[10, 11, '#f47a20', 24], [0, 0, '#fff6dd', 24]]) { text('LINH ĐI', dx, -92 + dy, { font: BG(148), fill: f, outlineW: o }); text('THỰC TẬP', dx, 66 + dy, { font: BG(148), fill: f, outlineW: o }); }
  pop(); push(); translate(0, 238); scale(b); rotate(.02); shape(rr(-440, -52, 880, 104, 26), { fill: '#ffd23f', lw: 9 }); text('TẬP 4: CONSIDERATION', 0, 4, { font: BG(60), fill: INK }); pop();
  for (const [x, y, r, i] of [[-470, -230, 40, 0], [480, -236, 30, 1], [500, 200, 36, 2]]) Wd.star4(x, y, r * b * (1 + .22 * Math.sin(tq_(t) * 7 + i * 2)), '#ffe27a');
  TX.push({ id: 'title', text: 'LINH ĐI THỰC TẬP TẬP 4: CONSIDERATION', x0: 70, y0: 290, x1: 1010, y1: 770 });
}
const tq_ = q;
D_.circle = (t, tq, s) => {
  const u = t - s.t0, k = eio(seg(u, .5, s.d)); R.cam3(lerp(3.35, 2.85, k), lerp(1.55, 1.62, k), lerp(3.1, 3.7, k), 0, .02, 1300);
  const t1 = inV('b1', .36), p = seg(tq, t1, s.t1 - .05), x = 3.74, rim = [PC[0] + .66, PC[1]];
  const no = tq < t1 - .25 ? Math.sin(tq * 11) * .45 * (tq > VO.b1 ? 1 : 0) : 0, tap = reach('thay', x, .75, rim[0] + .03, rim[1] - .02, 1, -1).h;
  const arm = armK(t, [[s.t0, [14, 150]], [t1 - .5, [14, 150]], [t1 - .2, [52, 30]], [t1, tap], [t1 + .4, tap], [t1 + .75, [84, 12]], [s.t1, [88, 6]]], { pose: tq > t1 + .5 ? 'open' : 'grip', behind: (a, b) => { if (tq > t1 - .4 && tq < t1 + .5) { push(); translate(a + 8, b - 10); rotate(.5); shape(rr(-6, -30, 12, 40, 4), { fill: Wd.PINK[2], lw: 4.5 }); pop(); } } });
  R.classroom(t, { from: 1, rows: 1, board: board({ extra: () => {
    const e = Wd.chalkSpiral(210, 74, 66, p, { lw: 8, a0: 0 }), f = seg(t, t1, t1 + .35); if (e && p < 1) for (let i = 0; i < 7; i++) dot(e[0] + (hash(i + Math.floor(t * 12)) - .5) * 26, e[1] + (hash(i + 3) - .3) * 30, 2.6, Wd.PINK[2]);
    if (f > 0 && f < 1) for (let i = 0; i < 6; i++) { const a = i / 6 * TAU + .3, r = 10 + f * 26; Wd.star4(276 + Math.cos(a) * r, 74 + Math.sin(a) * r, 7 * (1 - f), '#fff'); }
  } }), items: [R.actor(x, .75, Thay(t, { face: -1, turn: .1 + no, lid: .46, armR: arm, armL: CUP(), mouth: { sm: -.1 }, look: p > 0 ? [.3, 0] : [0, 0] }))] });
  if (p > .1) screenRect(Wd.PINK[0], .07 * p);
};
const FLY = [['paper', .35, 80, 1500, .9], ['extra', .45, 980, 1700, 1.5, 4], ['paper', .5, 950, 700, 1], ['chair', .55, 60, 1850, 1], ['extra', .72, 120, 1900, 1.6, 9], ['paper', .8, 560, 1950, 1.2], ['minh', .85, 1000, 1950, 1.8], ['khoa', 1.0, 90, 2050, 1.9], ['chair', 1.05, 900, 1900, 1.2], ['paper', 1.1, 300, 300, 1], ['linh', 1.22, 620, 2150, 2.0], ['extra', 1.3, 1060, 1300, 1.4, 11]];
D_.open = (t, tq, s) => {
  const u = t - s.t0, rush = ei(seg(u, 2.05, s.d)); R.cam3(lerp(2.78, PC[0], rush), lerp(1.62, PC[1], rush), lerp(lerp(3.7, 4.2, ss(seg(u, 0, .6))), .55, rush), 0, .02 * (1 - rush), 1300, { shake: 5 * seg(u, .2, .8), t });
  const op = u < .06 ? .3 : back(clamp((u - .06) / .34), 1.5), ps = 66 + 26 * ss(seg(u, .1, 1.4)), c = R.P3(PC[0], PC[1], .05), wx = lerp(4.6, 2.95, ss(seg(u, .7, 1.95))), hop = seg(u, 1.92, 2.3), gone = u > 2.3;
  R.classroom(t, { from: 1, rows: 2, empty: true, noScreen: false, board: board({ extra: () => Wd.portal(210, 74, ps * op, t) }),
    items: gone ? [] : [R.actor(lerp(wx, PC[0], hop), lerp(1.3, .3, hop), Thay(t, { face: -1, ...(hop > 0 ? {} : walk(t, 30, 12)), s: 1 - hop * .72, turn: .1, lid: .5, armR: cupArm(t, s.t0 + 1.2, s.t0 + 1.8), armL: { h: [-16, 126], bend: -12 }, rot: -hop * .5 }), lerp(0, 1.1, hop) + Math.sin(hop * Math.PI) * .3)] });
  screenRect(Wd.PINK[0], .1 * clamp(op));
  for (const [kind, d, x, y, k, sd] of FLY) {
    const v = seg(u, d, d + .95); if (v <= 0 || v >= 1) continue; const e = ei(v) * .92 + v * .08, px = lerp(x, c[0], e) + Math.sin(v * 7 + d * 9) * 60 * (1 - v), py = lerp(y, c[1], e), z = k * lerp(1, .06, e), a = v * v * 7 * (d % .2 > .1 ? 1 : -1);
    reset(); if (kind === 'paper') group(px, py, a, z * 1.1, z * 1.1 * Math.cos(v * 9), () => { shape(rect(-60, -80, 120, 160), { fill: '#fff', lw: 5 }); for (let i = 0; i < 4; i++) st([[-40, -50 + i * 30], [40 - i % 2 * 24, -50 + i * 30]], '#9aa3ad', 4); });
    else if (kind === 'chair') group(px, py, a, z, z, () => { stroke([[-60, 120], [-60, 20], [60, 20], [60, 120]], 9); shape(rr(-70, 0, 140, 30, 10), { fill: '#3d4152' }); shape(rr(-62, -130, 124, 110, 24), { fill: '#3d4152' }); });
    else person({ ...(kind === 'extra' ? { who: 'extra', seed: sd, mouth: { o: 1, sm: -.3 } } : { who: kind, mouth: { o: 1.2, sm: kind === 'linh' ? .9 : -.4, w: 1.1 } }), x: px + Math.sin(a) * 300 * z, y: py + Math.cos(a) * 300 * z, rot: -a, s: z, brow: 1, eyeS: 1.15, pupil: 4.5, armR: { h: [90, -80 + Math.sin(tq * 20) * 24], bend: 20 }, armL: { h: [-90, -70 - Math.sin(tq * 20) * 24], bend: -20 }, legL: [-30, -20], legR: [40, -10] });
  }
};

// —— world 1: the palace ——
const KING = { cape: Wd.royalCape, over: Wd.furCollar, hat: Wd.crown }, KN = { ...Wd.armour, emblem: Wd.armourMark, hat: Wd.knightHelm, flat: true };
const King = (t, o) => Thay(t, { ...KING, ...o }), Knight = (t, o) => Khoa(t, { ...KN, ...o });
D_.pWide = (t, tq, s) => {
  const u = t - s.t0, k = eio(seg(u, .3, 1.7)); Wd.cam2(540, lerp(420, 980, k), lerp(1.3, 1, k)); Wd.palace(t);
  Wd.throne(600, 1310, .95); const go = tq > VO.c1 - .15, a = popS(t, VO.c1 - .1, .3), pump = talk('thay', t).o * 14;
  person(King(t, { x: 600, y: 1212, s: 1.12, face: -1, turn: .2, lid: go ? .05 : .4, browUp: go ? .7 : 0, loud: 1.4, headTilt: -.04 * a, armR: { h: mix([16, 120], [96, -52 - pump], a), bend: lerp(12, -22, a), pose: 'open' }, armL: { h: mix([-16, 120], [-96, -52 - pump], a), bend: lerp(-12, 22, a), pose: 'open' }, mouth: { sm: .5 } }));
  person(Knight(t, { x: 190, y: 1500, s: 1.02, kneel: true, turn: .7, look: [.6, -.7], brow: .5, armR: { h: [40, 60], bend: -26, pose: 'fist' } }));
  snail(930, 1500, .68, { t, face: -1, gav: .15, look: [-.7, -.5] });
};
D_.pGift = (t, tq, s) => {
  const u = t - s.t0, k = ss(seg(u, 0, s.d)); Wd.cam2(lerp(530, 545, k), lerp(1010, 1000, k), lerp(1.2, 1.3, k)); Wd.palace(t); Wd.throne(860, 1330, .9);
  const pull = ss(seg(tq, vEnd('c2') + .12, vEnd('c2') + .5)), mx = lerp(545, 640, pull), my = lerp(1005, 960, pull), shine = tq > VO.c2;
  person(King(t, { x: 780, y: 1440, s: 1.08, face: -1, turn: .3, lid: pull > .5 ? .5 : .2, look: pull > .5 ? [-.2, -.2] : [.3, .5], armR: { h: [lerp(84, 40, pull), lerp(-6, -34, pull)], pose: 'grip', behind: (x, y) => { push(); translate(x + 84, y - 16); scale(-1, 1); Wd.halfMap(0, 0, .8, -.05 + pull * .12 + Math.sin(tq * 5) * .04); pop(); } }, armL: { h: [-24, 146], pose: 'relax' }, mouth: { sm: pull > .5 ? -.2 : .6 } }));
  person(Knight(t, { x: 270, y: 1450, s: 1.12, kneel: true, turn: .6, happy: shine, look: [.8, -.3], loud: 1.3, bob: shine ? -Math.abs(Math.sin(tq * 9)) * 10 : 0, armR: { h: [92, -30], pose: 'open' }, armL: { h: [-20, 60], pose: 'fist' }, mouth: { sm: 1 } }));
  if (shine) for (const [x, y, i] of [[110, 800, 0], [420, 760, 1], [90, 1080, 2]]) Wd.star4(x, y, 22 + 10 * Math.sin(tq * 9 + i * 2), '#ffe27a');
};
D_.pKing = (t, tq, s) => {
  Wd.cam2(560, 830, 2.0); Wd.palace(0); Wd.throne(560, 1330, 1);
  const lk = tq < s.t0 + .35 ? [-.1, .8] : tq < s.t0 + .65 ? [.5, .1] : [0, 0], brd = seg(tq, VO.c3, VO.c3 + .2);
  const dn = ss(seg(tq, inV('c3', .5), vEnd('c3'))); person(King(t, { x: 560, y: 1400, s: 1.02, face: 1, turn: 0, noBlink: tq < VO.c3, sq: 1, lid: .5, look: lk, headTilt: .05 * brd, browUp: brd * .5, mouth: { sm: -.4 }, armR: { h: dn < .5 ? mix([26, 58], [78, 74], dn * 2) : mix([78, 74], [66, 138], dn * 2 - 1), pose: 'grip', behind: (x, y) => { push(); translate(x - 78, y - 26); Wd.halfMap(0, 0, .78, .04 + dn * .5); pop(); } }, armL: { h: [-18, 150], pose: 'relax' } }));
};
D_.pKhoa = (t, tq, s) => {
  const u = t - s.t0, z = lerp(1.7, 2.35, eo(seg(u, 0, .16))); const y = tq > VO.c4 ? 1 : 0; Wd.cam2(540, 980, z, { shake: y * 9, t }); Wd.palace(t);
  person(Knight(t, { x: 530, y: 1430, s: 1.1, turn: .15, eyeS: 1.22, pupil: 4, nerv: 1, brow: y ? -1 : 1, noBlink: true, loud: 1.7, mouth: { o: .9, sm: -.7, w: .9 }, sweat: t, armR: { h: [64, y ? -60 : 40], bend: 26, pose: y ? 'point' : 'open' }, armL: { h: [-60, 40], bend: -26 } }));
};
D_.pSnail = (t, tq, s) => {
  const u = t - s.t0, hit = .95, k = tq - s.t0 < hit ? -.25 * ss(seg(tq - s.t0, .5, .8)) : 1; Wd.cam2(540, 1000, 1.25 + .05 * seg(u, 0, s.d), { shake: u > hit ? 16 * Math.exp(-(u - hit) * 8) : 0, t }); Wd.palace(t);
  shape([[250, 1240], [830, 1240], [880, 1700], [200, 1700]], { fill: '#a8683a', lw: 8, shade: () => flat(rect(180, 1240, 160, 500), '#8a512a') }); shape(rr(220, 1200, 640, 56, 14), { fill: '#c98a52', lw: 8 });
  snail(470, 1200, 1.55, { t, gav: k, look: u < .35 ? [-.6, 0] : [0, 0], brow: 1, blink: u > .4 && u < .55, stretch: u < hit ? ss(seg(u, .5, .85)) : 0 });
  if (u > hit) { reset(); Wd.stamp(540, 560, 1.15, seg(t, s.t0 + hit, s.t0 + hit + .16), 'THUA KIỆN', false); TX.push({ id: 'st1', text: 'THUA KIỆN', x0: 150, y0: 470, x1: 930, y1: 650, pass: true }); }
};
function arrow(x0, y0, x1, y1, p, col, w = 40, dash = false) {
  if (p <= 0) return; const L = Math.hypot(x1 - x0, y1 - y0), a = Math.atan2(y1 - y0, x1 - x0), l = L * p; group(x0, y0, a, 1, 1, () => { if (dash) { for (let k = 0; k < l - 70; k += 62) shape(rr(k, -w * .4, 38, w * .8, 8), { fill: col, lw: 6 }); } else if (l > 70) shape(rect(0, -w / 2, l - 60, w), { fill: col, lw: 7 }); shape([[l - 66, -w * 1.1], [l, 0], [l - 66, w * 1.1]], { fill: col, lw: 7 }); });
}
D_.quiz = (t, tq, s) => {
  const f = SH.pKhoa.t1 - .4, u = t - s.t0; Wd.cam2(540, 940, 1.02); Wd.palace(f); Wd.throne(560, 1330, .9);
  person(King(f, { x: 560, y: 1240, s: 1, face: -1, turn: .2, armR: { h: [50, 40], bend: -20 }, noBlink: true })); person(Knight(f, { x: 170, y: 1440, s: 1, turn: .5, eyeS: 1.2, brow: 1, noBlink: true, mouth: { o: .9, sm: -.6 }, armR: { h: [80, -50], bend: 10, pose: 'point' } })); snail(900, 1330, .6, { t: 0, face: -1, gav: 1, look: [-.4, 0] });
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'saturation'; g.fillStyle = '#808080'; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'source-over'; screenRect('#20183f', .5);
  const inn = eo(seg(u, 0, .4)), stop = popS(t, VO.d1 - .06, .2) * (1 - seg(tq, inV('d1', .3), inV('d1', .3) + .25)), go = vEnd('d1') + .15, left = clamp(5 - (t - go), 0, 5), n = Math.max(1, Math.ceil(left)), wait = t > go;
  reset(); LEVEL = lerp(.72, .6, seg(t, go + 1, go + 4)); const a = cupArm(t, go + 1.1, go + 3.7);
  person(Thay(t, { x: 540 + (1 - inn) * 760, y: 2030, s: 1.55, face: 1, turn: wait ? Math.sin(tq * .9) * .4 : 0, lid: wait ? .55 : .3, look: wait ? [Math.sin(tq * 1.1) * .8, a.k > .5 ? -.7 : -.3] : [0, 0], browUp: stop, ...(inn < 1 ? walk(t, 30, 14) : {}), armR: a, armL: { h: mix([-20, 110], [-58, -34], stop), bend: lerp(-12, -30, stop), pose: 'open', ang: lerp(1.6, -1.5, stop) }, mouth: { sm: -.1 } }));
  const qa = popS(t, inV('d1', .16), .26), ra = popS(t, inV('d1', .66), .26);
  if (qa > 0) { reset(); push(); translate(540, 330); scale(qa); rotate(-.03); shape(rr(-450, -150, 900, 300, 34), { fill: '#fff6dd', lw: 10 }); push(); lbl('quiz', 'VÌ SAO KHOA', 0, -56, { font: BG(98), fill: INK }); lbl('quiz2', 'THUA KIỆN?', 0, 66, { font: BG(112), fill: '#e0341f' }); pop(); pop(); TX = TX.filter(x => !x.id.startsWith('quiz')); TX.push({ id: 'quiz', text: 'VÌ SAO KHOA THUA KIỆN?', x0: 90, y0: 180, x1: 990, y1: 480 }); }
  if (ra > 0) { const beat = wait ? 1 + .12 * Math.exp(-((t - go) % 1) * 9) : 1; reset(); push(); translate(540, 690); scale(ra * beat); shape(ell(0, 0, 138, 138, 60), { fill: '#fff', lw: 10 }); const pts = [[0, 0], ...arc(0, 0, 122, 122, -TAU / 4, -TAU / 4 + TAU * Math.max(.002, left / 5), 50)]; flat(pts, '#ffd23f', { boil: 0 }); shape(ell(0, 0, 84, 84, 44), { fill: '#fff', lw: 7 }); text(String(n), 0, 6, { font: BG(116), fill: INK }); pop(); }
};
D_.reason = (t, tq, s) => {
  Wd.cam2(540, 940, 1.02); Wd.palace(t);
  const a1 = seg(tq, inV('d2', .02), inV('d2', .02) + .3), hk = popS(t, inV('d2', .05), .3), moth = seg(t, inV('d2', .16), s.t1);
  person(King(t, { x: 215, y: 1480, s: 1.0, face: 1, turn: .3, lid: .45, mouth: { sm: -.2, o: 0 }, noTalk: true, armR: { h: [70, 0], bend: -20, pose: 'open' } })); 
  person(Knight(t, { x: 850, y: 1450, s: 1.12, face: -1, turn: .2, look: [0, .7], brow: 1, mouth: { sm: -.9, o: 0 }, headTilt: .06, armR: { h: mix([14, 140], [74, 46], hk), pose: hk > .3 ? 'open' : 'relax' }, armL: { h: mix([-14, 140], [-74, 46], hk), pose: hk > .3 ? 'open' : 'relax' } }));
  if (moth > 0) mothAt(690 - moth * 60 + Math.sin(t * 5) * 40, 1150 - moth * 330, .9, t);
  reset(); const p1 = seg(t, s.t0 + .05, s.t0 + .35), p2 = seg(t, inV('d2', .1), inV('d2', .1) + .4), p3 = popS(t, inV('d2', .5), .26);
  arrow(180, 500, 900, 500, eo(p1), '#f0b63a'); arrow(900, 700, 340, 700, eo(p2), '#d5cfe2', 40, true);
  if (p1 >= 1) { push(); translate(520, 412); lbl('ar1', 'VUA: “TẶNG KHANH…”', 0, 0, { font: BA(62), fill: '#fff', outlineW: 14 }); pop(); fixTX('ar1', 520, 412); }
  if (p2 >= 1) { push(); translate(600, 612); lbl('ar2', 'KHOA: KHÔNG CÓ GÌ', 0, 0, { font: BA(62), fill: '#ffd36a', outlineW: 14 }); pop(); fixTX('ar2', 600, 612); }
  if (p3 > 0) { push(); translate(540, 250); scale(p3); shape(rr(-440, -72, 880, 144, 26), { fill: '#e0341f', lw: 9 }); lbl('ar3', 'CHỈ LÀ LỜI HỨA TẶNG', 0, 5, { font: BG(64), fill: '#fff' }); pop(); fixTX('ar3', 540, 260); }
};
function fixTX(id, dx, dy) { const x = TX.find(e => e.id === id); if (x) { x.x0 += dx; x.x1 += dx; x.y0 += dy; x.y1 += dy; } }
function mothAt(x, y, s, t) { const f = Math.floor(t * 12) % 2 ? .55 : 1; group(x, y, Math.sin(t * 6) * .3, s, s, () => { for (const k of [-1, 1]) { shape(sp([[0, -4], [k * 46 * f, -40], [k * 60 * f, -8], [k * 30 * f, 12]]), { fill: '#c9b79a', lw: 5 }); shape(sp([[0, 4], [k * 34 * f, 10], [k * 36 * f, 36], [k * 10 * f, 24]]), { fill: '#b09c7c', lw: 5 }); } shape(ell(0, 4, 8, 24, 14), { fill: '#8a7657', lw: 5 }); }); }

// —— world 2: the castle ——
const DUKE = { hat: P => { Wd.dukeHat(P); Wd.curlyMoustache(P); }, over: Wd.ruff, tunic: '#7a2f4f', tunicS: '#5c2039', sleeve: '#7a2f4f', cuff: '#f0b63a' };
D_.cTilt = (t, tq, s) => {
  const u = t - s.t0, k = eio(seg(u, .25, 1.0)), k2 = eio(seg(u, 1.05, 1.75)); Wd.cam2(lerp(lerp(400, 620, k), 540, k2), lerp(lerp(1330, 560, k), 985, k2), lerp(lerp(1.7, 1.25, k), 1, k2));
  Wd.valley(t); Wd.castle(620, 1290, 1.15, t); Wd.meadow(); Wd.saleSign(775, 1500, 1.0, t);
  const rd = tq > VO.e1 - .1; person(Linh(t, { x: lerp(150, 330, eo(seg(u, 0, .75))), y: 1530, s: 1.18, ...(u < .7 ? walk(t, 24, 13) : {}), turn: rd ? .7 : .3, look: rd ? [.9, 0] : [.4, -.9], brow: .4, browUp: 1, eyeS: 1.08, cape: Wd.travelCape(), loud: 1.2, mouth: { sm: .1, o: rd ? 0 : .3, w: .7 }, armR: armK(t, [[inV('e1', .4), [20, 100, 14]], [inV('e1', .5), [90, 0, -10]]], { pose: 'point' }) }));
};
D_.cCorn = (t, tq, s) => {
  const u = t - s.t0; reset(); flat(rect(-10, -10, 1100, 1940), '#ffd45e', { boil: 0 }); for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + t * .25; flat([[540, 900], [540 + Math.cos(a) * 1600, 900 + Math.sin(a) * 1600], [540 + Math.cos(a + .2) * 1600, 900 + Math.sin(a + .2) * 1600]], '#ffe695', { boil: 0 }); }
  translate(540, 960); scale(lerp(1.5, 1, eo(seg(u, 0, .3)))); translate(-540, -960); const w = Math.sin(tq * 6) * 6;
  // one hand, the grain between thumb and index, the other fingers fanned out
  push(); translate(0, w); const col = C.skinL, fing = (a, b, c, w0, w1) => { const Q = [noodle(a, b, 0, w0, (w0 + w1) / 2 + 4), noodle(b, c, 0, (w0 + w1) / 2 + 4, w1)]; for (const q of Q) shape(q, { fill: col, lw: 17, boil: .4 }); for (const q of Q) fillOnly(q, col, { boil: .4 }); };
  fing([760, 1400], [930, 1240], [985, 1120], 118, 88); fing([720, 1330], [880, 1100], [925, 950], 126, 96); fing([660, 1290], [780, 1010], [800, 830], 130, 100);
  shape(noodle([690, 2080], [640, 1640], 0, 310, 280), { fill: col, lw: 9 }); shape(sp([[470, 1300], [560, 1230], [700, 1240], [820, 1330], [840, 1480], [780, 1660], [640, 1720], [510, 1660], [440, 1480]]), { fill: col, lw: 9, shade: () => flat(ell(800, 1600, 150, 220), C.skinLs) });
  fillOnly(noodle([680, 1900], [645, 1640], 0, 268, 250), col, { boil: 0 }); st(quad([560, 1470], [640, 1400], [760, 1440], 10), C.skinLs, 8);
  Wd.peppercorn(530, 860, 92, 1, t);
  fing([520, 1370], [400, 1140], [440, 950], 132, 104); fing([760, 1420], [720, 1170], [625, 965], 146, 112); pop();
  reset(); const p = popS(t, s.t0 + .3, .25); if (p > 0) { translate(540, 400); scale(p); rotate(-.04); lbl('corn', '1 HẠT TIÊU', 0, 0, { font: BG(130), fill: '#fff6dd', outlineW: 26 }); fixTX('corn', 540, 400); TX.find(x => x.id === 'corn').pass = true; }
};
D_.cTrade = (t, tq, s) => {
  const hit = vEnd('e2') + .95; Wd.cam2(540, 1010, 1.12, { shake: t > hit ? 12 * Math.exp(-(t - hit) * 8) : 0, t }); Wd.valley(t); Wd.castle(560, 1230, .85, t); Wd.meadow();
  const g1 = ss(seg(tq, VO.e2 - .1, VO.e2 + .3)), got = tq > vEnd('e2') + .1, k = ss(seg(tq, vEnd('e2') + .15, vEnd('e2') + .5)), kx = lerp(612, 480, k), ky = lerp(1190, 1212, k) - Math.sin(k * Math.PI) * 120;
  person(Linh(t, { x: 275, y: 1500, s: 1.15, turn: .4, look: [.6, .1], cape: Wd.travelCape(), happy: k >= 1, bob: k >= 1 ? -Math.abs(Math.sin(tq * 9)) * 26 : 0, mouth: { sm: 1 }, armR: { h: mix([20, 90], [104, 16], g1), bend: -12, pose: 'grip', hold: (x, y) => { if (!got) Wd.peppercorn(x + 26, y - 20, 13, .8, t); } } }));
  person(Minh(t, { x: 790, y: 1500, s: 1.18, face: -1, turn: .4, look: [.5, got && k < 1 ? .7 : .2], ...DUKE, lean: got ? .06 : 0, headTilt: got ? .06 : 0, mouth: { sm: 1 }, armR: { h: [92, 8], bend: -14, pose: 'open', hold: (x, y) => { if (got) Wd.peppercorn(x + 6, y - 24, 13, .8, t); } } }));
  if (tq > vEnd('e2') + .05) keyAt(kx, ky, .95, k * TAU - .4);
  const sn = back(clamp((tq - vEnd('e2') - .42) / .26), 1.6); if (tq > vEnd('e2') + .42) snail(450, 1760 + (1 - sn) * 420, 1.15, { t, gav: tq < hit ? -.2 * ss(seg(tq, hit - .25, hit - .1)) : 1, look: [.2, tq > hit ? 0 : -.6], happy: tq > hit + .1 });
  reset(); if (t > hit) { Wd.stamp(540, 470, .94, seg(t, hit, hit + .16), 'CÓ TRAO ĐỔI', true, .05); TX.push({ id: 'st2', text: 'CÓ TRAO ĐỔI', x0: 120, y0: 390, x1: 960, y1: 550, pass: true }); }
};
const keyAt = (x, y, s, a) => group(x, y, a, s, s, () => { shape(ell(-50, 0, 36, 36, 26), { fill: '#f0b63a', lw: 6 }); shape(ell(-50, 0, 15, 15, 16), { fill: '#ffe695', lw: 5 }); shape(rr(-18, -9, 110, 18, 4), { fill: '#f0b63a', lw: 6 }); shape(rect(56, 6, 14, 26), { fill: '#f0b63a', lw: 5 }); shape(rect(78, 6, 12, 20), { fill: '#f0b63a', lw: 5 }); });
D_.cScale = (t, tq, s) => {
  const u = t - s.t0, k = ss(seg(u, 0, s.d)); Wd.cam2(540, 960, lerp(1, 1.05, k)); Wd.valley(t); Wd.meadow();
  const lv = inV('e3', .8), tl = t < lv ? -.24 + Math.sin(t * 3) * .02 : -.24 * Math.exp(-(t - lv) * 4) * Math.cos((t - lv) * 11); Wd.balance(690, 1500, .98, tl, t);
  const r1 = popS(t, inV('e3', .3), .26), no = seg(t, inV('e3', .58), inV('e3', .58) + .2), r2 = popS(t, inV('e3', .72), .26);
  person(Thay(t, { x: 200, y: 1600, s: 1.2, turn: .35, look: [.6, -.2], lid: .36, armL: CUP(), armR: armK(t, [[s.t0, [40, 60, 20]], [inV('e3', .28), [40, 40, 20]], [inV('e3', .34), [70, -90, 16]], [inV('e3', .66), [70, -90, 16]], [inV('e3', .74), [84, -40, 16]]], { pose: 'point' }), mouth: { sm: .2 } }));
  reset(); const row = (id, y, p, str, ok, cross) => { if (p <= 0) return; push(); translate(540, y); scale(p); shape(rr(-440, -66, 880, 132, 26), { fill: ok ? '#dff5d8' : '#fff6dd', lw: 8 }); lbl(id, str, 50, 4, { font: BA(68), fill: cross > .5 ? '#9a94a6' : INK }); fixTX(id, 540, y); shape(ell(-366, 0, 44, 44, 26), { fill: ok ? '#0e9f4f' : cross > .5 ? '#e0341f' : '#cfc9bd', lw: 7 }); if (ok) st([[-388, 2], [-370, 20], [-344, -18]], '#fff', 13); else if (cross > .5) { st([[-384, -18], [-348, 18]], '#fff', 13); st([[-348, -18], [-384, 18]], '#fff', 13); } else text('?', -366, 4, { font: BG(52), fill: '#fff' }); if (!ok && cross > 0) st([[-240, 8], [lerp(-240, 340, cross), -4]], '#e0341f', 14); pop(); };
  row('r1', 330, r1, 'Có xứng giá không?', false, no); row('r2', 490, r2, 'Có đổi hay không?', true, 0);
};
D_.cSneeze = (t, tq, s) => {
  const hit = inV('e4', .74), u = t - hit, bl = seg(t, hit, s.t1), pre = seg(tq, VO.e4, hit); Wd.cam2(540, 980, 1.05 + .1 * pre * (u < 0 ? 1 : 0), { shake: u > 0 ? 22 * Math.exp(-u * 4) : 0, t, rot: u > 0 ? .03 * Math.exp(-u * 3) : 0 }); Wd.valley(t);
  const f = u > 0 ? ei(seg(u, .05, .95)) : 0; Wd.castle(690 + f * 260, 1270 - f * 1500, .95 * (1 - f * .72), t, { a: f * 3.4, face: { look: u > 0 ? [0, 0] : [-.6, .2], mouth: u > 0 ? { o: 1, sm: -.4 } : { o: pre * .2, sm: -.4 }, pupil: 6 } }); Wd.meadow();
  const wx = u > 0 ? Math.exp(-u * 1.2) : 0; person(Linh(t, { x: 905, y: 1570, s: 1.0, face: -1, turn: .5, cape: Wd.travelCape(), brow: 1, eyeS: 1.1, look: u > .3 ? [-.4, -.9] : [.8, 0], lean: wx * -.25, headTilt: -wx * .2, mouth: { o: u > 0 ? .8 : 0, sm: -.4 }, hairSwing: -wx * 3, armR: { h: [20, 80], bend: 16, pose: 'grip', hold: (x, y) => keyAt(x + 10, y + 16, .6, 1.2) } }));
  person(Khoa(t, { x: 330, y: 1640, s: 1.5, turn: .4, closed: pre > .15 && u < .35, brow: .8, lean: u < 0 ? -.13 * pre : .22 * Math.exp(-u * 3), headTilt: u < 0 ? -.3 * pre : .25 * Math.exp(-u * 3), loud: 1.3, mouthS: u > 0 && u < .4 ? 1.5 : 1, mouth: { sm: -.3, o: u > 0 ? .2 : 0 }, armR: u < 0 ? { h: mix([14, 140], [12, -14], ss(pre * 2)), e: [44, 44], pose: 'fist' } : { h: mix([12, -14], [54, 104], ss(seg(tq, hit, hit + .25))), pose: 'open' }, armL: { h: u < 0 ? [-22, 134] : [-62, 90], pose: u < 0 ? 'relax' : 'open' } }));
  reset(); for (let i = 0; i < 22; i++) { const b = hash(i) * TAU, r = 60 + hash(i + 3) * 130; if (u < 0) dot(520 + Math.cos(b + t) * r, 950 + Math.sin(b * 2 + t * 1.3) * r * .6, 5 + hash(i + 8) * 5, '#4a352c'); else if (u < .9) dot(480 + Math.cos(b * .2) * r + u * (900 + hash(i) * 900), 960 + (hash(i + 5) - .5) * 400 * (u + .3), 6, '#4a352c'); }
  if (u > 0 && u < .55) for (let i = 0; i < 9; i++) { const yy = 700 + i * 70, x = 520 + u * 1100 + hash(i) * 200; st([[x, yy], [x + 220, yy + (i - 4) * 12]], '#fff', 10); }
};
// —— the quick three ——
const chip = (id, str, t, t0, y = 330, col = '#fff6dd') => { const p = popS(t, t0, .22); if (p <= 0) return; reset(); translate(540, y); scale(p); rotate(-.03); g.font = BG(112); const w = g.measureText(str).width + 110; shape(rr(-w / 2, -92, w, 184, 30), { fill: col, lw: 10 }); lbl(id, str, 0, 8, { font: BG(112), fill: INK }); fixTX(id, 540, y); TX.find(x => x.id === id).pass = true; };
const tick = (t, t0, x, y, s = 1) => { const p = popS(t, t0, .22); if (p <= 0) return; reset(); group(x, y, 0, s * p, null, () => { shape(ell(0, 0, 86, 86, 44), { fill: '#0e9f4f', lw: 10 }); st([[-42, 4], [-10, 38], [46, -34]], '#fff', 24); }); };
D_.stone = (t, tq, s) => {
  const x = ss(seg(tq, inV('f1', .3), vEnd('f1') - .05)); Wd.cam2(540, 990, 1.06); Wd.stoneAge(t); const mid = Math.sin(x * Math.PI) * 60;
  const A = { h: [lerp(56, 84, Math.sin(x * Math.PI)), -8], bend: -16, pose: 'grip' };
  person(Khoa(t, { x: 270, y: 1450, s: 1.28, turn: .4, look: [.7, 0], happy: x >= 1, ...Wd.furTunic, emblem: Wd.furSpots, mouth: { sm: 1, o: x >= 1 ? .7 : .1 }, armR: A })); person(Minh(t, { x: 810, y: 1450, s: 1.28, face: -1, turn: .4, look: [.7, 0], happy: x >= 1, ...Wd.furTunic, emblem: Wd.furSpots, mouth: { sm: 1, o: x >= 1 ? .7 : .1 }, armR: A }));
  Wd.torch(lerp(430, 640, x), 1130 - mid, 1.15, t, .1); Wd.meat(lerp(650, 425, x), 1090 + mid, 1, -.3 + x * .6); chip('k1', 'ĐỒ VẬT', t, VO.f1 + .05); tick(t, vEnd('f1') + .05, 540, 620);
};
D_.sea = (t, tq, s) => {
  Wd.cam2(540, 990, 1.04); Wd.undersea(t); const br = Math.sin(tq * 16) * 26, dx = lerp(-60, 40, seg(t, s.t0, s.t1)), bob = Math.sin(t * 2.4) * 10;
  person(Linh(t, { x: 415 + dx, y: 1105 + bob, s: 1.12, sit: true, turn: .6, look: [.8, .5], happy: true, hat: Wd.divingHelm, lean: .16, mouth: { sm: 1, o: .5 }, noArms: true }));
  Wd.shark(520 + dx, 1180, 1.2, t, { o: 1, happy: true });
  person({ ...Linh(t, { x: 415 + dx, y: 1105 + bob, s: 1.12, sit: true, lean: .16 }), only: 'arms', armR: { h: [112 + br * .25, 78 + br * .3], pose: 'grip', behind: (x, y) => Wd.brush(x - 30, y - 22, 1.62, .7) }, armL: { h: [-24, 110], pose: 'relax' } });
  for (let i = 0; i < 8; i++) { const u = (t * 1.2 + i / 8) % 1; shape(ell(870 + dx + Math.sin(i * 3) * 70, 1220 - u * 150, 10 + hash(i) * 16, 10 + hash(i) * 16, 14), { fill: 'rgba(255,255,255,.75)', lw: 4 }); }
  chip('k2', 'VIỆC LÀM', t, VO.f2 + .05); tick(t, vEnd('f2') - .1, 850, 700);
};
D_.orbit = (t, tq, s) => {
  Wd.cam2(540, 990, 1.04); Wd.orbit(t); const fl = Math.sin(t * 1.7) * 12;
  person(Khoa(t, { x: 270, y: 1470 + fl, s: 1.25, turn: .4, look: [.7, 0], flat: true, ...Wd.spaceSuit, hat: Wd.divingHelm, mouth: { sm: 1, o: .2 }, armR: { h: [142, 4], pose: 'fist' } }));
  Wd.alien(840, 1500 - fl, 1.4, t, { arm: [-252, -100 - fl * 1.4], look: [-.6, 0], o: .3 }); group(544, 1112 + fl, 0, 1.15, null, () => { shape(noodle([-26, 0], [14, -12], -10, 15, 13), { fill: '#f3f5fa', lw: 5 }); shape(noodle([26, 6], [-10, -4], -12, 16, 13), { fill: '#7f5be0', lw: 5 }); });
  const a = popS(t, inV('f3', .05), .22), b = popS(t, inV('f3', .38), .22); if (a > 0) group(250, 700, 0, a, null, () => Wd.bubbleSay(-200, -80, 400, 150, 20, 160, ['HỨA', 'SỬA TÀU'], 56)); if (b > 0) group(800, 770, 0, b, null, () => Wd.bubbleSay(-210, -80, 420, 150, 30, 140, ['HỨA', 'CHỈ ĐƯỜNG'], 56));
  chip('k3', 'LỜI HỨA', t, VO.f3 + .05, 330); tick(t, vEnd('f3') + .02, 540, 1010, .95);
};
// —— inside the spiral ——
D_.def = (t, tq, s) => {
  Wd.tunnel(t); const u = t - s.t0, a = popS(t, inV('g1', .1), .26), b = popS(t, inV('g1', .38), .26), c = popS(t, inV('g1', .66), .26), x = eio(seg(t, inV('g1', .6), inV('g1', .95))), in_ = eo(seg(u, .1, .7));
  const hx = lerp(-300, 0, in_), y0 = 1230;
  // two arms trade: the student gives work (the eraser), thầy gives tea
  const La = lerp(330, 640, x), Rb = lerp(750, 440, x), ar = Math.sin(x * Math.PI) * 90;
  shape(noodle([-120 + hx, y0 + 230], [La + hx, y0 - ar], 0, 120, 92), { fill: C.skinL, lw: 8 }); shape(noodle([-160 + hx, y0 + 250], [La * .45 + hx, y0 + 130 - ar * .4], 0, 190, 170), { fill: C.orange, lw: 8 }); Wd.eraser(La + 40 + hx, y0 - 60 - ar, 1.7, -.12); hand(La + hx, y0 - ar, -.35, 62, C.skinL, 'grip', 7);
  shape(noodle([1200 - hx, y0 + 260], [Rb - hx, y0 + 90 + ar * .7], 0, 120, 92), { fill: C.skinT, lw: 8 }); shape(noodle([1240 - hx, y0 + 280], [1080 - (1080 - Rb) * .45 - hx, y0 + 200 + ar * .4], 0, 190, 170), { fill: C.shirtT, lw: 8 }); milktea(Rb - 30 - hx, y0 + 20 + ar * .7, 2, { a: -.05, level: .85 }); hand(Rb - hx, y0 + 90 + ar * .7, Math.PI + .25, 62, C.skinT, 'grip', 7, -1);
  reset(); if (a > 0) { push(); translate(540, 330); scale(a); rotate(-.03); lbl('def1', 'CONSIDERATION', 0, 0, { font: BG(112), fill: '#fff6dd', outlineW: 26 }); pop(); fixTX('def1', 540, 330); }
  if (b > 0) { push(); translate(540, 510); scale(b); shape(rr(-455, -78, 910, 156, 26), { fill: '#fff6dd', lw: 9 }); lbl('def2', 'thứ mỗi bên đưa ra', 0, 6, { font: BA(94), fill: INK }); pop(); fixTX('def2', 540, 510); }
  if (c > 0) { push(); translate(540, 700); scale(c); shape(rr(-455, -78, 910, 156, 26), { fill: '#ffd23f', lw: 9 }); lbl('def3', 'để đổi lấy lời hứa', 0, 6, { font: BA(94), fill: INK }); pop(); fixTX('def3', 540, 700); }
};
D_.prov = (t, tq, s) => {
  Wd.tunnel(t); const u = t - s.t0, a = popS(t, inV('g2', .12), .24), b = popS(t, inV('g2', .45), .24), c = popS(t, inV('g2', .74), .24); reset(); const f = Math.sin(t * 1.8) * 16;
  person(Linh(t, { x: 540, y: 1905 + f, s: 1.95 * lerp(.9, 1, eo(seg(u, 0, .25))), turn: Math.sin(tq * 1.2) * .2, eyeS: 1.08, browUp: 1, brow: .2, happy: tq > inV('g2', .72), loud: 1.25, hairSwing: Math.sin(t * 2.2), mouth: { sm: 1 }, armR: armK(t, [[s.t0, [40, 40, 30]], [VO.g2, [60, -60, 34]], [inV('g2', .72), [60, -64, 34]], [inV('g2', .8), [76, -110, 24]]], { pose: 'point', ang: -1.4 }), armL: { h: [-60, 40], bend: -30, pose: 'open' } }));
  const ln = (id, p, y, str, z, col, rt) => { if (p <= 0) return; reset(); translate(540, y); scale(p); rotate(rt); lbl(id, str, 0, 0, { font: BG(z), fill: col, outlineW: 26 }); fixTX(id, 540, y); };
  ln('pv1', a, 270, 'CÓ QUA CÓ LẠI', 112, '#fff6dd', -.03); ln('pv2', b, 420, 'MỚI TOẠI', 112, '#fff6dd', .02); ln('pv3', c, 590, 'HỢP ĐỒNG!', 150, '#ffd23f', -.03);
};
D_.askVN = (t, tq, s) => {
  Wd.tunnel(t); const u = t - s.t0, fall = ei(seg(t, vEnd('h1') + .12, s.t1)); reset(); const f = Math.sin(t * 1.8) * 20;
  LEVEL = .55; person(Thay(t, { x: 790 + Math.sin(t) * 14, y: 1620 - f + fall * 1600, s: 1.25, face: -1, rot: -.12, turn: .4, armR: SIP(), look: [.4, .2], legL: [-20, -8], legR: [24, -30] }));
  person(Khoa(t, { x: 330 + f, y: 430 + fall * 2200, s: 1.35, rot: Math.PI + .2 + Math.sin(t * 1.3) * .1, turn: .2, brow: .5, browUp: .6, loud: 1.2, mouth: { sm: .3 }, armR: { h: [80, -70], bend: 20 }, armL: { h: [-70, -60], bend: -20 }, legL: [-24, -14], legR: [30, -6] }));
};
// —— back in room A203 ——
const trio = (t, f, o = {}) => [R.actor(1.82, 1.3, Khoa(t, f('khoa')), o.y?.[0] || 0), R.actor(2.6, 1.45, Linh(t, f('linh')), o.y?.[1] || 0), R.actor(3.36, 1.3, Minh(t, { face: -1, ...f('minh') }), o.y?.[2] || 0)];
D_.land = (t, tq, s) => {
  const u = t - s.t0; R.cam3(2.98, 1.45, 4.9, 0, -.02, 1230); const T0 = [.14, .3, .44], still = u > 1.0;
  const y = T0.map(a => { const v = (u - a); return v < 0 ? (-v) * 14 : 0; }), nm = { khoa: 0, linh: 1, minh: 2 }, spk = tq > VO.h2 - .15;
  const f = w => ({ sq: u > .9 ? 1 : landSq(t, s.t0 + T0[nm[w]]), turn: spk ? (w === 'linh' ? 0 : w === 'khoa' ? .8 : .8) : !still ? .2 : u < 1.4 ? .9 : -.9, look: still ? [u < 1.4 ? .7 : -.7, 0] : [0, .3], brow: .4, eyeS: 1.06, noBlink: u > 1 && u < 1.8, mouth: { sm: 0, w: .7, o: u < .8 ? .5 : 0 }, armR: w === 'linh' && spk ? { h: [70, 26], pose: 'open' } : { h: [14, 140], pose: 'relax' } });
  const ty = u < .62 ? Math.max(0, (.6 - u)) * 10 : 0; LEVEL = .52;
  R.classroom(t, { from: 1, rows: 1, board: board({ residue: true }), extra: () => ({ headTilt: 0, sq: 1 }), items: items(trio(t, f, { y }), R.actor(4.12, 1.15, Thay(t, { face: -1, turn: .2, lid: .5, sq: u > .9 ? 1 : landSq(t, s.t0 + .6), armR: CUP() }), ty)) });
};
D_.here = (t, tq, s) => {
  const u = t - s.t0; R.cam3(4.3, 1.62, 2.65, 0, .02, 1650); const a = cupArm(t, vEnd('h3') + .1, s.t1 + 1); LEVEL = lerp(.52, .46, seg(t, vEnd('h3') + .3, s.t1));
  R.classroom(t, { from: 1, rows: 1, board: board({ residue: true }), items: [R.actor(4.3, 1.05, Thay(t, { turn: 0, lid: a.k > .5 ? .6 : .5, sq: 1, look: a.k > .5 ? [-.6, 0] : [0, 0], browUp: .2, armR: a, mouth: { sm: -.25 } }))] });
};
const giftBox = (x, y, s = 1, a = 0) => group(x, y, a, s, s, () => milktea(0, 0, 1));
function slides(t) {   // 220 × 195 local units on the projector screen
  const A = t < inV('h4', .4); flat(rect(0, 0, 220, 195), A ? '#e8f4f1' : '#fff6dd', { boil: 0 });
  if (A) { text('LUẬT VIỆT NAM', 110, 24, { font: BG(20), fill: '#c62f2f' }); st([[22, 40], [198, 40]], '#c62f2f', 4); const p = popS(t, inV('h4', .1), .25), c = seg(t, inV('h4', .22), inV('h4', .3)); group(110, 96, 0, p || .001, null, () => { shape(rr(-98, -30, 196, 60, 10), { fill: '#fff', lw: 5 }); text('“consideration”', 0, 2, { font: BA(27), fill: c > .5 ? '#9a94a6' : INK }); if (c > 0) st([[-86, 6], [lerp(-86, 86, c), -4]], '#e0341f', 7); }); if (c >= 1) text('KHÔNG BẮT BUỘC', 110, 158, { font: BG(20.5), fill: '#0e9f4f' }); }
  else { text('ĐIỀU 458 · BLDS 2015', 110, 22, { font: BG(15.5), fill: '#c62f2f' }); st([[22, 35], [198, 35]], '#c62f2f', 4); text('Tặng cho động sản', 110, 52, { font: BA(20), fill: INK });
    const g1 = eio(seg(t, inV('h4', .66), inV('h4', .78))), ok = popS(t, inV('h4', .82), .24); for (const [x, c, w] of [[42, C.skinT, 'NGƯỜI TẶNG'], [178, C.skinL, 'NGƯỜI NHẬN']]) { shape(ell(x, 92, 17, 18, 20), { fill: c, lw: 4.5 }); shape(sp([[x - 27, 144], [x - 22, 118], [x, 110], [x + 22, 118], [x + 27, 144]]), { fill: x < 100 ? C.vestT : C.orange, lw: 4.5 }); }
    for (const [x, d] of [[42, 1], [178, -1]]) { dot(x - 6, 90, 2.5); dot(x + 6, 90, 2.5); } milktea(lerp(78, 144, g1), 118 - Math.sin(g1 * Math.PI) * 22, .3); arrowS(70, 150, 152, 150);
    if (ok > 0) group(110, 172, -.03, ok, null, () => { shape(rr(-98, -16, 196, 32, 8), { fill: '#0e9f4f', lw: 5 }); text('NHẬN RỒI → CÓ HIỆU LỰC', 0, 2, { font: BA(16.5), fill: '#fff' }); }); else text('Chưa nhận…', 110, 173, { font: BA(18), fill: '#8a8494' }); }
}
const arrowS = (a, b, c, d) => { stroke([[a, b], [c, d]], 5); stroke([[c - 9, d - 7], [c, d], [c - 9, d + 7]], 5); };
D_.screen = (t, tq, s) => {
  const u = t - s.t0, k = ss(seg(u, 0, s.d)); R.cam3(lerp(5.86, 5.94, k), lerp(1.8, 1.87, k), lerp(3.45, 3.3, k), 0, .015, 1210); const p2 = t > inV('h4', .4);
  LEVEL = .46; R.classroom(t, { from: 1, rows: 1, noScreen: false, screen: () => slides(t), items: [R.actor(lerp(4.3, 4.92, eo(seg(u, 0, .6))), .95, Thay(t, { ...(u < .55 ? walk(t, 28, 13) : {}), turn: .5, lid: .45, look: [.7, 0], s: .97, armL: CUP(), armR: armK(t, [[s.t0, [30, 80, 20]], [VO.h4 + .1, [66, -36, 20]], [inV('h4', .37), [66, -36, 20]], [inV('h4', .42), [40, 40, 24]], [inV('h4', .5), [70, -20, 18]]], { pose: 'point' }), mouth: { sm: -.1 } }))] });
  const A = p2 ? ['ls2', 'ĐIỀU 458 · BLDS 2015 Tặng cho động sản'] : ['ls1', 'LUẬT VIỆT NAM “consideration”']; TX.push({ id: A[0], text: A[1], x0: 200, y0: 500, x1: 1000, y1: 1200 });
};
D_.sad = (t, tq, s) => {
  const u = t - s.t0, k = ss(seg(u, 0, s.d)), dn = ss(seg(u, .05, .4)); R.cam3(lerp(3.72, 3.76, k), 1.42, lerp(.72, .9, k), Math.PI, -.09, 1080);
  const sl = seg(t, vEnd('h5') + .15, s.t1 - .1), dk = onDesk('linh', -.02, 1, .07, { pose: 'relax' }); LEVEL = lerp(.46, .3, sl); const a = cupArm(t, vEnd('h5') - .25, s.t1 + 1);
  R.classroom(t, { rows: 3, extra: () => ({ brow: 1, mouth: { sm: -.8 }, look: [0, .5] }), items: items(seat('linh', { t, desk: true, turn: 0, lid: .3, brow: 1, look: [0, .2], headTilt: .14 * dn, headDy: 44 * dn, mouth: { sm: -.9 }, loud: .8, armR: dk[1], armL: dk[0] }, { y: -.02 }), seat('khoa', { t, face: 1, turn: .4, brow: 1, lid: .3, mouth: { sm: -.9 }, look: [.4, .4] }), seat('minh', { t, face: -1, turn: .4, brow: 1, lid: .3, mouth: { sm: -.9 }, look: [.4, .4] }),
    R.actor(4.62, 3.1, Thay(t, { face: 1, turn: .5, lid: .52, look: a.k > .6 ? [-.3, -.3] : [.7, .4], armR: a }))) });
};
D_.idea = (t, tq, s) => {
  const u = t - s.t0, k = eio(seg(u, 0, .9)), i = tq > s.t0 + .6; R.cam3(2.81, lerp(1.2, 1.26, k), 1.3, Math.PI, lerp(-.08, -.0, k), lerp(1500, 3000, k));
  R.classroom(t, { rows: 2, extra: () => ({ brow: 1, mouth: { sm: -.8 } }), items: items(seat('linh', { t, turn: 0, lid: i ? 0 : .3, brow: i ? 0 : 1, browUp: i ? 1 : 0, eyeS: i ? 1.12 : 1, noBlink: true, look: u < .35 ? [0, .5] : i ? [.75, 0] : [.75, .1], mouth: { sm: i ? .8 : -.8 }, headDy: lerp(36, 0, k) }), seat('khoa', { t, face: 1, brow: 1 }), seat('minh', { t, face: -1, brow: 1 })) });
};
D_.tray = (t, tq, s) => {
  const u = t - s.t0, k = eo(seg(u, 0, .5)); R.cam3(lerp(2.2, 2.62, k), 1.22, lerp(1.75, 1.35, k), 0, -.09, 1500); const gl = u > .45 ? Math.sin(seg(u, .45, 1.0) * Math.PI) : 0;
  R.classroom(t, { empty: true, from: 1, rows: 1, board: board({ residue: true, extra: () => { for (const [x, c] of [[120, '#fff'], [140, '#ffd36a'], [292, '#fff']]) shape(rr(x, 153, 15, 4, 2), { fill: c, lw: 3 }); Wd.eraser(212, 151.5, .24, 0); if (gl > .05) { group(236, 136, u * 2, 1, 1, () => Wd.star4(0, 0, 17 * gl, '#fff')); } } }) });
};
const duo = (t, L, Th, xL = 2.62, xT = 3.78) => [R.actor(xL, 1.2, Linh(t, { turn: .6, look: [.6, -.5], ...L })), R.actor(xT, 1.2, Thay(t, { face: -1, turn: .4, look: [.4, .5], ...Th }))];
const ERA = (o) => ({ pose: 'grip', behind: (x, y) => Wd.eraser(x + 14, y - 14, .62, -.3), ...o });
D_.offer = (t, tq, s) => {
  const u = t - s.t0, k = ss(seg(u, 0, s.d)); R.cam3(3.2, 1.45, lerp(4.1, 3.8, k), 0, -.01, 1480); LEVEL = .3; const sw = Math.sin(tq * 12) * 12 * (tq > inV('i1', .15) && tq < inV('i1', .5) ? 1 : 0), ask = tq > inV('i1', .55);
  const inn = eo(seg(u, 0, .55)); R.classroom(t, { from: 1, rows: 1, board: board({ residue: true }), items: duo(t, { ...(inn < 1 ? walk(t, 26, 14) : {}), browUp: .8, brow: .3, eyeS: 1.05, mouth: { sm: .8 }, armR: ERA({ h: [74 + sw, -34], bend: 18 }), armL: { h: ask ? [-52, 62] : [-14, 140], pose: ask ? 'open' : 'relax' }, lean: ask ? .05 : 0 }, { armR: cupArm(t, s.t0 - .3, s.t1 + 1), lid: .56 }, lerp(1.7, 2.62, inn)) });
};
D_.yes = (t, tq, s) => {
  R.cam3(3.72, 1.63, 2.55, 0, .02, 1850); LEVEL = .28; const a = cupArm(t, s.t0 - 1, VO.i2 - .42);
  R.classroom(t, { from: 1, rows: 1, board: board({ residue: true }), items: [R.actor(3.75, 1.05, Thay(t, { face: -1, turn: .2, lid: .52, look: [-.3, .3], armR: a, mouth: { sm: -.1 } }))] });
};
D_.silence = (t, tq, s) => {
  const u = t - s.t0, k = seg(u, 0, s.d), w = ss(seg(tq - s.t0, 1.35, 1.75)); R.cam3(3.2, 1.45, lerp(3.75, 3.5, k), 0, -.01, 1480); LEVEL = .28;
  R.classroom(t, { from: 1, rows: 1, board: board({ residue: true }), items: duo(t, { sq: 1, noBlink: true, look: [.7, -.4], mouth: { sm: lerp(.5, 1.1, seg(tq - s.t0, .5, 1.1)) }, lid: .12, armR: ERA({ h: [40, 30], bend: -20 }), armL: { h: [-14, 140], pose: 'relax' } }, { sq: 1, noBlink: true, armR: SIP({ suck: 1 - w }), lid: lerp(.56, 0, w), eyeS: 1 + .1 * w, pupil: lerp(5.5, 4, w), look: [w * .5, w * .4], browUp: w, sweat: u > 1.9 ? t : null }) });
};
D_.gotcha = (t, tq, s) => {
  const u = t - s.t0; R.cam3(2.7, 1.13, lerp(2.72, 2.56, eo(seg(u, 0, .3))), 0, .0, 1600); const b = Math.abs(Math.sin(tq * 9)) * .02;
  R.classroom(t, { from: 1, rows: 1, board: board({ residue: true }), items: [R.actor(2.7, 1.1, Linh(t, { turn: .1, happy: tq > inV('i3', .5), brow: -.25, loud: 1.2, headTilt: .06, mouth: { sm: 1.1, w: 1.1 }, armR: ERA({ h: [64, -40], bend: 24 }), armL: { h: [-62, -30], bend: -26, pose: 'point', ang: -1.9 } }), b)] });
};
D_.verdict = (t, tq, s) => {
  const u = t - s.t0, hit = .75, k = tq - s.t0 < hit ? -.25 * ss(seg(tq - s.t0, .35, .6)) : 1; R.cam3(8.05, 1.06, 2.75, -.05, -.02, 1300, { shake: u > hit ? 18 * Math.exp(-(u - hit) * 8) : 0, t });
  R.classroom(t, { empty: true, from: 5, items: [{ x: 8.05, z: 1.2, y: .7, draw: () => R.putFn(7.94, .66, 1.25, () => snail(0, 0, .92 * lerp(.2, 1, back(seg(u, 0, .22), 1.6)), { t, gav: k, look: [0, 0], brow: 1, stretch: u < hit ? ss(seg(u, .35, .7)) : 0, happy: u > hit + .1 })) }] });
  if (u > hit) { reset(); Wd.stamp(540, 520, .74, seg(t, s.t0 + hit, s.t0 + hit + .16), 'CÓ CONSIDERATION!', true); TX.push({ id: 'st3', text: 'CÓ CONSIDERATION!', x0: 60, y0: 440, x1: 1020, y1: 600, pass: true }); }
};
const confetti = (t, t0, n = 34) => { reset(); for (let i = 0; i < n; i++) { const v = (t - t0) * (.5 + hash(i) * .4) + hash(i + 2) * .25; if (v < 0) continue; const x = hash(i * 3.3) * 1180 - 50 + Math.sin(v * 9 + i) * 40, y = 1500 - Math.sin(Math.min(1, v) * Math.PI * .62) * (900 + hash(i + 7) * 700) + Math.max(0, v - .5) * 700; group(x, y, v * 6 + i, 1, Math.cos(v * 11 + i), () => shape(rect(-24, -32, 48, 64), { fill: ['#fff', '#ffe27a', '#bfe9d8', '#ffd0a8'][i % 4], lw: 4.5 })); } };
D_.cheer = (t, tq, s) => {
  const u = t - s.t0, k = eio(seg(u, 0, s.d)); R.cam3(lerp(2.85, 3.7, k), lerp(1.4, 2.7, k), lerp(.7, .3, k), Math.PI, lerp(-.1, -.34, k), lerp(1050, 900, k)); const m = mood.cheer(t), up = n => { const e = m(n); return { ...e, y: 0 }; }, yy = n => m(n).y;
  R.classroom(t, { extra: m, items: items(seat('linh', { t, ...up(3), sit: true }, { y: yy(3) + .1 }), seat('khoa', { t, ...up(4) }, { y: yy(4) + .05 }), seat('minh', { t, ...up(5.5) }, { y: yy(5.5) + .05 })) }); confetti(t, s.t0 + .1);
};
D_.wallet = (t, tq, s) => {
  const u = t - s.t0; R.cam3(3.6, 1.45, 2.75, 0, .0, 1450); const op = ss(seg(tq - s.t0, .35, .6)), ww = lerp(20, 74, op), m = seg(u, .7, 2.4), a = seg(tq, VO.i4 - .1, VO.i4 + .2);
  R.classroom(t, { from: 1, rows: 1, board: board({ residue: true }), items: [R.actor(3.6, 1.05, Thay(t, { turn: 0, lid: .3 + .15 * a, brow: 1, look: u < .9 ? [0, .8] : a > .5 ? [0, 0] : [Math.sin(tq * 4) * .4, -.8 + m * .6], headTilt: .05, mouth: { sm: -.9 }, armR: { h: [(ww + 2 - 64.4) / 1.25, 83], pose: 'grip' }, armL: { h: [(64.4 - ww - 2) / 1.25, 83], pose: 'grip' }, over: (P, D) => { const y = -(D.leg + D.tor) + 108; const w = lerp(20, 74, op); shape([[0, y - 6], [-w, y - 26], [-w, y + 52], [0, y + 66]], { fill: '#8a5431' }); shape([[0, y - 6], [w, y - 26], [w, y + 52], [0, y + 66]], { fill: '#a3683f' }); if (op > .5) { shape([[8, y + 4], [w - 10, y - 12], [w - 10, y + 36], [8, y + 50]], { fill: '#5d3720', lw: 4.5 }); } hand(-w - 2, y + 30, -.5, 25, C.skinT, 'grip', 5.5, 1); hand(w + 2, y + 30, Math.PI + .5, 25, C.skinT, 'grip', 5.5, -1); } }))] });
  if (m > 0) { const c = R.P3(3.6, 1.0, 1.05); mothAt(c[0] - 40 - seg(m, 0, .35) * 270 + Math.sin(t * 4.2) * 50 * m, c[1] - 40 - m * 900, 1.2, t); }
};
// —— thirty minutes later ——
const dust = (x, y, t, n = 7, k = 1) => { for (let i = 0; i < n; i++) { const v = (t * 1.1 + i / n) % 1; alpha(.85 * (1 - v), () => shape(ell(x + Math.cos(i * 2.4) * v * 120 * k, y + Math.sin(i * 1.7) * v * 60 * k - v * 60 * k, (16 + v * 46) * k, (14 + v * 38) * k, 18), { fill: '#eef2ee', lw: 4 })); } };
D_.wipe = (t, tq, s) => {
  R.setPal(R.STORM); const u = t - s.t0, k = ss(seg(u, 0, s.d)), wx = lerp(1.5, 3.1, ss(seg(tq - s.t0, 0, s.d))), hy = 1.7 + Math.sin(tq * 9) * .42; R.cam3(lerp(2.05, 3.35, k), 1.5, 3.75, 0, .0, 1300);
  const hk = lerp(wx - .12, wx + .14, .5 + .5 * Math.sin(tq * 4.5)), top = [hk + .12, hy, .06], low = [wx + .7, .16, .62], on = h => { const v = (h - low[1]) / (top[1] - low[1]); return [lerp(low[0], top[0], v), h, lerp(low[2], top[2], v)]; }, g1 = on(.66), g2 = on(.88);
  R.classroom(t, { from: 1, rows: 1, flick: u > 2.1, wind: .2, board: board({ residue: false, wiped: (hk - R.BOARD.x0) * 100 }), items: [
    { x: wx, z: .4, draw: () => { R.seg3(low, top, INK, 17); R.seg3(low, top, '#e0b06a', 8); const a = R.P3(...top); reset(); S.lwScale = .8; Wd.eraser(a[0], a[1], a[2] / 327 * 1.1, Math.sin(tq * 4.5) * .1); S.lwScale = 1; } },
    R.actor(wx + .12, .62, Linh(t, { back: true, lean: Math.sin(tq * 4.5) * .03, armR: touch('linh', wx + .12, .62, 0, 1, g1, 1, { pose: 'grip' }), armL: touch('linh', wx + .12, .62, 0, 1, g2, -1, { pose: 'grip' }), headTilt: Math.sin(tq * 4.5) * .04, hairSwing: Math.sin(tq * 4.5) * .5 })),
    R.actor(wx + 1.12, 1.2, Khoa(t, { face: -1, turn: .1, closed: Math.sin(tq * 9) > .2, brow: 1, mouth: { o: Math.sin(tq * 9) > .5 ? .5 : 0, sm: -.6 }, armR: { h: [18 + Math.abs(Math.sin(tq * 9)) * 22, 44], bend: 26, pose: 'grip', behind: (x, y) => Wd.eraser(x - 8, y - 6, .6, 1.5) }, armL: { h: [44 - Math.abs(Math.sin(tq * 9)) * 22, 48], bend: -10, pose: 'grip', behind: (x, y) => Wd.eraser(x + 8, y - 6, .6, 1.5) } })),
    { x: wx + 1.1, z: 1.3, draw: () => { const p = R.P3(wx + .96, .74, 1.3); reset(); dust(p[0], p[1], t, 6, .9); } }] });
};
const rain = (t, n = 60, a = .5, sl = -.25) => { reset(); for (let i = 0; i < n; i++) { const v = (t * (2.2 + hash(i)) + hash(i + 5)) % 1, x = hash(i + 1) * 1500 - 200 + v * 1920 * sl, y = v * 2100 - 90; st([[x, y], [x + sl * 90, y + 90]], `rgba(190,215,245,${a})`, 5); } };
const flashAt = t => { for (const f of FLASH) { const u = t - f; if (u >= 0 && u < .42) return u < .08 ? 1 : u < .14 ? .2 : u < .22 ? .85 : 1 - u / .42; } return 0; };
const FLASH = [SH.phone.t0 + .12, SH.window.t0 + .55, SH.end.t0 + .2];
D_.phone = (t, tq, s) => {
  R.setPal(R.STORM); const u = t - s.t0; reset(); flat(rect(-10, -10, 1100, 1940), '#3c6b7d', { boil: 0 }); flat(rect(-10, 1180, 1100, 800), '#77889a', { boil: 0 }); rain(t, 34, .22); const fl = flashAt(t); if (fl > .3) screenRect('#fff', fl * .6);
  const bz = u < .5 ? Math.sin(t * 90) * 9 : 0, k = eo(seg(u, 0, .28)); reset(); translate(540 + bz, 900 + (1 - k) * 900); rotate(-.05); 
  shape(noodle([560, 1300], [220, 430], 0, 250, 190), { fill: C.skinK, lw: 9 }); shape(rr(-330, -640, 660, 1240, 76), { fill: '#23263a', lw: 10 }); shape(rr(-292, -592, 584, 1144, 44), { fill: '#fdfcf7', lw: 7, shade: () => { flat(rect(-300, -600, 600, 190), '#f47a20'); } });
  text('TRÀ SỮA 24H', 0, -500, { font: BG(56), fill: '#fff' }); milktea(-150, -260, 1.35, { level: .85 }); text('× 40 ly', 80, -270, { font: BA(92), fill: INK });
  st([[-240, -150], [240, -150]], '#d9d5cb', 6); const c = popS(t, s.t0 + .5, .24); if (c > 0) { push(); translate(0, -40); scale(c); shape(rr(-262, -76, 524, 152, 22), { fill: '#e0341f', lw: 8 }); text('CANCELLED', 0, 6, { font: BG(74), fill: '#fff' }); pop(); }
  const d = popS(t, inV('j1', .5), .24); text('Reason:', 0, 120, { font: BA(56), fill: '#7a7486' }); if (d > 0) { push(); translate(0, 232); scale(d); shape(rr(-262, -78, 524, 156, 22), { fill: '#ffd23f', lw: 8 }); text('ACT OF GOD', 0, 6, { font: BG(72), fill: INK }); pop(); TX.push({ id: 'ph', text: 'ACT OF GOD', x0: 280, y0: 1050, x1: 800, y1: 1210 }); }
  shape(rr(-150, 400, 300, 76, 38), { fill: '#e6e2d8', lw: 6 }); text('OK :(', 0, 441, { font: BA(46), fill: '#7a7486' });
  for (let i = 0; i < 4; i++) shape(noodle([-392, 50 + i * 150], [-268, 60 + i * 146], 0, 96, 86), { fill: C.skinK, lw: 8 });
};
const cupFly = (t, t0, y0, k = 1, z = 1) => { const v = (t - t0) * k; if (v < 0 || v > 1.1) return; reset(); group(1220 - v * 1500, y0 + Math.sin(v * 8) * 80, -v * 13, z, z, () => milktea(0, 0, 1, { level: .8 })); };
D_.window = (t, tq, s) => {
  R.setPal(R.STORM); const u = t - s.t0, fl = flashAt(t); R.cam3(lerp(6.6, 6.9, ss(seg(u, 0, s.d))), 1.75, 5.56, Math.PI / 2, .02, 1050, { shake: 4, t });
  const sky = z => { if (Math.abs(z - 4.6) > .1) return; for (let i = 0; i < 26; i++) { const v = (t * 2.4 + hash(i)) % 1, zz = z + .05 + hash(i + 3) * 1.8, yy = 2.85 - v * 1.75; R.seg3([9.17, yy, zz], [9.17, Math.max(1.02, yy - .2), Math.min(z + 1.88, zz + .05)], '#9fb8d8', 4); }
    if (fl > .3) { const p = [[4.95, 2.88], [5.2, 2.3], [5.05, 2.25], [5.4, 1.5], [5.25, 1.45], [5.45, 1.05]]; for (let i = 1; i < p.length; i++) R.seg3([9.16, p[i - 1][1], p[i - 1][0]], [9.16, p[i][1], p[i][0]], '#fff6b0', 16); }
    for (const [d, y, sp_] of [[.15, 2.1, 1.5], [.5, 1.5, 1.3], [.75, 2.4, 1.6], [1.05, 1.8, 1.4], [1.3, 1.35, 1.7]]) { const v = (u - d) * sp_; if (v > 0 && v < 1) R.putFn(9.1, y + Math.sin(v * 8) * .15, lerp(z + 1.75, z + .15, v), () => { rotate(-v * 11); milktea(0, 0, .8, { level: .8 }); }); } };
  R.classroom(t, { from: 0, rows: 4, wind: 1.1, sky, flash: 0, flick: true, extra: () => ({ back: true, brow: 1 }), items: [] });
  if (fl > 0) screenRect('#eaf4ff', fl * .5);
};
D_.ask = (t, tq, s) => {
  R.setPal(R.STORM); const u = t - s.t0, k = ss(seg(u, 0, s.d)); R.cam3(2.81, 1.36, lerp(1.62, 1.45, k), Math.PI, -.04, 1600); const w = Math.sin(t * 9) * .5 + 1.2, g_ = tq > inV('j2', .45);
  R.classroom(t, { rows: 3, wind: .8, flick: true, extra: n => n === 10 ? null : mood.storm(t)(n), items: items(seat('linh', { t, turn: .1, face: -1, hairSwing: w, brow: .7, browUp: .5, look: g_ ? [0, 0] : [.3, -.9], eyeS: 1.06, ...THINKHEAD, mouth: { sm: g_ ? .3 : 0, w: .9 }, armR: THINK, armL: { h: [-22, 96], pose: 'relax' } }), seat('khoa', { t, face: 1, turn: .8, look: [.3, -.9], brow: 1, mouth: { sm: -.6 } }), seat('minh', { t, face: -1, turn: .8, look: [.3, -.9], brow: 1, mouth: { sm: -.6 } })) });
  for (let i = 0; i < 5; i++) { const v = (t * .9 + i / 5) % 1; reset(); group(1200 - v * 1500, [180, 330, 470, 1330, 1470][i] + Math.sin(v * 9 + i) * 50, v * 9 + i, 1, Math.cos(v * 12 + i), () => shape(rect(-34, -46, 68, 92), { fill: '#e8eef2', lw: 5 })); }
};
D_.end = (t, tq, s) => {
  R.setPal(R.STORM); const u = t - s.t0, k = eio(seg(u, 0, 2.2)), fl = flashAt(t), blow = s.t0 + 1.55, gone = tq > blow, w = Math.sin(t * 9) * .5 + 1.2; R.cam3(2.98, lerp(1.5, 1.72, k), lerp(4.4, 5.0, k), 0, lerp(-.02, .05, k), 1230, { shake: 3, t });
  const c = R.P3(3.95, 1.3, 1.2); LEVEL = .16;
  R.classroom(t, { from: 1, rows: 1, wind: .9, flick: true, board: board({ fade: 0, p: 0, wiped: 400 }), items: items(trio(t, a => ({ hairSwing: -w, turn: .9 * (a === 'minh' ? -1 : 1), look: gone ? [-.7 * (a === 'minh' ? -1 : 1), -.3] : [.7 * (a === 'minh' ? -1 : 1), 0], brow: 1, lean: a === 'minh' ? .06 : -.06, mouth: { sm: -.4, o: gone ? .4 : 0, w: .7 }, armR: { h: [18, 120], bend: 12 } })),
    R.actor(4.12, 1.2, Thay(t, { face: -1, turn: .2, lid: gone ? .12 : .56, look: gone ? [.8, -.3] : [0, 0], browUp: gone ? .8 : 0, strawOnly: gone, armR: gone ? { h: [40, 20], pose: 'open' } : SIP(), lean: -.05 }))) });
  for (let i = 0; i < 6; i++) { const v = (t * .8 + i / 6) % 1; reset(); group(1200 - v * 1500, 700 + (i % 3) * 330 + Math.sin(v * 9 + i) * 60, v * 9 + i, .9, .9 * Math.cos(v * 12 + i), () => shape(rect(-34, -46, 68, 92), { fill: '#e8eef2', lw: 5 })); }
  if (gone) { const v = (t - blow) * .9; if (v < 1) { reset(); const e = v * v; group(lerp(c[0], -200, e), lerp(c[1], 500, v) - Math.sin(v * 3) * 90, -v * 12, lerp(.8, 1.7, v), null, () => milktea(0, 0, 1, { level: .16, noStraw: true })); } }
  if (fl > 0) screenRect('#eaf4ff', fl * .45);
  const a = popS(t, VO.j3 + .1, .26), b = popS(t, vEnd('j3') + .25, .26); reset();
  if (a > 0) { push(); translate(540, 330); scale(a); rotate(-.03); lbl('e1', 'ACT OF GOD', 0, 0, { font: BG(136), fill: '#fff6dd', outlineW: 28 }); pop(); fixTX('e1', 540, 330); }
  if (b > 0) { push(); translate(540, 520); scale(b); rotate(.015); shape(rr(-430, -72, 860, 144, 30), { fill: '#ffd23f', lw: 10 }); lbl('e2', 'XEM Ở TẬP 5 NHÉ!', 0, 6, { font: BG(76), fill: INK }); pop(); fixTX('e2', 540, 520); }
};

// ———————————————— overlays ————————————————
function tag(t) {
  for (const [id, [code, desc, bg, fg, upto]] of Object.entries(TAGS)) {
    const a = SH[id].t0 + (WIPES[id] || 0) * .6 + .05, b = SH[upto].t0; if (t < a || t >= b) continue; const u = t - a, n = Math.floor(u * 40), full = code + desc;
    reset(); translate(56, 96); scale(popS(t, a, .2)); g.font = '400 62px VT323'; const w = Math.max(g.measureText('▶ ' + code).width, g.measureText(desc).width * 50 / 62) + 56;
    shape(rr(0, 0, w, 132, 14), { fill: bg, lw: 7 }); text('▶ ' + code.slice(0, n) + (n < code.length && Math.floor(t * 6) % 2 ? '█' : ''), 24, 42, { font: '400 62px VT323', fill: fg, align: 'left' }); text(desc.slice(0, Math.max(0, n - code.length)), 26, 96, { font: '400 50px VT323', fill: fg, align: 'left' });
    TX.push({ id: 'tag_' + id, text: full, x0: 56, y0: 96, x1: 56 + w, y1: 228, pass: ['sea', 'orbit', 'stone'].includes(id) });
  }
}
const WHO = { linh: ['LINH', '#f47a20'], khoa: ['KHOA', '#0e9f4f'], thay: ['THẦY', '#7d3757'], vua: ['NHÀ VUA', '#c78c1f'], app: ['APP', '#3b6fd6'], narrator: ['NGƯỜI DẪN', '#2b3f9b'] };
const SUBS = []; { const order = Object.entries(VO).sort((a, b) => a[1] - b[1]); order.forEach(([id, t0], i) => { const L = LINE[id], d = DURS[id], parts = capOf(L).split('|').map(x => x.trim()), tot = parts.join('').length, next = order[i + 1]?.[1] ?? DUR; let a = t0; const quiet = { i2: SH.silence.t0, c2: SH.pKing.t0, c3: SH.pKhoa.t0, h3: SH.here.t1 }[id];
  parts.forEach((p, j) => { const last = j === parts.length - 1, e = last ? Math.min(Math.max(t0 + d + .45, a + Math.max(1.1, p.length / 17)), next - .02, quiet ?? 1e9) : a + d * p.length / tot; SUBS.push({ id: id + (parts.length > 1 ? '.' + j : ''), who: L.who, t0: a, t1: e, text: p }); a = e; }); }); }
function wrap(str, max = 930) { if (str.includes('\n')) return str.split('\n'); g.setTransform(1, 0, 0, 1, 0, 0); g.font = BA(58); if (g.measureText(str).width <= max) return [str]; const ws = str.split(' '); let best = null; for (let i = 1; i < ws.length; i++) { const a = ws.slice(0, i).join(' '), b = ws.slice(i).join(' '), m = Math.max(g.measureText(a).width, g.measureText(b).width); if (!best || m < best[0]) best = [m, a, b]; } return [best[1], best[2]]; }
function subs(t) {
  const s = SUBS.find(x => t >= x.t0 && t < x.t1); if (!s) return; const ls = wrap(s.text), [nm, col] = WHO[s.who], y = 1628 - (ls.length - 1) * 34; reset(); const p = back(seg(t, s.t0, s.t0 + .12), 2);
  g.font = BA(32); const nw = g.measureText(nm).width + 44; push(); translate(540, y - 74); scale(/\.[1-9]/.test(s.id) ? 1 : p); shape(rr(-nw / 2, -27, nw, 54, 18), { fill: col, lw: 5.5 }); text(nm, 0, 3, { font: BA(32), fill: '#fff' }); pop();
  ls.forEach((l, i) => text(l, 540, y + i * 68, { font: BA(58), fill: '#fff', outlineW: 15 }));
}
function wipes(t) { for (const [id, hw] of Object.entries(WIPES)) { const d = Math.abs(t - SH[id].t0); if (d < hw) Wd.swirl(1 - d / hw, t); } }
const shotAt = t => Object.values(SH).find(s => t >= s.t0 && t < s.t1) || SH.end;

function render(t) {
  t = Math.min(t, DUR - 1e-4); frame(t); TX = []; R.setPal(R.DAY); LEVEL = .8; screenRect('#000'); const s = shotAt(t); D_[s.id](t, q(t), s); wipes(t); tag(t); subs(t);
}

// ———————————————— sound events ————————————————
function events() {
  const ev = [], add = (type, t, o = {}) => ev.push({ type, t: +t.toFixed(3), ...o }), s = id => SH[id].t0, e = id => SH[id].t1;
  for (const [id, t0] of Object.entries(VO)) add('vo', t0, { id, who: LINE[id].who });
  for (const x of SUBS) add('sub', x.t0, { t1: +x.t1.toFixed(3), text: x.text });
  for (const x of Object.values(SH)) add('shot', x.t0, { id: x.id, world: x.world, d: +x.d.toFixed(3) });
  for (const [id, hw] of Object.entries(WIPES)) add('swirl', s(id) - hw - .06, { d: hw * 2 + .3 });
  add('slam', .17); add('slurp', s('sip') + .02, { d: .62 }); add('gasp', s('gasp') + .06); add('whoosh', s('sue') + .1); add('chalkTap', inV('a4', .6));
  add('chalk', s('write') + .1, { d: vEnd('a5') - s('write') - .1 }); add('pullback', vEnd('a5') - .3); [0, .16, .32].forEach((x, i) => add('blip', s('guess') + .08 + x, { p: i })); add('ding', inV('a6', .56), { v: .5 });
  add('laugh', s('title') + .02, { d: 3.4 }); add('titleHit', s('title') + .28); add('titleHit2', s('title') + .58);
  add('chalkTap', inV('b1', .36)); add('chalkSpiral', inV('b1', .36), { d: e('circle') - inV('b1', .36) }); add('portalOpen', s('open') + .05); add('wind', s('open') + .2, { d: 2.4 }); for (const f of FLY) add(f[0] === 'paper' ? 'paper' : 'fly', s('open') + f[1] + .1, { v: .7 }); add('scream', s('open') + .95, { d: 1.2 }); add('slurp', s('open') + 1.3, { d: .45, v: .7 }); add('gulpPortal', s('open') + 2.25);
  add('trumpet', s('pWide') + .25); add('cloth', VO.c1 - .1); add('paper', s('pGift') + .1); add('sparkle', VO.c2); add('paper', vEnd('c2') + .15); add('snapz', s('pKhoa') + .02); add('paper', inV('c3', .5), { v: 1.2 });
  add('sneakstep', s('pSnail') + .1); add('gavel', s('pSnail') + .95); add('stampBad', s('pSnail') + .97);
  add('freeze', s('quiz') + .01); [.05, .2, .35].forEach(x => add('slipper', s('quiz') + x)); add('pop', inV('d1', .16)); add('pop', inV('d1', .66)); const go = vEnd('d1') + .15; for (let i = 0; i < 5; i++) add('tick', go + i, { n: i }); add('slurp', go + 1.35, { d: 2.2, v: .55 }); add('timeup', go + 5);
  add('whoosh', s('reason') + .05); add('emptyWhoosh', inV('d2', .1)); add('moth', inV('d2', .18), { d: 1.6 }); add('stampBad', inV('d2', .5), { v: .7 });
  add('tiltUp', s('cTilt') + .25); add('ding', s('cCorn') + .08); add('pop', s('cCorn') + .3); add('dingSmall', vEnd('e2') + .1); add('key', vEnd('e2') + .48); add('gavel', vEnd('e2') + .95); add('stampGood', vEnd('e2') + .97);
  add('pop', inV('e3', .3)); add('strike', inV('e3', .58)); add('stampGood', inV('e3', .72), { v: .6 }); add('creak', inV('e3', .8)); add('sneeze', inV('e4', .74)); add('fly2', inV('e4', .74) + .12, { d: 1.1 });
  for (const [k, l] of [['stone', 'f1'], ['sea', 'f2'], ['orbit', 'f3']]) { add('pop', VO[l] + .05); add('good', vEnd(l) + .02); } add('fire', s('stone') + .1, { d: SH.stone.d - .2 }); add('scrub', s('sea') + .1, { d: SH.sea.d - .2 }); add('beep', s('orbit') + .2); add('pinky', inV('f3', .7));
  add('pop', inV('g1', .1)); add('pop', inV('g1', .38)); add('whoosh', inV('g1', .62)); add('whoosh', inV('g1', .8)); add('ding', inV('g1', .95)); add('pop', inV('g2', .12)); add('pop', inV('g2', .45)); add('titleHit2', inV('g2', .74)); add('fall', vEnd('h1') + .12, { d: .45 });
  [.14, .3, .44, .62].forEach((x, i) => add('thud', s('land') + x, { v: i === 3 ? .6 : 1 })); add('cough', s('land') + 1.45); add('slurp', vEnd('h3') + .32, { d: .55 });
  add('click', s('screen') + .1); add('strike', inV('h4', .22)); add('click', inV('h4', .4)); add('whoosh', inV('h4', .66), { v: .6 }); add('stampGood', inV('h4', .82), { v: .6 }); add('deskSoft', s('sad') + .35); [.06, .28, .5].forEach(x => { add('slipper', s('offer') + x, { v: .7 }); add('slipper', s('screen') + x); add('slipper', s('cTilt') + x, { v: .5 }); }); add('slurpEnd', vEnd('h5') + .15, { d: .85 });
  add('ideaTing', s('idea') + .6); add('glint', s('tray') + .45); add('squeak', inV('i1', .2)); add('squeak', inV('i1', .35)); add('slurp', s('offer') + .05, { d: .9, v: .5 }); add('gulp', s('silence') + 1.4); add('snapz', s('gotcha')); add('pop', s('verdict') + .02); add('gavel', s('verdict') + .75); add('stampGood', s('verdict') + .77);
  add('cheer', s('cheer') - .25, { d: SH.cheer.d + .8 }); add('zip', s('wallet') + .35); add('moth', s('wallet') + .7, { d: 1.8 });
  add('wipeBoard', s('wipe') + .05, { d: SH.wipe.d - .3 }); add('clap', s('wipe') + .4); add('clap', s('wipe') + 1.1); add('clap', s('wipe') + 1.8); add('cough', s('wipe') + 1.35, { v: .7 }); add('flick', s('wipe') + 2.1); FLASH.forEach((x, i) => add('thunder', x + (i === 1 ? .05 : .15), { v: i === 1 ? 1 : .7 }));
  add('buzz', s('phone') + .02); add('stampBad', s('phone') + .5, { v: .5 }); add('pop', inV('j1', .5)); [.15, .5, .75, 1.05].forEach(x => add('fly', s('window') + x)); add('rain', s('wipe'), { d: DUR - s('wipe') }); add('gust', s('window'), { d: 2.2 }); add('gust', s('end') + .9, { d: 2 }); add('fly2', s('end') + 1.55, { d: .9 }); add('pop', VO.j3 + .1); add('titleHit2', vEnd('j3') + .25); add('slurp', s('end') + .3, { d: 1.1, v: .5 });
  return ev.sort((a, b) => a.t - b.t);
}
window.render = render; window.DUR = +DUR.toFixed(3); window.EV = events(); window.SUBS = SUBS; window.SH = SH; window.TEXTS = t => { render(t); return TX.map(x => ({ ...x })); };
for (const f of ['800 50px "Baloo 2"', '700 50px "Baloo 2"', '400 60px Bungee', '400 40px VT323']) await document.fonts.load(f, 'Ắếợ');
render(parseFloat(new URLSearchParams(location.search).get('t') ?? '1'));
window.READY = true;
