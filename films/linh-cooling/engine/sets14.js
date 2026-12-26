// sets14.js — a bicycle and the people on it, the road of 1996, the bicycle shop, the flooded alley, the red basin, the wall of ice, the letter
import { Tn, R, F, clamp, lerp, hash, seg, ss, eo, ei, eio, TAU, W, H, INK, S, push, pop, translate, rotate, scale, reset, shape, fillOnly, stroke, ell, arc, rr, rect, noodle, quad, dot, text, st, flat, sp, group, alpha, person, hand, C, BG, BA, VT, no, PI, face, box, seg3, P3, putFn, decal, depth, sorted } from './kit.js';
import { solveLeg, limb, foot, DIMS, HEAD, SKIN, DIM, MOUTH, eyesOf, mouthOf, brows } from './chars.js'; import { seated, lapPanel, T, F0 } from './cast10.js'; import { YN } from './cast12.js';

// ———————————————— the bicycle: side view, it goes to the right. Origin: on the ground between the wheels ————————————————
export const BK = { r: 84, xr: -152, xf: 156, hub: -84, cr: [2, -88], crk: 34, sad: [-48, -204], rack: -178, bar: [92, -306] };
const wheel = (x, spin) => {
  shape(ell(x, BK.hub, BK.r, BK.r, 44), { fill: null, line: INK, lw: 19 }); st(ell(x, BK.hub, BK.r, BK.r, 44).concat([[x + BK.r, BK.hub]]), '#4a4654', 9);
  st(ell(x, BK.hub, BK.r - 11, BK.r - 11, 40).concat([[x + BK.r - 11, BK.hub]]), '#c9d0da', 4.5);
  for (let i = 0; i < 9; i++) { const a = spin + i * TAU / 9; st([[x + Math.cos(a) * 9, BK.hub + Math.sin(a) * 9], [x + Math.cos(a) * 72, BK.hub + Math.sin(a) * 72]], '#a7afbd', 3); } shape(ell(x, BK.hub, 12, 12, 14), { fill: '#c9d0da', lw: 5 });
};
const tube = (P, col, w = 11) => { stroke(P, w + 11, { boil: .5 }); st(P, col, w, { boil: .5 }); };
export function bicycle({ spin = 0, ph = 0, col = '#2f9a86', bell = 0, part = 'all' } = {}) {
  const [cx, cy] = BK.cr;
  if (part !== 'front') {
    wheel(BK.xr, spin); wheel(BK.xf, spin); for (const [x, a0, a1] of [[BK.xr, -2.95, -.45], [BK.xf, -2.5, -.35]]) { st(arc(x, BK.hub, 99, 99, a0, a1, 18), INK, 15); st(arc(x, BK.hub, 99, 99, a0, a1, 18), col, 6); }
    { const p = [cx - Math.cos(ph) * BK.crk, cy - Math.sin(ph) * BK.crk]; stroke([[cx, cy], p], 9); shape(rr(p[0] - 20, p[1] - 6, 40, 12, 4), { fill: '#3a3542', lw: 5 }); }   // the far pedal
    tube([[cx, cy], [BK.xr, BK.hub]], col, 8); tube([[-44, -168], [BK.xr, BK.hub]], col, 7); tube([[-50, -196], [cx, cy]], col); tube(quad([-34, -140], [40, -150], [118, -226], 12), col); tube([[cx, cy], [122, -206]], col);
    tube(quad([122, -236], [132, -150], [BK.xf, BK.hub], 12), col, 9);
    stroke([[-252, BK.rack], [-86, BK.rack - 6]], 15); st([[-250, BK.rack], [-88, BK.rack - 6]], '#c9d0da', 7); stroke([[-232, BK.rack], [BK.xr, BK.hub]], 8); stroke([[-120, BK.rack], [BK.xr, BK.hub]], 8);
    shape(rr(cx - 112, cy - 19, 138, 38, 18), { fill: '#fff6dd', lw: 6 }); shape(ell(cx, cy, 23, 23, 22), { fill: '#c9d0da', lw: 6 });
    stroke([[-50, -196], [-50, -206]], 12); shape(sp([[-96, -214], [-84, -226], [-30, -222], [8, -212], [2, -200], [-46, -198], [-86, -196]]), { fill: '#5a3a2a', lw: 7 });
  }
  if (part !== 'back') {
    const p = [cx + Math.cos(ph) * BK.crk, cy + Math.sin(ph) * BK.crk]; stroke([[cx, cy], p], 10); shape(rr(p[0] - 21, p[1] - 6, 42, 13, 4), { fill: '#3a3542', lw: 5 });
  }
}
const bars = bell => { stroke([[122, -232], [120, -292]], 13); stroke(quad([120, -290], [122, -314], [66, -308], 10), 14); st(quad([120, -290], [122, -314], [66, -308], 10), '#c9d0da', 5); shape(rr(56, -319, 50, 21, 9), { fill: '#7a3b2a', lw: 5 });
  shape([...arc(130, -304, 21, 21, PI, TAU, 14)], { fill: '#ffd23f', lw: 6 }); dot(130, -326, 5); if (bell > 0) for (let i = 0; i < 3; i++) { const a = -2.2 + i * .62, r0 = 40 + 26 * (1 - bell), r1 = r0 + 30; alpha(Math.min(1, bell * 1.6), () => st([[130 + Math.cos(a) * r0, -312 + Math.sin(a) * r0], [130 + Math.cos(a) * r1, -312 + Math.sin(a) * r1]], '#ffe14a', 9)); } };
