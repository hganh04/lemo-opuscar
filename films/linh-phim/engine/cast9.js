// cast9.js — cô Ba (`sau` in the code: she was called cô Sáu until 27 December 2026) and Yên (episode 9), moved out of chars.js so that they live with the newest rig
import { clamp, lerp, hash, ss, TAU } from '/core/lib.js';
import { INK, S, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, arc, rr, rect, noodle, quad, dot, st, flat, sp, group } from './toon.js';
import { C, HEAD, SKIN, DIM, MOUTH, viewOf, chestX, brows, eyesOf, mouthOf, sweat } from './chars.js';
const T = (P, k = 22) => (P.turn ?? .35) * k, F0 = (P, k = 22) => { const t = P.turn ?? .35; return lerp(7, t * k, ss(clamp((Math.abs(t) - .75) / .5))); };
// ———————————————— episode 9 ————————————————
export const YN = { skin: '#dfeaff', skinS: '#b3c6ee', hair: '#28325e', hairS: '#4a5a98', ao: '#f4f8ff', aoS: '#bccbee' };
function headYen(P) {   // a girl of twenty from 1996: long straight hair, a white band, eyes that have had time
  const live = P.alive, sk = live ? '#ffdcc0' : YN.skin, skS = live ? '#eeb48e' : YN.skinS, hc = live ? '#2a2028' : YN.hair, hl = live ? '#52414e' : YN.hairS, fx = T(P), f0 = F0(P), w = P.hairSwing ?? 0;
  if (P.back) shape(sp([[-98, 190 + w * 4], [-118 - w * 8, 60], [-114, -60], [-62, -134], [10, -142], [84, -124], [118, -50], [120 - w * 8, 70], [104 - w * 12, 192], [56 - w * 10, 214], [0 - w * 8, 200], [-54 - w * 10, 216]]), { fill: hc, shade: () => { for (const x of [-84, -40, 30, 78]) st(sp([[x, 60], [x - w * 6, 130], [x - w * 12, 210]], false), hl, 5); } });
  else shape(sp([[-92, 104], [-112, 40], [-112, -60], [-62, -132], [10, -140], [84, -122], [116, -50], [116, 40], [98, 104], [40, 84], [-40, 84]]), { fill: hc });
  if (P.back) { st(sp([[-112, -52], [0, -84], [112, -52]], false), live ? '#ffffff' : '#eef4ff', 16); return; }
  shape(sp([[-80 + f0 * .3, -40], [-82 + f0 * .4, 24], [-48 + f0 * .6, 74], [4 + f0 * .8, 96], [54 + f0 * .6, 72], [84 + f0 * .4, 22], [82 + f0 * .3, -40], [4, -108]]), { fill: sk, shade: () => flat(sp([[-100, -60], [-64 + f0, -40], [-72 + f0, 40], [-38 + f0, 104], [-110, 104]]), skS) });
  flat(ell(Math.max(-68, fx - 56), 42, 14, 8, 14), live ? C.blush : '#a9b4ee'); flat(ell(Math.min(76, fx + 60), 42, 13, 8, 14), live ? C.blush : '#a9b4ee');
  eyesOf(P, fx + 3, 2, 32, 27, 31, sk, { lidCol: skS }); st(quad([fx + 4, 28], [fx + 14, 36], [fx + 5, 40], 6), live ? '#c9835c' : '#8298cc', 5); mouthOf(P, fx + 4, 62, 40);
  shape(sp([[-100, 60], [-114, -50], [-66, -126], [8, -138], [82, -114], [114, -44], [106, 60], [94, 20], [88, -30], [44, -66], [6, -104], [-34, -64], [-84, -30], [-90, 20]]), { fill: hc }); st(sp([[-72, -84], [-30, -110], [30, -114]], false), hl, 8);
  for (const s of [-1, 1]) shape(sp([[s * 92, -20], [s * 110, 40], [s * 104 - w * 6, 120], [s * 84 - w * 12, 176], [s * 74 - w * 4, 110], [s * 80, 40]]), { fill: hc, lw: 5.5 });
  for (const [c_, l] of [[INK, 25], [live ? '#ff8fb0' : '#ffffff', 14]]) st(sp([[-92, -74], [-54, -112], [8, -126], [68, -106], [98, -68]], false), c_, l); brows(P, fx + 3, -40, 14, 28, hc, 6);
}
const curlers = [[-76, -86], [-30, -122], [26, -126], [74, -92]];
function headSau(P) {   // the landlady: four rollers, a mole, a gold tooth, a smile that costs extra
  const fx = T(P), f0 = F0(P), sk = '#f2c095', skS = '#d2966a', hc = '#3a2230', roll = ([x, y], i) => group(x, y, (x / 90) * .7, 1, 1, () => { shape(rr(-30, -21, 60, 42, 15), { fill: i % 2 ? '#ff7fb0' : '#5fd0c4', lw: 6 }); for (const u of [-14, 0, 14]) st([[u, -16], [u, 16]], i % 2 ? '#d2508a' : '#38a094', 4); });
  shape(sp([[-100, 40], [-112, -40], [-70, -118], [0, -132], [72, -118], [114, -40], [102, 40], [60, 60], [-60, 60]]), { fill: hc }); if (P.back) { curlers.forEach(roll); roll([-40, -60], 1); roll([40, -60], 0); return; }
  for (const s of [-1, 1]) { shape(ell(s * 88 - fx * .2, 14, 13, 20, 14), { fill: sk, lw: 5 }); st(ell(s * 90 - fx * .2, 46, 10, 12, 14).concat([[s * 90 - fx * .2 + 10, 46]]), '#f0b93a', 7); }
  shape(sp([[-86 + f0 * .2, -40], [-94 + f0 * .3, 26], [-66 + f0 * .5, 84], [4 + f0 * .8, 106], [72 + f0 * .5, 82], [96 + f0 * .3, 24], [88 + f0 * .2, -40], [4, -106]]), { fill: sk, shade: () => { flat(sp([[-112, -60], [-70 + f0, -40], [-80 + f0, 40], [-40 + f0, 112], [-120, 112]]), skS); flat(ell(fx - 52, 44, 24, 14, 16), '#ef8a86'); flat(ell(fx + 60, 44, 23, 14, 16), '#ef8a86'); } });
  eyesOf({ ...P, lid: P.lid ?? .3 }, fx + 3, 0, 33, 28, 28, sk, { lidCol: '#7fa8d8' }); st(arc(fx - 30, 30, 18, 8, .3, 2.7, 8), skS, 5); st(arc(fx + 36, 30, 18, 8, .3, 2.7, 8), skS, 5);
  shape(sp([[fx - 8, 26], [fx + 6, 20], [fx + 24, 32], [fx + 16, 46], [fx - 6, 44]]), { fill: sk, lw: 5.5 }); dot(fx + 46, 58, 6, '#4a2a22');
  const m = P.mouth || {}, o = m.o || 0, sm = m.sm ?? .6; if (o < .08) { st(quad([fx - 32, 70 - sm * 16], [fx + 4, 70 + sm * 24], [fx + 42, 70 - sm * 16], 12), INK, 17); st(quad([fx - 32, 70 - sm * 16], [fx + 4, 70 + sm * 24], [fx + 42, 70 - sm * 16], 12), '#e0243a', 9); } else mouthOf({ ...P, gold: .22, mouth: { ...m, sm: sm * .7 } }, fx + 4, 68, 60);
  shape(sp([[-96, 6], [-108, -56], [-64, -114], [6, -124], [74, -112], [110, -56], [98, 6], [88, -38], [44, -74], [0, -66], [-48, -76], [-86, -38]]), { fill: hc }); curlers.forEach(roll); brows(P, fx + 3, -42, 14, 34, '#5a2a30', 6);
}
export function wig(P, open = 0) {   // black hair to the waist with nobody in it
  const w = P.hairSwing ?? 0; shape(sp([[-96, 230 + w * 6], [-124, 90], [-118, -60], [-66, -142], [6, -152], [80, -138], [122, -56], [126, 90], [104 - w * 12, 236], [62 - w * 12, 210], [30 - w * 10, 250], [-10 - w * 10, 214], [-52 - w * 10, 246]]), { fill: '#120d1c', shade: () => { for (const x of [-86, -56, -24, 10, 44, 76]) st(sp([[x * .5, -140], [x, -20], [x * 1.06 - w * 5, 110], [x * 1.0 - w * 12, 244]], false), '#352b4c', 6); } });
  if (!P.back) { const fx = T(P); shape(sp([[fx + 14, 14], [fx + 22, -26], [fx + 46, -34], [fx + 62, -8], [fx + 46, 22]]), { fill: '#e9edf6', lw: 5 }); dot(fx + 40, -6, 6 + 2 * Math.sin((P.t || 0) * 9), '#c4281a'); }
}
function headMa(P) { wig(P); }
function headYoung(P) {   // Thầy, 1996
  const fx = T(P, 20), f0 = F0(P, 20), sk = '#f6c9a0', skS = '#d99f74', hc = '#2b2630'; if (P.back) { shape(sp([[-84, 60], [-92, -60], [-52, -134], [0, -146], [52, -134], [92, -60], [84, 60], [0, 84]]), { fill: hc }); return; }
  for (const s of [-1, 1]) shape(ell(s * 78 - fx * .3, 6, 15, 25, 16), { fill: sk, lw: 5.5 }); shape(sp([[-72, -90], [0, -114], [72, -90], [80, -20], [72, 50], [42 + f0 * .5, 102], [2 + f0 * .7, 116], [-40 + f0 * .4, 100], [-72, 48], [-80, -20]]), { fill: sk, shade: () => flat(sp([[-110, -60], [-62 + f0, -40], [-66 + f0, 50], [-26 + f0, 122], [-110, 122]]), skS) });
  eyesOf(P, fx + 2, 0, 35, 25, 28, sk); for (const s of [-1, 1]) st([...ell(fx + 2 + s * 36, 0, 35, 33, 30), [fx + 37 + s * 36, 0]], INK, 7); stroke([[fx - 2, -4], [fx + 6, -4]], 7); shape(sp([[fx + 0, 8], [fx + 6, 26], [fx + 22, 42], [fx + 10, 52], [fx - 8, 46], [fx - 9, 28]]), { fill: sk, lw: 5.5 }); mouthOf(P, fx + 4, 78, 46);
  for (const x of [-16, -6, 8, 18]) st([[fx + x + 3, 63], [fx + x + 1, 68]], hc, 3); shape(sp([[-88, 0], [-96, -76], [-60, -140], [-10, -168], [44, -160], [90, -110], [90, 0], [80, -46], [54, -84], [16, -66], [-20, -88], [-56, -58], [-78, -44]]), { fill: hc }); st(sp([[-50, -116], [-6, -142], [40, -136]], false), '#564c60', 8); brows(P, fx + 2, -46, 12, 36, hc, 9);
}
export const yenHair = (P, D) => { if (P.back) return; const y = -(D.leg + D.tor), w = P.hairSwing ?? 0, live = P.alive; shape(sp([[-78, y - 100], [-104, y - 20], [-98 - w * 8, y + 70], [-86 - w * 16, y + 124], [-30 - w * 14, y + 106], [30 - w * 14, y + 126], [92 - w * 16, y + 112], [104 - w * 8, y + 50], [106, y - 30], [80, y - 100]]), { fill: live ? '#2a2028' : YN.hair }); };
const petals = (x, y, r, c) => { for (let i = 0; i < 5; i++) { const a = i / 5 * TAU; flat(ell(x + Math.cos(a) * r, y + Math.sin(a) * r, r * .72, r * .72, 9), c); } dot(x, y, r * .6, '#ffd23f'); };
export const SAU = { tunic: '#8e5bb8', tunicS: '#6c3f94', pants: '#8e5bb8', pantsS: '#6c3f94', sleeve: '#8e5bb8', cuff: '#ffd23f', boots: '#e0341f', emblem: (P, D) => { const y = -(D.leg + D.tor), bx = chestX(P), k = lerp(1, .76, viewOf(P).k); for (const [a, b, c] of [[-46, 34, '#ffb3d0'], [38, 58, '#fff'], [-20, 92, '#fff'], [44, 122, '#ffb3d0'], [-48, 136, '#fff'], [4, 148, '#ffb3d0']]) petals(a * k, y + b, 10, c); if (!P.back) { stroke([[bx, y], [bx, y + D.tor + 16]], 4); for (let i = 0; i < 4; i++) dot(bx + 1, y + 26 + i * 34, 4.5, '#ffd23f'); shape(sp([[bx - 26, y - 6], [bx, y + 26], [bx + 28, y - 6], [bx + 1, y + 6]]), { fill: '#ffd23f', lw: 4 }); } } };
// the gown of the false ghost: to the ankle, never quite to the floor
export const MA = { tunic: '#eef1fa', tunicS: '#b9c1dc', sleeveLong: '#eef1fa', boots: '#e0341f', pants: '#e2a97c', pantsS: '#c48a5e', under: (P, D) => { const h = -D.leg, a = Math.sin((P.t || 0) * 5) * 5; shape(sp([[-66, h - 20], [-84, h + 40], [-98 + a, -46], [-60 + a, -36], [-20 + a, -46], [24 + a, -36], [62 + a, -46], [98 + a, -36], [84, h + 40], [66, h - 20]]), { fill: '#eef1fa', shade: () => { flat(sp([[-120, h - 30], [-52, h], [-56, 0], [-130, 0]]), '#b9c1dc'); for (const x of [-20, 24, 58]) st([[x * .7, h + 20], [x + a, -48]], '#c9d0e6', 5); } }); } };
// Yên: a white áo dài that ends in mist. There are no feet
export const YEN = { noLegs: true, cape: yenHair, shadow: false, tunic: YN.ao, tunicS: YN.aoS, sleeveLong: YN.ao, under: (P, D) => { const h = -D.leg, t = P.t || 0, a = Math.sin(t * 2.1) * 12, b = Math.sin(t * 2.1 + 1) * 16; shape(sp([[-52, h - 16], [-66, h + 34], [-58 + a * .4, h + 84], [-36 + a, h + 126], [-30 + b, h + 168], [-62 + b * 1.4, h + 196], [6 + b, h + 180], [26 + a, h + 128], [50 + a * .5, h + 88], [64, h + 34], [52, h - 16]]), { fill: YN.ao, shade: () => { flat(sp([[-90, h - 30], [-40, h], [-36, h + 90], [-10 + b, h + 170], [-120, h + 170]]), YN.aoS); } }); }, emblem: (P, D) => { if (P.back) return; const y = -(D.leg + D.tor), bx = chestX(P); stroke(sp([[bx - 2, y + 4], [bx + 26, y + 26], [bx + 46, y + 60]], false), 4); for (const [u, v] of [[8, 9], [26, 27], [40, 48]]) dot(bx + u, y + v, 4, '#8298cc'); } };
export const YEN96 = { tunic: '#ffffff', tunicS: '#dcd6cc', sleeveLong: '#ffffff', pants: '#ffffff', pantsS: '#dcd6cc', alive: true, cape: yenHair, skinCol: ['#ffdcc0', '#eeb48e'], under: (P, D) => { const h = -D.leg; shape([[-50, h - 20], [50, h - 20], [58, -34], [-58, -34]], { fill: '#ffffff', shade: () => flat([[-70, h - 20], [-28, h], [-30, 0], [-70, 0]], '#dcd6cc') }); } };
Object.assign(HEAD, { yen: headYen, sau: headSau, ma: headMa, young: headYoung }); Object.assign(SKIN, { yen: [YN.skin, YN.skinS], sau: ['#f2c095', '#d2966a'], ma: ['#f2c095', '#d2966a'], young: ['#f6c9a0', '#d99f74'] });
Object.assign(DIM, { yen: { leg: 142, tor: 148, sh: 54, hip: 42, head: .96, neck: 94, a1: 78, a2: 76 }, sau: { leg: 122, tor: 160, sh: 68, hip: 62, head: 1, neck: 94, a1: 80, a2: 78 }, ma: { leg: 128, tor: 160, sh: 60, hip: 52, head: .98, neck: 90, a1: 80, a2: 78 }, young: { leg: 196, tor: 184, sh: 66, hip: 48, head: 1, neck: 114, a1: 100, a2: 98 } });
Object.assign(MOUTH, { yen: P => [T(P) + 4, 64], sau: P => [T(P) + 4, 72] });

