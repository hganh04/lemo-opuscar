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
// o open 0..1 (screams go above 1), w width, sm smile/frown. Both corners are always level with each other; skew only leans the whole mouth.
export function mouth(cx, cy, mw, { o = 0, w = 1, sm = 0, skew = 0, lw = 5.5, teeth = true } = {}) {
  const hw = mw * w / 2, k = mw * .2; push(); translate(cx, cy); if (skew) rotate(-skew * .16);
  if (o < .1) { stroke(quad([-hw, -sm * k * .6], [0, sm * k * 1.1], [hw, -sm * k * .6], 14), lw); pop(); return; }
  const h = mw * (.16 + .62 * o), c = -sm * k * .55, up = -h * .16 + Math.max(0, -sm) * k * -.5;   // a soft bean: flat-ish upper lip, round lower lip
  shape(spline([[-hw, c], [-hw * .55, up - h * .05], [0, up + Math.max(0, sm) * k * .25], [hw * .55, up - h * .05], [hw, c], [hw * .82, h * .46], [hw * .38, h * .84], [0, h * .92], [-hw * .38, h * .84], [-hw * .82, h * .46]], true, 7), {
    fill: C.mouthIn, lw, shade: () => {
      flat(ell(0, h * .86, hw * .62, h * .34, 20), C.tongue);
      if (teeth && o > .34) flat(rect(-hw * 1.3, -h, hw * 2.6, h * 1.0 + h * .14), C.white);
    },
  });
  pop();
}
// ang: direction of the fore-arm. pose: open | fist | point | grip | palm
// flip mirrors the hand so that the thumb is on the other side. pose: open | fist | grip | point | relax
export function hand(x, y, ang, r = 20, col = C.skinL, pose = 'open', lw = 5.5, flip = 1) {
  push(); translate(x, y); rotate(ang); scale(1, flip);
  const palm = () => { fillOnly(ell(r * .1, 0, r * .9, r * .88, 22), col); st(arc(0, 0, r * .98, r * .94, Math.PI * .62, Math.PI * 1.3, 12), INK, lw); };
  if (pose === 'point') {
    shape(rr(r * .1, -r * .78, r * 2.0, r * .6, r * .3), { fill: col, lw });                                                              // index
    shape(sp([[-r * .8, -r * .72], [r * .1, -r * .86], [r * .82, -r * .3], [r * .92, r * .34], [r * .4, r * .86], [-r * .66, r * .8], [-r, 0]]), { fill: col, lw });
    for (const k of [-.12, .3]) stroke(quad([r * .3, r * k], [r * .62, r * (k - .04)], [r * .88, r * (k + .05)], 6), lw * .6);
    shape(noodle([-r * .1, -r * .1], [r * .52, r * .02], -r * .08, r * .46, r * .4), { fill: col, lw: lw * .8 });                          // thumb folded over the others
  } else if (pose === 'fist' || pose === 'grip') {
    shape(sp([[-r * .82, -r * .76], [r * .34, -r * .98], [r * .98, -r * .52], [r * 1.04, r * .3], [r * .62, r * .9], [-r * .74, r * .8], [-r * 1.02, 0]]), { fill: col, lw });
    for (const k of [-.36, .06, .46]) stroke(quad([r * .42, r * k], [r * .74, r * (k - .05)], [r * 1.0, r * (k + .02)], 6), lw * .6);
    shape(noodle([-r * .24, -r * .5], [r * .42, -r * .5], -r * .1, r * .48, r * .42), { fill: col, lw: lw * .85 });
  } else if (pose === 'relax') {   // a hanging hand: fingers together, slightly curled
    shape(noodle([-r * .1, -r * .52], [r * .78, -r * .78], r * .1, r * .46, r * .38), { fill: col, lw });
    shape(sp([[-r * .84, -r * .62], [r * .2, -r * .74], [r * 1.1, -r * .5], [r * 1.5, -r * .06], [r * 1.36, r * .46], [r * .7, r * .74], [-r * .66, r * .7], [-r, 0]]), { fill: col, lw });
    for (const k of [-.1, .26]) stroke(quad([r * .7, r * k], [r * 1.05, r * k], [r * 1.36, r * (k + .06)], 6), lw * .6);
  } else {
    for (const [k, L] of [[-.6, 1.42], [-.2, 1.62], [.22, 1.54], [.6, 1.26]]) shape(noodle([r * .3, r * k * .85], [r * L, r * k * 1.12], 0, r * .46, r * .4), { fill: col, lw });
    shape(noodle([-r * .2, -r * .5], [r * .42, -r * 1.36], r * .14, r * .5, r * .42), { fill: col, lw }); palm();
  }
  pop();
}
export const sweat = (x, y, s = 1) => shape(sp([[x, y - 17 * s], [x + 9 * s, y + 4 * s], [x, y + 13 * s], [x - 9 * s, y + 4 * s]]), { fill: '#c9f0ff', lw: 4.5 });

