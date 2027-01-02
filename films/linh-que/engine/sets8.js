// sets8.js — the lawyer's street door with the clock above it, her office with the paying machine and the cliff of cups, the inside of the tea, the sea of tea
import { clamp, lerp, hash, vnoise, seg, ss, eo, ei, eio, back, TAU } from '/core/lib.js';
import { W, H, INK, S, g, tx, zoom, push, pop, translate, rotate, scale, reset, shape, fillOnly, stroke, ell, arc, rr, rect, noodle, quad, dot, text, st, flat, sp, weight, group, alpha, target } from './toon.js';
import { face, seg3, box, plane, decal, P3, depth, sorted, putFn, shadow, lens, U } from './room.js';
import { milktea, C, hand, bigArm, DIMS, sweat } from './chars.js'; import * as F from './film.js'; import { sleeveOf } from './uniform.js';
const PI = Math.PI, no = { stroke: false, boil: 0 }, BG = z => `400 ${z}px Bungee`, BA = z => `800 ${z}px "Baloo 2"`, VT = z => `400 ${z}px VT323`;
export const TEA = '#d79a5e', TEAS = '#b87a42', TEAD = '#7d4a2a', CREAM = '#fff0d6', GLOW = '#4ff0e0';

// ———————————————— the clock over the door: 1.05 m across the half. hm [h, m, s] ————————————————
export function clockFace(r, hm = [7, 59, 0], { crack = 0, glow = 0 } = {}) {   // 2D, centre 0,0
  shape(ell(0, 0, r * 1.14, r * 1.14, 60), { fill: '#d9a53a', lw: 9, shade: () => flat(ell(r * .16, r * .2, r * 1.1, r * 1.1, 50), '#b5802a') });
  shape(ell(0, 0, r, r, 60), { fill: glow ? '#fff3c4' : '#fffaf0', lw: 7, shade: () => flat(sp([[-r * 1.1, r * .3], [0, r * .72], [r * 1.1, r * .3], [r, r * 1.2], [-r, r * 1.2]]), glow ? '#f3dc98' : '#e9dfcb') });
  for (let i = 0; i < 12; i++) { const a = i / 12 * TAU - PI / 2, k = i % 3 ? .1 : .19; st([[Math.cos(a) * r * (.92 - k), Math.sin(a) * r * (.92 - k)], [Math.cos(a) * r * .92, Math.sin(a) * r * .92]], i ? INK : '#e0341f', (i % 3 ? .035 : .06) * r * zoom()); }
  const [h, m, s] = hm, H_ = (h + m / 60) / 12 * TAU - PI / 2, M_ = (m + s / 60) / 60 * TAU - PI / 2, Q = s / 60 * TAU - PI / 2, z = zoom();
  st([[0, 0], [Math.cos(H_) * r * .5, Math.sin(H_) * r * .5]], INK, r * .1 * z); st([[0, 0], [Math.cos(M_) * r * .76, Math.sin(M_) * r * .76]], INK, r * .07 * z); st([[-Math.cos(Q) * r * .16, -Math.sin(Q) * r * .16], [Math.cos(Q) * r * .82, Math.sin(Q) * r * .82]], '#e0341f', r * .026 * z); shape(ell(0, 0, r * .075, r * .075, 16), { fill: '#e0341f', lw: 5 });
  if (crack) for (const P of [[[-.2, -.95], [-.05, -.5], [-.3, -.2], [.1, .1], [-.1, .5], [.12, .9]], [[-.9, .2], [-.5, .1], [-.3, -.2]], [[.1, .1], [.5, -.05], [.7, -.4], [.88, -.3]]]) st(P.map(([a, b]) => [a * r, b * r]), INK, 5);
}
export const CK = { x: 0, y: 3.72, z: .5, r: .92 };
export const clock3 = (hm, o = {}) => putFn(o.x ?? CK.x, o.y ?? CK.y, o.z ?? CK.z, () => { if (o.rot) rotate(o.rot); scale(o.sq ?? 1, 1); clockFace(CK.r * U, hm, o); });
// the wreck on the doorstep. Its hands stand at eight
export function wreck(x = .1, z = 1.25) {
  return { x, z, dy: .1, draw: () => { shadow(x, z, 1.1, .25); putFn(x, 0, z, () => {
    push(); translate(0, -96); scale(1, .52); rotate(-.32); clockFace(CK.r * U * .86, [8, 0, 0], { crack: 1 }); pop();
    for (const [a, b, r, w, c] of [[-330, -16, .3, 70, '#d9a53a'], [300, -8, -.5, 84, '#d9a53a'], [236, -52, .9, 46, '#fffaf0'], [-250, 14, -.2, 52, '#fffaf0'], [390, 8, .4, 34, '#b5802a']]) group(a, b, r, 1, 1, () => shape([[-w * .6, 14], [-w * .2, -22], [w * .5, -14], [w * .6, 16]], { fill: c, lw: 6 }));
    group(-190, -112, -.5, 1, 1, () => { shape(noodle([0, 0], [-34, -90], 26, 13, 11), { fill: '#8c93a6', lw: 5 }); shape(noodle([-34, -90], [6, -128], -16, 11, 9), { fill: '#8c93a6', lw: 5 }); });
  }); } };
}