// she sits across the rack, knees towards us: thighs foreshortened, shins hanging to the left, the long front of her áo dài over them
const sideLegs = (Q, D) => { const h = -D.leg, sw = 6 * Math.sin((Q.t || 0) * 3); for (const s of [1, -1]) { const A = [s * 20, h + 6], K = [s * 21 - 12, h + 50], B = [s * 17 - 32 + sw, h + 128]; limb(A, K, B, 50, 48, 38, s > 0 ? '#dcd6cc' : '#ffffff'); foot(B[0], B[1], -1, .75, .12, { boots: '#8a5a3a' }, false); }
  shape(sp([[-54, h - 22], [54, h - 22], [58, h + 34], [44, h + 72], [34 + sw, h + 108], [-52 + sw, h + 112], [-58, h + 66], [-62, h + 30]]), { fill: '#ffffff', shade: () => { flat(sp([[-90, h - 30], [-40, h - 10], [-44, h + 60], [-30, h + 130], [-110, h + 130]]), '#dcd6cc'); } }); st(quad([-34, h + 30], [0, h + 44], [36, h + 28], 8), '#dcd6cc', 6); };
// drv, pax: figures (fig()). ph: the angle of the near pedal, spin: the wheels. paxA: how much of her there is
export function ride(drv, pax, { spin = 0, ph = 0, rot = 0, col, bell = 0, paxA = 1, lean = .16, front } = {}) {
  push(); rotate(rot); const D = drv && DIMS[drv.who], hip = -212, px = -44;
  const leg = near => {
    const sg = near ? 1 : -1, a = near ? ph : ph + PI, A = [px + sg * 5, hip + 16], pd = [BK.cr[0] + Math.cos(a) * BK.crk, BK.cr[1] + Math.sin(a) * BK.crk], B0 = [pd[0] - 14, pd[1] - 23], isT = drv.who === 'thay', c1 = drv.pants ?? (isT ? C.trouT : C.pants), c2 = drv.pantsS ?? (isT ? C.trouTs : C.pantsS);
    const { K, B } = solveLeg(A, B0, 84, 1, 1, 1); limb(A, K, B, 48, 45, 37, near ? c1 : c2); foot(B[0], B[1], 1, 1, .1 + .16 * Math.sin(a), drv, isT || drv.slip);
  };
  if (drv) leg(false); bicycle({ spin, ph, col, part: 'back' });
  if (pax) { const at = -178, dr = () => { const g_ = pax.noLegs, q = g_ ? { ...pax, sit: true } : { ...pax, sit: true, under: (Q, D_) => sideLegs(Q, D_) }; person({ ...q, x: at, y: BK.rack + 142 - 4, s: 1 }); }; if (paxA >= 1) dr(); else if (paxA > .01) F.sheet(dr, { alpha: paxA }); }
  bicycle({ spin, ph, col, part: 'front' }); front?.();
  if (drv) {
    leg(true); const y = hip + D.leg, ln = (drv.lean || 0) + lean, L = drv.who === 'thay' ? 1.25 : 1, dx = 84 - px, dy = -300 - y + D.leg, gx = dx * Math.cos(-ln) - dy * Math.sin(-ln), gy = dx * Math.sin(-ln) + dy * Math.cos(-ln) - D.leg, shY = -(D.leg + D.tor) + 34, to = sx => ({ h: [(gx - sx) / L, (gy - shY) / L], pose: 'grip', exact: 1, front: true, e: [34, 74] });
    const P = { ...drv, body: 1.45, turn: drv.rideTurn ?? 1.05, lean: ln, sit: true, armL: to(13), armR: drv.armR ?? to(-4), x: px, y, s: 1 }; person(P); bars(bell); person({ ...P, only: 'hands' });
  } else bars(bell);
  pop();
}
export const bikeAlone = (o = {}) => ride(null, null, o);

