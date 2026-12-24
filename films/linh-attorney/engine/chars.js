// chars.js — the cast of "Linh đi thực tập", redrawn for this film: Linh, Khoa, Minh, Thầy, class extras, Judge Snail
// Local coordinates: origin at the feet, y down, body faces right (face: -1 mirrors). `turn` (-1..1) turns the head within that.
import { clamp, lerp, hash, TAU } from '/core/lib.js';
import { INK, g, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, arc, spline, rr, rect, noodle, quad, dot, text, S, st, flat, sp, group } from './toon.js';

export const C = {
  skinL: '#ffd2ac', skinLs: '#eeae84', skinK: '#e9b183', skinKs: '#c98a5c', skinT: '#efc096', skinTs: '#cf9468',
  hairL: '#2b2440', hairLs: '#4d4470', hairK: '#33272a', hairKs: '#59474a', hairM: '#4a3226', hairT: '#3d3a46', hairTg: '#9a97a3',
  white: '#ffffff', polo: '#fdfcf7', poloS: '#d9dfea', orange: '#f47a20', orangeS: '#cf5d10', green: '#0e9f4f', blue: '#2b3f9b', blueS: '#1f2e78',
  pants: '#2f3550', pantsS: '#222740', shoe: '#f4f1ea', shoeS: '#c9c3b6',
  shirtT: '#f6edd8', shirtTs: '#dccfae', vestT: '#7d3757', vestTs: '#5c2540', tie: '#e3a72f', trouT: '#3c4466', trouTs: '#2b3150', slip: '#f2dc8c', slipS: '#d2b45c',
  mouthIn: '#4a1a2a', tongue: '#e8637a', blush: '#f79a86', tea: '#d79a5e', teaS: '#b87a42', pearl: '#3a2522',
};

// ———————————————— face parts ————————————————
export function eye(cx, cy, rx, ry, { lid = 0, look = [0, 0], pupil = 5, skin = C.skinL, closed = false, happy = false, lw = 5.5, low = 0, lidCol } = {}) {
  if (happy) { stroke(arc(cx, cy + ry * .35, rx * .72, ry * .7, Math.PI * 1.08, Math.PI * 1.92, 14), lw * 1.25); return; }
  if (closed || lid >= .97) { stroke(arc(cx, cy + ry * .05, rx * .8, ry * .4, Math.PI * .1, Math.PI * .9, 14), lw * 1.1); return; }
  shape(ell(cx, cy, rx, ry, 34), {
    fill: C.white, lw, shade: () => {
      dot(cx + look[0] * rx * .56, cy + look[1] * ry * .52, pupil);
      if (lid > 0) {
        const yl = cy - ry + lid * 2 * ry;
        flat([[cx - rx * 1.4, cy - ry * 1.5], [cx + rx * 1.4, cy - ry * 1.5], [cx + rx * 1.4, yl], [cx - rx * 1.4, yl]], lidCol ?? skin);
        stroke([[cx - rx * 1.3, yl], [cx + rx * 1.3, yl]], lw);
      }
      if (low > 0) { const yb = cy + ry - low * 2 * ry; flat([[cx - rx * 1.4, yb], [cx + rx * 1.4, yb], [cx + rx * 1.4, cy + ry * 1.5], [cx - rx * 1.4, cy + ry * 1.5]], skin); stroke(quad([cx - rx, yb + 3], [cx, yb - 5], [cx + rx, yb + 3], 8), lw * .8); }
    },
  });
}
// o open 0..1 (screams go above 1), w width, sm smile/frown, skew
export function mouth(cx, cy, mw, { o = 0, w = 1, sm = 0, skew = 0, lw = 5.5, teeth = true } = {}) {
  const hw = mw * w / 2, k = mw * .24, lc = [cx - hw, cy - sm * k + skew * k], rc = [cx + hw, cy - sm * k - skew * k];
  if (o < .07) { stroke(quad(lc, [cx, cy + sm * k * 1.3], rc, 12), lw); return; }
  const h = o * mw * .86, up = quad(lc, [cx, cy - h * .22 + sm * k * .5], rc, 12), dn = quad(rc, [cx, cy + h * 1.25 + sm * k * .6], lc, 16);
  shape([...up, ...dn], {
    fill: C.mouthIn, lw, shade: () => {
      flat(ell(cx + hw * .1, cy + h * .78, hw * .62, h * .36, 18), C.tongue);
      if (teeth && o > .2) flat(rect(cx - hw * 1.3, cy - h - 20, hw * 2.6, h * .82 + 20 + Math.max(0, sm * k * .2)), C.white);
    },
  });
}
// ang: direction of the fore-arm. pose: open | fist | point | grip | palm
export function hand(x, y, ang, r = 20, col = C.skinL, pose = 'open', lw = 5.5) {
  push(); translate(x, y); rotate(ang);
  if (pose === 'point') {
    shape(rr(r * .3, -r * .75, r * 1.9, r * .62, r * .3), { fill: col, lw });
    shape(sp([[-r * .8, -r * .8], [r * .6, -r * .9], [r * .95, 0], [r * .6, r * .85], [-r * .7, r * .8], [-r, 0]]), { fill: col, lw });
    shape(noodle([-r * .5, -r * .7], [-r * .05, -r * 1.5], r * .1, r * .5, r * .42), { fill: col, lw });
    stroke([[r * .05, -r * .1], [r * .75, -r * .15]], lw * .6); stroke([[r * .05, r * .35], [r * .68, r * .3]], lw * .6);
  } else if (pose === 'fist' || pose === 'grip') {
    shape(sp([[-r * .8, -r * .85], [r * .6, -r * 1.0], [r * 1.1, -r * .3], [r * 1.05, r * .5], [r * .4, r * .95], [-r * .8, r * .85], [-r * 1.05, 0]]), { fill: col, lw });
    for (const k of [-.42, 0, .42]) stroke([[r * .45, r * k], [r * 1.02, r * (k - .04)]], lw * .55);
  } else {
    const F = [[-.72, 1.25], [-.22, 1.55], [.28, 1.45], [.72, 1.15]];
    for (const [k, L] of F) shape(noodle([r * .3, r * k * .8], [r * L, r * k * 1.15], 0, r * .5, r * .44), { fill: col, lw });
    shape(noodle([-r * .1, -r * .6], [r * .5, -r * 1.5], r * .15, r * .5, r * .42), { fill: col, lw });
    fillOnly(ell(r * .12, 0, r * .92, r * .92, 20), col);
    st(arc(r * .02, 0, r * .98, r * .98, Math.PI * .55, Math.PI * 1.32, 12), INK, lw);
  }
  pop();
}
export const sweat = (x, y, s = 1) => shape(sp([[x, y - 17 * s], [x + 9 * s, y + 4 * s], [x, y + 13 * s], [x - 9 * s, y + 4 * s]]), { fill: '#c9f0ff', lw: 4.5 });

