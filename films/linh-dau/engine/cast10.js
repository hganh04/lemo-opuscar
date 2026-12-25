// cast10.js — the people of the Tết episode: Mẹ, Ba, Ông Táo; true profiles (nose, lips at the edge, chin); áo dài; somebody seated; new clothes for old friends
import { clamp, lerp, hash, ss, TAU } from '/core/lib.js';
import { INK, S, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, arc, rr, rect, noodle, quad, dot, st, flat, sp, group } from './toon.js';
import { C, HEAD, SKIN, DIM, MOUTH, viewOf, chestX, limb, foot, brows, eyesOf, mouthOf, eye } from './chars.js';
export const T = (P, k = 22) => (P.turn ?? .35) * k, F0 = (P, k = 22) => { const t = P.turn ?? .35; return lerp(7, t * k, ss(clamp((Math.abs(t) - .75) / .5))); };

// ———————————————— profile, facing right (mirrored for left) ————————————————
export const isProf = P => !P.back && !P.noProf && Math.abs(P.turn ?? 0) > 1.12;
const PMOUTH = [85, 50];
// the same round head as from the front, only seen from the side: a full forehead, a small soft nose, lips that just stand out, a round chin
// K: { skin, shade, nose: [length, drop], eye: [x, rx, ry], chin: [x, y], jaw, hairBack(P), hairFront(P), brow, extra(P, drop) }
function prof(P, K) {
  const m = P.mouth || {}, o = P.sipping ? 0 : m.o || 0, sm = m.sm ?? .3, dp = o * 20, [nl, nd] = K.nose ?? [11, 0], d = (P.turn ?? 1) < 0 ? -1 : 1, [cx, cy] = K.chin ?? [60, 92], pk = P.sipping ? 4 : 0, fl = K.fore ?? 0; push(); scale(d, 1);
  K.hairBack?.(P);
  const up = [[-60, -40], [-30, -104], [24, -112 - fl], [62, -88 - fl], [80 + fl * .3, -50], [82, -18], [79, 0], [81 + nl * .5, 9 + nd * .6], [80 + nl * .96, 16 + nd], [80 + nl * .96, 23 + nd], [80 + nl * .5, 29 + nd], [79, 34 + nd * .6], [84 + pk, 41], [84 + pk, 47], [78, 50]], lo = [[78, 50 + dp * .7], [82 + pk, 55 + dp], [80 + pk, 61 + dp], [75, 66 + dp], [cx + 15, cy - 13 + dp], [cx + 3, cy + 1 + dp], [cx - 22, cy + 8 + dp * .7], [6, cy + 4 + dp * .25], [-34, 76], [-58, 40], [-64, 0]];
  const U = sp(up, false, 7), Lw = sp(lo, false, 7), wedge = [54 + (1 - o) * 12, 48 + dp * .32];
  shape([...U, ...(o > .1 ? [wedge] : []), ...Lw], { fill: K.skin, boil: .5, shade: () => { flat(sp([[-90, -110], [-26, -80], [-24, 30], [-4, 78], [30, 112 + dp], [-90, 130]]), K.shade); if (K.beard) flat(sp([[36, 72 + dp], [84, 64 + dp], [90, 110 + dp], [20, 116 + dp]]), K.beard); } });
  if (o > .1) shape([[80, 49], wedge, [80, 51 + dp * .7]], { fill: C.mouthIn, lw: 4.5, shade: () => { if (o > .34) flat(rect(56, 42, 40, 13), C.white); flat(ell(70, 56 + dp, 13, 7), C.tongue); } });
  else if (!P.sipping) stroke(quad([79, 50], [68, 52 + sm * 5], [56, 49 - sm * 8], 9), 4.5);
  if (o > .1 && sm > 0) stroke(quad([wedge[0], wedge[1]], [wedge[0] - 4, wedge[1] - 2], [wedge[0] - 7, wedge[1] - 6], 5), 4.5);
  st(quad([80, 28 + nd], [74, 25 + nd], [75, 19 + nd], 6), K.shade, 4.5);
  if (!K.noBlush) flat(ell(38, 38, 15, 9, 16), C.blush);
  const [ex, rx, ry] = K.eye ?? [46, 23, 33], lk = P.look || [0, 0], shut = P.closed || P.blink;
  if (shut && !P.happy) { st(quad([ex - 20, -2], [ex, 13], [ex + 19, 0], 12), INK, 6.5); if (K.lashes) { st([[ex + 15, 4], [ex + 24, 11]], INK, 4.5); st([[ex + 5, 8], [ex + 9, 18]], INK, 4.5); } }
  else eye(ex, -2, rx * (P.eyeS ?? 1), ry * (P.eyeS ?? 1), { lid: P.lid ?? 0, look: [clamp(.35 + lk[0] * d * .5, -.8, .8), lk[1]], pupil: P.pupil ?? 5.5, skin: K.skin, happy: P.happy, lidCol: K.lidCol });
  if (K.lashes && !shut && !P.happy) { st([[ex + 14, -28], [ex + 25, -39]], INK, 5); }
  shape(ell(-28, 14, 14, 20, 18), { fill: K.skin, lw: 5.5, shade: () => flat(ell(-26, 17, 6, 10, 12), K.shade) });
  { const br = P.brow ?? 0, bu = P.browUp ?? 0, y = -47 - bu * 14, w = K.browW ?? 7; st(quad([ex - 25, y + 4 + br * 7], [ex + 2, y - 9], [ex + 24, y + 2 - br * 9], 10), K.brow ?? K.hair, w); }
  K.hairFront?.(P); K.extra?.(P, dp); P.ear?.(-30, 36, 0); pop();
}
export const PROF = {
  linh: { skin: C.skinL, shade: C.skinLs, hair: '#1a1428', eye: [45, 24, 33], lashes: true, nose: [9, -1], chin: [54, 88],
    hairBack: P => { const h = P.hairSwing ?? 0; shape(sp([[60, -110], [0, -142], [-74, -120], [-116, -50], [-120 - h * 8, 30], [-104 - h * 14, 98], [-40 - h * 10, 108], [2 - h * 6, 96], [-6, 20], [20, -60]]), { fill: C.hairL }); },
    hairFront: P => { const h = P.hairSwing ?? 0; shape(sp([[90, -66], [72, -118], [10, -142], [-62, -126], [-112, -56], [-116 - h * 6, 30], [-100 - h * 12, 96], [-44 - h * 8, 100], [-10 - h * 4, 66], [-2, 16], [4, -34], [44, -62], [70, -58], [86, -40]]), { fill: C.hairL }); st(sp([[-70, -70], [-30, -106], [26, -112]], false), C.hairLs, 9); st(sp([[-78, 30], [-76 - h * 6, 66], [-70 - h * 8, 88]], false), C.hairLs, 5); } },
  thay: { skin: C.skinT, shade: C.skinTs, nose: [23, 10], hair: C.hairT, browW: 11, noBlush: true, beard: '#dfaa82', chin: [58, 112], eye: [44, 19, 25], lidCol: '#d99f74',
    hairFront: () => { shape(sp([[78, -72], [82, -104], [40, -138], [-30, -142], [-76, -104], [-84, -30], [-70, 26], [-48, 34], [-38, -8], [-26, -30], [10, -50], [30, -84]]), { fill: C.hairT, shade: () => flat(sp([[-60, -20], [-20, -40], [-26, 40], [-70, 50]]), C.hairTg) }); for (const c of [0, 1, 2]) st(sp([[-40 + c * 14, -96 - c * 10], [10 + c * 8, -114 - c * 8], [60, -100 - c * 6]], false), '#6a6778', 5); st(sp([[-20, -138], [-30, -160], [-14, -172]], false), INK, 5); },
    extra: (P, dp) => { shape(rr(17, -30, 58, 56, 14), { fill: P.glare > 0 ? '#eefaff' : null, line: INK, lw: 8 }); stroke([[17, -8], [-24, -2]], 7); stroke([[75, -6], [83, -3]], 7); shape(sp([[60, 43], [72, 36], [88, 35], [96, 40], [90, 47], [74, 47]]), { fill: C.hairT, lw: 5 }); } },
  khoa: { skin: C.skinK, shade: C.skinKs, hair: C.hairK, browW: 10, nose: [14, 2], chin: [60, 96], eye: [45, 22, 31], noBlush: true,
    hairFront: () => { shape(sp([[80, -66], [112, -104], [118, -150], [70, -180], [10, -164], [-56, -148], [-98, -104], [-100, -30], [-74, 30], [-48, 34], [-40, -20], [-10, -46], [30, -62]]), { fill: C.hairK }); st(sp([[-56, -108], [-8, -134], [44, -146], [84, -146]], false), C.hairKs, 9); } },
  me: { skin: '#f6c39a', shade: '#d89a6c', hair: '#4a3d40', browW: 6, nose: [11, 1], chin: [57, 92], eye: [45, 22, 28], lidCol: '#e8ae84',
    hairBack: () => { shape(ell(-104, 34, 42, 38, 24), { fill: '#3a3138', shade: () => flat(ell(-112, 50, 40, 30), '#2a232a') }); st(arc(-104, 34, 20, 18, .4, 4.6, 12), '#6b5d66', 6); },
    hairFront: () => { shape(sp([[74, -76], [50, -124], [-20, -138], [-84, -98], [-104, -30], [-92, 40], [-58, 52], [-40, 10], [-20, -34], [30, -72]]), { fill: '#3a3138' }); st(sp([[-70, -60], [-30, -104], [28, -112]], false), '#8f8691', 8); st(sp([[-76, -20], [-56, -58], [-10, -90]], false), '#b9b2bb', 5); st(quad([44, 42], [37, 50], [41, 60], 6), '#d3966a', 4); st([[16, 6], [7, 2]], '#d3966a', 4); st([[16, 13], [7, 15]], '#d3966a', 4); } },
  ba: { skin: '#d9a173', shade: '#b57c4e', nose: [19, 6], chin: [60, 98], hair: '#55505a', browW: 11, noBlush: true, eye: [44, 19, 25], lidCol: '#c58d5f',
    hairFront: () => { shape(sp([[10, -112], [-40, -128], [-86, -84], [-88, -10], [-66, 34], [-46, 30], [-40, -20], [-30, -60], [0, -84]]), { fill: '#6d6872', shade: () => flat(rect(-100, -30, 80, 90), '#a5a1a9') }); st(quad([24, 28], [17, 38], [22, 48], 6), '#a56d40', 4.5); st(quad([20, -4], [12, -8], [8, -14], 6), '#a56d40', 4); } },
  ship: { skin: '#e2a878', shade: '#bf8354', hair: '#2a1f22', browW: 9, noBlush: true, nose: [14, 3], chin: [58, 96], eye: [45, 21, 29],
    hairFront: () => { shape(sp([[96, -44], [92, -100], [30, -148], [-50, -142], [-108, -84], [-112, -10], [-60, -4], [0, -40], [60, -52]]), { fill: '#f47a20', lw: 7, shade: () => flat(sp([[-120, -80], [0, -118], [100, -92], [100, -76], [0, -100], [-120, -62]]), '#fff') }); shape(sp([[66, -56], [122, -50], [118, -38], [64, -42]]), { fill: '#2a2d3b', lw: 5.5 }); stroke(quad([-20, -10], [-6, 78], [54, 106], 10), 6); } },
};
export const wrap = (who, front) => { HEAD[who] = P => isProf(P) ? prof(P, PROF[who]) : front(P); const m = MOUTH[who]; MOUTH[who] = P => isProf(P) ? [PMOUTH[0] * Math.sign(P.turn), PMOUTH[1]] : m(P); };