// ———————————————— the road of 1996, seen from beside it. X: pixels travelled ————————————————
export function road96(t, X, { y = 1500, tone = 0 } = {}) {
  reset(); const sky = ['#ffe9ae', '#ffdd92', '#ffcf7d', '#ffc071']; sky.forEach((c, i) => fillOnly(rect(-40, i * 330 - 20, W + 80, 360), c, no)); fillOnly(rect(-40, 1240, W + 80, 800), '#ffc071', no);
  shape(ell(770, 470, 128, 128, 44), { fill: '#fff6cf', stroke: false }); alpha(.3, () => fillOnly(ell(770, 470, 190, 190, 44), '#fff6cf', { boil: .6 }));
  const rep = (k, w, fn) => { const o = ((X * k) % w + w) % w, n0 = Math.floor(X * k / w); for (let i = -1; i <= Math.ceil(W / w) + 1; i++) { reset(); push(); translate(i * w - o, 0); fn(i + n0); pop(); } };
  rep(.08, 760, i => shape(sp([[-120, 1140], [40, 900 - 60 * hash(i)], [240, 800 - 90 * hash(i + 3)], [430, 930], [640, 850 - 60 * hash(i + 7)], [900, 1140]]), { fill: '#e0a56e', lw: 6 }));
  fillOnly(rect(-40, 1090, W + 80, 500), '#d9c25a', no); for (let i = 0; i < 7; i++) st([[-20, 1130 + i * 34], [1100, 1126 + i * 34]], '#c2a843', 5);
  rep(.35, 620, i => { if (hash(i * 3.1) > .45) {   // yellow houses with green shutters
    const h = 250 + 90 * hash(i), c = hash(i * 7) > .5 ? '#f3b84a' : '#efc777'; shape(rect(30, 1240 - h, 330, h), { fill: c, lw: 8 }); shape([[0, 1246 - h], [195, 1150 - h], [390, 1246 - h]], { fill: '#b5502c', lw: 8 }); for (const x of [70, 245]) { shape(rect(x, 1290 - h, 76, 104), { fill: '#3f8f74', lw: 6 }); for (let j = 1; j < 5; j++) st([[x + 8, 1290 - h + j * 21], [x + 68, 1290 - h + j * 21]], '#2c6f5a', 5); st([[x + 38, 1290 - h], [x + 38, 1394 - h]], INK, 5); } shape(rect(160, 1130, 70, 110), { fill: '#6b4126', lw: 6 });
  } else for (const [x, z] of [[120, 1], [330, .8]]) { stroke([[x, 1250], [x + 26 * z, 1000 - 60 * z]], 17); st([[x, 1250], [x + 26 * z, 1000 - 60 * z]], '#9a6a3a', 8); for (let j = 0; j < 7; j++) { const a = -PI + j * PI / 6 + .05 * Math.sin(t * 2 + j); shape(sp([[x + 26 * z, 1000 - 60 * z], [x + 26 * z + Math.cos(a) * 120 * z, 960 - 60 * z + Math.sin(a) * 90 * z], [x + 26 * z + Math.cos(a) * 190 * z, 1010 - 60 * z + Math.sin(a) * 40 * z]]), { fill: j % 2 ? '#6fa04a' : '#5a8a3c', lw: 5 }); } } });
  rep(.7, 330, i => { shape(sp([[20, 1330], [10, 1250 - 40 * hash(i)], [90, 1210], [180, 1240 - 30 * hash(i * 3)], [270, 1262], [280, 1330]]), { fill: hash(i * 5) > .5 ? '#7fae4e' : '#6b9c44', lw: 6 }); if (hash(i * 11) > .4) for (let j = 0; j < 4; j++) shape(ell(70 + j * 46, 1252 + 16 * hash(i + j), 13, 13, 10), { fill: '#ff8fb0', lw: 4 }); });
  reset(); fillOnly(rect(-40, 1326, W + 80, 700), '#d99a62', no); stroke([[-20, 1326], [1100, 1326]], 9); fillOnly(rect(-40, 1420, W + 80, 600), '#c98a55', no);
  rep(1, 270, i => { st([[20 + 120 * hash(i), 1390], [110 + 120 * hash(i), 1390]], '#e8b27a', 8); st([[60 * hash(i * 3), 1650], [150 + 60 * hash(i * 3), 1650]], '#b37644', 9); st([[140 + 50 * hash(i * 7), 1790], [260 + 50 * hash(i * 7), 1790]], '#b37644', 9); });
  if (tone) F.grade({ mul: '#ffce80', mulA: tone });
}
// ———————————————— tonight's street, seen from beside it, wet ————————————————
const NE = [['PHỞ', '#ff5a6a'], ['CẦM ĐỒ', '#ffd23f'], ['KARAOKE', '#ff4fd0'], ['HOA 14/2', '#ff8ab0'], ['NET 24H', '#36e0d0'], ['BÁNH MÌ', '#ffb02e'], ['NHÀ THUỐC', '#5af0a0']];
export function street27(t, X, { y = 1326, wet = 1 } = {}) {
  reset(); ['#0c1030', '#141745', '#1f1c58', '#33236a', '#54307c'].forEach((c, i) => fillOnly(rect(-40, i * 270 - 20, W + 80, 300), c, no));
  const rep = (k, w, fn) => { const o = ((X * k) % w + w) % w, n0 = Math.floor(X * k / w); for (let i = -1; i <= Math.ceil(W / w) + 1; i++) { reset(); push(); translate(i * w - o, 0); fn(i + n0); pop(); } };
  rep(.12, 300, i => { const h = 420 + 420 * hash(i * 3); shape(rect(10, y - h - 120, 270, h + 200), { fill: '#241f55', lw: 5 }); for (let j = 0; j < 8; j++) if (hash(i * 9 + j) > .45) fillOnly(rect(40 + (j % 2) * 120, y - h - 80 + Math.floor(j / 2) * 96, 66, 46), hash(i + j * 3) > .5 ? '#ffd98a' : '#8fb0ff', no); });
  rep(.6, 560, i => { const [w_, col] = NE[((i % NE.length) + NE.length) % NE.length], h = 560 + 160 * hash(i * 5); shape(rect(6, y - h, 540, h), { fill: ['#3b3272', '#2c3a72', '#432a68'][((i % 3) + 3) % 3], lw: 8 }); fillOnly(rect(50, y - 300, 452, 300), hash(i) > .3 ? '#ffc87a' : '#1d1c4a'); stroke([[50, y - 300], [502, y - 300], [502, y]], 7); stroke([[50, y], [50, y - 300]], 7); for (let j = 1; j < 4; j++) st([[50 + j * 113, y - 296], [50 + j * 113, y]], '#a9704a', 7); shape(rr(70, y - 440, 412, 112, 22), { fill: '#150c2a', line: col, lw: 10 }); text(w_, 276, y - 382, { font: BG(w_.length > 7 ? 60 : 74), fill: '#fff', outlineW: 14, outlineCol: col }); for (let j = 0; j < 3; j++) fillOnly(rect(70 + j * 145, y - h + 40, 96, 74), hash(i * 7 + j) > .5 ? '#ffe0a0' : '#1d1c4a'); });
  reset(); fillOnly(rect(-40, y, W + 80, 1000), '#1b2050', no); stroke([[-20, y], [1100, y]], 10); fillOnly(rect(-40, y + 34, W + 80, 1000), '#232a5e', no); stroke([[-20, y + 34], [1100, y + 34]], 6);
  if (wet) rep(.6, 560, i => { const [, col] = NE[((i % NE.length) + NE.length) % NE.length]; for (let j = 0; j < 6; j++) alpha(.24 - j * .03, () => fillOnly(rect(80 + 16 * Math.sin(t * 5 + j * 2 + i), y + 52 + j * 74, 390 - j * 26, 26), j % 2 ? col : '#ffc87a')); });
  rep(1, 420, i => st([[30, y + 214], [230, y + 214]], '#e9e2c0', 13));
}

