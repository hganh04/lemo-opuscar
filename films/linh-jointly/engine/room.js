// room.js — lecture hall in building A as a small 3D set: turquoise walls, green board, pull-down screen, long beige tables,
// black chairs, brown curtains. Everything is projected to the screen first and then inked with the toon line, so the camera
// can crane, dolly and pan like a real one. Metres; x to the right when facing the board, y up, z from the board to the back.
import { clamp, lerp, hash, TAU } from '/core/lib.js';
import { W, H, INK, S, g, push, pop, translate, scale, rotate, reset, setM, getM, shape, fillOnly, stroke, ell, arc, rr, rect, spline, noodle, dot, text, st, flat, sp, weight, group, alpha } from './toon.js';
import { person, C, DIMS } from './chars.js';
import * as F from './film.js';

export const U = 327;                    // rig units per metre
export const ROOM = { x1: 9.2, y1: 3.5, z1: 11.4 };
export const BOARD = { x0: .55, x1: 4.75, y0: 1.0, y1: 2.5 }, SCREEN = { x0: 5.15, x1: 7.35, y0: 1.05, y1: 3.0 };
export const ROWS = [2.7, 4.1, 5.5, 6.9, 8.3], TB = .6, BLK = [[.45, 4.25], [5.05, 8.85]];
export const DAY = {
  wall: '#7fd8d1', wallS: '#66c3bc', ceil: '#f3f6f2', ceilL: '#d5ddd8', floor: '#ccd6d4', floorL: '#b2bfbd', skirt: '#4fa8a1', board: '#1f6d56', frame: '#c9ccd2', top: '#f0dcb4', topS: '#d9bd8a', panel: '#e2c795',
  leg: '#f7f7f4', chair: '#3d4152', chairS: '#2a2d3b', win: '#eaf8ff', winS: '#c6e9f7', cur: '#a8754a', curS: '#855733', screen: '#ffffff', tube: '#ffffff', wood: '#b08a5a', desk: '#c99a63',
};
export const STORM = { ...DAY, wall: '#5a93a5', wallS: '#487d90', ceil: '#a9b8c4', ceilL: '#8fa0ae', floor: '#8c9cab', floorL: '#77889a', skirt: '#3c6b7d', board: '#17503f', top: '#c9b795', topS: '#a99470', panel: '#b8a27c', win: '#46546f', winS: '#35415a', cur: '#7d5638', curS: '#5e3e27', screen: '#d5dbe4', leg: '#ccd3da' };
export let PALR = DAY; export const setPal = p => { PALR = p; };