// ———————————————— new heads, front and three quarters ————————————————
MOUTH.me = P => [T(P) + 4, 60]; MOUTH.ba = P => [T(P) + 4, 72]; MOUTH.tao = P => [T(P) + 4, 72];
function headMe(P) {   // a bun, two grey strands, eyes that smile before the mouth does
  const fx = T(P), f0 = F0(P), sk = '#f6c39a', sS = '#d89a6c', yg = P.young, h = P.old ? '#e6e2e8' : '#3a3138', sd = (P.turn ?? .3) >= 0 ? -1 : 1;
  if (P.back) { shape(ell(0, -18, 102, 100, 34), { fill: h }); shape(ell(0, 40, 48, 42, 24), { fill: h }); st(arc(0, 40, 24, 20, .2, 4.6, 12), '#6b5d66', 6); st(sp([[-60, -70], [-10, -104], [50, -90]], false), '#8f8691', 8); return; }
  shape(ell(sd * 92, 46, 34, 32, 22), { fill: h }); shape(sp([[-98, 20], [-108, -60], [-60, -124], [10, -136], [78, -118], [108, -56], [98, 20], [60, -30], [-60, -30]]), { fill: h });
  for (const s of [-1, 1]) { shape(ell(s * 86 - fx * .2, 14, 12, 19, 14), { fill: sk, lw: 5 }); P.ear?.(s * 88 - fx * .2, 36, s); }
  shape(sp([[-82 + f0 * .3, -44], [-86 + f0 * .4, 24], [-54 + f0 * .6, 78], [4 + f0 * .8, 96], [60 + f0 * .6, 76], [90 + f0 * .4, 22], [84 + f0 * .3, -44], [4, -108]]), { fill: sk, shade: () => flat(sp([[-100, -60], [-66 + f0, -40], [-74 + f0, 40], [-40 + f0, 104], [-110, 100]]), sS) });
  for (const s of [-1, 1]) flat(ell(fx + 2 + s * 58, 40, 15, 8, 14), '#f2a083'); eyesOf(P, fx + 3, 0, 31, 26, 28, sk, { lidCol: '#e8ae84' });
  for (const s of [-1, 1]) { const x = fx + 3 + s * 31; if (!yg && s * (P.turn ?? 0) < .8) { st([[x + s * 30, 6], [x + s * 40, 2]], '#c98a5c', 4); st([[x + s * 29, 14], [x + s * 39, 16]], '#c98a5c', 4); } if (!yg) st(quad([x - 14, 34], [x, 39], [x + 14, 34], 6), '#dca176', 4); }
  st(quad([fx + 4, 26], [fx + 15, 34], [fx + 5, 38], 6), '#c07f52', 5); mouthOf(P, fx + 4, 62, 46); if (!yg) for (const s of [-1, 1]) st(quad([fx + 4 + s * 34, 46], [fx + 4 + s * 40, 56], [fx + 4 + s * 36, 66], 6), '#d3966a', 4);
  shape(sp([[-100, 14], [-110, -60], [-62, -126], [8, -138], [78, -120], [110, -58], [100, 14], [92, -34], [60, -74], [4, -104], [-54, -70], [-90, -34]]), { fill: h }); st(sp([[4, -134], [2, -118], [4, -104]], false), '#6b5d66', 4); st(sp([[-76, -60], [-46, -96], [-8, -116]], false), yg ? '#6b5d66' : '#8f8691', 8); if (!yg) st(sp([[80, -62], [56, -92], [20, -114]], false), '#b9b2bb', 5);
  brows(P, fx + 3, -42, 14, 28, '#4a3d40', 6);
}
function headBa(P) {   // sun-dark, a high forehead, few words
  const fx = T(P), f0 = F0(P), sk = '#d9a173', sS = '#b57c4e', yg = P.young, h = yg ? '#2a2228' : '#6d6872';
  for (const s of [-1, 1]) shape(ell(s * 86, 10, 16, 24, 16), { fill: sk, lw: 5.5, shade: P.back ? undefined : () => flat(ell(s * 86, 13, 7, 12, 10), sS) });
  shape(sp([[-82, -44], [-86, 26], [-60 + f0 * .4, 80], [2 + f0 * .7, 102], [62 + f0 * .5, 80], [88, 26], [84, -44], [50, -110], [0, -122], [-50, -110]]), { fill: sk, shade: () => { if (P.back) { flat(sp([[-110, -60], [0, -92], [110, -60], [100, 60], [40, 74], [-40, 74], [-100, 60]]), h); return; } flat(sp([[-100, -90], [-64 + f0, -60], [-72 + f0, 40], [-36 + f0, 108], [-110, 106]]), sS); } }); if (P.back) return;
  for (const s of [-1, 1]) shape(sp([[s * 90, 4], [s * 102, -40], [s * 84, -92], [s * 48, -118], [s * 60, -78], [s * 78, -40]]), { fill: h, shade: () => { if (!yg) flat(rect(s > 0 ? 60 : -110, -30, 50, 50), '#a5a1a9'); } });
  if (yg) { shape(sp([[-92, -20], [-100, -74], [-66, -124], [0, -140], [70, -122], [102, -70], [92, -20], [78, -62], [40, -84], [-10, -92], [-56, -74], [-80, -50]]), { fill: h }); st(sp([[-60, -92], [-10, -116], [46, -110]], false), '#5a4e58', 7); } else for (const [a, b] of [[-30, -122], [0, -128], [28, -124]]) st(quad([a, b + 4], [a + 10, b - 12], [a + 30, b + 2], 8), h, 6);
  if (!yg) for (const y of [-74, -62]) st(quad([fx - 26, y], [fx + 4, y - 5], [fx + 34, y], 8), '#b57c4e', 4);
  eyesOf(P, fx + 3, 0, 32, 24, 25, sk, { lidCol: '#c58d5f' }); for (const s of [-1, 1]) { const x = fx + 3 + s * 32; if (!yg && s * (P.turn ?? 0) < .8) { st([[x + s * 28, 4], [x + s * 40, -2]], '#a56d40', 4.5); st([[x + s * 28, 12], [x + s * 40, 14]], '#a56d40', 4.5); } }
  shape(sp([[fx + 2, 10], [fx + 24, 36], [fx + 10, 46], [fx - 12, 42], [fx - 8, 26]]), { fill: sk, lw: 5 }); mouthOf(P, fx + 4, 72, 48); if (!yg) for (const s of [-1, 1]) st(quad([fx + 4 + s * 34, 50], [fx + 4 + s * 44, 62], [fx + 4 + s * 38, 78], 6), '#a56d40', 4.5); brows(P, fx + 3, -38, 12, 38, yg ? '#2a2228' : '#55505a', 11);
}
function headTao(P) {   // the clerk of the kitchen: black hat with wings, a moustache in two needles, soot on the nose
  const fx = T(P), f0 = F0(P), sk = '#e59a72', sS = '#bf6f4a', w = Math.sin((P.t || 0) * 22) * .1;
  if (!P.back) for (const s of [-1, 1]) shape(ell(s * 86, 12, 14, 22, 16), { fill: sk, lw: 5.5 });
  shape(sp([[-84, -44], [-88, 24], [-60 + f0 * .4, 78], [2 + f0 * .7, 98], [62 + f0 * .5, 78], [88, 24], [84, -44], [0, -104]]), { fill: P.back ? '#241f2b' : sk, shade: () => { if (!P.back) flat(sp([[-100, -60], [-66 + f0, -40], [-72 + f0, 40], [-36 + f0, 106], [-110, 106]]), sS); } });
  if (!P.back) { eyesOf(P, fx + 3, 0, 32, 28, 30, sk); shape(ell(fx + 8, 32, 17, 14, 18), { fill: '#d9704e', lw: 5 }); dot(fx + 14, 28, 4, '#5a3428'); mouthOf(P, fx + 4, 72, 46);
    for (const s of [-1, 1]) shape(sp([[fx + 4, 50], [fx + 4 + s * 30, 48], [fx + 4 + s * 78, 62 + w * 60], [fx + 4 + s * 98, 88 + w * 90], [fx + 4 + s * 52, 66], [fx + 4 + s * 10, 60]]), { fill: '#241f2b', lw: 4.5 }); shape(sp([[fx - 10, 94], [fx + 18, 94], [fx + 10, 140 + w * 60], [fx + 2, 160 + w * 80]]), { fill: '#241f2b', lw: 5 }); brows(P, fx + 3, -40, 12, 34, '#241f2b', 10); }
  for (const s of [-1, 1]) { push(); translate(s * 84, -92); rotate(s * (w - .08)); shape(rr(s > 0 ? 0 : -118, -15, 118, 30, 14), { fill: '#241f2b', lw: 6 }); st([[s * 18, 0], [s * 102, 0]], '#f3bf3f', 5); pop(); }
  shape(sp([[-98, -40], [-100, -100], [-58, -122], [-52, -176], [0, -192], [52, -176], [58, -122], [100, -100], [98, -40], [40, -62], [-40, -62]]), { fill: '#241f2b', lw: 7 }); st(sp([[-92, -64], [0, -84], [92, -64]], false), '#f3bf3f', 10); if (!P.back) shape(ell(fx * .4, -128, 20, 20, 20), { fill: '#e0341f', line: '#f3bf3f', lw: 7 });
}
Object.assign(DIM, { me: { leg: 122, tor: 152, sh: 60, hip: 50, head: .96, neck: 92, a1: 78, a2: 76 }, ba: { leg: 144, tor: 158, sh: 64, hip: 48, head: .96, neck: 94, a1: 82, a2: 80 }, tao: { leg: 92, tor: 150, sh: 64, hip: 56, head: 1.02, neck: 92, a1: 78, a2: 76 } });
Object.assign(SKIN, { me: ['#f6c39a', '#d89a6c'], ba: ['#d9a173', '#b57c4e'], tao: ['#e59a72', '#bf6f4a'] });
HEAD.tao = headTao; for (const [w, f] of [['linh', HEAD.linh], ['thay', HEAD.thay], ['khoa', HEAD.khoa], ['ship', HEAD.ship], ['me', headMe], ['ba', headBa]]) wrap(w, f);