// ———————————————— the bicycle shop, 1996, frontal. inWin: the bicycle hangs in the window ————————————————
export function xeShop(t, { inWin = 1, rainy = 0, lampOn = 0, ox = 0, by = 1080, bs = 1.12 } = {}) {
  const reset = () => { Tn.reset(); translate(ox, 0); }; reset(); const d = rainy; fillOnly(rect(-300, 0, W + 600, H), d ? '#8a94a8' : '#ffe2a4', no); fillOnly(rect(-300, 1420, W + 600, 600), d ? '#7c7484' : '#d99a62', no); stroke([[-320, 1420], [1400, 1420]], 9);
  shape(rect(-330, 330, 1740, 1090), { fill: d ? '#b59a5e' : '#f3b84a', lw: 10 }); shape(rect(-330, 1240, 1740, 180), { fill: d ? '#5c7a72' : '#7fae9a', lw: 8 });
  shape([[-360, 340], [1440, 340], [1380, 240], [-300, 240]], { fill: d ? '#8a3e26' : '#b5502c', lw: 9 }); for (let i = 0; i < 19; i++) st([[-306 + i * 92, 336], [-252 + i * 92, 244]], d ? '#6e2f1c' : '#943d20', 6);
  shape(rr(150, 372, 780, 142, 16), { fill: '#2b6f5e', lw: 10 }); text('TIỆM XE ĐẠP', 540, 446, { font: BG(82), fill: '#fff6dd' });
  shape(rect(70, 570, 600, 640), { fill: '#6b4126', lw: 10 }); shape(rect(98, 598, 544, 584), { fill: d && !lampOn ? '#a9b27e' : '#fff0b8', lw: 8 });
  if (inWin) { st([[260, 598], [260, by - 300 * bs]], '#8a94a6', 5); st([[500, 598], [500, by - 310 * bs]], '#8a94a6', 5); reset(); push(); translate(372, by); scale(bs); bikeAlone({}); pop(); }
  reset(); alpha(.35, () => { flat([[130, 1182], [330, 598], [400, 598], [200, 1182]], '#ffffff', { boil: 0 }); flat([[240, 1182], [440, 598], [462, 598], [262, 1182]], '#ffffff', { boil: 0 }); });
  shape(rect(730, 600, 290, 820), { fill: '#5a3420', lw: 10 }); shape(rect(752, 624, 246, 796), { fill: d ? '#4a3a34' : '#8a5a36', lw: 7 });
  for (let i = 0; i < 3; i++) { const y = 700 + i * 150; st(ell(875, y, 56, 56, 26).concat([[931, y]]), INK, 14); st(ell(875, y, 56, 56, 26).concat([[931, y]]), '#6a6470', 6); }
}
// the old man of the shop: a beret, a white moustache, blue overalls
function headChu(P) {
  const fx = T(P), f0 = F0(P), sk = '#e2a878', skS = '#bf8354'; if (P.back) { shape(sp([[-84, 60], [-92, -50], [0, -110], [92, -50], [84, 60], [0, 88]]), { fill: '#e9e6df' }); beret(P); return; }
  for (const s of [-1, 1]) shape(ell(s * 84 - fx * .3, 10, 16, 25, 16), { fill: sk, lw: 5.5 }); shape(sp([[-78, -80], [0, -108], [78, -80], [86, -10], [76, 56], [44 + f0 * .5, 98], [2 + f0 * .7, 110], [-42 + f0 * .4, 98], [-76, 54], [-86, -10]]), { fill: sk, shade: () => flat(sp([[-110, -60], [-66 + f0, -40], [-70 + f0, 50], [-30 + f0, 122], [-110, 122]]), skS) });
  for (const s of [-1, 1]) shape(sp([[s * 78, -56], [s * 96, -36], [s * 92, 16], [s * 78, 22]]), { fill: '#e9e6df', lw: 5 });
  eyesOf(P, fx + 2, 0, 33, 24, 26, sk, { lidCol: skS }); for (const s of [-1, 1]) st(quad([fx + s * 60, 24], [fx + s * 48, 34], [fx + s * 30, 34], 6), skS, 5); shape(sp([[fx - 2, 4], [fx + 10, 24], [fx + 24, 38], [fx + 10, 50], [fx - 12, 46], [fx - 10, 26]]), { fill: sk, lw: 5.5 }); mouthOf(P, fx + 4, 82, 40);
  for (const s of [-1, 1]) shape(sp([[fx + 5, 60], [fx + 5 + s * 26, 50], [fx + 5 + s * 54, 66], [fx + 5 + s * 28, 74], [fx + 5, 70]]), { fill: '#f4f1ea', lw: 5 }); brows(P, fx + 2, -44, 12, 32, '#e9e6df', 10); beret(P);
}
const beret = P => { shape(sp([[-104, -46], [-122, -84], [-70, -136], [20, -146], [100, -116], [110, -70], [94, -46], [0, -64]]), { fill: '#3a4a6a', lw: 7, shade: () => flat(sp([[-130, -40], [-60, -60], [-80, -140], [-130, -120]]), '#2a3750') }); stroke([[2, -142], [8, -158]], 8); };
HEAD.chu = headChu; SKIN.chu = ['#e2a878', '#bf8354']; MOUTH.chu = P => [T(P) + 4, 82]; DIM.chu = { leg: 142, tor: 156, sh: 64, hip: 52, head: .98, neck: 94, a1: 81, a2: 79 };
export const CHU = { tunic: '#5a7fa8', tunicS: '#41628a', sleeve: '#5a7fa8', cuff: '#dfe8ee', pants: '#4a4652', pantsS: '#35323e', boots: '#7a4a2a' };