// ———— camera ————
let K = null;
export const lens = () => K;
export function cam3(x, y, z, yaw = 0, pitch = 0, f = 1150, { roll = 0, shake = 0, t = 0, ox = 0, oy = 0 } = {}) {
  if (shake) { const n = Math.floor(t * 24); ox += (hash(n) - .5) * shake * 2; oy += (hash(n + 77) - .5) * shake * 2; }
  K = { x, y, z, sy: Math.sin(yaw), cy: Math.cos(yaw), sp: Math.sin(pitch), cp: Math.cos(pitch), f, roll, cr: Math.cos(roll), sr: Math.sin(roll), ox, oy };
  reset();
}
const view = p => { const dx = p[0] - K.x, dy = p[1] - K.y, dz = p[2] - K.z, xc = dx * K.cy + dz * K.sy, zf = dx * K.sy - dz * K.cy; return [xc, dy * K.cp - zf * K.sp, zf * K.cp + dy * K.sp]; };
const NEAR = .22;
const scr = v => { const x = K.f * v[0] / v[2], y = -K.f * v[1] / v[2]; return [W / 2 + K.ox + x * K.cr - y * K.sr, H / 2 + K.oy + x * K.sr + y * K.cr]; };
export const depth = (x, y, z) => view([x, y, z])[2];
export const P3 = (x, y, z) => { const v = view([x, y, z]); if (v[2] < NEAR) v[2] = NEAR; const s = scr(v); return [s[0], s[1], K.f / v[2]]; };   // screen x, y, pixels per metre
function clipPoly(ps) {
  const v = ps.map(view), out = [];
  for (let i = 0; i < v.length; i++) {
    const a = v[i], b = v[(i + 1) % v.length], ia = a[2] >= NEAR, ib = b[2] >= NEAR;
    if (ia) out.push(a);
    if (ia !== ib) { const u = (NEAR - a[2]) / (b[2] - a[2]); out.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u), NEAR]); }
  }
  return out.map(scr);
}
const LIM = 2600;   // keep far-off-screen points finite
export function face(ps, fill, o = {}) {
  let s = clipPoly(ps); if (s.length < 3) return;
  s = s.map(([x, y]) => [clamp(x, -LIM, W + LIM), clamp(y, -LIM, H + LIM)]);
  if (s.every(p => p[0] < -20) || s.every(p => p[0] > W + 20) || s.every(p => p[1] < -20) || s.every(p => p[1] > H + 20)) return;
  reset(); shape(s, { fill, ...o });
}
export function seg3(a, b, col, lw = 4) { const va = view(a), vb = view(b); if (va[2] < NEAR && vb[2] < NEAR) return; const cl = (p, q) => { if (p[2] >= NEAR) return p; const u = (NEAR - p[2]) / (q[2] - p[2]); return [lerp(p[0], q[0], u), lerp(p[1], q[1], u), NEAR]; };
  const A = scr(cl(va, vb)), B = scr(cl(vb, va)); if (Math.max(...A.map(Math.abs), ...B.map(Math.abs)) > 6000) return; reset(); st([A, B], col, lw); }