// ———————————————— clothes ————————————————
const blossom = (x, y, r, col = '#ffd23f', c = '#e0801f') => { for (let i = 0; i < 5; i++) { const a = i / 5 * TAU - .3; flat(ell(x + Math.cos(a) * r * .62, y + Math.sin(a) * r * .62, r * .46, r * .46, 10), col); } dot(x, y, r * .26, c); };
export { blossom };
// áo dài: a long tunic slit from the waist; two panels that lag behind the step. Drawn over the trousers, under the arms
export const aodai = (col = '#d8232f', colS = '#a5152c', o = {}) => ({ tunic: col, tunicS: colS, sleeveLong: col, pants: o.pants ?? '#fffaf0', pantsS: '#ddd5e6', boots: o.boots ?? '#f3bf3f', emblem: (P, D) => {
  const y0 = -(D.leg + D.tor), hip = -D.leg, v = viewOf(P), bx = P.back ? 0 : chestX(P), G = P.gait, sw = G ? Math.sin(G.ph) * (G.kind === 'run' ? 1.6 : 1) : 0, wind = P.wind ?? 0, L = D.leg - 34, w = (D.hip + 13) * lerp(1, .84, v.k), back = -v.d * v.k, lag = back * (G ? (G.kind === 'run' ? 46 : 20) : 0) + wind * 46, fl = Math.sin((P.t || 0) * 8) * 5 * (G || wind ? 1 : .2);
  if (!P.sit) { shape(sp([[-w + 2, hip - 8], [-w - 5 + lag * .4, hip + L * .5], [-w - 8 + lag + sw * 5, hip + L + fl], [lag * .9 + sw * 8, hip + L + 9 - fl], [w + 8 + lag + sw * 5, hip + L + fl], [w + 5 + lag * .4, hip + L * .5], [w - 2, hip - 8]], true, 6), { fill: col, shade: () => { const sd = v.b < -.5 ? 1 : -1; flat(sp([[sd * (w + 60) + lag, hip - 30], [sd * w * .5, hip - 10], [sd * w * .5 + lag, hip + L + 30], [sd * (w + 60) + lag, hip + L + 30]]), colS); if (!P.back) { blossom(bx + 14 + lag * .8 + sw * 5, hip + L - 26, 16); blossom(bx - 18 + lag * .7, hip + L - 52, 11); blossom(bx + 30 + lag * .5, hip + L - 66, 9); } } }); fillOnly(rect(-w + 5, hip - 12, w * 2 - 10, 16), col, { boil: 0 }); }
  if (!P.back) { const kx = 1 - .28 * v.k; for (const [x, y, r] of [[-26, 54, 14], [-6, 78, 10], [-34, 86, 9]]) blossom(bx * .7 + x * kx, y0 + y, r); st(quad([bx + 4, y0 + 2], [bx + 28 * kx, y0 + 18], [bx + 40 * kx, y0 + 40], 8), '#f3bf3f', 5); }
  shape(rr(-27, y0 - 17, 58, 27, 9), { fill: col, lw: 5.5 }); st([[-24, y0 - 12], [28, y0 - 12]], '#f3bf3f', 4);
}, ...o.more });
// flowered house clothes: a short-sleeved top and trousers of the same cloth
export const cloth = (P, D, cols, n = 11) => { const y0 = -(D.leg + D.tor); if (P.back && 0) return; for (let i = 0; i < n; i++) { const x = (hash(i * 3.7) - .5) * (D.sh * 1.55), y = y0 + 22 + hash(i * 7.1) * (D.tor - 20); blossom(x, y, 7 + 4 * hash(i), cols[i % cols.length], '#fff6dd'); } };
export const ME = { tunic: '#8a5fb0', tunicS: '#6a4490', sleeve: '#8a5fb0', cuff: '#e9d3f5', pants: '#8a5fb0', pantsS: '#6a4490', boots: '#e06a8a', emblem: (P, D) => { cloth(P, D, ['#f7c6de', '#ffe27a', '#f7c6de']); if (!P.back) { const bx = chestX(P), y = -(D.leg + D.tor); shape([[-24 + bx * .5, y - 8], [30 + bx * .5, y - 8], [4 + bx, y + 26]], { fill: '#f6c39a', lw: 4.5 }); for (const k of [48, 78, 108]) dot(6 + bx, y + k, 4, '#fff'); } } };
export const BA = { tunic: '#dfe8ee', tunicS: '#b4c4d2', sleeve: '#dfe8ee', cuff: '#b4c4d2', pants: '#4a5568', pantsS: '#363f50', boots: '#7a4a2a', emblem: (P, D) => { if (P.back) return; const bx = chestX(P), y = -(D.leg + D.tor); shape([[-34 + bx * .6, y - 10], [0 + bx * .8, y + 12], [-16 + bx * .8, y + 32], [-44 + bx * .6, y + 8]], { fill: '#f1f6f9', lw: 5 }); shape([[40 + bx * .6, y - 10], [8 + bx * .8, y + 12], [22 + bx * .8, y + 32], [50 + bx * .6, y + 8]], { fill: '#f1f6f9', lw: 5 }); stroke([[4 + bx, y + 14], [4 + bx, y + D.tor + 10]], 4); for (const k of [44, 78, 112]) dot(12 + bx, y + k, 3.6, INK); shape(rr(-44 + bx * .5, y + 52, 30, 32, 4), { fill: '#cfdbe4', lw: 4 }); } };
export const TAO = { tunic: '#c22a2a', tunicS: '#8e1a1f', sleeveLong: '#c22a2a', pants: '#e59a72', pantsS: '#bf6f4a', boots: '#241f2b', emblem: (P, D) => { const y = -(D.leg + D.tor), h = -D.leg, w = D.hip + 26, f = Math.sin((P.t || 0) * 6) * 4; shape(sp([[-w + 14, h - 14], [-w - 8, h + 34 + f], [0, h + 44], [w + 8, h + 34 - f], [w - 14, h - 14]]), { fill: '#c22a2a', shade: () => flat(rect(-200, h + 22, 400, 40), '#f3bf3f') }); fillOnly(rect(-w + 16, h - 18, w * 2 - 32, 16), '#c22a2a', { boil: 0 }); if (!P.back) { const bx = chestX(P); shape(rr(-34 + bx, y + 40, 72, 66, 8), { fill: '#f3bf3f', lw: 5 }); shape(sp([[2 + bx, y + 94], [-20 + bx, y + 76], [-8 + bx, y + 62], [0 + bx, y + 48], [12 + bx, y + 64], [22 + bx, y + 78]]), { fill: '#ff7a2a', lw: 4 }); } shape(rr(-D.hip - 14, h - 30, D.hip * 2 + 28, 20, 8), { fill: '#241f2b', lw: 5 }); } };
export const SHIP = { tunic: '#f47a20', tunicS: '#c95a0c', sleeve: '#f47a20', cuff: '#fff' };
// a proper helmet for the back seat; and Thầy's
export const helmet = (col = '#fff6dd', band = '#e0341f') => P => { const d = Math.sign(P.turn || 1); if (P.back) { shape(sp([[-104, 14], [-114, -50], [-80, -122], [0, -146], [80, -122], [114, -50], [104, 14], [60, 30], [-60, 30]]), { fill: col, lw: 7 }); st(sp([[-108, -34], [0, -46], [108, -34]], false), band, 14); return; } if (isProf(P)) { push(); scale(d, 1); shape(sp([[98, -40], [94, -98], [40, -148], [-40, -152], [-104, -98], [-118, -20], [-92, 24], [-52, 22], [-34, -34], [30, -58], [84, -52]]), { fill: col, lw: 7 }); st(sp([[-112, -34], [-20, -84], [92, -72]], false), band, 14); stroke(quad([-30, 4], [-10, 90], [52, 104], 10), 6); pop(); return; } shape(sp([[-104, 6], [-116, -56], [-82, -128], [0, -152], [82, -128], [116, -56], [104, 6], [88, -40], [0, -64], [-88, -40]]), { fill: col, lw: 7 }); st(sp([[-108, -52], [0, -88], [108, -52]], false), band, 14); const fx = T(P); stroke(quad([-94, 4], [-66, 96], [4 + fx * .5, 106], 10), 5.5); stroke(quad([96, 4], [70, 96], [4 + fx * .5, 106], 10), 5.5); };