// ———————————————— the street. The facade stands on z = 0, the pavement runs to +z ————————————————
const DW = .74, DH = 2.32;
const shopWin = (x0, x1, y0, y1, col, colS) => { face([[x0, y0, .01], [x1, y0, .01], [x1, y1, .01], [x0, y1, .01]], col, { lw: 6 }); const m = lerp(x0, x1, .5); face([[lerp(x0, x1, .12), y0, .015], [lerp(x0, x1, .34), y0, .015], [lerp(x0, x1, .62), y1, .015], [lerp(x0, x1, .4), y1, .015]], colS, no); seg3([m, y0, .02], [m, y1, .02], INK, 6); };
export const TIMES = {
  dawn: { sky: ['#ffd9a8', '#ffe6bd', '#fff1d6'], wall: '#f2e4cc', wallS: '#dcc9a8', brick: '#c96f4a', brickS: '#a9553a', road: '#8d90a6', walk: '#d9d3c6', walkL: '#bdb5a5', far: '#e8b48c' },
  cold: { sky: ['#5f6f9a', '#7f8db4', '#a7b2cf'], wall: '#b9bfd2', wallS: '#9aa1ba', brick: '#8a6a7e', brickS: '#6f5268', road: '#565b76', walk: '#a3a8bc', walkL: '#878da6', far: '#6d7699' },
};
// o: hm (clock hands; null: it is gone), ck {x,y,z,rot,sq} moves it, open 0..1, items, pal, sign false hides the wreck/plants
export function street(t, o = {}) {
  const c = o.pal || TIMES.dawn, K = lens(); reset(); c.sky.forEach((q, i) => fillOnly(rect(-10, i * 480 - 5, W + 20, 1100), q, { boil: 0 }));
  if (K.cy > -.1) {   // looking at the office
    face([[-30, 0, 0], [30, 0, 0], [30, 0, 5.2], [-30, 0, 5.2]], c.walk, no); for (let x = -12; x <= 12; x += 1.2) seg3([x, 0, 0], [x, 0, 5.2], c.walkL, 3); for (const z of [1.3, 2.6, 3.9]) seg3([-14, 0, z], [14, 0, z], c.walkL, 3); face([[-30, 0, 5.2], [30, 0, 5.2], [30, -.14, 5.2], [-30, -.14, 5.2]], '#a39c8d', { lw: 5 }); face([[-30, -.14, 5.2], [30, -.14, 5.2], [30, -.14, 24], [-30, -.14, 24]], c.road, no);
    face([[-9, 0, 0], [-3.6, 0, 0], [-3.6, 6.4, 0], [-9, 6.4, 0]], c.brick, { lw: 7 }); face([[3.6, 0, 0], [9, 0, 0], [9, 5.8, 0], [3.6, 5.8, 0]], c.brick, { lw: 7 }); for (const s of [-1, 1]) { for (let r = 0; r < 2; r++) for (let i = 0; i < 2; i++) { const x = s * (4.5 + i * 2) - .6; shopWin(x, x + 1.2, 3.2 + r * 1.5, 4.3 + r * 1.5, '#9fc4d8', '#c8e2ec'); } face([[s * 4.0, .5, .02], [s * 7.6, .5, .02], [s * 7.6, 2.2, .02], [s * 4.0, 2.2, .02]], s < 0 ? '#ffcf86' : '#b9dfd2', { lw: 6 }); face([[s * 3.9, 2.3, .02], [s * 7.7, 2.3, .02], [s * 7.7, 2.3, .9], [s * 3.9, 2.3, .9]], s < 0 ? '#e0432f' : '#0e9f4f', { lw: 6 }); face([[s * 3.9, 2.3, .9], [s * 7.7, 2.3, .9], [s * 7.7, 2.62, .02], [s * 3.9, 2.62, .02]], s < 0 ? '#e0432f' : '#0e9f4f', { lw: 6 }); }
    face([[-3.6, 0, 0], [3.6, 0, 0], [3.6, 7.2, 0], [-3.6, 7.2, 0]], c.wall, { lw: 8 }); face([[-3.6, 0, .02], [3.6, 0, .02], [3.6, .36, .02], [-3.6, .36, .02]], c.wallS, { lw: 5 }); for (const x of [-3.35, 3.35]) face([[x - .2, 0, .04], [x + .2, 0, .04], [x + .2, 7.2, .04], [x - .2, 7.2, .04]], c.wallS, { lw: 5 });
    for (const s of [-1, 1]) shopWin(s * 2.15 - .72, s * 2.15 + .72, .9, 2.5, '#8fb6cc', '#c4e0ea'); for (const x of [-2.15, 2.15]) shopWin(x - .6, x + .6, 5.2, 6.6, '#8fb6cc', '#c4e0ea'); shopWin(-.6, .6, 5.4, 6.6, '#8fb6cc', '#c4e0ea');
    plane(-3.0, 3.02, .05, () => { shape(rr(0, 0, 178, 46, 6), { fill: '#2a1f3a', lw: 5 }); text('VĂN PHÒNG', 89, 25, { font: BG(24), fill: '#f0c93a' }); }); plane(1.22, 3.02, .05, () => { shape(rr(0, 0, 178, 46, 6), { fill: '#2a1f3a', lw: 5 }); text('LUẬT SƯ VY', 89, 25, { font: BG(23), fill: '#f0c93a' }); });
    door(t, o);
    if (o.hm !== undefined || o.ck) { if (!o.ck?.free) { for (const s of [-1, 1]) seg3([s * .5, 5.1, .02], [s * .42, CK.y + .7, CK.z], INK, 13); for (const s of [-1, 1]) seg3([s * .5, 5.1, .02], [s * .42, CK.y + .7, CK.z], '#8c93a6', 6); } }
  } else {   // looking away from it: the other side of the road
    face([[-30, 0, -2], [30, 0, -2], [30, 0, 5.2], [-30, 0, 5.2]], c.walk, no); for (let x = -12; x <= 12; x += 1.2) seg3([x, 0, -1], [x, 0, 5.2], c.walkL, 3); for (const z of [1.3, 2.6, 3.9]) seg3([-14, 0, z], [14, 0, z], c.walkL, 3); face([[-30, 0, 5.2], [30, 0, 5.2], [30, 0, 15], [-30, 0, 15]], c.road, no); for (let i = -6; i < 7; i++) face([[i * 2.4, .01, 9.8], [i * 2.4 + 1.3, .01, 9.8], [i * 2.4 + 1.3, .01, 10.1], [i * 2.4, .01, 10.1]], '#fff3d0', no); face([[-30, 0, 15], [30, 0, 15], [30, 0, 17], [-30, 0, 17]], c.walk, no);
    for (let i = -4; i < 5; i++) { const x = i * 3.4, h = 4.5 + hash(i + 9) * 4; face([[x, 0, 17], [x + 3.3, 0, 17], [x + 3.3, h, 17], [x, h, 17]], [c.far, c.brick, c.wallS, c.wall][(i + 8) % 4], { lw: 6 }); for (let r = 0; r < 2; r++) for (let k = 0; k < 2; k++) shop0(x + .5 + k * 1.4, 2.6 + r * 1.5); face([[x + .4, 0, 16.98], [x + 2.9, 0, 16.98], [x + 2.9, 1.9, 16.98], [x + .4, 1.9, 16.98]], ['#ffcf86', '#b9dfd2', '#f2a7a0'][(i + 9) % 3], { lw: 5 }); }
  }
  const it = [...(o.items || [])]; if (o.plants !== false) for (const s of [-1, 1]) it.push(plant(s * 1.16, .42)); if (o.hm) it.push({ x: o.ck?.x ?? CK.x, z: (o.ck?.z ?? CK.z) - .05, dy: o.ck?.y ?? CK.y, bias: o.ck?.bias ?? 0, draw: () => clock3(o.hm, o.ck) }); sorted(it, o.dof);
}
const shop0 = (x, y) => face([[x, y, 16.98], [x + .9, y, 16.98], [x + .9, y + 1, 16.98], [x, y + 1, 16.98]], '#9fc4d8', { lw: 4 });
function door(t, o) {
  const k = o.open ?? 0, a = k * 1.35; face([[-DW - .16, 0, .03], [DW + .16, 0, .03], [DW + .16, DH + .16, .03], [-DW - .16, DH + .16, .03]], '#5a2f22', { lw: 7 }); face([[-DW, 0, .04], [DW, 0, .04], [DW, DH, .04], [-DW, DH, .04]], k > .02 ? '#ffe2a0' : '#2a1f3a', { lw: 6 });
  if (o.wave) face([[-DW, 0, .045], [DW, 0, .045], [DW, DH, .045], [-DW, DH, .045]], TEA, no);
  for (const s of [-1, 1]) { const x1 = s * (DW - DW * Math.cos(a)), z1 = -.0 + DW * Math.sin(a); const A = [s * DW, 0, .05], B = [x1, 0, .05 + z1]; face([A, B, [B[0], DH, B[2]], [A[0], DH, A[2]]], '#a8432f', { lw: 7 }); const q = (u, y) => [lerp(A[0], B[0], u), y, lerp(A[2], B[2], u) + .006]; face([q(.18, 1.15), q(.82, 1.15), q(.82, 2.08), q(.18, 2.08)], '#ffdf9e', { lw: 5 }); face([q(.18, .22), q(.82, .22), q(.82, .95), q(.18, .95)], '#8a3424', { lw: 5 }); const h = P3(...q(.88, 1.05)); reset(); dot(h[0], h[1], .055 * h[2], INK); dot(h[0], h[1], .038 * h[2], '#f0c93a'); }
}
export const plant = (x, z, k = 1) => ({ x, z, draw: () => { shadow(x, z, .3 * k); putFn(x, 0, z, () => { scale(k); for (const [a, b, r] of [[-60, -250, -.5], [0, -300, 0], [62, -246, .5], [-34, -200, -.9], [40, -196, .9]]) group(0, -110, r, 1, 1, () => shape(sp([[0, 0], [-34, -80], [0, -190], [34, -80]]), { fill: Math.abs(r) > .6 ? '#2f8a55' : '#3fa868', lw: 6 })); shape([[-66, -120], [66, -120], [48, 0], [-48, 0]], { fill: '#e8e2d4', lw: 7, shade: () => flat(rect(-80, -130, 50, 140), '#c9c0ac') }); shape(rr(-74, -136, 148, 30, 8), { fill: '#e8e2d4', lw: 7 }); }); } });