// axis-aligned box, visible faces only
export function box(x0, x1, y0, y1, z0, z1, top, side, front, o = {}) {
  if (K.y > y1) face([[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], top, o);
  if (K.y < y0) face([[x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]], side, o);
  if (K.x < x0) face([[x0, y0, z0], [x0, y1, z0], [x0, y1, z1], [x0, y0, z1]], side, o);
  if (K.x > x1) face([[x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1]], side, o);
  if (K.z < z0) face([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0]], front, o);
  if (K.z > z1) face([[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], front, o);
}
// flat plane drawn with ordinary 2D code: origin at (x,y,z), 100 local units = 1 m, y down. dir: +1 on the front wall, -1 on the back wall
export function plane(x, y, z, fn, dir = 1) {
  if (depth(x, y, z) < .4) return;
  // affine map taken where the lens looks, so that perspective does not skew what is on screen
  const m = getM(), dz = z - K.z, u0 = clamp((K.x + dz * -K.sy / (K.cy || 1e-6) - x) * dir, 0, 4.5), v0 = clamp(y - (K.y + Math.abs(dz) * Math.tan(Math.asin(K.sp))), -1, 3), h = .25, q = (u, v) => P3(x + dir * u, y - v, z);
  const o = q(u0, v0), a1 = q(u0 + h, v0), a0 = q(u0 - h, v0), b1 = q(u0, v0 + h), b0 = q(u0, v0 - h), s = 200 * h, A = [(a1[0] - a0[0]) / s, (a1[1] - a0[1]) / s, (b1[0] - b0[0]) / s, (b1[1] - b0[1]) / s];
  setM([...A, o[0] - (A[0] * u0 + A[2] * v0) * 100, o[1] - (A[1] * u0 + A[3] * v0) * 100]); push(); fn(); pop(); setM(m);
}
// a character standing at (x, z); returns nothing, scales with distance
export function put(x, z, P, y = 0) {
  if (depth(x, .8, z) < .45) return;
  const [sx, sy, k] = P3(x, y, z), s = k / U; if (sx < -400 * s || sx > W + 400 * s) return;
  if (P.dir != null) {   // dir: where the figure faces in the world, same convention as the camera's yaw (0 = towards the board, PI = towards the back)
    const v = Math.atan2(x - K.x, -(z - K.z)), a = P.dir - v, sn = Math.sin(a), back = Math.cos(a) > .22; P = { ...P, face: 1, back: P.back ?? back, body: P.body ?? clamp(sn * 1.45, -1.5, 1.5), turn: clamp(sn * 1.45 + (P.turnHead ?? 0), -1.5, 1.5) };
  }
  if (P.shadow !== false && y < .8 && P.only !== 'arms' && !P.sit) shadow(x, z, .3 * (P.s ?? 1) * (1 - y * .8));
  reset(); const o = S.lwScale; S.lwScale = clamp(s * 1.25, .38, 1); if (K.roll) { translate(sx, sy); rotate(K.roll); translate(-sx, -sy); }
  person({ ...P, x: sx + (P.dx || 0) * s, y: sy + (P.dy || 0) * s, s: (P.s ?? 1) * s }); S.lwScale = o;
}
export function shadow(x, z, r = .3, a = .2) { const pts = []; for (let i = 0; i < 20; i++) { const b = i / 20 * TAU; pts.push([x + Math.cos(b) * r, .004, z + Math.sin(b) * r * .8]); } face(pts, `rgba(24,16,48,${a})`, { stroke: false, boil: .4 }); }
export function putFn(x, y, z, fn) { if (depth(x, y, z) < .4) return; const [sx, sy, k] = P3(x, y, z), s = k / U; reset(); const o = S.lwScale; S.lwScale = clamp(s * 1.25, .38, 1); push(); translate(sx, sy); scale(s); fn(s); pop(); S.lwScale = o; }

// like putFn, but lying on an upright board that faces +z (dir 1) or −z (dir −1): follows the perspective. U units, y down
export function decal(x, y, z, fn, dir = 1) {
  if (depth(x, y, z) < .4) return; const h = .3, a = P3(x + dir * h, y, z), a0 = P3(x - dir * h, y, z), b = P3(x, y + h, z), b0 = P3(x, y - h, z), o = P3(x, y, z), k = 2 * h * U, s = o[2] / U, m = getM(), w = S.lwScale; reset();
  setM([(a[0] - a0[0]) / k, (a[1] - a0[1]) / k, (b0[0] - b[0]) / k, (b0[1] - b[1]) / k, o[0], o[1]]); S.lwScale = clamp(s * 1.25, .38, 1); push(); fn(s); pop(); setM(m); S.lwScale = w;
}
// ———— shell ————
function shell(t, o) {
  const R = ROOM, c = PALR, no = { stroke: false, boil: 0 };
  face([[0, 0, 0], [R.x1, 0, 0], [R.x1, 0, R.z1], [0, 0, R.z1]], c.floor, no);
  for (let z = .6; z < R.z1; z += 1.2) seg3([0, 0, z], [R.x1, 0, z], c.floorL, 3); for (let x = .8; x < R.x1; x += 1.2) seg3([x, 0, 0], [x, 0, R.z1], c.floorL, 3);
  face([[0, R.y1, 0], [R.x1, R.y1, 0], [R.x1, R.y1, R.z1], [0, R.y1, R.z1]], c.ceil, no);
  for (let z = .9; z < R.z1; z += 1.4) seg3([0, R.y1, z], [R.x1, R.y1, z], c.ceilL, 3); for (let x = 1.1; x < R.x1; x += 1.4) seg3([x, R.y1, 0], [x, R.y1, R.z1], c.ceilL, 3);
  const wall = (ps, col) => face(ps, col, { lw: 6 });
  wall([[0, 0, 0], [0, R.y1, 0], [0, R.y1, R.z1], [0, 0, R.z1]], c.wallS); wall([[R.x1, 0, 0], [R.x1, R.y1, 0], [R.x1, R.y1, R.z1], [R.x1, 0, R.z1]], c.wallS);
  wall([[0, 0, 0], [R.x1, 0, 0], [R.x1, R.y1, 0], [0, R.y1, 0]], c.wall); if (K.cy < 0) wall([[0, 0, R.z1], [R.x1, 0, R.z1], [R.x1, R.y1, R.z1], [0, R.y1, R.z1]], c.wall);
  face([[0, 0, .01], [R.x1, 0, .01], [R.x1, .14, .01], [0, .14, .01]], c.skirt, { lw: 4 }); if (K.cy < 0) face([[0, 0, R.z1 - .01], [R.x1, 0, R.z1 - .01], [R.x1, .14, R.z1 - .01], [0, .14, R.z1 - .01]], c.skirt, { lw: 4 });
  // tube lights
  for (const z of [2, 5, 8]) for (const x of [2.3, 6.9]) face([[x - .7, R.y1 - .02, z], [x + .7, R.y1 - .02, z], [x + .7, R.y1 - .02, z + .28], [x - .7, R.y1 - .02, z + .28]], (o.flick && hash(Math.floor(t * 12) + x) > .72) ? c.ceilL : c.tube, { lw: 4 });
  // windows with curtains on the right wall
  for (const z of [1.2, 4.6, 8.0]) windowR(z, t, o);
  box(R.x1 - .32, R.x1, 0, R.y1, 3.5, 4.1, c.wall, c.wall, c.wallS, { lw: 5 });   // pillar
}
function windowR(z, t, o) {
  const x = ROOM.x1 - .02, c = PALR, w = 1.9;
  face([[x, 1.0, z], [x, 2.9, z], [x, 2.9, z + w], [x, 1.0, z + w]], o.flash > .5 ? '#ffffff' : c.win, { lw: 6 });
  if (o.sky) o.sky(z);
  for (const u of [1 / 3, 2 / 3]) seg3([x, 1, z + w * u], [x, 2.9, z + w * u], INK, 5); seg3([x, 2.35, z], [x, 2.35, z + w], INK, 5);
  const blow = o.wind || 0;
  for (const [a, b, d] of [[z - .22, z + .3, 1], [z + w - .3, z + w + .22, -1]]) {
    const pts = []; const n = 10; for (let i = 0; i <= n; i++) pts.push([x - .05 - blow * (i / n) * (.35 + .2 * Math.sin(t * 7 + i * .7 + z)), 3.02 - i * .24, a]); for (let i = n; i >= 0; i--) pts.push([x - .05 - blow * (i / n) * (.5 + .25 * Math.sin(t * 7 + i * .7 + z + 1)), 3.02 - i * .24, b]);
    face(pts, c.cur, { lw: 5 }); for (const u of [.3, .65]) { const zz = lerp(a, b, u); seg3([x - .06, 3.0, zz], [x - .06 - blow * .5, .66, zz], c.curS, 4); }
  }
  seg3([x - .08, 3.06, z - .35], [x - .08, 3.06, z + w + .35], INK, 7);
}
export function boardFrame(o) {
  const B = BOARD, c = PALR;
  face([[B.x0 - .06, B.y0 - .06, .02], [B.x1 + .06, B.y0 - .06, .02], [B.x1 + .06, B.y1 + .06, .02], [B.x0 - .06, B.y1 + .06, .02]], c.frame, { lw: 6 });
  face([[B.x0, B.y0, .03], [B.x1, B.y0, .03], [B.x1, B.y1, .03], [B.x0, B.y1, .03]], c.board, { lw: 5 });
  box(B.x0 + .1, B.x1 - .1, B.y0 - .12, B.y0 - .07, .02, .14, c.frame, c.frame, c.frame, { lw: 4 });
  const Sx = SCREEN; if (o.noScreen) return;
  box(Sx.x0 - .08, Sx.x1 + .08, Sx.y1, Sx.y1 + .14, .05, .2, c.leg, c.leg, c.leg, { lw: 5 });
  face([[Sx.x0, Sx.y0, .1], [Sx.x1, Sx.y0, .1], [Sx.x1, Sx.y1, .1], [Sx.x0, Sx.y1, .1]], o.screenCol ?? c.screen, { lw: 7 });
  box(Sx.x0 - .02, Sx.x1 + .02, Sx.y0 - .06, Sx.y0, .06, .14, c.chairS, c.chairS, c.chairS, { lw: 4 });
}
export function clock(x, y, z, t, dir, hhmm = [8, 5]) {
  plane(x, y, z, () => {
    shape(ell(0, 0, 27, 27, 30), { fill: '#fff', lw: 5.5 }); const m = (hhmm[1] + t / 60) / 60 * TAU - TAU / 4, h = (hhmm[0] + hhmm[1] / 60) / 12 * TAU - TAU / 4, s = Math.floor(t) / 60 * TAU - TAU / 4;
    for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; stroke([[Math.cos(a) * 20, Math.sin(a) * 20], [Math.cos(a) * 23, Math.sin(a) * 23]], 2.5); }
    stroke([[0, 0], [Math.cos(h) * 12, Math.sin(h) * 12]], 5); stroke([[0, 0], [Math.cos(m) * 19, Math.sin(m) * 19]], 4); st([[0, 0], [Math.cos(s) * 20, Math.sin(s) * 20]], '#e8392b', 2.5);
  }, dir);
}
function backWall(t, time) {
  const z = ROOM.z1 - .03;
  clock(4.65, 2.95, z, t, -1, time);
  plane(7.9, 2.55, z, () => { shape(rr(0, 0, 250, 135, 4), { fill: '#c99a63', lw: 5 }); shape(rr(8, 8, 234, 119, 3), { fill: '#e9cf9f', lw: 4 }); [['#fff', 20, 20, 60, 44], ['#ffe27a', 92, 16, 52, 60], ['#cdeccd', 156, 24, 70, 40], ['#fff', 28, 74, 84, 40], ['#ffd0a8', 128, 82, 44, 34], ['#cfe3ff', 184, 74, 46, 44]].forEach(([c, a, b, w, h]) => { shape(rr(a, b, w, h, 2), { fill: c, lw: 3 }); st([[a + 8, b + h * .4], [a + w - 8, b + h * .4]], '#9aa3ad', 2.5); st([[a + 8, b + h * .65], [a + w - 16, b + h * .65]], '#9aa3ad', 2.5); }); }, -1);
  plane(3.7, 2.62, z, () => { shape(rr(0, 0, 200, 90, 6), { fill: '#2b3f9b', lw: 5 }); text('KHU A', 100, 34, { font: '800 44px "Baloo 2"', fill: '#fff' }); text('PHÒNG A203', 100, 68, { font: '800 25px "Baloo 2"', fill: '#ffe27a' }); }, -1);
}
// ———— furniture ————
function table(x0, x1, z) {
  const c = PALR, d = z + .52, k = P3((x0 + x1) / 2, TB, z)[2] / U;
  weight(clamp(k * 1.3, .4, 1), () => {
    const xm = (x0 + x1) / 2;
    if (K.z > z) {   // seen from behind: legs then slab
      for (const x of [x0 + .06, xm, x1 - .06]) { seg3([x, 0, z + .06], [x, TB, z + .02], INK, 15); seg3([x, 0, z + .06], [x, TB, z + .02], c.leg, 7); seg3([x, 0, d - .04], [x, TB, d - .08], INK, 17); seg3([x, 0, d - .04], [x, TB, d - .08], c.leg, 9); }
    } else {
      for (const x of [x0 + .06, xm, x1 - .06]) { seg3([x, 0, d - .04], [x, TB, d - .06], INK, 14); seg3([x, 0, d - .04], [x, TB, d - .06], c.leg, 6); }
      for (const [a, b] of [[x0 + .12, xm - .06], [xm + .06, x1 - .12]]) {
        face([[a, .2, z + .04], [b, .2, z + .04], [b, TB - .05, z + .04], [a, TB - .05, z + .04]], c.panel, { lw: 5 });
        if (k > .5) for (let i = 0; i < 12; i++) for (let j = 0; j < 3; j++) { const p = P3(lerp(a + .12, b - .12, i / 11), .29 + j * .085, z + .035); reset(); dot(p[0], p[1], 3.4 * k, c.topS); }
      }
      for (const x of [x0 + .06, xm, x1 - .06]) { seg3([x - .03, 0, z], [x - .03, TB, z + .02], INK, 19); seg3([x - .03, 0, z], [x - .03, TB, z + .02], c.leg, 10); }
    }
    box(x0, xm, TB - .045, TB, z - .02, d, c.top, c.topS, c.topS, { lw: 5.5 }); box(xm, x1, TB - .045, TB, z - .02, d, c.top, c.topS, c.topS, { lw: 5.5 });
  });
}
function chair(x, z) {   // black padded cantilever chair, facing the board
  const c = PALR; if (depth(x, .5, z) < .5) return; const k = P3(x, .5, z)[2] / U;
  weight(clamp(k * 1.2, .4, 1), () => {
    for (const s of [-.2, .2]) { seg3([x + s, .02, z + .2], [x + s, .02, z - .2], INK, 7); seg3([x + s, .02, z - .2], [x + s, .38, z - .16], INK, 7); seg3([x + s, .38, z + .16], [x + s, .72, z + .24], INK, 7); }
    box(x - .22, x + .22, .36, .43, z - .2, z + .18, c.chair, c.chairS, c.chairS, { lw: 5 });
    const p = P3(x, .74, z + .22); reset(); shape(rr(p[0] - .21 * p[2], p[1] - .17 * p[2], .42 * p[2], .36 * p[2], .09 * p[2]), { fill: c.chair, lw: 5.5, shade: () => flat(rect(p[0] - .3 * p[2], p[1] + .06 * p[2], .6 * p[2], .3 * p[2]), c.chairS) });
  });
}
function teacherDesk() {
  const c = PALR; box(7.35, 8.75, 0, .66, .95, 1.55, c.top, c.topS, c.panel, { lw: 5.5 });
}
export const SEAT = (row, i) => [[.95, 1.88, 2.81, 3.74, 5.5, 6.43, 7.36, 8.29][i], ROWS[row] + .74];
export const MAIN = { khoa: [0, 1], linh: [0, 2], minh: [0, 3] };