// ———————————————— sitting: hips at seat height, thighs forward, shins down, feet flat ————————————————
// h: seat height in rig units above the feet. Give the result to person() (P.y stays on the floor)
export function seated(P, h = 142, o = {}) {
  const D = P.dim ? { ...DIM[P.who], ...P.dim } : DIM[P.who]; const isT = P.who === 'thay', drop = D.leg - h - 6;
  return { ...P, sit: true, dy: (P.dy || 0) + drop, bob: (P.bob || 0), under: (Q, D_) => {
    const v = viewOf(Q), hy = -D_.leg + 8, fy = -drop - 20, order = v.d > 0 || v.k < .3 ? [-1, 1] : [1, -1], c1 = Q.pants ?? (isT ? C.trouT : C.pants), c2 = Q.pantsS ?? (isT ? C.trouTs : C.pantsS), th = isT ? 118 : 92, w = isT ? 44 : 46;
    for (const s of order) { const far = s === order[0], A = [s * D_.hip * lerp(.5, .2, v.k), hy], K = [A[0] + v.d * th * v.k + s * lerp(15, 0, v.k), hy + lerp(24, 4, v.k)], B = [K[0] + v.d * (o.tuck ?? 4) * v.k + (o.swing?.[far ? 0 : 1] ?? 0), fy]; limb(A, K, B, w, w - 3, w - 10, far ? c2 : c1); foot(B[0], B[1], v.k > .25 ? v.d : s, v.k > .25 ? lerp(.35, 1, v.k) : .35, 0, Q, isT); }
    if (Q.lap) Q.lap(Q, D_, hy);
  } };
}
// the front panel of the áo dài over seated knees
export const lapPanel = (col = '#d8232f') => (Q, D, hy) => { const v = viewOf(Q); if (v.k > .5) shape(sp([[-v.d * 30, hy - 20], [v.d * 60, hy - 24], [v.d * 106, hy - 6], [v.d * 112, hy + 60], [v.d * 76, hy + 64], [v.d * 70, hy + 22], [-v.d * 30, hy + 20]]), { fill: col }); else shape(sp([[-44, hy - 22], [44, hy - 22], [52, hy + 34], [44, hy + 100], [-44, hy + 100], [-52, hy + 34]]), { fill: col, shade: () => { blossom(8, hy + 70, 14); } }); };