// ———————————————— traps ————————————————
export const banana = (x, y, s = 1, a = 0) => group(x, y, a, s, s, () => { for (const [r, L] of [[-1.35, 74], [1.3, 78], [-.35, 40], [.5, 44]]) group(0, -26, r, 1, 1, () => shape(sp([[-13, 0], [-20, 34], [-6, L], [12, L - 6], [16, 30], [12, 0]]), { fill: '#ffd23f', lw: 6 })); shape(sp([[-15, -22], [-9, -62], [0, -74], [10, -62], [15, -22]]), { fill: '#ffd23f', lw: 6 }); flat(rect(-6, -78, 12, 12), '#5b3a1a'); });
export const parcel = (x, y, w, h, c = '#d9a066') => { shape(rect(x - w / 2, y - h, w, h), { fill: c, lw: 7, shade: () => flat(rect(x - w / 2, y - h, w * .24, h), '#b98048') }); flat(rect(x - w * .1, y - h, w * .2, h), '#f2dcae'); stroke([[x - w * .1, y - h], [x - w * .1, y]], 4); stroke([[x + w * .1, y - h], [x + w * .1, y]], 4); };
export const bucket = (x, y, s = 1, a = 0, col = '#5ab0ff') => group(x, y, a, s, s, () => { shape([[-56, -96], [56, -96], [42, 0], [-42, 0]], { fill: '#c9ced8', lw: 7, shade: () => flat(rect(-70, -100, 40, 110), '#9aa1b4') }); shape(ell(0, -96, 57, 15, 24), { fill: col, lw: 6 }); });
export const ball = (x, y, r, a = 0) => group(x, y, a, 1, 1, () => { shape(ell(0, 0, r, r, 30), { fill: '#ff6a5a', lw: 7 }); st(arc(0, -r * .9, r * 1.1, r, .5, 2.6, 12), '#fff', r * .14); });
export const duck = (x, y, s = 1, d = 1) => group(x, y, 0, s * d, s, () => { for (const k of [-10, 14]) stroke([[k, -4], [k, 0], [k + 12, 0]], 5); shape(sp([[-52, -40], [-30, -10], [20, -8], [42, -34], [34, -62], [54, -78], [44, -104], [16, -106], [6, -84], [12, -62], [-20, -56], [-60, -66]]), { fill: '#fff6dd', lw: 6 }); shape([[52, -96], [80, -88], [54, -80]], { fill: '#f47a20', lw: 5 }); dot(36, -92, 5); });