// ———————————————— milk tea (thầy's own cup): origin = middle of the cup ————————————————
export function milktea(x, y, s = 1, { a = 0, level = .8, straw = 0 } = {}) {
  group(x, y, a, s, s, () => {
    shape([[10, -62], [24, -62], [38, -150 + straw], [24, -152 + straw]], { fill: '#ffe27a', lw: 5 });                       // straw
    shape([[-40, -52], [40, -52], [30, 62], [-30, 62]], {
      fill: '#f4f7f4', lw: 5.5, shade: () => {
        const yl = 62 - 112 * level; flat(rect(-60, yl, 120, 200), C.tea); flat([[14, yl], [60, yl], [60, 80], [8, 80]], C.teaS);
        for (let i = 0; i < 11; i++) dot(-22 + (i % 5) * 11 + (i > 4 ? 5 : 0), 54 - Math.floor(i / 5) * 11, 5, C.pearl);
        flat([[-34, -60], [-24, -60], [-20, 70], [-27, 70]], 'rgba(255,255,255,.55)');
      },
    });
    shape(arc(0, -52, 41, 26, Math.PI, TAU, 18), { fill: 'rgba(255,255,255,.75)', lw: 5 });
    shape(rr(-45, -58, 90, 12, 5), { fill: '#fff', lw: 5 });
  });
}

// ———————————————— heads: centre of the face at 0,0, about 95 px radius ————————————————
const T = (P, k = 22) => (P.turn ?? .35) * k;
function brows(P, fx, y, gap, len, col, w) {   // br: -1 angry … +1 worried
  const br = P.brow ?? 0, up = P.browUp ?? 0;
  for (const s of [-1, 1]) st([[fx + s * (gap + len), y - up * 14 + br * 9], [fx + s * (gap + len * .4), y - 5 - up * 15 - br * 1], [fx + s * gap, y - up * 14 - br * 10]], col, w);
}
function eyesOf(P, fx, y, gap, rx, ry, skin, o = {}) {
  const jit = P.nerv ? (hash(Math.floor((P.t || 0) * 24) * 1.7) - .5) * .16 * P.nerv : 0, lk = P.look || [0, 0];
  const tn = P.turn ?? .35, over = Math.max(0, Math.abs(tn) - .55);
  for (const s of (tn > 0 ? [1, -1] : [-1, 1])) { const far = s * tn > 0 ? 1 - Math.min(.62, over * .62) : 1, dx = s * tn > 0 ? -s * over * 13 : 0;
    eye(fx + s * gap + dx, y, rx * (P.eyeS ?? 1) * far, ry * (P.eyeS ?? 1) * (.5 + .5 * far) , { lid: P.blink ? 1 : P.lid ?? 0, low: P.low ?? 0, look: [lk[0] + jit, lk[1]], pupil: P.pupil ?? 5.5, skin, happy: P.happy, closed: P.closed, ...o }); }
}
const mouthOf = (P, x, y, w, o = {}) => { const m = P.mouth || {}; mouth(x, y, w * (P.mouthS ?? 1), { o: m.o || 0, w: m.w ?? 1, sm: m.sm ?? .5, skew: m.skew || 0, ...o }); };