// ———————————————— the flood: a sheet of brown-blue water at height wl over any 3D set. items stand in it ————————————————
export const WCOL = ['#24395f', '#2e4a76', '#6d8fc0'];
export function floodOver(t, wl, items = [], { zb = 0, zf = 12, xw = 14, cols = WCOL, dof, ripples = [] } = {}) {
  const L = R.lens(), sheet = z0 => { if (z0 >= L.z - .25) return; face([[-xw, wl, z0], [xw, wl, z0], [xw, wl, L.z - .24], [-xw, wl, L.z - .24]], cols[0], no); };
  const wave = (z0, z1) => { for (let i = 0; i < 16; i++) { const z = lerp(z0, z1, (i + .5 * hash(i)) / 16); if (z > L.z - .5) continue; const x = -5 + hash(i * 7.7) * 10 + .3 * Math.sin(t * 1.4 + i), w = .3 + .6 * hash(i * 3.3); seg3([x - w, wl + .004, z], [x + w, wl + .004, z], i % 3 ? cols[1] : cols[2], 6); } };
  sheet(zb); wave(zb, zf); const it = items.map(e => ({ ...e, d: depth(e.x, e.dy ?? .6, e.z) + (e.bias || 0) })).filter(e => e.d > .3).sort((a, b) => b.d - a.d);
  for (const e of it) { reset(); e.draw(); if (!e.dry) { sheet(e.z + (e.zo ?? .02)); wave(e.z + .1, zf); if (e.ring !== false) ringW(t, e.x, wl, e.z, e.rr ?? .3); } }
  for (const [x, z, r] of ripples) ringW(t, x, wl, z, r);
}
export function ringW(t, x, wl, z, r = .3) { if (depth(x, wl, z) < .4) return; for (let k = 0; k < 2; k++) { const u = (t * .7 + k * .5) % 1, rr_ = r * (1 + u * .9), P = []; for (let i = 0; i <= 26; i++) { const a = i / 26 * TAU, p = P3(x + Math.cos(a) * rr_, wl + .005, z + Math.sin(a) * rr_ * .8); P.push([p[0], p[1]]); } reset(); alpha(.75 * (1 - u), () => st(P, WCOL[2], 6)); } }
// the boat: only its bow, close, along the bottom of the picture
export function bow(t, y = 1660) { reset(); const b = 14 * Math.sin(t * 1.9); push(); translate(540, y + b); rotate(.02 * Math.sin(t * 1.5)); shape(sp([[-700, 60], [-420, -30], [-160, -86], [0, -100], [160, -86], [420, -30], [700, 60], [700, 500], [-700, 500]]), { fill: '#8a5632', lw: 12, shade: () => { flat(sp([[-520, 90], [-160, -16], [0, -30], [160, -16], [520, 90], [520, 500], [-520, 500]]), '#5a3420'); for (let i = 0; i < 4; i++) st([[-560, 170 + i * 80], [560, 170 + i * 80]], '#472817', 9); } }); shape(rr(-26, -128, 52, 90, 14), { fill: '#6b4126', lw: 9 }); st(quad([0, -90], [150, -40], [250, 60], 12), '#d9b98a', 13); pop(); }