// ———————————————— milk tea (thầy's own cup): origin = middle of the cup. The straw leans towards the drinker ————————————————
export const STRAW = [-30, -124];   // its tip in the cup's own space
export const strawTip = (x, y, s, a, mir = 1) => [x + (STRAW[0] * mir * Math.cos(a) - STRAW[1] * Math.sin(a)) * s, y + (STRAW[0] * mir * Math.sin(a) + STRAW[1] * Math.cos(a)) * s];
export function straw(x0, y0, x1, y1, w = 13, tea = 0) {   // tea 0..1: how far the drink has climbed
  const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = -dy / L * w / 2, ny = dx / L * w / 2;
  shape([[x0 + nx, y0 + ny], [x1 + nx, y1 + ny], [x1 - nx, y1 - ny], [x0 - nx, y0 - ny]], { fill: '#ffe27a', lw: 4.5, shade: () => { if (tea > 0) flat([[x0 + nx, y0 + ny], [x0 + dx * tea + nx, y0 + dy * tea + ny], [x0 + dx * tea - nx, y0 + dy * tea - ny], [x0 - nx, y0 - ny]], C.tea); } });
}
export function milktea(x, y, s = 1, { a = 0, level = .8, suck = 0, noStraw = false, mir = 1 } = {}) {
  group(x, y, a, s * mir, s, () => {
    if (!noStraw) straw(-6, -58, STRAW[0], STRAW[1], 13, suck);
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
const T = (P, k = 22) => (P.turn ?? .35) * k, f0 = 7;   // f0: where the face outline sits; it never moves with the turn
// centre of the mouth in head space, for anything that has to reach it (a straw)
export const MOUTH = { linh: P => [T(P) + 4, 62], khoa: P => [T(P) + 4, 66], minh: P => [T(P) + 4, 68], thay: P => [T(P, 20) + 4, 89], extra: P => [T(P) + 4, 64] };
function brows(P, fx, y, gap, len, col, w) {   // br: -1 angry … +1 worried
  const br = P.brow ?? 0, up = P.browUp ?? 0;
  for (const s of [-1, 1]) st([[fx + s * (gap + len), y - up * 14 + br * 9], [fx + s * (gap + len * .4), y - 5 - up * 15 - br * 1], [fx + s * gap, y - up * 14 - br * 10]], col, w);
}
function eyesOf(P, fx, y, gap, rx, ry, skin, o = {}) {
  const jit = P.nerv ? (hash(Math.floor((P.t || 0) * 24) * 1.7) - .5) * .16 * P.nerv : 0, lk = P.look || [0, 0];
  for (const s of [-1, 1]) eye(fx + s * gap, y, rx * (P.eyeS ?? 1), ry * (P.eyeS ?? 1), { lid: P.blink ? 1 : P.lid ?? 0, low: P.low ?? 0, look: [lk[0] + jit, lk[1]], pupil: P.pupil ?? 5.5, skin, happy: P.happy, closed: P.closed, ...o });
}
const mouthOf = (P, x, y, w, o = {}) => { const m = P.mouth || {}; if (P.sipping) { shape(ell(x, y + 3, 10, 9, 16), { fill: C.mouthIn, lw: 5 }); for (const s of [-1, 1]) stroke(quad([x + s * 15, y - 4], [x + s * 19, y + 3], [x + s * 15, y + 10], 6), 3.5); return; } mouth(x, y, w * (P.mouthS ?? 1), { o: m.o || 0, w: m.w ?? 1, sm: m.sm ?? .5, skew: m.skew || 0, ...o }); };

function headLinh(P) {
  const fx = T(P), hs = P.hairSwing ?? 0;
  shape(sp([[-104 - hs * 10, 92], [-128 - hs * 6, 10], [-118, -78], [-58, -136], [22, -140], [92, -108], [124, -26], [118 - hs * 6, 60], [100 - hs * 10, 96], [40, 104], [-50, 106]]), { fill: C.hairL, shade: () => flat(sp([[-140, 40], [-90, 60], [-70, 120], [-140, 120]]), '#1f1930') });
  if (P.back) { st(sp([[-60, -96], [10, -112], [72, -84]], false), C.hairLs, 9); st(sp([[-40, 40], [-44, 80], [-38, 98]], false), C.hairLs, 5); st(sp([[40, 40], [44, 76], [36, 98]], false), C.hairLs, 5); return; }
  shape(sp([[-82 + f0 * .3, -40], [-86 + f0 * .4, 24], [-52 + f0 * .6, 76], [4 + f0 * .8, 94], [58 + f0 * .6, 74], [88 + f0 * .4, 22], [84 + f0 * .3, -40], [4, -108]]), { fill: C.skinL, shade: () => flat(sp([[-100, -60], [-66 + f0, -40], [-74 + f0, 40], [-40 + f0, 100], [-110, 100]]), C.skinLs) });
  flat(ell(fx - 58, 40, 15, 9, 14), C.blush); flat(ell(fx + 62, 40, 14, 9, 14), C.blush);
  eyesOf(P, fx + 3, 0, 32, 30, 34, C.skinL);
  if (!P.happy && !P.closed && !P.blink) for (const s of [-1, 1]) { const ex = fx + 3 + s * 32 + s * 24; st([[ex, -20], [ex + s * 14, -30]], INK, 5); st([[ex + s * 5, -10], [ex + s * 18, -14]], INK, 5); }
  st(quad([fx + 4, 26], [fx + 16, 34], [fx + 5, 38], 6), '#c9835c', 5);
  mouthOf(P, fx + 4, 60, 46);
  // fringe
  shape(sp([[-104, 20], [-116, -60], [-70, -126], [10, -138], [84, -110], [116, -40], [106, 24], [95, 4], [91, -44], [64, -72], [40, -92], [10, -72], [-40, -62], [-82, -48], [-94, -4]]), { fill: C.hairL });
  st(sp([[-66, -88], [-30, -108], [20, -112]], false), C.hairLs, 9);
  brows(P, fx + 3, -47, 13, 32, '#1a1428', 7);
}
function headKhoa(P) {
  const fx = T(P);
  if (!P.back) shape(sp([[-94, 0], [-104, -70], [-60, -130], [20, -140], [96, -120], [106, -60], [96, 0]]), { fill: '#1f1719', stroke: false });
  if (!P.back) for (const s of [-1, 1]) shape(ell(s * 88 - fx * .2, 10, 16, 23, 16), { fill: C.skinK, lw: 5.5, shade: () => flat(ell(s * 88 - fx * .2, 13, 7, 12, 10), C.skinKs) });
  shape(sp([[-86, -44], [-88, 24], [-54 + f0 * .4, 80], [2 + f0 * .7, 100], [58 + f0 * .5, 80], [88, 24], [86, -44], [0, -104]]), { fill: C.skinK, shade: () => flat(sp([[-100, -60], [-66 + f0, -40], [-72 + f0, 40], [-36 + f0, 106], [-110, 106]]), C.skinKs) });
  if (P.back) { shape(sp([[-96, 36], [-108, -50], [-74, -124], [0, -146], [78, -124], [108, -50], [96, 36], [50, 62], [-50, 62]]), { fill: C.hairK }); st(sp([[-60, -92], [0, -118], [60, -92]], false), C.hairKs, 8); return; }
  eyesOf(P, fx + 3, 0, 31, 29, 32, C.skinK);
  st(quad([fx + 2, 24], [fx + 18, 38], [fx + 2, 42], 8), '#a3683f', 5.5);
  mouthOf(P, fx + 4, 64, 52);
  if (P.flat) { shape(sp([[-96, 6], [-108, -56], [-84, -116], [-20, -138], [56, -132], [104, -84], [98, 4], [90, -36], [70, -66], [30, -88], [-10, -72], [-56, -56], [-84, -50], [-90, -20]]), { fill: C.hairK }); brows(P, fx + 3, -46, 12, 38, C.hairK, 10); return; }
  shape(sp([[-96, 6], [-110, -56], [-96, -112], [-52, -148], [-6, -158], [30, -178], [86, -178], [122, -150], [112, -118], [116, -62], [98, 4], [90, -36], [76, -66], [38, -96], [-6, -72], [-56, -56], [-84, -50], [-90, -20]]), { fill: C.hairK });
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
  shape(sp([[-86, -44], [-88, 24], [-56 + f0 * .4, 78], [2 + f0 * .7, 94], [58 + f0 * .5, 78], [88, 24], [86, -44], [0, -100]]), { fill: C.skinK, shade: () => flat(sp([[-100, -60], [-68 + f0, -40], [-72 + f0, 40], [-36 + f0, 106], [-110, 106]]), C.skinKs) });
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
  shape(sp([[-70, -100], [0, -122], [70, -100], [80, -20], [76, 56], [46 + f0 * .5, 110], [2 + f0 * .7, 122], [-44 + f0 * .4, 108], [-76, 54], [-80, -20]]), {
    fill: C.skinT, shade: () => {
      flat(sp([[-110, -60], [-62 + f0, -40], [-66 + f0, 50], [-26 + f0, 126], [-110, 126]]), C.skinTs);
      flat(sp([[-46 + f0, 80], [4 + f0, 72], [56 + f0, 80], [50 + f0, 130], [-30 + f0, 130]]), '#dfaa82');
      for (const s of [-1, 1]) flat(sp([[s * 90, -60], [s * 66, -52], [s * 65, -14], [s * 69, 14], [s * 90, 18]]), C.hairTg);
    },
  });
  // a combed-over parting, three loyal strands
  shape(sp([[-84, -20], [-90, -84], [-52, -134], [16, -146], [74, -122], [92, -70], [84, -18], [72, -56], [44, -86], [-14, -92], [-58, -74], [-72, -50]]), { fill: C.hairT });
  for (const [a, b, c] of [[-60, -92, 0], [-46, -108, 1], [-26, -120, 2]]) st(sp([[a, b], [a + 40, b - 14 + c * 4], [a + 92, b - 2 + c * 2], [a + 122, b + 22]], false), '#6a6778', 5);
  st(sp([[-50, -130], [-58, -152], [-42, -166]], false), INK, 5);
  // glasses, heavy lids
  eyesOf(P, fx + 2, 0, 36, 24, 26, C.skinT, { lidCol: '#d99f74' });
  for (const s of [-1, 1]) shape(rr(fx + 2 + s * 36 - 34, -30, 68, 60, 13), { fill: null, line: INK, lw: 8 });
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
  shape(sp([[-84, -44], [-86, 24], [-52, 78], [2 + f0 * .5, 94], [56, 78], [86, 24], [84, -44], [0, -100]]), { fill: skin });
  eyesOf(P, fx + 3, 2, 31, 25, 28, skin);
  if (hash(k * 2.2) > .7) for (const s of [-1, 1]) st([...ell(fx + 3 + s * 32, 2, 33, 32, 28), [fx + 36 + s * 32, 2]], INK, 5);
  mouthOf(P, fx + 4, 62, 48);
  if (kind === 2) shape(sp([[-96, 0], [-104, -80], [-40, -146], [40, -146], [104, -80], [96, 0], [84, -50], [20, -70], [-84, -50]]), { fill: hair });
  else if (kind === 3) shape(sp([[-94, -10], [-100, -70], [-60, -130], [-10, -120], [30, -150], [70, -118], [104, -70], [94, -10], [70, -60], [30, -46], [-10, -70], [-50, -44]]), { fill: hair });
  else shape(sp([[-100, 10], [-104, -70], [-50, -124], [50, -124], [104, -70], [100, 10], [82, -46], [0, -80], [-82, -46]]), { fill: hair });
  brows(P, fx + 3, -44, 14, 32, hair, 7);
}
const HEAD = { linh: headLinh, khoa: headKhoa, minh: headMinh, thay: headThay, extra: headExtra };
const SKIN = { linh: [C.skinL, C.skinLs], khoa: [C.skinK, C.skinKs], minh: [C.skinK, C.skinKs], thay: [C.skinT, C.skinTs], extra: [C.skinK, C.skinKs] };

// ———————————————— bodies ————————————————
// P: { who, x, y, s, face, sq, lean, headTilt, turn, look, lid, brow, browUp, mouth, blink, happy, legL, legR, sit, back,
//      armR:{h:[dx,dy], bend, pose, ang, hold(x,y,ang)}, armL, under(P) / over(P) / hat(P) costume hooks, sweat }
const DIM = {
  linh: { leg: 128, tor: 150, sh: 58, hip: 46, head: .98, neck: 92, a1: 76, a2: 74 }, khoa: { leg: 150, tor: 162, sh: 66, hip: 48, head: .98, neck: 98, a1: 82, a2: 80 },
  minh: { leg: 142, tor: 156, sh: 64, hip: 50, head: .98, neck: 94, a1: 80, a2: 78 }, thay: { leg: 214, tor: 212, sh: 70, hip: 50, head: 1.04, neck: 122, a1: 112, a2: 110 }, extra: { leg: 138, tor: 154, sh: 62, hip: 48, head: .96, neck: 94, a1: 78, a2: 76 },
};
export const DIMS = DIM;
export const topOf = who => { const D = DIM[who]; return D.leg + D.tor; };
export const headY = who => { const D = DIM[who]; return D.leg + D.tor + D.neck * D.head; };   // height of the face centre above the feet
// Two bones and an elbow. The elbow would like to hang below the shoulder, a little outwards; it goes as near to that as the bones allow,
// so a folded arm is foreshortened (it points at the camera) and an arm out of reach stops at full stretch instead of growing.
export function solveArm(S, H, l1, l2, side, want) {
  const dx = H[0] - S[0], dy = H[1] - S[1], d = Math.hypot(dx, dy) || 1, max = (l1 + l2) * .985; if (d > max) H = [S[0] + dx / d * max, S[1] + dy / d * max];
  const W = want ? [S[0] + want[0], S[1] + want[1]] : [S[0] + side * l1 * (.3 - .35 * clamp(side * dx / (l1 * .8), -1, 1)), S[1] + l1 * .93];   // the elbow keeps to the side away from the hand, so it never has to swap sides
  let E = W.slice(); const hold = (C, r, lo) => { const a = E[0] - C[0], b = E[1] - C[1], m = Math.hypot(a, b) || 1, q = m > r ? r / m : m < lo ? lo / m : 1; E = [C[0] + a * q, C[1] + b * q]; };
  for (let i = 0; i < 24; i++) { hold(H, l2, l2 * .36); hold(S, l1, l1 * .5); }
  const e2 = Math.hypot(H[0] - E[0], H[1] - E[1]); if (e2 > l2 * 1.02) H = [E[0] + (H[0] - E[0]) / e2 * l2, E[1] + (H[1] - E[1]) / e2 * l2];
  return { E, H };
}
export function person(P) {
  const who = P.who, D = DIM[who], [skin, skinS] = SKIN[who], isT = who === 'thay', f = P.face ?? 1;
  const amp0 = S.amp; S.amp = amp0 * .5;
  push(); translate(P.x, P.y + (P.bob || 0)); if (P.rot) rotate(P.rot); scale((P.s ?? 1) * f, (P.s ?? 1) * (P.sq ?? 1));
  const hipY = -D.leg, shY = -(D.leg + D.tor);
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
    shape(noodle(hip, ank, sx * -4 - lg[0] * .12, isT ? 46 : 48, isT ? 38 : 40), { fill: P.pants ?? (isT ? C.trouT : C.pants), shade: () => { if (sx < 0) flat(rect(-400, -500, 800, 600), P.pantsS ?? (isT ? C.trouTs : C.pantsS)); } });
    if (isT && !P.boots) slipper(ank[0], ank[1], f);
    else shape(sp([[ank[0] - 24, ank[1] + 20], [ank[0] - 24, ank[1] - 2], [ank[0] + 8, ank[1] - 6], [ank[0] + 42, ank[1] + 8], [ank[0] + 42, ank[1] + 21]]), { fill: P.boots ?? C.shoe, shade: () => flat(rect(ank[0] - 50, ank[1] + 13, 120, 20), P.boots ? INK : C.shoeS) });
  }
  push(); translate(0, hipY); rotate(P.lean ?? 0); translate(0, -hipY);
  const shB = [-D.sh * .92, shY + 34], shF = [D.sh * .92, shY + 34];
  const rest = isT ? 154 : 140, armB = P.armL || { h: [-14, rest], pose: 'relax' }, armF = P.armR || { h: [14, rest], pose: 'relax' }, slv = P.sleeveLong;
  // the mouth, seen from the body: the cup is placed from here so that the straw always ends between the lips
  const headAt = [5 + (P.headX || 0), shY - D.neck * D.head + (P.headDy || 0)], hr = P.headTilt ?? 0, hsc = D.head * (P.headS ?? 1), mo = MOUTH[who] ? MOUTH[who](P) : [4, 64];
  const mouthAt = [headAt[0] + (mo[0] * Math.cos(hr) - mo[1] * Math.sin(hr)) * hsc, headAt[1] + (mo[0] * Math.sin(hr) + mo[1] * Math.cos(hr)) * hsc];
  const arm = (sh, a, side) => {
    const L = isT ? 1.25 : 1, w = 32; let hp = [sh[0] + a.h[0] * L, sh[1] + a.h[1] * L], cup = null;
    if (a.cup) {   // k 0: held in front of the chest … 1: at the lips
      const c = a.cup, k = c.k ?? 0, s = c.s ?? .92, ca = lerp(.07, .02, k) * side, off = strawTip(0, 0, s, ca, side), low = [sh[0] + side * 62 + (c.dx || 0), sh[1] + 62 + (c.dy || 0)], sip = [mouthAt[0] - off[0], mouthAt[1] - off[1]], at = [lerp(low[0], sip[0], k), lerp(low[1], sip[1], k)];
      cup = { at, s, ca, c, k }; hp = [at[0] + side * 12, at[1] + 20];
    }
    const { E, H } = solveArm(sh, hp, D.a1, D.a2, side, a.e ?? (cup ? [side * 22, 103] : null)); if (globalThis.ARMS) globalThis.ARMS.push([who + (P.seed ?? ''), side, E[0] - sh[0], E[1] - sh[1], H[0] - sh[0], H[1] - sh[1]]);
    const ang = a.ang ?? Math.atan2(H[1] - E[1], H[0] - E[0]), tx_ = Math.sin(ang), ty_ = -Math.cos(ang), flip = a.flip ?? (-side * tx_ - ty_ * .6 >= 0 ? 1 : -1), r = isT ? 25 : 22;
    if (cup) milktea(cup.at[0], cup.at[1], cup.s, { a: cup.ca, level: cup.c.level ?? .8, suck: cup.c.suck ?? 0, mir: side });
    if (a.under) a.under(H[0], H[1], ang);
    // one silhouette for the whole arm: ink both bones, then paint both, so that no line crosses the elbow; only a sharply folded arm keeps its crease
    const c = slv ?? skin, A = [noodle(sh, E, 0, w, w - 1), noodle(E, H, 0, w - 1, w * .78)], fold = ((E[0] - sh[0]) * (H[0] - E[0]) + (E[1] - sh[1]) * (H[1] - E[1])) / (Math.hypot(E[0] - sh[0], E[1] - sh[1]) * Math.hypot(H[0] - E[0], H[1] - E[1]) || 1) < -.25;
    if (fold) { shape(A[0], { fill: c }); shape(A[1], { fill: c }); fillOnly(ell(E[0], E[1], w * .5 - 4, w * .5 - 4, 16), c, { boil: 0 }); }
    else { for (const q of A) shape(q, { fill: c, lw: S.lw * 1.7, boil: .4 }); for (const q of A) fillOnly(q, c, { boil: .4 }); }
    if (!slv && !P.noSleeve) { sleeve(sh, E); if (fold) { shape(A[1], { fill: c }); fillOnly(ell(E[0], E[1], w * .5 - 4, w * .5 - 4, 16), c, { boil: 0 }); } }
    if (a.behind) a.behind(H[0], H[1], ang);
    hand(H[0], H[1], ang, r, skin, a.pose ?? 'open', 5.5, flip);
    if (a.hold) a.hold(H[0], H[1], ang);
  };
  // short sleeve: orange with a green cuff for the students, cream for thầy; it covers a bit more than half of the upper arm
  const sleeve = (sh, E) => {
    const dx = E[0] - sh[0], dy = E[1] - sh[1], l = Math.hypot(dx, dy) || 1, n = Math.min(l * .72, D.a1 * .6), m = [sh[0] + dx / l * n, sh[1] + dy / l * n], m2 = [sh[0] + dx / l * n * .72, sh[1] + dy / l * n * .72], base = P.sleeve ?? (isT ? C.shirtT : C.orange), cf = P.sleeve ? P.cuff ?? '#fff' : isT ? C.shirtTs : C.green;
    const ux = dx / l, uy = dy / l, b0 = 27, b1 = 25; shape([...arc(sh[0], sh[1], b0, b0, Math.atan2(uy, ux) + Math.PI / 2, Math.atan2(uy, ux) + Math.PI * 1.5, 12), [m[0] + uy * b1, m[1] - ux * b1], [m[0] - uy * b1, m[1] + ux * b1]], { fill: base, shade: () => flat([[m2[0] + uy * 60, m2[1] - ux * 60], [m2[0] - uy * 60, m2[1] + ux * 60], [m[0] - uy * 60 + ux * 30, m[1] + ux * 60 + uy * 30], [m[0] + uy * 60 + ux * 30, m[1] - ux * 60 + uy * 30]], cf) });
  };
  if (P.only === 'arms') { arm(shB, armB, -1); arm(shF, armF, 1); pop(); pop(); S.amp = amp0; return; }
  if (P.noArms) { /* drawn later, over the desk */ } else if (!P.back) arm(shB, armB, -1); else { arm(shB, armB, -1); arm(shF, armF, 1); }
  // torso
  const w = D.sh + 14, hw = D.hip + 12, tor = sp([[-30, shY - 6], [-w * .86, shY + 16], [-w * .92, shY + D.tor * .55], [-hw, hipY + 20], [0, hipY + 28], [hw, hipY + 20], [w * .92, shY + D.tor * .55], [w * .86, shY + 16], [30, shY - 6]]);
  if (P.under) P.under(P, D);
  if (isT) {
    shape(tor, {
      fill: P.tunic ?? C.vestT, shade: () => {
        flat(sp([[-w - 20, shY - 20], [-w * .5, shY], [-w * .5, hipY + 50], [-w - 20, hipY + 50]]), P.tunicS ?? C.vestTs);
        if (!P.back && !P.tunic) { flat([[-36, shY - 20], [40, shY - 20], [6, shY + 108]], C.shirtT); }
      },
    });
    if (!P.back && !P.tunic) {
      stroke([[-36, shY - 2], [6, shY + 108], [6, hipY + 26]], 5); stroke([[40, shY - 2], [6, shY + 108]], 5);
      shape([[-8, shY + 8], [16, shY + 8], [20, shY + 78], [5, shY + 98], [-9, shY + 78]], { fill: C.tie, lw: 5 }); shape(rr(-9, shY - 2, 27, 20, 5), { fill: C.tie, lw: 5 });
      for (const k of [132, 164, 196]) dot(16, shY + k, 4.5, '#e9c9a0');
      shape(rr(-w * .72, shY + 72, 34, 8, 3), { fill: C.vestTs, lw: 4 }); shape(rr(-w * .72 + 8, shY + 48, 9, 28, 4), { fill: '#fff', lw: 4 });   // chalk in the pocket
    }
  } else {
    shape(tor, {
      fill: P.tunic ?? C.polo, shade: () => {
        flat(sp([[-w - 20, shY - 20], [-w * .56, shY], [-w * .6, hipY + 40], [-w - 20, hipY + 50]]), P.tunicS ?? C.poloS);
      },
    });
    if (!P.tunic) {
      if (!P.back) { shape(rr(-9, shY + 14, 26, 70, 4), { fill: C.blue, lw: 4.5 }); dot(4, shY + 36, 3.5, '#fff'); dot(4, shY + 60, 3.5, '#fff'); }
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
  const sipping = P.strawOnly || [P.armR, P.armL].some(a => a && a.cup && (a.cup.k ?? 0) > .93); HEAD[who](sipping ? { ...P, sipping } : P); if (P.hat) P.hat(P);
  if (P.sweat != null) { const u = P.sweat % 1; sweat(-104, -40 + u * 46, 1.1); sweat(110, -60 + ((u + .5) % 1) * 46, .9); }
  pop();
  if (P.strawOnly) straw(mouthAt[0] + 34, mouthAt[1] + 66, mouthAt[0], mouthAt[1]);
  if (P.mid) P.mid(P, D);
  if (!P.back && !P.noArms) arm(shF, armF, 1);
  if (P.over) P.over(P, D);
  pop(); pop(); S.amp = amp0;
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