function headLinh(P) {
  const fx = T(P), hs = P.hairSwing ?? 0;
  shape(sp([[-104 - hs * 10, 92], [-128 - hs * 6, 10], [-118, -78], [-58, -136], [22, -140], [92, -108], [124, -26], [118 - hs * 6, 60], [100 - hs * 10, 96], [40, 104], [-50, 106]]), { fill: C.hairL, shade: () => flat(sp([[-140, 40], [-90, 60], [-70, 120], [-140, 120]]), '#1f1930') });
  if (P.back) { st(sp([[-60, -96], [10, -112], [72, -84]], false), C.hairLs, 9); st(sp([[-40, 40], [-44, 80], [-38, 98]], false), C.hairLs, 5); st(sp([[40, 40], [44, 76], [36, 98]], false), C.hairLs, 5); return; }
  shape(sp([[-82 + fx * .3, -40], [-86 + fx * .4, 24], [-52 + fx * .6, 76], [4 + fx * .8, 94], [58 + fx * .6, 74], [88 + fx * .4, 22], [84 + fx * .3, -40], [4, -108]]), { fill: C.skinL, shade: () => flat(sp([[-100, -60], [-66 + fx, -40], [-74 + fx, 40], [-40 + fx, 100], [-110, 100]]), C.skinLs) });
  flat(ell(fx - 58, 40, 15, 9, 14), C.blush); flat(ell(fx + 62, 40, 14, 9, 14), C.blush);
  eyesOf(P, fx + 3, 0, 32, 30, 34, C.skinL);
  if (!P.happy && !P.closed && !P.blink) for (const s of [-1, 1]) { if (s * (P.turn ?? 0) > .8) continue; const ex = fx + 3 + s * 32 + s * 24; st([[ex, -20], [ex + s * 14, -30]], INK, 5); st([[ex + s * 5, -10], [ex + s * 18, -14]], INK, 5); }
  st(quad([fx + 4, 26], [fx + 16, 34], [fx + 5, 38], 6), '#c9835c', 5);
  mouthOf(P, fx + 4, 60, 46);
  // fringe
  shape(sp([[-104, 20], [-116, -60], [-70, -126], [10, -138], [84, -110], [116, -40], [106, 24], [95, 4], [91, -44], [64 + fx * .4, -72], [40 + fx * .3, -92], [10 + fx * .3, -72], [-40 + fx * .2, -62], [-82 + fx * .1, -48], [-94, -4]]), { fill: C.hairL });
  st(sp([[-66, -88], [-30, -108], [20, -112]], false), C.hairLs, 9);
  brows(P, fx + 3, -47, 13, 32, '#1a1428', 7);
}
function headKhoa(P) {
  const fx = T(P);
  if (!P.back) shape(sp([[-94, 0], [-104, -70], [-60, -130], [20, -140], [96, -120], [106, -60], [96, 0]]), { fill: '#1f1719', stroke: false });
  if (!P.back) for (const s of [-1, 1]) shape(ell(s * 88 - fx * .2, 10, 16, 23, 16), { fill: C.skinK, lw: 5.5, shade: () => flat(ell(s * 88 - fx * .2, 13, 7, 12, 10), C.skinKs) });
  shape(sp([[-86, -44], [-88, 24], [-54 + fx * .4, 80], [2 + fx * .7, 100], [58 + fx * .5, 80], [88, 24], [86, -44], [0, -104]]), { fill: C.skinK, shade: () => flat(sp([[-100, -60], [-66 + fx, -40], [-72 + fx, 40], [-36 + fx, 106], [-110, 106]]), C.skinKs) });
  if (P.back) { shape(sp([[-96, 36], [-108, -50], [-74, -124], [0, -146], [78, -124], [108, -50], [96, 36], [50, 62], [-50, 62]]), { fill: C.hairK }); st(sp([[-60, -92], [0, -118], [60, -92]], false), C.hairKs, 8); return; }
  eyesOf(P, fx + 3, 0, 31, 29, 32, C.skinK);
  st(quad([fx + 2, 24], [fx + 18, 38], [fx + 2, 42], 8), '#a3683f', 5.5);
  mouthOf(P, fx + 4, 64, 52);
  if (P.flat) { shape(sp([[-96, 6], [-108, -56], [-84, -116], [-20, -138], [56, -132], [104, -84], [98, 4], [90, -36], [70 + fx * .3, -66], [30 + fx * .3, -88], [-10, -72], [-56, -56], [-84, -50], [-90, -20]]), { fill: C.hairK }); brows(P, fx + 3, -46, 12, 38, C.hairK, 10); return; }
  shape(sp([[-96, 6], [-110, -56], [-96, -112], [-52, -148], [-6, -158], [30, -178], [86, -178], [122, -150], [112, -118], [116, -62], [98, 4], [90, -36], [76 + fx * .3, -66], [38 + fx * .3, -96], [-6, -72], [-56, -56], [-84, -50], [-90, -20]]), { fill: C.hairK });
  stroke(sp([[34, -96], [66, -122], [112, -128]], false), 5);
  st(sp([[-62, -108], [-18, -132], [30, -148], [72, -152]], false), C.hairKs, 9);
  brows(P, fx + 3, -46, 12, 38, C.hairK, 10);
}
function headMinh(P) {
  const fx = T(P);
  const curl = [[-92, -30, 30], [-84, -78, 32], [-48, -116, 34], [0, -130, 36], [48, -118, 34], [84, -80, 32], [94, -32, 28]];
  for (const [x, y, r] of curl) shape(ell(x, y, r, r, 18), { fill: C.hairM });
  if (P.back) { shape(ell(0, -20, 98, 92, 34), { fill: C.hairM }); for (const [x, y] of [[-40, -40], [20, -60], [44, 0], [-20, 20]]) st(arc(x, y, 18, 16, 0, 4.4, 12), '#6d4c3a', 6); return; }
  for (const s of [-1, 1]) shape(ell(s * 88 - fx * .2, 12, 15, 22, 16), { fill: C.skinK, lw: 5.5 });
  shape(sp([[-86, -44], [-88, 24], [-56 + fx * .4, 78], [2 + fx * .7, 94], [58 + fx * .5, 78], [88, 24], [86, -44], [0, -100]]), { fill: C.skinK, shade: () => flat(sp([[-100, -60], [-68 + fx, -40], [-72 + fx, 40], [-36 + fx, 106], [-110, 106]]), C.skinKs) });
  eyesOf(P, fx + 3, 4, 34, 25, 27, C.skinK);
  for (const s of [-1, 1]) st([...ell(fx + 3 + s * 34, 4, 35, 35, 34), [fx + 38 + s * 34, 4]], INK, 7);
  stroke([[fx - 1, 0], [fx + 7, 0]], 7);
  st(quad([fx + 2, 34], [fx + 14, 42], [fx + 2, 46], 6), '#a3683f', 5);
  mouthOf(P, fx + 4, 66, 46);
  for (const [x, y, r] of [[-60, -70, 28], [-16, -84, 30], [30, -84, 30], [66, -66, 26]]) shape(ell(x + fx * .2, y, r, r * .9, 18), { fill: C.hairM });
  for (const [x, y] of [[-48, -108], [4, -122], [52, -106]]) st(arc(x, y, 14, 12, 2.6, 5.6, 8), '#7a5642', 6);
  brows(P, fx + 3, -46, 14, 32, C.hairM, 8);
}
function headThay(P) {
  const fx = T(P, 20);
  if (P.back) {
    for (const s of [-1, 1]) shape(ell(s * 78, 8, 15, 26, 16), { fill: C.skinT });
    shape(sp([[-70, -108], [0, -132], [70, -108], [80, -20], [70, 70], [0, 92], [-70, 70], [-80, -20]]), { fill: C.skinT, shade: () => { flat(sp([[-90, -140], [90, -140], [96, 30], [40, 50], [-40, 50], [-96, 30]]), C.hairT); } });
    st(sp([[-50, -100], [0, -114], [50, -100]], false), '#5d5a68', 7); return;
  }
  for (const s of [-1, 1]) shape(ell(s * 78 - fx * .3, 6, 16, 27, 16), { fill: C.skinT, lw: 5.5, shade: () => flat(ell(s * 78 - fx * .3, 9, 7, 14, 10), C.skinTs) });
  shape(sp([[-70, -100], [0, -122], [70, -100], [80, -20], [76, 56], [46 + fx * .5, 110], [2 + fx * .7, 122], [-44 + fx * .4, 108], [-76, 54], [-80, -20]]), {
    fill: C.skinT, shade: () => {
      flat(sp([[-110, -60], [-62 + fx, -40], [-66 + fx, 50], [-26 + fx, 126], [-110, 126]]), C.skinTs);
      flat(sp([[-46 + fx, 80], [4 + fx, 72], [56 + fx, 80], [50 + fx, 130], [-30 + fx, 130]]), '#dfaa82');
      flat(rect(-100, -34, 34, 50), C.hairTg); flat(rect(66, -34, 34, 50), C.hairTg);
    },
  });
  // a combed-over parting, three loyal strands
  shape(sp([[-84, -20], [-90, -84], [-52, -134], [16, -146], [74, -122], [92, -70], [84, -18], [72, -56], [44, -86], [-14, -92], [-58, -74], [-72, -50]]), { fill: C.hairT });
  for (const [a, b, c] of [[-60, -92, 0], [-46, -108, 1], [-26, -120, 2]]) st(sp([[a, b], [a + 40, b - 14 + c * 4], [a + 92, b - 2 + c * 2], [a + 122, b + 22]], false), '#6a6778', 5);
  st(sp([[-50, -130], [-58, -152], [-42, -166]], false), INK, 5);
  // glasses, heavy lids
  eyesOf(P, fx + 2, 0, 36, 24, 26, C.skinT, { lidCol: '#d99f74' });
  for (const s of [-1, 1]) shape(rr(fx + 2 + s * 36 - 34, -30, 68, 60, 13), { fill: null, line: INK, lw: 8 });
  if (P.glare > 0) for (const s of [-1, 1]) { const cx = fx + 2 + s * 36; shape(rr(cx - 34, -30, 68, 60, 13), { fill: '#eefaff', lw: 8, alpha: Math.min(1, P.glare), shade: () => { const k = (P.glareX ?? .3) * 120 - 60; flat([[cx + k - 12, -40], [cx + k + 14, -40], [cx + k - 16, 40], [cx + k - 42, 40]], '#b9d8e6'); } }); }
  stroke([[fx - 2, -8], [fx + 6, -8]], 8); stroke([[fx + 72, -12], [82 - fx * .3, -6]], 6); stroke([[fx - 68, -12], [-80 - fx * .3, -6]], 6);
  st(arc(fx - 32, 36, 18, 7, .4, 2.7, 8), '#b57c52', 4); st(arc(fx + 40, 36, 18, 7, .4, 2.7, 8), '#b57c52', 4);
  // long nose, moustache
  shape(sp([[fx + 0, 6], [fx + 6, 26], [fx + 24, 44], [fx + 12, 56], [fx - 8, 50], [fx - 10, 30]]), { fill: C.skinT, lw: 5.5 });
  mouthOf({ ...P, mouth: { sm: -.25, ...(P.mouth || {}) } }, fx + 4, 86, 50);
  shape(sp([[fx - 32, 74], [fx - 14, 62], [fx + 6, 66], [fx + 24, 62], [fx + 42, 74], [fx + 6, 74]]), { fill: C.hairT, lw: 5 });
  brows(P, fx + 2, -46, 12, 42, C.hairT, 11);
}
// class extras: seed → hair, skin
const XH = ['#2a2433', '#3b2a22', '#241f2b', '#4a352a'], XS = ['#ffd2ac', '#e9b183', '#f4c39a', '#d99f70'];
function headExtra(P) {
  const k = P.seed ?? 0, hair = XH[Math.floor(hash(k * 3.1) * 4)], skin = XS[Math.floor(hash(k * 5.7) * 4)], kind = Math.floor(hash(k * 9.3) * 4), fx = T(P);
  if (kind === 0) shape(sp([[-100, 150], [-118, 0], [-90, -110], [0, -138], [90, -110], [118, 0], [100, 150], [40, 120], [-40, 120]]), { fill: hair });      // long
  if (kind === 1) { shape(ell(0, -138, 38, 34, 20), { fill: hair }); shape(ell(0, -20, 106, 104, 34), { fill: hair }); }                                       // bun
  if (P.back) { shape(ell(0, -14, 100, 104, 34), { fill: hair }); return; }
  if (kind > 1) for (const s of [-1, 1]) shape(ell(s * 88, 10, 14, 21, 14), { fill: skin });
  shape(sp([[-84, -44], [-86, 24], [-52, 78], [2 + fx * .5, 94], [56, 78], [86, 24], [84, -44], [0, -100]]), { fill: skin });
  eyesOf(P, fx + 3, 2, 31, 25, 28, skin);
  if (hash(k * 2.2) > .7) for (const s of [-1, 1]) st([...ell(fx + 3 + s * 32, 2, 33, 32, 28), [fx + 36 + s * 32, 2]], INK, 5);
  mouthOf(P, fx + 4, 62, 48);
  if (kind === 2) shape(sp([[-96, 0], [-104, -80], [-40, -146], [40, -146], [104, -80], [96, 0], [84, -50], [20, -70], [-84, -50]]), { fill: hair });
  else if (kind === 3) shape(sp([[-94, -10], [-100, -70], [-60, -130], [-10, -120], [30, -150], [70, -118], [104, -70], [94, -10], [70, -60], [30, -46], [-10, -70], [-50, -44]]), { fill: hair });
  else shape(sp([[-100, 10], [-104, -70], [-50, -124], [50, -124], [104, -70], [100, 10], [82, -46], [0, -80], [-82, -46]]), { fill: hair });
  brows(P, fx + 3, -44, 14, 32, hair, 7);
}
// cuff band across the end of a sleeve that runs from a to b
function cuff(a, b, col) { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, ux = dx / l, uy = dy / l, x = b[0] + ux * 7, y = b[1] + uy * 7; flat([[x - uy * 60, y + ux * 60], [x + uy * 60, y - ux * 60], [x + uy * 60 + ux * 60, y - ux * 60 + uy * 60], [x - uy * 60 + ux * 60, y + ux * 60 + uy * 60]], col); }
function headShip(P) {
  const fx = T(P), sk = '#e2a878', skS = '#bf8354', hc = '#f47a20', hs = '#c95a0c';
  if (P.back) { shape(sp([[-104, 20], [-116, -50], [-80, -124], [0, -146], [80, -124], [116, -50], [104, 20], [60, 44], [-60, 44]]), { fill: hc, shade: () => { flat(sp([[-140, 60], [-130, -80], [-60, -150], [-50, 60]]), hs); flat(rect(-140, -26, 280, 22), '#fff'); } }); return; }
  for (const s of [-1, 1]) shape(ell(s * 86 - fx * .2, 14, 14, 22, 16), { fill: sk, lw: 5.5 });
  shape(sp([[-84, -44], [-86, 24], [-54 + fx * .4, 78], [2 + fx * .7, 98], [56 + fx * .5, 78], [86, 24], [84, -44], [0, -100]]), { fill: sk, shade: () => flat(sp([[-100, -60], [-66 + fx, -40], [-72 + fx, 40], [-36 + fx, 106], [-110, 106]]), skS) });
  eyesOf(P, fx + 3, 0, 32, 27, 30, sk); st(quad([fx + 2, 26], [fx + 18, 38], [fx + 2, 42], 8), '#a3683f', 5.5);
  st([[fx - 8, 84], [fx - 2, 88]], '#5b3a2a', 4); st([[fx + 10, 86], [fx + 15, 82]], '#5b3a2a', 4);
  mouthOf(P, fx + 4, 62, 56); brows(P, fx + 3, -40, 13, 34, '#2a1f22', 9);
  shape(sp([[-98, -14], [-114, -60], [-80, -128], [0, -150], [82, -128], [118, -60], [102, -14], [84, -50], [0 + fx * .3, -66], [-80, -50]]), { fill: hc, lw: 7, shade: () => { flat(sp([[-140, 0], [-130, -90], [-60, -156], [-50, -120], [-90, -40]]), hs); flat(sp([[-120, -86], [0, -112], [120, -86], [120, -70], [0, -94], [-120, -70]]), '#fff'); } });
  shape(sp([[-86 + fx * .3, -52], [0 + fx * .3, -70], [90 + fx * .3, -52], [96 + fx * .3, -38], [0 + fx * .3, -52], [-90 + fx * .3, -38]]), { fill: '#2a2d3b', lw: 5.5 });
  stroke(quad([-88, 10], [-60, 96], [0 + fx * .5, 104], 10), 6); stroke(quad([90, 10], [64, 96], [0 + fx * .5, 104], 10), 6);
}
function headVy(P) {   // the lawyer: hair scraped back into a whip of a ponytail, red lips, lids that never hurry
  const fx = T(P), sk = '#ffdcc2', skS = '#eab594', hc = '#16121f', hl = '#3d3658', w = P.hairSwing ?? 0, bk = P.back, sd = (P.turn ?? .35) >= 0 ? -1 : 1;
  const tail = () => shape(sp([[sd * 30, -138], [sd * 96, -150 - w * 6], [sd * (150 + w * 16), -70], [sd * (138 + w * 30), 60], [sd * (166 + w * 44), 170], [sd * (112 + w * 36), 130], [sd * (92 + w * 20), 20], [sd * 86, -70]]), { fill: hc, shade: () => st(sp([[sd * 70, -130], [sd * (120 + w * 12), -60], [sd * (118 + w * 26), 60], [sd * (136 + w * 36), 130]], false), hl, 8) });
  if (bk) { shape(sp([[-88, 40], [-96, -50], [-64, -118], [0, -136], [64, -118], [96, -50], [88, 40], [44, 66], [-44, 66]]), { fill: hc }); shape(sp([[-20, -150], [24, -156], [40 + w * 10, -60], [30 + w * 30, 80], [40 + w * 40, 190], [-6 + w * 34, 150], [-26 + w * 18, 40], [-34, -70]]), { fill: hc, shade: () => st(sp([[4, -140], [10 + w * 16, 0], [14 + w * 34, 150]], false), hl, 8) }); shape(ell(2, -138, 24, 13, 16), { fill: '#e0243a', lw: 5 }); return; }
  tail(); shape(ell(sd * 34, -138, 22, 14, 16), { fill: '#e0243a', lw: 5 });
  shape(sp([[-92, 20], [-100, -60], [-58, -124], [10, -134], [70, -118], [102, -56], [94, 20], [60, -40], [-60, -40]]), { fill: hc });
  for (const s of [-1, 1]) { shape(ell(s * 82 - fx * .25, 8, 11, 19, 14), { fill: sk, lw: 5 }); st(ell(s * 84 - fx * .25, 42, 12, 15, 16).concat([[s * 84 - fx * .25 + 12, 42]]), '#f0b93a', 6); }
  shape(sp([[-78 + fx * .3, -46], [-80 + fx * .4, 20], [-44 + fx * .6, 74], [4 + fx * .85, 102], [50 + fx * .6, 74], [82 + fx * .4, 20], [80 + fx * .3, -46], [4, -112]]), { fill: sk, shade: () => flat(sp([[-100, -60], [-62 + fx, -40], [-68 + fx, 40], [-30 + fx, 110], [-110, 110]]), skS) });
  eyesOf({ ...P, lid: P.lid ?? .36 }, fx + 3, 2, 32, 28, 25, sk, { lidCol: '#d9a0ad' });
  if (!P.blink && !P.closed && !P.happy) for (const s of [-1, 1]) if (s * (P.turn ?? 0) < .9) { const ex = fx + 3 + s * 32, y = 2 - 25 + (P.lid ?? .36) * 50; st([[ex - s * 26, y + 1], [ex + s * 26, y - 1], [ex + s * 48, y - 16]], INK, 8); }
  st(quad([fx + 4, 28], [fx + 14, 38], [fx + 4, 42], 6), '#d08a66', 5);
  const m = P.mouth || {}, o = m.o || 0, mw = 40 * (m.w ?? 1) * (P.mouthS ?? 1), sm = m.sm ?? .3, y0 = 66, k = mw * .22; // lips first, then the mouth itself
  shape(sp([[fx + 4 - mw * .72, y0 - sm * k], [fx + 4 - mw * .2, y0 - 11 - o * 8], [fx + 4, y0 - 7 - o * 8], [fx + 4 + mw * .2, y0 - 11 - o * 8], [fx + 4 + mw * .72, y0 - sm * k], [fx + 4 + mw * .3, y0 + 13 + o * mw * .5], [fx + 4 - mw * .3, y0 + 13 + o * mw * .5]]), { fill: '#d81f3c', lw: 5 });
  if (o > .07) mouth(fx + 4, y0 + 1, mw * .95, { o: o * .8, w: 1, sm, lw: 4 }); else st(quad([fx + 4 - mw * .55, y0 - sm * k * .8], [fx + 4, y0 + 4 + sm * k], [fx + 4 + mw * .55, y0 - sm * k * .8], 10), INK, 4.5);
  dot(fx + 34, 50, 3.4, '#5b2a30'); brows({ ...P, browUp: (P.browUp ?? 0) + .2 }, fx + 3, -36, 14, 36, hc, 6);
  shape(sp([[-96, -14], [-102, -62], [-60, -126], [8, -138], [72, -122], [104, -62], [96, -14], [80, -52], [40, -84], [0 + fx * .2, -92], [-44, -82], [-80, -50]]), { fill: hc }); st(sp([[-66, -84], [-20, -118], [40, -116]], false), hl, 8);
}
export const suit = (P, D) => {   // white jacket, red silk, one gold button
  if (P.back) return; const y = -(D.leg + D.tor), bx = clamp((P.turn ?? .35) - .35, -1.6, 1.4) * 11, h = -D.leg + 26; flat([[-26 + bx, y - 8], [32 + bx, y - 8], [4 + bx, y + 92]], '#d81f3c'); push(); translate(bx, 0);
  shape([[-30, y - 6], [-48, y + 20], [-34, y + 40], [-42, y + 52], [3, y + 104], [4, y + 92]], { fill: '#ffffff', lw: 5 }); shape([[36, y - 6], [56, y + 20], [42, y + 40], [50, y + 52], [7, y + 104], [4, y + 92]], { fill: '#e4e1f2', lw: 5 }); stroke([[4, y + 104], [4, h]], 5); shape(ell(14, y + 120, 6, 6, 10), { fill: '#f0b93a', lw: 4 }); pop();
};
export const VY = { tunic: '#f7f5fd', tunicS: '#cbc7e4', sleeveLong: '#f7f5fd', pants: '#f7f5fd', pantsS: '#cbc7e4', boots: '#d81f3c', emblem: suit };
const HEAD = { vy: headVy, ship: headShip, linh: headLinh, khoa: headKhoa, minh: headMinh, thay: headThay, extra: headExtra };
const SKIN = { vy: ['#ffdcc2', '#eab594'], ship: ['#e2a878', '#bf8354'], linh: [C.skinL, C.skinLs], khoa: [C.skinK, C.skinKs], minh: [C.skinK, C.skinKs], thay: [C.skinT, C.skinTs], extra: [C.skinK, C.skinKs] };