// ———————————————— the red basin, with somebody of eleven months in it. origin: middle of the rim. k: how much we look down ————————————————
export function basin(x, y, s = 1, { t = 0, a = 0, cry = 0, look = [0, 0], happy = false, letter = 1, front = true, baby = true, k = .34 } = {}) {
  group(x, y, a, s, s, () => {
    const R0 = 250, red = '#e0341f', dk = '#a5200f'; shape(ell(0, 0, R0, R0 * k, 44), { fill: dk, lw: 9 });
    if (baby) {
      const br = 3 * Math.sin(t * 5); shape(sp([[-120, 34], [-130, -40], [-70, -90], [60, -92], [128, -44], [120, 34], [0, 62]]), { fill: '#fff6dd', lw: 7, shade: () => { flat(rect(-200, 6, 400, 90), '#e6d8b4'); for (const [a_, b_] of [[-80, -30], [-20, 0], [60, -40], [90, 6]]) shape(ell(a_, b_, 13, 13, 12), { fill: '#ff9db0', lw: 3 }); } });
      shape(ell(0, -150 + br, 96, 90, 40), { fill: '#ffdcc2', lw: 7, shade: () => flat(ell(-70, -120, 70, 90, 24), '#f0b896') }); for (const q of [-1, 1]) shape(ell(q * 95, -144 + br, 17, 21, 14), { fill: '#ffdcc2', lw: 6 }); st(sp([[-14, -234 + br], [6, -262 + br], [30, -250 + br], [18, -236 + br]], false), INK, 9);
      for (const q of [-1, 1]) { flat(ell(q * 54, -122 + br, 19, 12, 14), '#ff9d9d'); const ex = q * 34 + look[0] * 8, ey = -156 + br + look[1] * 6; if (cry > .3 || happy) st(quad([ex - 17, ey + (happy ? 5 : -3)], [ex, ey + (happy ? -13 : 12)], [ex + 17, ey + (happy ? 5 : -3)], 8), INK, 7); else { shape(ell(ex, ey, 18, 21, 18), { fill: '#fff', lw: 5 }); dot(ex + look[0] * 6, ey + look[1] * 7, 9); } if (cry > .3) for (let i = 0; i < 2; i++) { const v = (t * 1.6 + i * .5) % 1; alpha(1 - v, () => shape(ell(q * (44 + 40 * v), -140 + 60 * v * v, 8, 11, 10), { fill: '#bfe6ff', lw: 4 })); } }
      if (cry > .3) shape(ell(0, -106 + br, 30, 17 + 13 * cry * (.6 + .4 * Math.sin(t * 17)), 22), { fill: C.mouthIn, lw: 6, shade: () => flat(ell(0, -92 + br, 20, 12), C.tongue) }); else st(quad([-17, -112 + br], [0, happy ? -90 + br : -100 + br], [17, -112 + br], 8), INK, 6);
      for (const q of [-1, 1]) shape(ell(q * 108, -44 + 8 * Math.sin(t * 6 + q), 27, 25, 16), { fill: '#ffdcc2', lw: 6 });
    }
    if (letter) { push(); translate(118, -2); rotate(.34); scale(letter); envelope(); pop(); }
    if (front) shape([...arc(0, 0, R0, R0 * k, 0, PI, 30), [-R0 * .72, 150], [-R0 * .5, 178], [R0 * .5, 178], [R0 * .72, 150]], { fill: red, lw: 9, shade: () => { flat([[-R0, 0], [-R0 * .5, 60], [-R0 * .42, 200], [-R0, 200]], dk); } }); st(arc(0, 0, R0, R0 * k, 0, PI, 30), '#ff7a62', 13);
  });
}
// a folded letter in a clear bag, tied at the neck
export const envelope = (s = 1) => { push(); scale(s); shape(rect(-58, -40, 116, 80), { fill: '#fffdf4', lw: 5 }); st([[-58, -40], [0, 10], [58, -40]], INK, 4); alpha(.45, () => fillOnly(rr(-74, -58, 148, 114, 16), '#cfeaff')); st(rr(-74, -58, 148, 114, 16).concat([[74, -42]]), '#8fc6e8', 5); shape([[-16, -56], [16, -56], [30, -92], [-30, -92]], { fill: '#cfeaff', lw: 4.5 }); st([[-15, -58], [15, -58]], '#d8232f', 7); pop(); };
// the letter itself, 760 × 560, centred. n: letters written so far (0…1), wet: how far the ink has run
export function letter(n = 1, { wet = 0, old = 0 } = {}) {
  shape(rect(-400, -270, 800, 540), { fill: old ? '#f3e3bb' : '#fffdf4', lw: 9, shade: () => { for (let i = 0; i < 7; i++) st([[-370, -160 + i * 66], [370, -160 + i * 66]], old ? '#dcc592' : '#cfe0f0', 4); if (old) { flat(sp([[250, -280], [420, -280], [420, -120], [330, -170]]), '#e0c78e'); for (const [x, y, r] of [[-300, 190, 46], [210, 150, 30], [-60, -210, 22]]) alpha(.5, () => flat(ell(x, y, r, r * .8, 20), '#e0c78e')); st([[0, -270], [6, 270]], '#d6bd84', 5); st([[-400, 0], [400, 4]], '#d6bd84', 5); } } });
  const L = ['Hết chiến tranh lạnh nha.', 'Mình chờ cậu', 'ở phòng số 9.'], tot = L.join('').length; let c = 0; L.forEach((s, i) => { const k = clamp(Math.round(n * tot) - c, 0, s.length); c += s.length; if (k > 0) { push(); translate(-346, -138 + i * 132); rotate(-.025); text(s.slice(0, k), 0, 0, { font: BA(62), fill: '#2b3f9b', align: 'left' }); pop(); } });
  if (wet > 0) for (let i = 0; i < 5; i++) alpha(.35 * wet, () => fillOnly(ell(-250 + i * 130, -60 + 60 * hash(i * 3), 60 * wet, 46 * wet, 20), '#7a8ad0'));
}
// ———————————————— the wall of ice down the middle of the shop, cut into slabs so that it sorts with the people ————————————————
export const iceWall = (t, { k = 1, z0 = -3.6, z1 = .5, h = 1.62, x = 0, melt = 0, a = .8 } = {}) => { const n = 7, o = []; for (let i = 0; i < n; i++) { const za = lerp(z0, z1, i / n), zb = lerp(z0, z1, (i + 1) / n), g_ = eo(seg(k, i / n * .55, i / n * .55 + .45)), hh = (h + .32 * (hash(i * 3.7) - .5)) * g_ * (1 - .55 * melt), w = .085 * (1 - .3 * melt); if (hh < .03) continue; o.push({ x, z: (za + zb) / 2, dy: .8, bias: -.1, draw: () => {
  const L = R.lens(), sd = L.x < x ? -1 : 1, xs = x + sd * w, hz = hh + .13 * (hash(i * 9.1) - .3); if (Math.abs(L.x - x) > w) { face([[xs, 0, za], [xs, 0, zb], [xs, hz, zb], [xs, hh + .1, (za + zb) / 2], [xs, hh, za]], '#a9dcf4', { lw: 6, alpha: a }); seg3([xs, hh * .3, za + .1], [xs, hh * .8, zb - .12], '#e6f8ff', 7); }
  if (L.z > zb) face([[x - w, 0, zb], [x + w, 0, zb], [x + w * .8, hz, zb], [x, hz + .1, zb], [x - w * .8, hz - .04, zb]], '#d6f3ff', { lw: 7, alpha: .94 }); if (L.y > hz) face([[x - w, hh, za], [x + w, hh, za], [x + w, hz, zb], [x - w, hz, zb]], '#f0fbff', { lw: 5 });
} }); } return o; };
export const snow = (t, n = 46, a = .9) => { reset(); alpha(a, () => { for (let i = 0; i < n; i++) { const v = (t * (.1 + .12 * hash(i * 3)) + hash(i * 1.7)) % 1, r = 4 + 9 * hash(i * 5); fillOnly(ell(((hash(i * 7.3) * 1240 + 50 * Math.sin(t * 1.2 + i)) % 1160) - 40, -30 + 1980 * v, r, r, 10), '#ffffff', { boil: 0 }); } }); };
export const icicles = (t, k = 1, y = 0, n = 15) => { reset(); for (let i = 0; i < n; i++) { const x = (i + .5) * W / n + 20 * (hash(i) - .5), h = (90 + 190 * hash(i * 3.3)) * k; if (h < 8) continue; shape([[x - 34, y - 20], [x + 34, y - 20], [x + 6, y + h], [x - 4, y + h]], { fill: '#d6f3ff', lw: 6, shade: () => flat([[x + 6, y - 30], [x + 40, y - 30], [x + 10, y + h]], '#9fd4ee') }); } };
export const frost = (k, t = 0) => { if (k <= 0) return; reset(); const n = 30; for (const [sx, c, m] of [[0, '#a9dcf4', 1], [1, '#e9f9ff', .68]]) { const P = []; for (let i = 0; i <= n; i++) { const u = i / n, d = (70 + 210 * hash(i * 3.1 + sx)) * k * m; P.push([u * W, d * (i % 2 ? 1 : .35)]); } fillOnly([[-20, -20], ...P, [W + 20, -20]], c); fillOnly([[-20, H + 20], ...P.map(([x, y]) => [x, H - y * .9]), [W + 20, H + 20]], c); const Q = []; for (let i = 0; i <= n * 1.6; i++) { const u = i / (n * 1.6), d = (50 + 150 * hash(i * 5.7 + sx)) * k * m; Q.push([d * (i % 2 ? 1 : .3), u * H]); } fillOnly([[-20, -20], ...Q, [-20, H + 20]], c); fillOnly([[W + 20, -20], ...Q.map(([x, y]) => [W - x, y]), [W + 20, H + 20]], c); } };
export const breath = (x, y, t, d = 1, a = .7) => { for (let i = 0; i < 3; i++) { const v = (t * .8 + i / 3) % 1; reset(); alpha(a * (1 - v) * Math.min(1, v * 5), () => fillOnly(ell(x + d * 130 * v, y - 26 * v, 14 + 44 * v, 11 + 34 * v, 16), '#f4fcff')); } };