// ———————————————— the paying machine: household junk with a face. 2D, 100 units = 1 m when on a plane; origin top left, 120 × 210 ————————————————
// m: {n: counter text, arm: lever 0..1, tag: 0..1 printed, tagText, cup: 0..1 slot, face: -1..1, shake, lit 0..1}
export function machine2(t, m = {}) {
  const lit = m.lit ?? .5, eyes = m.look || [0, 0];
  shape(rr(0, 0, 120, 210, 14), { fill: '#e0533f', lw: 7, shade: () => { flat(rect(0, 0, 18, 220), '#b53a2c'); } }); shape(rr(-6, -14, 132, 30, 10), { fill: '#fff0d6', lw: 6 }); text('MÁY ĐỀN', 60, 2, { font: BG(19), fill: '#b53a2c' });
  if (lit > .05) { alpha(.22 * lit, () => fillOnly(rr(4, 18, 112, 62, 16), GLOW, { boil: 0 })); } shape(rr(12, 24, 96, 48, 8), { fill: '#12222a', lw: 6 }); text(m.n ?? '0', 60, 50, { font: VT(m.nz ?? 52), fill: lit > .05 ? GLOW : '#2c6a68' });
  for (const s of [-1, 1]) { shape(ell(60 + s * 22, 94, 15, 15, 20), { fill: '#fff', lw: 5 }); dot(60 + s * 22 + eyes[0] * 7, 94 + eyes[1] * 7, 3.4); if (m.lid) { flat(rect(60 + s * 22 - 18, 74, 36, 5 + m.lid * 22), '#e0533f'); stroke([[60 + s * 22 - 15, 79 + m.lid * 22], [60 + s * 22 + 15, 79 + m.lid * 22]], 4.5); } }
  shape(rr(22, 120, 76, 66, 10), { fill: '#3a1420', lw: 6 }); if (m.cup) alpha(1, () => { g.save(); milktea(60, 163, .33 * m.cup, { level: .8 }); g.restore(); }); for (let i = 0; i < 5; i++) shape(rect(25 + i * 14.4, 121, 12, 9), { fill: '#fffaf0', lw: 3.4 });
  shape(rr(30, 192, 60, 9, 4), { fill: '#2a1018', lw: 4 });
  if (m.tag > 0) { const L = 74 * m.tag; shape(rect(34, 196, 52, L), { fill: '#fffef9', lw: 5 }); if (m.tag > .6) { text(m.tagA ?? '', 60, 196 + L - 48, { font: BA(15), fill: INK }); text(m.tagB ?? '', 60, 196 + L - 24, { font: BG(19), fill: '#e0341f' }); } }
}
export const MC = { x: 1.05, y: 2.12, z: .1 };   // top left corner of its front
export function machine3(t, m = {}) {
  const x0 = MC.x, x1 = x0 + 1.2, z1 = MC.z, z0 = z1 - .7; return { x: (x0 + x1) / 2, z: z1 - .3, draw: () => {
    shadow((x0 + x1) / 2, z1 - .2, .8); const j = m.shake ? (hash(Math.floor(t * 24)) - .5) * .06 * m.shake : 0; box(x0 + j, x1 + j, .02, MC.y, z0, z1 - .005, '#c94433', '#b53a2c', '#e0533f', { lw: 7 }); plane(x0 + j, MC.y, z1, () => machine2(t, m));
    const b = [x1 + .06 + j, LV.y, z1 - .3], e = leverTip(m.arm ?? 0); e[0] += j; box(x1 + j, x1 + .1 + j, LV.y - .12, LV.y + .12, z1 - .42, z1 - .18, '#8c93a6', '#6b7288', '#8c93a6', { lw: 5 }); seg3(b, e, INK, 24); seg3(b, e, '#c9ced8', 13); const p = P3(...e); reset(); shape(ell(p[0], p[1], .085 * p[2], .085 * p[2], 24), { fill: '#ffd23f', lw: 7 });
  } };
}
const LV = { y: .74 };
export const leverTip = arm => { const a = lerp(-.35, .85, arm); return [MC.x + 1.2 + .2, LV.y - Math.sin(a) * .42, MC.z - .3 + Math.cos(a) * .4]; };