// ———————————————— bodies ————————————————
// P: { who, x, y, s, face, sq, lean, headTilt, turn, look, lid, brow, browUp, mouth, blink, happy, legL, legR, sit, back,
//      armR:{h:[dx,dy], bend, pose, ang, hold(x,y,ang)}, armL, under(P) / over(P) / hat(P) costume hooks, sweat }
const DIM = {
  vy: { leg: 186, tor: 170, sh: 58, hip: 42, head: .96, neck: 106 },
  ship: { leg: 146, tor: 160, sh: 66, hip: 50, head: .98, neck: 96 },
  linh: { leg: 128, tor: 150, sh: 58, hip: 46, head: .98, neck: 92 }, khoa: { leg: 150, tor: 162, sh: 66, hip: 48, head: .98, neck: 98 },
  minh: { leg: 142, tor: 156, sh: 64, hip: 50, head: .98, neck: 94 }, thay: { leg: 214, tor: 212, sh: 70, hip: 50, head: 1.04, neck: 122 }, extra: { leg: 138, tor: 154, sh: 62, hip: 48, head: .96, neck: 94 },
};
export const DIMS = DIM;
export const topOf = who => { const D = DIM[who]; return D.leg + D.tor; };
export const headY = who => { const D = DIM[who]; return D.leg + D.tor + D.neck * D.head; };   // height of the face centre above the feet
export function person(P) {
  const who = P.who, D = P.dim ? { ...DIM[who], ...P.dim } : DIM[who], [skin, skinS] = SKIN[who], isT = who === 'thay', f = P.face ?? 1;
  push(); translate(P.x, P.y + (P.bob || 0)); if (P.rot) rotate(P.rot); scale((P.s ?? 1) * f, (P.s ?? 1) * (P.sq ?? 1));
  const hipY = -D.leg, shY = -(D.leg + D.tor), bx = clamp((P.turn ?? .35) - .35, -1.6, 1.4) * 11;
  if (P.kneel && P.only !== 'arms') {
    const c1 = P.pants ?? C.pants, c2 = P.pantsS ?? C.pantsS, bt = P.boots ?? C.shoe, d = 66;
    shape(noodle([-20, hipY + d + 10], [-30, -26], 0, 46, 42), { fill: c2 }); shape(noodle([-34, -24], [-108, -20], 0, 40, 36), { fill: c2 }); shape(sp([[-104, -40], [-140, -34], [-146, 4], [-104, 0]]), { fill: bt });
    shape(noodle([20, hipY + d + 6], [84, hipY + d + 6], -8, 48, 44), { fill: c1 }); shape(noodle([86, hipY + d + 4], [88, -22], 0, 42, 38), { fill: c1 }); shape(sp([[64, 0], [64, -26], [98, -30], [132, -14], [132, 1]]), { fill: bt });
  }
  if (P.kneel) translate(0, 66);
  if (P.cape && P.only !== 'arms') P.cape(P, D);
  // legs
  if (!P.sit && !P.kneel && P.only !== 'arms') for (const [sx, lg] of [[-1, P.legL || [0, 0]], [1, P.legR || [0, 0]]]) {
    const hip = [sx * D.hip * .5, hipY + 14], ank = [sx * D.hip * .56 + lg[0], -20 + lg[1]];
    shape(noodle(hip, ank, sx * -4 - lg[0] * .12 - (lg[2] || 0), isT ? 46 : 48, isT ? 38 : 40), { fill: P.pants ?? (isT ? C.trouT : C.pants), shade: () => { if (sx < 0) flat(rect(-400, -500, 800, 600), P.pantsS ?? (isT ? C.trouTs : C.pantsS)); } });
    if (isT && !P.boots) slipper(ank[0], ank[1], f);
    else shape(sp([[ank[0] - 24, ank[1] + 20], [ank[0] - 24, ank[1] - 2], [ank[0] + 8, ank[1] - 6], [ank[0] + 42, ank[1] + 8], [ank[0] + 42, ank[1] + 21]]), { fill: P.boots ?? C.shoe, shade: () => flat(rect(ank[0] - 50, ank[1] + 13, 120, 20), P.boots ? INK : C.shoeS) });
  }
  push(); translate(0, hipY); rotate(P.lean ?? 0); translate(0, -hipY);
  const shB = [-D.sh * .92, shY + 34], shF = [D.sh * .92, shY + 34];
  const armB = P.armL || { h: [-16, 128], bend: -12 }, armF = P.armR || { h: [16, 128], bend: 12 };
  const arm = (sh, a) => {
    const L = isT ? 1.25 : 1, hp = [sh[0] + a.h[0] * L, sh[1] + a.h[1] * L], w = isT ? 32 : 32;
    const dx = hp[0] - sh[0], dy = hp[1] - sh[1], len = Math.hypot(dx, dy) || 1, b = (a.bend ?? 0) * L;
    const q = t => { const u = 1 - t, cx = (sh[0] + hp[0]) / 2 - dy / len * b, cy = (sh[1] + hp[1]) / 2 + dx / len * b; return [u * u * sh[0] + 2 * u * t * cx + t * t * hp[0], u * u * sh[1] + 2 * u * t * cy + t * t * hp[1]]; };
    const e = q(.94), ang = a.ang ?? Math.atan2(hp[1] - e[1], hp[0] - e[0]);
    shape(noodle(sh, hp, b, w, w * .84 * (a.s ? .5 + .5 * a.s : 1)), { fill: P.sleeveLong ?? skin });
    if (a.behind) a.behind(hp[0], hp[1], ang);
    hand(hp[0], hp[1], ang, (isT ? 21 : 19) * (a.s ?? 1), skin, a.pose ?? 'open');
    if (a.hold) a.hold(hp[0], hp[1], ang);
    // sleeve: orange with a green cuff for the students, cream for thầy
    const m = q(Math.min(.5, 62 / len)), m2 = q(Math.min(.4, 48 / len));
    if (!P.sleeveLong && !P.noSleeve) {
      if (P.sleeve) shape(noodle(sh, m, b * .15, 54, 50), { fill: P.sleeve, shade: () => cuff(m2, m, P.cuff ?? '#fff') });
      else if (isT) shape(noodle(sh, m, b * .15, 54, 48), { fill: C.shirtT, shade: () => flat(noodle([m2[0], m2[1]], [m[0] + (m[0] - m2[0]), m[1] + (m[1] - m2[1])], 0, 60), C.shirtTs) });
      else shape(noodle(sh, m, b * .15, 52, 47), { fill: C.orange, shade: () => cuff(m2, m, C.green) });
    }
  };
  if (P.only === 'arms') { arm(shB, armB); arm(shF, armF); pop(); pop(); return; }
  if (P.noArms) { /* drawn later, over the desk */ } else if (!P.back) arm(shB, armB); else { arm(shB, armB); arm(shF, armF); }
  // torso
  const w = D.sh + 14, hw = D.hip + 12, tor = sp([[-30, shY - 6], [-w * .86, shY + 16], [-w * .92, shY + D.tor * .55], [-hw, hipY + 20], [0, hipY + 28], [hw, hipY + 20], [w * .92, shY + D.tor * .55], [w * .86, shY + 16], [30, shY - 6]]);
  if (P.under) P.under(P, D);
  if (isT) {
    shape(tor, {
      fill: P.tunic ?? C.vestT, shade: () => {
        flat(sp([[-w - 20, shY - 20], [-w * .5, shY], [-w * .5, hipY + 50], [-w - 20, hipY + 50]]), P.tunicS ?? C.vestTs);
        if (!P.back && !P.tunic) { flat([[-36 + bx * .5, shY - 20], [40 + bx * .5, shY - 20], [6 + bx, shY + 108]], C.shirtT); }
      },
    });
    if (!P.back && !P.tunic) {
      push(); translate(bx, 0); stroke([[-36, shY - 2], [6, shY + 108], [6, hipY + 26]], 5); stroke([[40, shY - 2], [6, shY + 108]], 5);
      shape([[-8, shY + 8], [16, shY + 8], [20, shY + 78], [5, shY + 98], [-9, shY + 78]], { fill: C.tie, lw: 5 }); shape(rr(-9, shY - 2, 27, 20, 5), { fill: C.tie, lw: 5 });
      for (const k of [132, 164, 196]) dot(16, shY + k, 4.5, '#e9c9a0'); pop();
      shape(rr(-w * .72, shY + 72, 34, 8, 3), { fill: C.vestTs, lw: 4 }); shape(rr(-w * .72 + 8, shY + 48, 9, 28, 4), { fill: '#fff', lw: 4 });   // chalk in the pocket
    }
  } else {
    shape(tor, {
      fill: P.tunic ?? C.polo, shade: () => {
        flat(sp([[-w - 20, shY - 20], [-w * .56, shY], [-w * .6, hipY + 40], [-w - 20, hipY + 50]]), P.tunicS ?? C.poloS);
      },
    });
    if (!P.tunic) {
      if (!P.back) { push(); translate(bx, 0); shape(rr(-9, shY + 14, 26, 70, 4), { fill: C.blue, lw: 4.5 }); dot(4, shY + 36, 3.5, '#fff'); dot(4, shY + 60, 3.5, '#fff'); pop(); if (P.stain) { shape(sp([[-48, shY + 96], [-22, shY + 78], [4, shY + 98], [16, shY + 126], [-14, shY + 142], [-44, shY + 128]]), { fill: '#c98f55', lw: 0.01, stroke: false }); dot(26, shY + 140, 6, '#c98f55'); dot(-52, shY + 146, 4, '#c98f55'); } }
    }
  }
  if (P.emblem) P.emblem(P, D);
  // neck
  shape(noodle([2, shY + 8], [4, shY - 26], 0, 34, 34), { fill: skin, lw: 5.5, shade: () => flat(rect(-40, shY - 24, 80, 14), skinS) });
  if (!P.tunic || P.collar) {
    if (isT) { if (!P.back) { shape([[-32, shY - 8], [-4, shY + 6], [-16, shY + 26], [-38, shY + 8]], { fill: C.shirtT, lw: 5 }); shape([[38, shY - 8], [12, shY + 6], [24, shY + 26], [44, shY + 8]], { fill: C.shirtT, lw: 5 }); } else shape(rr(-34, shY - 12, 72, 22, 8), { fill: C.shirtT, lw: 5 }); }
    else if (P.back) shape(rr(-36, shY - 12, 74, 26, 9), { fill: C.blue, lw: 5 });
    else { shape([[-34, shY - 12], [0, shY + 10], [-14, shY + 36], [-46, shY + 10]], { fill: C.blue, lw: 5 }); shape([[40, shY - 12], [8, shY + 10], [22, shY + 36], [52, shY + 10]], { fill: C.blue, lw: 5 }); }
  }
  // head
  push(); translate(5 + (P.headX || 0), shY - D.neck * D.head + (P.headDy || 0)); rotate(P.headTilt ?? 0); scale(D.head * (P.headS ?? 1));
  HEAD[who](P); if (P.hat) P.hat(P);
  if (P.sweat != null) { const u = P.sweat % 1; sweat(-104, -40 + u * 46, 1.1); sweat(110, -60 + ((u + .5) % 1) * 46, .9); }
  pop();
  if (P.mid) P.mid(P, D);
  if (!P.back && !P.noArms) arm(shF, armF);
  if (P.over) P.over(P, D);
  pop(); pop();
}
function slipper(x, y) {   // honeycomb plastic slippers
  shape(sp([[x - 30, y + 20], [x - 28, y + 8], [x + 46, y + 8], [x + 52, y + 21]]), { fill: C.slipS });
  shape(sp([[x - 18, y + 14], [x - 14, y - 8], [x + 14, y - 14], [x + 44, y + 4], [x + 50, y + 14]]), { fill: C.slip });
  for (const [a, b] of [[-2, -2], [11, -4], [24, 1], [5, 7], [18, 7], [31, 8]]) dot(x + a, y + b, 3.6, '#8d7430');
}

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