// a head on its own (a pillow, under a bed)
export function headOnly(P, x, y, s = 1, a = 0) { const amp0 = S.amp; S.amp = amp0 * .5; push(); translate(x, y); rotate(a + (P.headTilt || 0)); scale(s); HEAD[P.who](P); if (P.hat) P.hat(P); if (P.sweat != null) { const u = P.sweat % 1; sweat(-104, -40 + u * 46, 1.1); } pop(); S.amp = amp0; }
// ———————————————— Judge Snail: origin = middle of the foot. gav: 0 raised … 1 on the block ————————————————
export function snail(x, y, s, { t = 0, face = 1, gav = 0, look = [0, 0], blink = false, happy = false, o = 0, brow = 0, pal = ['#c7d36b', '#9fae45', '#e07a2f', '#b8571a'], block = true, stretch = 0 } = {}) {
  push(); translate(x, y); scale(s * face, s);
  const br = Math.sin(t * 3) * 2;
  // foot and neck
  shape(sp([[-120, 0], [-132, -14], [-60, -34], [20, -34], [44, -70 - stretch * 20], [40, -130 - stretch * 34], [66, -168 - stretch * 40], [104, -156 - stretch * 40], [112, -110 - stretch * 20], [96, -50], [104, -16], [92, 0]]), { fill: pal[0], shade: () => flat(sp([[-140, 6], [-60, -14], [40, -14], [66, -90], [56, -170 - stretch * 40], [30, -160], [30, -30], [-130, -30]]), pal[1]) });
  // shell
  shape(ell(-34, -92 + br * .5, 80, 78, 40), { fill: pal[2], shade: () => flat(ell(-60, -70, 70, 80, 30), pal[3]) });
  const spir = []; for (let i = 0; i <= 46; i++) { const u = i / 46; spir.push([-34 + Math.cos(u * 12.4) * 62 * (1 - u), -92 + br * .5 + Math.sin(u * 12.4) * 60 * (1 - u)]); } stroke(spir, 6);
  const hx = 82, hy = -146 - stretch * 40;
  // eye stalks
  for (const [ex, ey] of [[62, -226 - stretch * 50 + br], [112, -222 - stretch * 50 - br]]) {
    shape(noodle([hx + (ex - hx) * .4, hy - 18], [ex, ey + 14], 4, 15, 13), { fill: pal[0], lw: 5.5 });
  }
  // wig
  for (const [a, b, r] of [[46, -128, 19], [44, -154, 19], [54, -178, 20], [80, -190, 22], [106, -180, 20], [118, -156, 18], [120, -130, 18]]) shape(ell(a, b - stretch * 40, r, r, 16), { fill: '#f4f1ea', lw: 5.5 });
  for (const [a, b] of [[46, -128], [54, -178], [80, -190], [106, -180], [120, -130]]) st(arc(a, b - stretch * 40, 9, 9, .5, 4.6, 8), '#b9b3a6', 4);
  fillOnly(sp([[64, -166 - stretch * 40], [100, -166 - stretch * 40], [108, -120 - stretch * 30], [66, -118 - stretch * 30]]), pal[0]);
  for (const [i, ex, ey] of [[0, 62, -226 - stretch * 50 + br], [1, 112, -222 - stretch * 50 - br]]) eye(ex, ey, 22, 23, { look, blink, closed: blink, happy, pupil: 5, skin: pal[0], lid: brow > 0 ? .3 : 0 });
  mouth(92, -128 - stretch * 34, 34, { o, sm: happy ? 1 : -.4, lw: 5 });
  // gavel arm + block
  if (block) { shape(rr(146, -22, 92, 22, 6), { fill: '#a8683a' }); shape(rr(158, -34, 68, 14, 5), { fill: '#c98a52' }); }
  const a = lerp(-1.25, .1, gav), sx = 98, sy = -84, L = 60, hxx = sx + Math.cos(a) * L * .55, hyy = sy + Math.sin(a) * L * .55 + 6;
  shape(noodle([sx - 6, sy + 8], [hxx, hyy], 6, 17, 15), { fill: pal[0], lw: 5.5 });
  push(); translate(hxx, hyy); rotate(a);
  shape(rr(-12, -5, 92, 11, 5), { fill: '#c98a52', lw: 5 }); shape(rr(68, -30, 38, 60, 8), { fill: '#a8683a' }); stroke([[68, -14], [106, -14]], 4); stroke([[68, 14], [106, 14]], 4);
  shape(ell(0, 0, 12, 12, 14), { fill: pal[0], lw: 5 });
  pop();
  pop();
}