// ———————————————— the office: desk on z = 0, the cliff of cups behind it, the street door at z = 6 ————————————————
const cupMini = (x, y, k, i, tilt = 0) => { const s = .001 * k; reset(); push(); translate(x, y); if (tilt) rotate(tilt); scale(k / 250); if (k < 34) { flat([[-30, -44], [30, -44], [22, 42], [-22, 42]], hash(i) > .5 ? TEA : '#c98a52'); st([[-30, -44], [30, -44], [22, 42], [-22, 42], [-30, -44]], INK, 2.6); st([[6, -44], [18, -92]], '#ffe27a', 3); } else milktea(0, 0, 1, { level: .55 + .35 * hash(i * 3) }); pop(); };
// o: hm (small clock above the wall), m (machine), items, dof, n: how many cups stand on the shelves (0..1012), burst 0..1, night
export function office(t, o = {}) {
  const K = lens(), c = o.pal || { wall: '#3d7f86', wallS: '#2f666d', floor: '#e8d3ac', floorL: '#cdb487', shelf: '#7a4a2a', shelfS: '#5a3420', desk: '#8a4a2c', deskS: '#6a3520', deskT: '#b36a40' }, top = 14; reset(); fillOnly(rect(-10, -10, W + 20, H + 20), c.wallS, { boil: 0 });
  face([[-3.4, 0, -1.6], [3.4, 0, -1.6], [3.4, 0, 6], [-3.4, 0, 6]], c.floor, no); for (let z = -1.2; z < 6; z += .8) seg3([-3.4, 0, z], [3.4, 0, z], c.floorL, 3);
  for (const s of [-1, 1]) { face([[s * 3.4, 0, -1.6], [s * 3.4, top, -1.6], [s * 3.4, top, 6], [s * 3.4, 0, 6]], c.wall, { lw: 6 }); for (const z of [.4, 2.8]) { face([[s * 3.39, 1.1, z], [s * 3.39, 2.7, z], [s * 3.39, 2.7, z + 1.5], [s * 3.39, 1.1, z + 1.5]], '#ffe9b8', { lw: 6 }); seg3([s * 3.38, 1.9, z], [s * 3.38, 1.9, z + 1.5], INK, 5); seg3([s * 3.38, 1.1, z + .75], [s * 3.38, 2.7, z + .75], INK, 5); } }
  if (K.cy > 0) {
    face([[-3.4, 0, -1.6], [3.4, 0, -1.6], [3.4, top, -1.6], [-3.4, top, -1.6]], c.shelfS, { lw: 7 });
    const n = o.n ?? 1012, per = 14, dy = .62, y0 = .22, rows = Math.ceil(n / per); const bu = o.burst || 0;
    for (let r = 0; r < Math.min(rows, 22); r++) { const y = y0 + r * dy; const a = P3(-3.3, y, -1.2), b = P3(3.3, y, -1.2); if (a[1] < -80 || a[1] > H + 260) continue; if (!bu) { face([[-3.38, y - .05, -1.2], [3.38, y - .05, -1.2], [3.38, y, -1.2], [-3.38, y, -1.2]], c.shelf, { lw: 5 }); }
      for (let i = 0; i < per; i++) { const id = r * per + i; if (id >= n) break; const v = clamp(bu * 1.9 - hash(id * 3.1) * .7), x = lerp(-3.12, 3.12, i / (per - 1)), p = P3(x + (hash(id) - .5) * v * 1.4, y + .185 - v * v * (2 + 5 * hash(id * 7)) + Math.sin(v * PI) * .5, -1.25 + v * (2.2 + 2.6 * hash(id * 5))); if (p[1] > H + 120 || p[0] < -80 || p[0] > W + 80) continue; cupMini(p[0], p[1], p[2], id, v * (hash(id * 2) - .5) * 9); } }
  } else {   // towards the street door
    face([[-3.4, 0, 6], [3.4, 0, 6], [3.4, top, 6], [-3.4, top, 6]], c.wall, { lw: 7 }); face([[-3.4, 0, 5.98], [3.4, 0, 5.98], [3.4, .3, 5.98], [-3.4, .3, 5.98]], c.wallS, { lw: 5 });
    const k = o.open ?? 0, a = k * 1.35; face([[-.9, 0, 5.97], [.9, 0, 5.97], [.9, 2.48, 5.97], [-.9, 2.48, 5.97]], '#5a2f22', { lw: 7 }); face([[-DW, 0, 5.96], [DW, 0, 5.96], [DW, DH, 5.96], [-DW, DH, 5.96]], k > .02 ? '#fff3d0' : '#2a1f3a', { lw: 6 }); if (k > .02) { face([[-DW, 0, 5.955], [DW, 0, 5.955], [DW, .55, 5.955], [-DW, .55, 5.955]], '#cfc6b4', no); }
    if (o.wreck) { const p = P3(-.05, .0, 5.95); reset(); push(); translate(p[0], p[1] - .12 * p[2]); scale(p[2] / U * .62, p[2] / U * .34); clockFace(290, [8, 0, 0], { crack: 1 }); pop(); }
    for (const s of [-1, 1]) { const A = [s * DW, 0, 5.95], B = [s * (DW - DW * Math.cos(a)), 0, 5.95 - DW * Math.sin(a)], q = (u, y) => [lerp(A[0], B[0], u), y, lerp(A[2], B[2], u) - .006]; face([A, B, [B[0], DH, B[2]], [A[0], DH, A[2]]], '#a8432f', { lw: 7 }); face([q(.18, 1.15), q(.82, 1.15), q(.82, 2.08), q(.18, 2.08)], '#ffdf9e', { lw: 5 }); face([q(.18, .22), q(.82, .22), q(.82, .95), q(.18, .95)], '#8a3424', { lw: 5 }); }
    if (o.hm) { const p = P3(0, 3.35, 5.95); reset(); push(); translate(p[0], p[1]); scale(p[2] / U); clockFace(U * .52, o.hm, { glow: 1 }); pop(); }
  }
  const it = [...(o.items || [])]; if (o.desk !== false) it.push({ x: -.35, z: .22, draw: () => desk(c, o) }); if (o.m) it.push(machine3(t, o.m)); sorted(it, o.dof);
}
function desk(c, o) { box(-1.35, .75, 0, .68, -.02, .52, c.deskT, c.deskS, c.desk, { lw: 7 }); box(-1.45, .85, .68, .75, -.1, .6, c.deskT, c.deskS, c.deskT, { lw: 7 }); if (depth(0, .4, .52) > .3) plane(-1.2, .6, .53, () => { for (const x of [0, 98]) shape(rr(x, 0, 88, 46, 4), { fill: c.deskS, lw: 5 }); }); o.onDesk?.(); }
export const deskCup = (x = .2, o = {}) => putFn(x, .75, .25, () => milktea(0, -62, o.s ?? 1, { level: o.level ?? .8 }));

// ———————————————— inside the tea ————————————————
export function pearl(x, y, r, a = 0) { shape(ell(x, y, r, r, 30), { fill: C.pearl, lw: 7, shade: () => { flat(ell(x + r * .2, y + r * .24, r * .9, r * .9, 24), '#26130f'); } }); flat(ell(x - r * .36, y - r * .4, r * .22, r * .14, 14), '#8a5f4c'); }
export function under(t, { deep = 0, rays = 1, up = 0 } = {}) {   // 2D, whole frame. up: where the light is (−1 left … 1 right)
  const B = ['#f6cf98', '#eab878', '#dca063', '#c98a50', '#b27540', '#985f33', '#7d4a2a'], k = deep * 2; reset(); B.forEach((c, i) => { const y = i * 290 - 60 - k * 110; const P = [[-20, H + 40]]; for (let j = 0; j <= 14; j++) P.push([j * 80 - 20, y + Math.sin(j * .7 + t * 1.3 + i * 2) * 26]); P.push([W + 20, H + 40]); fillOnly(i ? P : rect(-20, -20, W + 40, H + 60), c, { boil: 0 }); });
  if (rays) for (let i = 0; i < 6; i++) { const x = 540 + up * 300 + (i - 2.5) * 210 + Math.sin(t * .7 + i * 1.9) * 60; alpha(.2, () => fillOnly([[540 + up * 300 + (i - 2.5) * 70, -40], [540 + up * 300 + (i - 2.5) * 70 + 60, -40], [x + 200, 1960], [x - 60, 1960]], '#fff3d6', { boil: 0 })); }
}
export const bubbles = (t, n, x, y, w = 120, v = 520, col = 'rgba(255,248,230,.85)') => { for (let i = 0; i < n; i++) { const k = (hash(i * 3.3) + t * v / 1500 * (.6 + .8 * hash(i * 5))) % 1, r = 7 + 24 * hash(i * 7) * (1 - k * .4); const yy = y - k * 1500; if (yy < -60) continue; st(ell(x + (hash(i) - .5) * w * (1 + k * 3) + Math.sin(t * 5 + i) * 16, yy, r, r, 16).concat([[x + (hash(i) - .5) * w * (1 + k * 3) + Math.sin(t * 5 + i) * 16 + r, yy]]), col, 5); } };
export const pearls = (t, n, v = 90, k = 1, seed = 0) => { for (let i = 0; i < n; i++) { const z = .35 + hash(i * 3.1 + seed) * .9, y = ((hash(i * 7.3 + seed) * 2300 - t * v * z * 1.4) % 2300 + 2300) % 2300 - 180, x = hash(i * 1.7 + seed) * 1240 - 80 + Math.sin(t * .9 + i) * 30; reset(); pearl(x, y, 56 * z * k); } };