// ———— the whole room. o.items: extra things to sort into the scene [{x, z, y, draw()}]; o.extra(i, row, seat): pose of a class member ————
export function classroom(t, o = {}) {
  shell(t, o); boardFrame(o);
  if (K.cy > -.2 || o.drawBoard) { if (o.board) plane(BOARD.x0, BOARD.y1, .035, o.board); if (o.screen) plane(SCREEN.x0, SCREEN.y1, .11, o.screen); clock(4.95, 3.22, .02, t, 1, o.time); }
  if (K.cy < 0) backWall(t, o.time);
  const it = [{ x: 8, z: 1.25, draw: teacherDesk }];
  const empty = o.empty;
  for (let r = 0; r < ROWS.length; r++) {
    if (o.rows != null && r >= o.rows) break; if (r < (o.from || 0)) continue;
    for (const [a, b] of BLK) it.push({ x: (a + b) / 2, z: ROWS[r] + .25, draw: () => table(a, b, ROWS[r]) });
    for (let i = 0; i < 8; i++) {
      const [x, z] = SEAT(r, i), n = r * 8 + i, main = r === 0 && i >= 1 && i <= 3;
      it.push({ x, z: z + .18, draw: () => chair(x, z + .1) });
      if (main || empty || hash(n * 4.7 + 1) < .13) continue;
      const E = o.extra ? o.extra(n, r, i) : {}; if (E === null) continue;
      it.push({ x, z, draw: () => put(x + (E.ox || 0), z, { who: 'extra', seed: n + 2, sit: !E.stand, face: K.cy < 0 ? (hash(n) > .5 ? 1 : -1) : 1, back: K.cy > .3, shadow: false, blink: Math.floor(t * 12 + hash(n) * 40) % 38 === 0, sq: 1 + .008 * Math.sin(Math.floor(t * 12) / 12 * 2 + n), ...E }, E.y || 0) });
    }
  }
  for (const e of o.items || []) it.push(e);
  sorted(it, o.dof);
}
export function sorted(it, dof) { for (const e of it) e.d = depth(e.x, e.dy ?? .6, e.z) + (e.bias || 0); it.sort((a, b) => b.d - a.d); F.throughLens(it.filter(e => e.d > .3), dof, e => { reset(); e.draw(); }); reset(); }
export const actor = (x, z, P, y = 0) => ({ x, z, draw: () => put(x, z, P, y) });