// ———————————————— one half of the picture (0 above, 1 below) ————————————————
export const halfOf = (which, fn, y = 960) => { const g = Tn.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.beginPath(); which ? g.rect(0, y, W, H - y) : g.rect(0, 0, W, y); g.clip(); fn(); g.restore(); reset(); };
// a desk, a lamp, a window with rain. m −1: the lamp stands on the left. c: colours {wall, low, desk, sky}. y0: the top of the half
export function desk(t, y0, m, c, { rain = 1, lamp = 1, wl = 0 } = {}) {
  const X = u => 540 + m * (u - 540); reset(); fillOnly(rect(0, y0, W, 960), c.wall, no); fillOnly(rect(0, y0 + 640, W, 330), c.low, no); st([[-10, y0 + 640], [1090, y0 + 640]], INK, 6);
  const wx = Math.min(X(60), X(360)); shape(rect(wx, y0 + 96, 300, 380), { fill: '#7a5030', lw: 9 }); shape(rect(wx + 24, y0 + 120, 252, 332), { fill: c.sky, lw: 7 }); if (rain) { const g = Tn.g; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.beginPath(); g.rect(wx + 24, y0 + 120, 252, 332); g.clip(); for (let i = 0; i < 16; i++) { const v = (t * 1.7 + hash(i * 3)) % 1, x = wx + 30 + hash(i * 7) * 260; st([[x, y0 + 100 + 380 * v], [x - 9, y0 + 150 + 380 * v]], '#e2f0ff', 4); } g.restore(); } stroke([[wx + 150, y0 + 120], [wx + 150, y0 + 452]], 7); stroke([[wx + 24, y0 + 286], [wx + 276, y0 + 286]], 7);
  const lx = X(910); if (lamp) alpha(.3, () => fillOnly([[lx - 50, y0 + 380], [lx + 50, y0 + 380], [lx + 260, y0 + 720], [lx - 330 * 1, y0 + 720]], '#fff3a8', no));
  return { front: () => { reset(); shape(rect(-20, y0 + 700, 1120, 300), { fill: c.desk, lw: 9 }); st([[-20, y0 + 752], [1100, y0 + 752]], c.deskS, 8); stroke([[lx, y0 + 700], [lx + m * 46, y0 + 540], [lx, y0 + 396]], 12); shape([[lx - 74, y0 + 420], [lx - 34, y0 + 340], [lx + 34, y0 + 340], [lx + 74, y0 + 420]], { fill: c.lamp, lw: 8 }); shape(rr(lx - 56, y0 + 686, 112, 22, 9), { fill: c.lamp, lw: 7 }); } };
}
// the clock that everybody looks at: digits on a plate
export const digits = (str, x, y, s = 1, { col = '#ff5a4e', bg = '#16121f' } = {}) => { reset(); push(); translate(x, y); scale(s); { const w = 60 + str.length * 108; shape(rr(-w / 2, -120, w, 240, 34), { fill: bg, lw: 12 }); } text(str, 0, 14, { font: VT(270), fill: col }); pop(); };
export const HEART = (x, y, s, col = '#d8232f', a = 0) => group(x, y, a, s, s, () => shape(sp([[0, 60], [-74, -6], [-54, -58], [0, -30], [54, -58], [74, -6]]), { fill: col, lw: 6 }));
// the present of episode 13, with the milk-tea ring on its lid; origin in the middle
export const present = (x, y, s = 1, a = 0) => group(x, y, a, s, s, () => { shape(sp([[0, 100], [-126, -10], [-92, -98], [0, -52], [92, -98], [126, -10]]), { fill: '#d8232f', lw: 8, shade: () => flat(sp([[0, 120], [-140, 0], [-60, -20], [0, 60]]), '#a5152c') }); st(quad([-70, -58], [-60, -78], [-34, -70], 8), '#ff8aa0', 9); st(sp([[-118, 6], [0, 24], [118, 6]], false), '#ffe27a', 16); shape(sp([[0, 18], [-44, -12], [-46, 26]]), { fill: '#ffe27a', lw: 6 }); shape(sp([[0, 18], [44, -12], [46, 26]]), { fill: '#ffe27a', lw: 6 }); st(ell(36, 66, 15, 14, 18).concat([[51, 66]]), '#c98f55', 6); });