// ———————————————— the sea of tea, a street deep ————————————————
export function wave(t, y, col, { amp = 26, ph = 0, a = 1, line = '#fff0d6', lw = 11 } = {}) { const P = []; for (let i = 0; i <= 28; i++) { const x = -40 + i * 42; P.push([x, y + Math.sin(i * .55 + t * 2.6 + ph) * amp + Math.sin(i * .23 - t * 1.9 + ph) * amp * .7]); } reset(); alpha(a, () => fillOnly([[-40, H + 80], ...P, [1140, H + 80]], col, { boil: 0 })); st(P, line, lw, { boil: .5 }); }
export function sea(t, { y = 1150, sun = 1, roofs = true } = {}) {
  reset(); ['#ff9d7a', '#ffb98a', '#ffd3a0', '#ffe6bd', '#fff1d6'].forEach((c, i) => fillOnly(rect(-10, i * 230 - 6, W + 20, 1600), c, { boil: 0 })); if (sun) { reset(); shape(ell(540, y - 40, 300, 300, 60), { fill: '#fff6dc', stroke: false, boil: .3 }); alpha(.35, () => fillOnly(ell(540, y - 40, 390, 390, 60), '#fff6dc', { boil: .2 })); }
  if (roofs) for (const [x, w, h, c] of [[-80, 260, 470, '#c97a6a'], [150, 170, 300, '#b5667a'], [800, 190, 340, '#b5667a'], [930, 260, 520, '#c97a6a']]) { reset(); shape(rect(x, y - h, w, h + 200), { fill: c, lw: 8 }); for (let r = 0; r < 4; r++) for (let i = 0; i < 2; i++) if (r * 110 + 60 < h) shape(rect(x + w * (.16 + i * .42), y - h + 46 + r * 110, w * .26, 62), { fill: '#ffe3a8', lw: 5 }); }
  wave(t, y, '#e3aa6c', { amp: 13, ph: 1 }); wave(t, y + 90, '#d79a5e', { amp: 18, ph: 2.4, line: '#f1c891', lw: 8 });
}
// a flamingo for one lecturer
export function flamingo(fn) { st(ell(0, 0, 170, 56, 44).concat([[170, 0]]), INK, 84 * zoom()); st(ell(0, 0, 170, 56, 44).concat([[170, 0]]), '#ff8fb0', 66 * zoom()); }

// ———————————————— the word, liquid, then not ————————————————
export function wordLiquid(t, str, x, y, size, k, { col = '#ffd9a0', solid = '#fff6dd' } = {}) {   // k 0 melting … 1 set hard
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.font = BG(size); const ch = [...str], w = ch.map(c => g.measureText(c).width), tot = w.reduce((a, b) => a + b, 0); g.restore(); let x0 = x - tot / 2;
  ch.forEach((c, i) => { const m = 1 - clamp(k * 1.8 - i / ch.length * .8), xx = x0 + w[i] / 2, wy = Math.sin(t * 6 + i * .8) * 16 * m; x0 += w[i]; if (m > .05) { const L = m * (60 + hash(i * 5.1) * 190) * (.8 + .2 * Math.sin(t * 5 + i)); shape(sp([[xx - w[i] * .24, y + wy + size * .2], [xx + w[i] * .24, y + wy + size * .2], [xx + w[i] * .14, y + wy + size * .3 + L * .7], [xx, y + wy + size * .36 + L], [xx - w[i] * .14, y + wy + size * .3 + L * .7]]), { fill: TEA, lw: 7 }); } push(); translate(xx, y + wy); rotate(Math.sin(t * 4 + i) * .1 * m); scale(1 - .05 * m, 1 + .16 * m * Math.sin(t * 7 + i)); text(c, 0, 0, { font: BG(size), fill: m > .4 ? TEA : solid, outlineW: size * .17 }); pop(); });
}

// ———————————————— a street that runs away from us: she runs, the camera backs off in front of her ————————————————
export function avenue(t, z0, o = {}) {   // the camera looks along +z; houses repeat every 26 m
  const c = o.pal || TIMES.dawn; reset(); c.sky.forEach((q, i) => fillOnly(rect(-10, i * 380 - 5, W + 20, 1200), q, { boil: 0 })); face([[-40, 0, z0 - 1], [40, 0, z0 - 1], [40, 0, z0 + 90], [-40, 0, z0 + 90]], c.road, no); for (const s of [-1, 1]) face([[s * 2.6, .01, z0 - 1], [s * 6, .01, z0 - 1], [s * 6, .01, z0 + 90], [s * 2.6, .01, z0 + 90]], c.walk, no);
  for (const s of [-1, 1]) seg3([s * 2.6, .01, z0 + .3], [s * 2.6, .01, z0 + 80], '#a39c8d', 7); const k0 = Math.floor(z0 / 3) - 1; for (let i = k0; i < k0 + 22; i++) if (i * 3 > z0 - .5) face([[-.12, .012, i * 3], [.12, .012, i * 3], [.12, .012, i * 3 + 1.4], [-.12, .012, i * 3 + 1.4]], '#fff3d0', no);
  const h0 = Math.floor(z0 / 4.4) - 1; for (let i = h0 + 13; i >= h0; i--) for (const s of [-1, 1]) { const n = ((i * 2 + (s > 0 ? 1 : 0)) % 97 + 97) % 97, z = i * 4.4, h = 4.4 + 4.5 * hash(n * 3.1), w = [c.brick, c.wall, '#e8b48c', '#b9dfd2', c.wallS, '#f2a7a0'][Math.floor(hash(n * 7.7) * 6)], X = s * 6, x2 = s * 14, zf = Math.max(z, z0 + .05); if (z + 4.4 < z0) continue;
    if (z > z0) face([[X, 0, z], [x2, 0, z], [x2, h, z], [X, h, z]], c.wallS, { lw: 6 }); face([[X, 0, zf], [X, h, zf], [X, h, z + 4.3], [X, 0, z + 4.3]], w, { lw: 6 }); for (let r = 0; r < 2; r++) for (let q = 0; q < 2; q++) { const a = z + .6 + q * 1.9; if (a < z0) continue; face([[X - s * .02, 2.7 + r * 1.6, a], [X - s * .02, 3.8 + r * 1.6, a], [X - s * .02, 3.8 + r * 1.6, a + 1.2], [X - s * .02, 2.7 + r * 1.6, a + 1.2]], '#9fc4d8', { lw: 5 }); }
    if (z > z0) { face([[X, 2.3, z + .3], [X, 2.3, z + 4], [X - s * .9, 2, z + 4], [X - s * .9, 2, z + .3]], ['#e0432f', '#0e9f4f', '#2b3f9b', '#f47a20'][n % 4], { lw: 6 }); face([[X - s * .02, .3, z + .5], [X - s * .02, 1.9, z + .5], [X - s * .02, 1.9, z + 3.8], [X - s * .02, .3, z + 3.8]], '#ffdf9e', { lw: 5 }); } }
  sorted(o.items || [], o.dof);
}
// ———————————————— hands ————————————————
const vw = b => { const k = clamp((Math.abs(b) - .45) / .75); return { k: k * k * (3 - 2 * k), d: b < 0 ? -1 : 1 }; };
// where to put a hand so that it touches a point of the set: the figure stands at (x, z) facing dir, side −1/+1 = the arm on the left/right of the picture
export function touch(who, x, z, dir, w, side, y0 = 0) { const K = lens(), D = DIMS[who], f = P3(x, y0, z), p = P3(...w), s = f[2] / U, v = Math.atan2(x - K.x, -(z - K.z)), b = clamp(Math.sin(dir - v) * 1.45, -1.5, 1.5), q = vw(b), near = q.d > 0 || q.k < .3 ? 1 : -1, sx = lerp(side * D.sh * .92, side === near ? -4 * q.d : 13 * q.d, q.k), L = who === 'thay' ? 1.25 : 1; return [((p[0] - f[0]) / s - sx) / L, ((p[1] - f[1]) / s + D.leg + D.tor - 34) / L]; }
// an arm that comes into the picture from outside: the sleeve of the shirt he wears. (x, y) is the hand, a the direction it points, s its size
export function sleeveArm(x, y, a, s = 1, pose = 'grip', o = {}) {   // Khoa's
  const sl = o.sl ?? sleeveOf('khoa');   // o.sl: another sleeve, the hood of episode 8
  const ux = Math.cos(a), uy = Math.sin(a), q = (d, w) => [x - ux * d * s - uy * w * s, y - uy * d * s + ux * w * s]; if (o.under) o.under();
bigArm(q(330, 0), x, y, a, 27 * s, C.skinK, pose, 7, o.flip ?? 1, 2.1, 1.0); shape([q(150, -40), q(620, -58), q(620, 58), q(150, 40)], { fill: sl.fill, lw: 8, shade: () => { flat([q(150, 14), q(620, 20), q(620, 70), q(150, 60)], sl.shade); if (!sl.stripe) flat([q(140, -80), q(188, -80), q(188, 80), q(140, 80)], sl.cuff); else flat([q(172, -80), q(194, -80), q(194, 80), q(172, 80)], sl.stripe); } }); if (o.hold) o.hold();
}
export const leaf = (x, y, a, s, col = '#2f8a55') => group(x, y, a, s, s, () => { shape(sp([[0, 0], [-90, -190], [-70, -420], [0, -560], [70, -420], [90, -190]]), { fill: col, lw: 9, shade: () => flat(sp([[0, 0], [90, -190], [70, -420], [0, -560]]), '#23704a') }); st([[0, -20], [0, -500]], '#1d5c3c', 7); });
export const magnifier = (x, y, a = .25, s = 1, crack = 0, big = 0) => group(x, y, a, s, s, () => { shape(rr(-10, -10, 20, 76, 8), { fill: '#7a4a2a', lw: 5 }); shape(ell(0, -62, 56, 56, 34), { fill: 'rgba(220,244,255,.5)', lw: 15 }); if (big) { shape(ell(0, -62, 52, 52, 34), { fill: '#fff', stroke: false }); dot(4, -58, 11); for (const q of [.5, .9, 1.3]) stroke([[Math.cos(-q) * 50, -62 + Math.sin(-q) * 50], [Math.cos(-q) * 38, -62 + Math.sin(-q) * 38]], 4); } st(ell(0, -62, 56, 56, 34).concat([[56, -62]]), '#e8c06a', 7); if (crack) for (const P of [[[-40, -90], [-6, -66], [10, -30], [30, -16]], [[-6, -66], [34, -92]], [[10, -30], [-30, -24]]]) stroke(P, 4); });
export const tear = (x, y, s = 1) => shape(sp([[x, y - 20 * s], [x + 10 * s, y + 3 * s], [x, y + 14 * s], [x - 10 * s, y + 3 * s]]), { fill: '#d6f3ff', lw: 4.5 });
export const paper2 = (x, y, a, s, fn, w = 120, h = 152) => group(x, y, a, s, s, () => { shape(rect(-w / 2, -h / 2, w, h), { fill: '#fffef9', lw: 6 }); if (fn) fn(); else for (let i = 0; i < 5; i++) st([[-w * .35, -h * .33 + i * h * .145], [w * (.35 - (i % 3) * .12), -h * .33 + i * h * .145]], '#a9a4b8', 4.5); });
// ———————————————— the cat that has the last word: a grey tabby, straight on, and one yellow finger. Centre of the face at 0,0; about 900 units wide ————————————————
export function catRoom(t) {   // dusk, a fence behind
  reset(); fillOnly(rect(0, 0, W, H), '#1d1a20', { boil: 0 }); for (const [x0, y0, x1, y1, n] of [[-60, 560, 330, 700, 5], [760, 690, 1140, 640, 6]]) { for (let i = 0; i < n; i++) { const k = (i + .5) / n, x = lerp(x0, x1, k), y = lerp(y0, y1, k); reset(); shape([[x - 22, y - 190], [x, y - 222], [x + 22, y - 190], [x + 22, y + 330], [x - 22, y + 330]], { fill: i % 2 ? '#6d655f' : '#5b544f', lw: 6 }); } for (const d of [-60, 170]) { reset(); shape([[x0, y0 + d], [x1, y1 + d], [x1, y1 + d + 44], [x0, y0 + d + 44]], { fill: '#4a4440', lw: 6 }); } }
  reset(); shape(sp([[-80, 1500], [200, 1390], [540, 1420], [880, 1380], [1160, 1480], [1160, 2000], [-80, 2000]]), { fill: '#3a353b', lw: 8 });
}
export function cat(t, { lid = 0, look = [0, 0], pupil = 1, ear = 0, breathe = 0 } = {}) {
  const G1 = '#a9a6a4', G2 = '#8a8685', D = '#4a4647', L = '#e6e2dc', stripe = (pts, w = 24) => st(sp(pts, false, 7), D, w * zoom(), { boil: .4 }), both = fn => { for (const s of [-1, 1]) { push(); scale(s, 1); fn(s); pop(); } };
  // body: broad chest, bib, stripes across the shoulders
  shape(sp([[-250, 250], [-390, 520], [-450, 900], [-460, 1300], [460, 1300], [450, 900], [390, 520], [250, 250]]), { fill: G1, lw: 11, shade: () => flat(sp([[-560, 300], [-330, 420], [-350, 900], [-330, 1400], [-560, 1400]]), G2) });
  flat(sp([[-150, 330], [-190, 620], [-120, 980], [0, 1160], [120, 980], [190, 620], [150, 330]]), L); both(() => { for (let i = 0; i < 4; i++) stripe([[404 + i * 10, 560 + i * 150], [320, 590 + i * 150], [226 - i * 8, 560 + i * 158]], 28); for (let i = 0; i < 2; i++) stripe([[210 - i * 24, 450 + i * 110], [120, 500 + i * 110], [52, 480 + i * 110]], 18); });
  // ears
  both(s => { push(); translate(230, -270); rotate((s > 0 ? ear : 0) * .14); shape(sp([[-120, 60], [-40, -130], [66, -330], [112, -300], [150, -90], [140, 130]]), { fill: G1, lw: 11 }); flat(sp([[-46, 40], [16, -110], [72, -250], [98, -90], [90, 70]]), '#c9a29a'); for (let i = 0; i < 3; i++) st([[-30 + i * 34, 60], [6 + i * 26, -70 - i * 22]], L, 9 * zoom()); pop(); });
  // head
  shape(sp([[0, -330], [170, -318], [320, -220], [392, -40], [388, 130], [310, 280], [170, 366], [0, 392], [-170, 366], [-310, 280], [-388, 130], [-392, -40], [-320, -220], [-170, -318]]), { fill: G1, lw: 11, shade: () => { flat(sp([[-460, -260], [-330, -120], [-336, 120], [-230, 330], [-460, 420]]), G2); both(() => { flat(sp([[62, -20], [170, -132], [290, -96], [330, 10], [250, 96], [110, 90]]), '#d3cfca'); }); flat(sp([[0, -30], [70, 60], [170, 130], [212, 230], [130, 330], [0, 372], [-130, 330], [-212, 230], [-170, 130], [-70, 60]]), L); } });
  // the M on the forehead, the cheeks
  stripe([[0, -316], [0, -190]], 26); both(() => { stripe([[66, -306], [62, -230], [92, -170]], 26); stripe([[142, -300], [150, -236], [206, -196]], 24); stripe([[378, -30], [326, 30], [282, 40]], 24); stripe([[380, 90], [320, 140], [262, 142]], 24); stripe([[334, 212], [282, 224], [238, 210]], 18); });
  // eyes: round, wide, nothing behind them but the question
  both(s => { const cx = 176, cy = -20; push(); translate(cx, cy); scale(s, 1); shape(ell(0, 0, 104, 98, 48), { fill: '#b9c07a', lw: 13, shade: () => { flat(ell(0, 22, 92, 74, 40), '#cdd292'); fillOnly(ell(look[0] * 26, look[1] * 20, 70 * pupil, 74 * pupil, 40), '#120d16', { boil: .2 }); fillOnly(ell(look[0] * 26 - 26, look[1] * 20 - 32, 19, 19, 20), '#fff', { boil: 0 }); fillOnly(ell(look[0] * 26 + 24, look[1] * 20 + 28, 9, 9, 14), '#fff', { boil: 0 }); if (lid > 0) { const y = -100 + lid * 200; flat([[-130, -130], [130, -130], [130, y], [0, y + 14], [-130, y]], G1); stroke([[-120, y], [0, y + 14], [120, y]], 13); } } }); pop(); });
  // nose, mouth, whiskers
  st(sp([[-44, 60], [-58, 0], [-48, -70]], false), G2, 9 * zoom()); st(sp([[44, 60], [58, 0], [48, -70]], false), G2, 9 * zoom());
  shape(sp([[-58, 112], [0, 100], [58, 112], [34, 162], [0, 184], [-34, 162]]), { fill: '#c98a7c', lw: 9 }); stroke([[0, 184], [0, 222]], 8); both(() => { stroke(sp([[0, 222], [44, 252], [104, 236]], false), 8); for (let i = 0; i < 3; i++) { dot(118 + i * 30, 196 + (i % 2) * 26, 6, D); st(sp([[150, 200 + i * 26], [330, 176 + i * 52 + breathe * 5], [540, 190 + i * 78 + breathe * 9]], false), '#f4f0ea', 5.5); } });
}
// one yellow finger, from below. (x, y) is its tip, s its size
export const shush = (x, y, s = 1) => { const r = 128; push(); translate(x, y); scale(s); translate(r * .48, r * 2.1); rotate(-PI / 2); hand(0, 0, 0, r, '#ffc83a', 'point', 11); pop(); };
