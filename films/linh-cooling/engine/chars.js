// chars.js — the cast of "Linh đi thực tập", redrawn for this film: Linh, Khoa, Minh, Thầy, class extras, Judge Snail
// Local coordinates: origin at the feet, y down. `turn` says where the head looks, `body` where chest, knees and feet point. See RIG.md.
import { clamp, lerp, hash, ss, TAU } from '/core/lib.js';
import { INK, g, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, arc, spline, rr, rect, noodle, quad, dot, text, S, st, flat, sp, group } from './toon.js';
import { shirtOf } from './uniform.js';

export const C = {
  skinL: '#ffd2ac', skinLs: '#eeae84', skinK: '#e9b183', skinKs: '#c98a5c', skinT: '#efc096', skinTs: '#cf9468',
  hairL: '#2b2440', hairLs: '#4d4470', hairLd: '#1f1930', hairK: '#33272a', hairKs: '#59474a', hairM: '#4a3226', hairT: '#3d3a46', hairTg: '#9a97a3',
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
export function mouth(cx, cy, mw, { o = 0, w = 1, sm = 0, skew = 0, lw = 5.5, teeth = true, gap = 0, gold = null } = {}) {
  const hw = mw * w / 2, k = mw * .2; push(); translate(cx, cy); if (skew) rotate(-skew * .16);
  if (o < .1) { stroke(quad([-hw, -sm * k * .6], [0, sm * k * 1.1], [hw, -sm * k * .6], 14), lw); pop(); return; }
  const h = mw * (.16 + .55 * o), c = -sm * k * .55, up = -h * .16 + Math.max(0, -sm) * k * -.5;   // a soft bean: flat-ish upper lip, round lower lip
  shape(spline([[-hw, c], [-hw * .55, up - h * .05], [0, up + Math.max(0, sm) * k * .25], [hw * .55, up - h * .05], [hw, c], [hw * .82, h * .46], [hw * .38, h * .84], [0, h * .92], [-hw * .38, h * .84], [-hw * .82, h * .46]], true, 7), {
    fill: C.mouthIn, lw, shade: () => { flat(ell(0, h * .86, hw * .62, h * .34, 20), C.tongue); if (teeth && o > .34) { if (!gap) flat(rect(-hw * 1.3, -h, hw * 2.6, h * 1.14), C.white); else { const l = hw * .04, r = l + hw * gap; flat(rect(-hw * 1.3, -h, hw * 1.3 + l, h * 1.14), C.white, { boil: 0 }); flat(rect(r, -h, hw * 1.3 - r, h * 1.14), C.white, { boil: 0 }); }
      if (gold != null) { const x = hw * gold, w_ = hw * .3; flat(rect(x, -h, w_, h * 1.14), '#ffc93f', { boil: 0 }); for (const e of [x, x + w_]) st([[e, -h], [e, h * .14]], '#c9923a', 3); } } },   // one tooth of the row is gold
  });
  pop();
}
// Hands, rig 3. x runs from the wrist (−.95 r) to the finger tips, the thumb is on the −y side; `flip` mirrors it. A hand is some solids, inked together and then painted together, so no line crosses it where the parts meet;
// then the lines between the fingers, and a thumb that lies over them. pose: open | relax | fist | grip | point
const PALM = [[-.98, -.42], [-.4, -.68], [.28, -.78], [.6, -.52], [.66, .08], [.54, .64], [-.06, .74], [-.56, .62], [-.98, .42]];
export const HANDS = {
  open: { solid: r => [PALM_(PALM, r), noodle([.2 * r, -.5 * r], [1.4 * r, -.98 * r], -.05 * r, .48 * r, .42 * r), noodle([.24 * r, -.18 * r], [1.74 * r, -.4 * r], 0, .5 * r, .44 * r), noodle([.24 * r, .18 * r], [1.7 * r, .2 * r], 0, .48 * r, .42 * r), noodle([.2 * r, .48 * r], [1.36 * r, .76 * r], .04 * r, .44 * r, .37 * r), noodle([-.46 * r, -.28 * r], [.2 * r, -1.36 * r], .14 * r, .56 * r, .44 * r)], lines: [[[.1, .28], [-.1, .02], [-.06, -.36]]], thumb: null },
  relax: { solid: r => [PALM_([[-.98, -.4], [-.3, -.6], [.5, -.68], [1.2, -.6], [1.66, -.24], [1.66, .22], [1.22, .58], [.34, .68], [-.44, .6], [-.98, .4]], r), noodle([-.42 * r, -.34 * r], [.8 * r, -.86 * r], -.1 * r, .54 * r, .42 * r)], lines: [[[.92, -.26], [1.3, -.28], [1.62, -.2]], [[.96, .04], [1.34, .04], [1.68, .06]], [[.88, .32], [1.2, .34], [1.52, .34]], [[.12, -.38], [.5, -.46], [.86, -.62]]], thumb: null },
  fist: { solid: r => [PALM_([[-.98, -.42], [-.44, -.74], [.24, -.9], [.84, -.82], [1.12, -.42], [1.14, .2], [.96, .7], [.4, .88], [-.34, .76], [-.98, .42]], r)], lines: [[[.62, -.42], [.9, -.44], [1.1, -.4]], [[.66, -.02], [.94, -.03], [1.14, 0]], [[.6, .38], [.86, .38], [1.06, .42]]], thumb: [[-.3, -.44], [.6, -.06], .1, .54, .46] },
  grip: { solid: r => [PALM_([[-.98, -.42], [-.44, -.72], [.24, -.86], [.8, -.78], [1.1, -.4], [1.12, .2], [.94, .7], [.38, .88], [-.34, .76], [-.98, .42]], r), noodle([-.4 * r, -.4 * r], [.52 * r, -1.02 * r], -.06 * r, .54 * r, .44 * r)], lines: [[[.3, -.4], [.74, -.44], [1.08, -.4]], [[.26, 0], [.74, -.02], [1.12, 0]], [[.26, .4], [.7, .4], [1.04, .42]]], thumb: null },
  point: { solid: r => [PALM_([[-.98, -.42], [-.44, -.72], [.2, -.82], [.66, -.62], [.92, -.16], [.92, .34], [.62, .78], [0, .84], [-.44, .72], [-.98, .42]], r), noodle([0, -.54 * r], [1.98 * r, -.62 * r], -.03 * r, .5 * r, .4 * r)], lines: [[[.5, -.24], [.72, -.26], [.94, -.24]], [[.48, .12], [.72, .1], [.94, .14]], [[.4, .46], [.62, .46], [.82, .5]]], thumb: [[-.34, -.34], [.44, .08], .08, .5, .42] },
  // a flat hand seen edge on, its straight side on +y: two of them pressed together are prayer() below
  pray: { solid: r => [PALM_([[-.98, -.4], [-.5, -.6], [.2, -.66], [.9, -.56], [1.5, -.36], [1.94, -.06], [1.98, .2], [1.72, .3], [1, .31], [.2, .31], [-.5, .31], [-.98, .3]], r)], lines: [[[.42, -.2], [.98, -.18], [1.5, -.02]]], thumb: null },
};
function PALM_(p, r) { return sp(p.map(([x, y]) => [x * r, y * r])); }
// `arm` = { ink(), paint() }: the fore-arm that ends in this wrist; both become one silhouette
export function hand(x, y, ang, r = 20, col = C.skinL, pose = 'open', lw = 5.5, flip = 1, arm = null) {
  const Hn = HANDS[pose] || HANDS.open, k = Math.min(1, .55 + r / 60), at = f => { push(); translate(x, y); rotate(ang); scale(1, flip); f(); pop(); }; let Q; if (arm) arm.ink();
  at(() => { Q = Hn.solid(r); for (const q of Q) shape(q, { fill: col, lw: lw * 1.7 * k, boil: .4 }); }); if (arm) arm.paint();
  at(() => {
    for (const q of Q) fillOnly(q, col, { boil: .4 }); const li = lw * .74 * k; for (const [p0, p1, p2] of Hn.lines) stroke(quad([p0[0] * r, p0[1] * r], [p1[0] * r, p1[1] * r], [p2[0] * r, p2[1] * r], 7), li, { boil: .3 });
    if (Hn.thumb) { const [p0, p1, b, w0, w1] = Hn.thumb, q = noodle([p0[0] * r, p0[1] * r], [p1[0] * r, p1[1] * r], b * r, w0 * r, w1 * r); fillOnly(q, col, { boil: .3 }); stroke(q.slice(5, 34), li, { boil: .3 }); }
  });
}
// a big arm for close-ups: from somewhere outside the picture to a hand at x, y, in one piece. w0, w1: how thick at the start and at the wrist (in r)
export function bigArm(from, x, y, ang, r, col, pose, lw = 11, flip = 1, w0 = 1.75, w1 = .98, bend = 0) {
  const wr = [x - Math.cos(ang) * r * .82, y - Math.sin(ang) * r * .82], q = noodle(from, wr, bend, r * w0, r * w1);
  hand(x, y, ang, r, col, pose, lw, flip, { ink: () => shape(q, { fill: col, lw: lw * 1.7, boil: .4 }), paint: () => fillOnly(q, col, { boil: .4 }) });
}
// the same arm in a long sleeve that ends at `k` of the way to the wrist
export function sleevedArm(from, x, y, ang, r, col, pose, slv, { lw = 11, flip = 1, w0 = 2.3, w1 = .98, k = .62, slvS, cuff, stripe } = {}) {
  bigArm(from, x, y, ang, r, col, pose, lw, flip, w0 * .8, w1); const wr = [x - Math.cos(ang) * r * .82, y - Math.sin(ang) * r * .82], e = [lerp(from[0], wr[0], k), lerp(from[1], wr[1], k)], d = Math.atan2(e[1] - from[1], e[0] - from[0]), we = lerp(w0, w1, k) * r * 1.24;
  const a = Math.cos(d), b = Math.sin(d), p = (P, s, w) => [P[0] + a * s - b * w, P[1] + b * s + a * w], w9 = w0 * r * 1.1; shape([p(from, 0, -w9 / 2), p(e, 0, -we / 2), p(e, 0, we / 2), p(from, 0, w9 / 2)], { fill: slv, lw, boil: .4, shade: () => { if (slvS) flat([p(from, 0, w9 * .16), p(e, 0, we * .16), p(e, 0, we), p(from, 0, w9)], slvS); } });
  if (cuff) shape([p(e, -r * (stripe ? .5 : .26), -we * .53), p(e, 0, -we * .53), p(e, 0, we * .53), p(e, -r * (stripe ? .5 : .26), we * .53)], { fill: cuff, lw, boil: .4, shade: () => stripe && flat([p(e, -r * .36, -we), p(e, -r * .17, -we), p(e, -r * .17, we), p(e, -r * .36, we)], stripe) });
}
// a hand round a big telephone (or a card, a tablet): called twice. The first time the palm and the fore-arm, before the thing is drawn; the second time what lies over its edges: four finger ends on one side, the thumb on the other.
// In the space of the thing: w, h half its size; side −1: the thumb on the left (a left hand seen from the palm); y where the fingers are; from: where the arm comes from
export function holdBig(part, w, h, col, { side = -1, y = h * .3, k = 1, from = [side * -90, h + 1100], lw = 11, sleeve, sleeveK = .5, thumbTo } = {}) {
  const s = side, F_ = 118 * k; if (part === 'back') { const palm = sp([[s * (w + 74 * k), y + 60 * k], [s * (w + 40 * k), y + 250 * k], [s * w * .55, h + 120 * k], [-s * w * .35, h + 130 * k], [-s * (w + 20 * k), y + 330 * k], [-s * (w + 56 * k), y + 40 * k], [-s * w * .6, y - 60 * k], [s * w * .6, y - 40 * k]]), arm = noodle(from, [s * w * .1, h + 10 * k], 0, 400 * k, 330 * k);
    for (const q of [arm, palm]) shape(q, { fill: col, lw: lw * 1.7, boil: .3 }); for (const q of [arm, palm]) fillOnly(q, col, { boil: .3 });
    if (sleeve) { const e = [lerp(from[0], s * w * .1, sleeveK), lerp(from[1], h, sleeveK)], d = Math.atan2(h - from[1], s * w * .1 - from[0]), a = Math.cos(d), b = Math.sin(d), P = (q, u, v) => [q[0] + a * u - b * v, q[1] + b * u + a * v]; shape([P(from, 0, -240 * k), P(e, 0, -215 * k), P(e, 0, 215 * k), P(from, 0, 240 * k)], { fill: sleeve, lw, boil: .3 }); }
    return; }
  for (let i = 3; i >= 0; i--) { const yy = y + (i - .4) * F_ * .84, q = noodle([-s * (w + 58 * k), yy + 26 * k], [-s * (w - (i === 3 ? 26 : 40) * k), yy], 8 * k * s, F_ * .92, (i === 3 ? .72 : .84) * F_); fillOnly(q, col, { boil: .3 }); stroke(q.slice(3, 36), lw, { boil: .3 }); }
  const q = noodle([s * (w + 40 * k), y + 200 * k], thumbTo ?? [s * (w - 34 * k), y - 96 * k], s * -22 * k, 150 * k, 104 * k); fillOnly(q, col, { boil: .3 }); stroke(q.slice(4, 35), lw, { boil: .3 });
}
// palms pressed together in front of the chest, elbows out: ...prayer(who, { y, hold }). `hold(x, y)` draws what is between the palms (joss sticks), x, y at the finger tips; the hands close over it
export const prayer = (who, { y = 62, x = 0, dy = 0, hold } = {}) => { const D = DIMS[who], L = who === 'thay' ? 1.25 : 1, r = who === 'thay' ? 28 : 25, o = r * .3, a = (sx, more) => ({ h: [(x + sx * o - sx * D.sh * 1.02) / L, (y + dy) / L], e: [sx * 20, 92 + dy * .4], pose: 'pray', ang: -Math.PI / 2, flip: -sx, front: true, exact: 1, ...more }); return { armL: a(-1, hold ? { behind: (hx, hy) => hold(hx + o, hy - r * 1.9) } : {}), armR: a(1, {}) }; };
// somebody facing us who shows a sheet, a board, a poster: both hands on its edges, elbows out, the fore-arms behind it and the fingers over it. Spread it into the person: ...holdSheet(who, { y, w, h }, draw)
// y: middle of the sheet below the shoulders; draw() works in the sheet's own space, origin in its middle
export function holdSheet(who, { y = 60, w = 150, h = 180, at = .1, up = 1, r = 25, tilt = 0 } = {}, draw) {
  const D = DIM[who], L = who === 'thay' ? 1.25 : 1, hx = w / 2 + 3, hy = y + h * at, S0 = D.sh * 1.02, rest = D.a1 + D.a2 - 12, arm = s => ({ h: [lerp(s * 12, (s * hx - s * S0) / L, up), lerp(rest, hy / L, up)], pose: 'grip', exact: 1, ang: s < 0 ? .12 : Math.PI - .12, back: false });
  return { armL: arm(-1), armR: arm(1), noGest: true, over: P => { const sy = -(D.leg + D.tor) + 34, dy = (1 - up) * 160; push(); translate(0, sy + y + dy); rotate(tilt); draw(); pop(); if (up > .85) for (const s of [-1, 1]) hand(s * hx, sy + hy + dy, s < 0 ? .12 : Math.PI - .12, who === 'thay' ? 28 : r, (P.skinCol ?? SKIN[who])[0], 'grip', 5.5, s < 0 ? 1 : -1); } };
}
// a finger that presses or points: its tip lands on tx, ty, the arm comes from `from`. nail: a painted finger nail
export function fingerAt(from, tx, ty, r, col, { lw = 11, flip, nail, w0 = 1.75, w1 = .98, bend = 0, a = 0 } = {}) {
  const ang = Math.atan2(ty - from[1], tx - from[0]) + a, f = flip ?? (tx < from[0] ? -1 : 1), c = Math.cos(ang), s = Math.sin(ang), lx = 2.16 * r, ly = -.62 * r * f, x = tx - c * lx + s * ly, y = ty - s * lx - c * ly;
  bigArm(from, x, y, ang, r, col, 'point', lw, f, w0, w1, bend);
  if (nail) { push(); translate(tx, ty); rotate(ang); shape(sp([[-.02 * r, 0], [-.12 * r, -.17 * r], [-.46 * r, -.18 * r], [-.52 * r, 0], [-.46 * r, .18 * r], [-.12 * r, .17 * r]]), { fill: nail, lw: lw * .6, boil: .3 }); pop(); }
}
// somebody flat on the floor who looks at us, chin on both hands: x, y the middle of the face. All in one: shirt, sleeves, fore-arms, hands, then the head
export function prone(P, x, y, s = 1, { shirt = shirtOf(P).shirt, shirtS = shirtOf(P).shirtS, sleeve = shirtOf(P).sleeve, cuff = shirtOf(P).cuff, collar = shirtOf(P).collar, a = 0 } = {}) {
  const [skin, skinS] = P.skinCol ?? SKIN[P.who], amp0 = S.amp; S.amp = amp0 * .5; push(); translate(x, y); scale(s);
  shape(sp([[-96, 214], [-104, 150], [-70, 92], [0, 74], [70, 92], [104, 150], [96, 214], [0, 226]]), { fill: shirt, shade: () => flat(sp([[-130, 230], [-120, 70], [-52, 80], [-58, 230]]), shirtS) });
  { const U = shirtOf(P); fillOnly(ell(0, 226, 176, 20, 30), 'rgba(10,6,30,.45)', { boil: 0 }); shape(sp([[-96, 214], [-104, 150], [-70, 92], [0, 74], [70, 92], [104, 150], [96, 214], [0, 226]]), { fill: shirt, shade: () => { flat(sp([[-130, 230], [-120, 70], [-52, 80], [-58, 230]]), shirtS); st(sp([[-90, 196], [0, 210], [90, 196]], false), shirtS, 6); } }); for (const k of [-1, 1]) shape([[k * 6, 118], [k * 60, 92], [k * 74, 124], [k * 26, 152]], { fill: collar, lw: 5, shade: () => U.stripe && flat([[k * 20, 146], [k * 72, 116], [k * 74, 126], [k * 26, 154]], U.stripe) }); shape(rr(-9, 124, 18, 74, 4), { fill: U.stripe ? shirt : C.blue, lw: 4.5 }); dot(0, 146, 3.6, U.stripe || '#fff'); dot(0, 172, 3.6, U.stripe || '#fff'); }
  for (const k of [-1, 1]) {
    const sh = [k * 82, 122], E = [k * 132, 214], H = [k * 40, 112], ang = Math.atan2(H[1] - E[1], H[0] - E[0]) + k * .12, r = 25, W0 = [H[0] - Math.cos(ang) * r * .82, H[1] - Math.sin(ang) * r * .82], up = noodle(sh, E, k * -6, 52, 40), fore = noodle(E, W0, 0, 34, 23);
    shape(up, { fill: sleeve, shade: () => { const m = [lerp(sh[0], E[0], .74), lerp(sh[1], E[1], .74)], d = [E[0] - sh[0], E[1] - sh[1]], l = Math.hypot(...d), u = [d[0] / l, d[1] / l]; flat([[m[0] - u[1] * 50, m[1] + u[0] * 50], [m[0] + u[1] * 50, m[1] - u[0] * 50], [m[0] + u[1] * 50 + u[0] * 11, m[1] - u[0] * 50 + u[1] * 11], [m[0] - u[1] * 50 + u[0] * 11, m[1] + u[0] * 50 + u[1] * 11]], shirtOf(P).stripe || cuff); flat([[m[0] - u[1] * 50 + u[0] * 11, m[1] + u[0] * 50 + u[1] * 11], [m[0] + u[1] * 50 + u[0] * 11, m[1] - u[0] * 50 + u[1] * 11], [m[0] + u[1] * 50 + u[0] * 90, m[1] - u[0] * 50 + u[1] * 90], [m[0] - u[1] * 50 + u[0] * 90, m[1] + u[0] * 50 + u[1] * 90]], skin); } });
    hand(H[0], H[1], ang, r, skin, 'relax', 5.5, k, { ink: () => shape(fore, { fill: skin, lw: S.lw * 1.75, boil: .4 }), paint: () => fillOnly(fore, skin, { boil: .4 }) });
  }
  push(); rotate(a + (P.headTilt || 0)); scale(DIM[P.who]?.head ?? 1); HEAD[P.who](P); if (P.hat) P.hat(P); if (P.sweat != null) { const u = P.sweat % 1; sweat(-104, -40 + u * 46, 1.1); } pop(); pop(); S.amp = amp0;
}
export const sweat = (x, y, s = 1) => shape(sp([[x, y - 17 * s], [x + 9 * s, y + 4 * s], [x, y + 13 * s], [x - 9 * s, y + 4 * s]]), { fill: '#c9f0ff', lw: 4.5 });

// ———————————————— milk tea: origin = middle of the cup. The straw leans towards the drinker (mir −1: to the right) ————————————————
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
const T = (P, k = 22) => (P.turn ?? .35) * k;
const F0 = (P, k = 22) => { const t = P.turn ?? .35; return lerp(7, t * k, ss(clamp((Math.abs(t) - .75) / .5))); };   // where the face outline sits: it moves only when the head turns far
// centre of the mouth in head space, for anything that has to reach it (a straw)
export const MOUTH = { linh: P => [T(P) + 4, 62], khoa: P => [T(P) + 4, 66], minh: P => [T(P) + 4, 68], thay: P => [T(P, 20) + 4, 89], vy: P => [T(P) + 4, 68], ship: P => [T(P) + 4, 64], extra: P => [T(P) + 4, 64] };
export function brows(P, fx, y, gap, len, col, w) {   // br: -1 angry … +1 worried
  const br = P.brow ?? 0, up = P.browUp ?? 0;
  for (const s of [-1, 1]) st([[fx + s * (gap + len), y - up * 14 + br * 9], [fx + s * (gap + len * .4), y - 5 - up * 15 - br * 1], [fx + s * gap, y - up * 14 - br * 10]], col, w);
}
export function eyesOf(P, fx, y, gap, rx, ry, skin, o = {}) {
  const jit = P.nerv ? (hash(Math.floor((P.t || 0) * 24) * 1.7) - .5) * .16 * P.nerv : 0, lk = P.look || [0, 0];
  const tn = P.turn ?? .35, over = Math.max(0, Math.abs(tn) - .55);
  for (const s of (tn > 0 ? [1, -1] : [-1, 1])) { const far = s * tn > 0 ? 1 - Math.min(.62, over * .62) : 1, dx = s * tn > 0 ? -s * over * 13 : 0;
    eye(fx + s * gap + dx, y, rx * (P.eyeS ?? 1) * far, ry * (P.eyeS ?? 1) * (.5 + .5 * far) , { lid: P.blink ? 1 : P.lid ?? 0, low: P.low ?? 0, look: [lk[0] + jit, lk[1]], pupil: P.pupil ?? 5.5, skin, happy: P.happy, closed: P.closed, ...o }); }
}
const purse = (x, y, col = C.mouthIn) => { shape(ell(x, y + 3, 10, 9, 16), { fill: col, lw: 5 }); for (const s of [-1, 1]) stroke(quad([x + s * 15, y - 4], [x + s * 19, y + 3], [x + s * 15, y + 10], 6), 3.5); };
export const mouthOf = (P, x, y, w, o = {}) => { const m = P.mouth || {}; if (P.sipping) return purse(x, y); mouth(x, y, w * (P.mouthS ?? 1), { o: m.o || 0, w: m.w ?? 1, sm: m.sm ?? .5, skew: m.skew || 0, gold: P.gold ?? null, ...o }); };

function headLinh(P) {
  const fx = T(P), f0 = F0(P), hs = P.hairSwing ?? 0;
  shape(sp([[-104 - hs * 10, 92], [-128 - hs * 6, 10], [-118, -78], [-58, -136], [22, -140], [92, -108], [124, -26], [118 - hs * 6, 60], [100 - hs * 10, 96], [40, 104], [-50, 106]]), { fill: C.hairL, shade: () => flat(sp([[-140, 40], [-90, 60], [-70, 120], [-140, 120]]), C.hairLd) });
  if (P.back) { st(sp([[-60, -96], [10, -112], [72, -84]], false), C.hairLs, 9); st(sp([[-40, 40], [-44, 80], [-38, 98]], false), C.hairLs, 5); st(sp([[40, 40], [44, 76], [36, 98]], false), C.hairLs, 5); return; }
  shape(sp([[-82 + f0 * .3, -40], [-86 + f0 * .4, 24], [-52 + f0 * .6, 76], [4 + f0 * .8, 94], [58 + f0 * .6, 74], [88 + f0 * .4, 22], [84 + f0 * .3, -40], [4, -108]]), { fill: C.skinL, shade: () => flat(sp([[-100, -60], [-66 + f0, -40], [-74 + f0, 40], [-40 + f0, 100], [-110, 100]]), C.skinLs) });
  { const tn = P.turn ?? .35; if (tn > -.85) flat(ell(Math.max(-70, fx - 58), 40, 15, 9, 14), C.blush); if (tn < .85) flat(ell(Math.min(78, fx + 62), 40, 14, 9, 14), C.blush); }
  eyesOf(P, fx + 3, 0, 32, 30, 34, C.skinL);
  if (!P.happy && !P.closed && !P.blink) for (const s of [-1, 1]) { if (s * (P.turn ?? 0) > .8) continue; const ex = fx + 3 + s * 32 + s * 24; st([[ex, -20], [ex + s * 14, -30]], INK, 5); st([[ex + s * 5, -10], [ex + s * 18, -14]], INK, 5); }
  st(quad([fx + 4, 26], [fx + 16, 34], [fx + 5, 38], 6), '#c9835c', 5);
  mouthOf(P, fx + 4, 60, 46);
  // fringe
  shape(sp([[-104, 20], [-116, -60], [-70, -126], [10, -138], [84, -110], [116, -40], [106, 24], [95, 4], [91, -44], [64, -72], [40, -92], [10, -72], [-40, -62], [-82, -48], [-94, -4]]), { fill: C.hairL });
  st(sp([[-66, -88], [-30, -108], [20, -112]], false), C.hairLs, 9);
  brows(P, fx + 3, -47, 13, 32, '#1a1428', 7);
}
function headKhoa(P) {
  const fx = T(P), f0 = F0(P);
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
  const fx = T(P), f0 = F0(P);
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
  const fx = T(P, 20), f0 = F0(P, 20);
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
  const k = P.seed ?? 0, hair = XH[Math.floor(hash(k * 3.1) * 4)], skin = XS[Math.floor(hash(k * 5.7) * 4)], kind = Math.floor(hash(k * 9.3) * 4), fx = T(P), f0 = F0(P);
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
function headShip(P) {
  const fx = T(P), f0 = F0(P), sk = '#e2a878', skS = '#bf8354', hc = '#f47a20', hs = '#c95a0c';
  if (P.back) { shape(sp([[-104, 20], [-116, -50], [-80, -124], [0, -146], [80, -124], [116, -50], [104, 20], [60, 44], [-60, 44]]), { fill: hc, shade: () => { flat(sp([[-140, 60], [-130, -80], [-60, -150], [-50, 60]]), hs); flat(rect(-140, -26, 280, 22), '#fff'); } }); return; }
  for (const s of [-1, 1]) shape(ell(s * 86 - fx * .2, 14, 14, 22, 16), { fill: sk, lw: 5.5 });
  shape(sp([[-84, -44], [-86, 24], [-54 + f0 * .4, 78], [2 + f0 * .7, 98], [56 + f0 * .5, 78], [86, 24], [84, -44], [0, -100]]), { fill: sk, shade: () => flat(sp([[-100, -60], [-66 + f0, -40], [-72 + f0, 40], [-36 + f0, 106], [-110, 106]]), skS) });
  eyesOf(P, fx + 3, 0, 32, 27, 30, sk); st(quad([fx + 2, 26], [fx + 18, 38], [fx + 2, 42], 8), '#a3683f', 5.5);
  st([[fx - 8, 84], [fx - 2, 88]], '#5b3a2a', 4); st([[fx + 10, 86], [fx + 15, 82]], '#5b3a2a', 4);
  mouthOf(P, fx + 4, 62, 56); brows(P, fx + 3, -40, 13, 34, '#2a1f22', 9);
  shape(sp([[-98, -14], [-114, -60], [-80, -128], [0, -150], [82, -128], [118, -60], [102, -14], [84, -50], [0, -66], [-80, -50]]), { fill: hc, lw: 7, shade: () => { flat(sp([[-140, 0], [-130, -90], [-60, -156], [-50, -120], [-90, -40]]), hs); flat(sp([[-120, -86], [0, -112], [120, -86], [120, -70], [0, -94], [-120, -70]]), '#fff'); } });
  shape(sp([[-86, -52], [0, -70], [90, -52], [96, -38], [0, -52], [-90, -38]]), { fill: '#2a2d3b', lw: 5.5 });
  stroke(quad([-88, 10], [-60, 96], [0 + fx * .5, 104], 10), 6); stroke(quad([90, 10], [64, 96], [0 + fx * .5, 104], 10), 6);
}
function headVy(P) {   // the lawyer: hair scraped back into a whip of a ponytail, red lips, lids that never hurry
  const fx = T(P), f0 = F0(P), sk = '#ffdcc2', skS = '#eab594', hc = '#16121f', hl = '#3d3658', w = P.hairSwing ?? 0, bk = P.back, sd = -Math.tanh((P.turn ?? .35) * 3.4) || .01;   // the ponytail swings across behind the head, it never changes sides at once
  const tail = () => shape(sp([[sd * 30, -138], [sd * 96, -150 - w * 6], [sd * (150 + w * 16), -70], [sd * (138 + w * 30), 60], [sd * (166 + w * 44), 170], [sd * (112 + w * 36), 130], [sd * (92 + w * 20), 20], [sd * 86, -70]]), { fill: hc, shade: () => st(sp([[sd * 70, -130], [sd * (120 + w * 12), -60], [sd * (118 + w * 26), 60], [sd * (136 + w * 36), 130]], false), hl, 8) });
  if (bk) { shape(sp([[-88, 40], [-96, -50], [-64, -118], [0, -136], [64, -118], [96, -50], [88, 40], [44, 66], [-44, 66]]), { fill: hc }); shape(sp([[-20, -150], [24, -156], [40 + w * 10, -60], [30 + w * 30, 80], [40 + w * 40, 190], [-6 + w * 34, 150], [-26 + w * 18, 40], [-34, -70]]), { fill: hc, shade: () => st(sp([[4, -140], [10 + w * 16, 0], [14 + w * 34, 150]], false), hl, 8) }); shape(ell(2, -138, 24, 13, 16), { fill: '#e0243a', lw: 5 }); return; }
  tail(); shape(ell(sd * 34, -138, 22, 14, 16), { fill: '#e0243a', lw: 5 });
  shape(sp([[-92, 20], [-100, -60], [-58, -124], [10, -134], [70, -118], [102, -56], [94, 20], [60, -40], [-60, -40]]), { fill: hc });
  for (const s of [-1, 1]) { shape(ell(s * 82 - fx * .25, 8, 11, 19, 14), { fill: sk, lw: 5 }); st(ell(s * 84 - fx * .25, 42, 12, 15, 16).concat([[s * 84 - fx * .25 + 12, 42]]), '#f0b93a', 6); }
  shape(sp([[-78 + f0 * .3, -46], [-80 + f0 * .4, 20], [-44 + f0 * .6, 74], [4 + f0 * .85, 102], [50 + f0 * .6, 74], [82 + f0 * .4, 20], [80 + f0 * .3, -46], [4, -112]]), { fill: sk, shade: () => flat(sp([[-100, -60], [-62 + f0, -40], [-68 + f0, 40], [-30 + f0, 110], [-110, 110]]), skS) });
  eyesOf({ ...P, lid: P.lid ?? .36 }, fx + 3, 2, 32, 28, 25, sk, { lidCol: '#d9a0ad' });
  if (!P.blink && !P.closed && !P.happy) for (const s of [-1, 1]) if (s * (P.turn ?? 0) < .9) { const ex = fx + 3 + s * 32, y = 2 - 25 + (P.lid ?? .36) * 50; st([[ex - s * 26, y + 1], [ex + s * 26, y - 1], [ex + s * 48, y - 16]], INK, 8); }
  st(quad([fx + 4, 28], [fx + 14, 38], [fx + 4, 42], 6), '#d08a66', 5);
  const m = P.mouth || {}, o = m.o || 0, mw = 38 * (.7 + .3 * (m.w ?? 1)) * (P.mouthS ?? 1), sm = m.sm ?? .3, k = mw * .2, jaw = o * mw * .62, cy = -sm * k * .9; push(); translate(fx + 4, 66); if (m.skew) rotate(-m.skew * .12); if (P.sipping) shape(ell(0, 4, 13, 12, 16), { fill: '#d81f3c', lw: 5 });
  else {   // upper lip with its bow, lower lip fuller; the corners level and always in the same place
    if (o >= .1) shape(sp([[-mw * .56, cy], [0, -4], [mw * .56, cy], [mw * .4, jaw * .8 + 4], [0, jaw + 7], [-mw * .4, jaw * .8 + 4]]), { fill: C.mouthIn, lw: 4, shade: () => { flat(rect(-mw, -12, mw * 2, 10 + jaw * .34), '#fff'); flat(ell(0, jaw + 6, mw * .34, jaw * .34, 14), C.tongue); } });
    shape(sp([[-mw * .7, cy], [-mw * .3, -10], [-mw * .1, -12], [0, -9], [mw * .1, -12], [mw * .3, -10], [mw * .7, cy], [mw * .34, 0 + sm * 2], [0, 2 + sm * 3], [-mw * .34, 0 + sm * 2]]), { fill: '#d81f3c', lw: 4.5 });
    shape(sp([[-mw * .7, cy], [-mw * .34, jaw + 2 + sm * 2], [0, jaw + 4 + sm * 3], [mw * .34, jaw + 2 + sm * 2], [mw * .7, cy], [mw * .4, jaw + 13], [0, jaw + 18], [-mw * .4, jaw + 13]]), { fill: '#e2304b', lw: 4.5 }); st(quad([-mw * .16, jaw + 11], [0, jaw + 13], [mw * .16, jaw + 11], 6), '#ff8a9a', 3.5); } pop();
  dot(fx + 34, 50, 3.4, '#5b2a30'); brows({ ...P, browUp: (P.browUp ?? 0) + .2 }, fx + 3, -36, 14, 36, hc, 6);
  shape(sp([[-96, -14], [-102, -62], [-60, -126], [8, -138], [72, -122], [104, -62], [96, -14], [80, -52], [40, -84], [0, -92], [-44, -82], [-80, -50]]), { fill: hc }); st(sp([[-66, -84], [-20, -118], [40, -116]], false), hl, 8);
}
export const suit = (P, D) => {   // white jacket, red silk, one gold button
  if (P.back) return; const y = -(D.leg + D.tor), bx = chestX(P), kx = 1 - .28 * viewOf(P).k, h = -D.leg + 26; push(); translate(bx, 0); scale(kx, 1); flat([[-26, y - 8], [32, y - 8], [4, y + 92]], '#d81f3c');
  shape([[-30, y - 6], [-48, y + 20], [-34, y + 40], [-42, y + 52], [3, y + 104], [4, y + 92]], { fill: '#ffffff', lw: 5 }); shape([[36, y - 6], [56, y + 20], [42, y + 40], [50, y + 52], [7, y + 104], [4, y + 92]], { fill: '#e4e1f2', lw: 5 }); stroke([[4, y + 104], [4, h]], 5); shape(ell(14, y + 120, 6, 6, 10), { fill: '#f0b93a', lw: 4 }); pop();
};
export const VY = { tunic: '#f7f5fd', tunicS: '#cbc7e4', sleeveLong: '#f7f5fd', pants: '#f7f5fd', pantsS: '#cbc7e4', boots: '#d81f3c', emblem: suit };
export const HEAD = { vy: headVy, ship: headShip, linh: headLinh, khoa: headKhoa, minh: headMinh, thay: headThay, extra: headExtra };
export const SKIN = { vy: ['#ffdcc2', '#eab594'], ship: ['#e2a878', '#bf8354'], linh: [C.skinL, C.skinLs], khoa: [C.skinK, C.skinKs], minh: [C.skinK, C.skinKs], thay: [C.skinT, C.skinTs], extra: [C.skinK, C.skinKs] };

// ———————————————— bodies ————————————————
// P: { who, x, y, s, face, sq, lean, headTilt, turn, body, look, lid, brow, browUp, mouth, blink, happy, gait, legL, legR, sit, kneel, back,
//      armR:{h:[dx,dy], e:[dx,dy], pose, ang, s, cup:{k,level,suck}, hold(x,y,ang)}, armL, under(P) / over(P) / hat(P) costume hooks, sweat }
// turn: where the head looks (−1.5 screen left … 0 at us … 1.5 screen right). body: where chest, hips, knees and feet point, same scale; it follows `turn` when nothing else is said.
// h: hand, measured from the shoulder. e: where the elbow would like to be (only when the pose needs it). a1, a2: upper arm and fore-arm; they are bones.
export const DIM = {
  vy: { leg: 186, tor: 170, sh: 58, hip: 42, head: .96, neck: 106, a1: 90, a2: 88 },
  ship: { leg: 146, tor: 160, sh: 66, hip: 50, head: .98, neck: 96, a1: 82, a2: 80 },
  linh: { leg: 128, tor: 150, sh: 58, hip: 46, head: .98, neck: 92, a1: 77, a2: 75 }, khoa: { leg: 150, tor: 162, sh: 66, hip: 48, head: .98, neck: 98, a1: 83, a2: 81 },
  minh: { leg: 142, tor: 156, sh: 64, hip: 50, head: .98, neck: 94, a1: 81, a2: 79 }, thay: { leg: 214, tor: 212, sh: 70, hip: 50, head: 1.04, neck: 122, a1: 112, a2: 110 }, extra: { leg: 138, tor: 154, sh: 62, hip: 48, head: .96, neck: 94, a1: 79, a2: 77 },
};
export const DIMS = DIM;
export const topOf = who => { const D = DIM[who]; return D.leg + D.tor; };
export const headY = who => { const D = DIM[who]; return D.leg + D.tor + D.neck * D.head; };   // height of the face centre above the feet
// how far the body is turned: b −1.5 … 1.5, k 0 seen from the front … 1 in profile, d the side it faces
export const viewOf = P => { const b = clamp(P.body ?? P.turn ?? .35, -1.5, 1.5); return { b, k: ss(clamp((Math.abs(b) - .45) / .75)), d: b < 0 ? -1 : 1 }; };
export const chestX = P => { const v = viewOf(P); return v.b * lerp(9, 17, v.k) - (Math.abs(v.b) < .5 ? 3 : 0) * (1 - Math.abs(v.b) * 2); };   // middle of the chest: placket, tie, badge
// Two bones and an elbow. The elbow hangs where it is comfortable (below the shoulder; out to the side for a raised hand; behind for a hand held forward) and is then brought
// back to where both bones can reach. That is a projection onto two discs, so the elbow never jumps; a folded arm is foreshortened and no arm grows.
export function solveArm(S, H, l1, l2, side, want) {
  const max = (l1 + l2) * .985; let dx = H[0] - S[0], dy = H[1] - S[1], d = Math.hypot(dx, dy) || 1; if (d > max) { H = [S[0] + dx / d * max, S[1] + dy / d * max]; dx = H[0] - S[0]; dy = H[1] - S[1]; d = max; }
  const up = ss(clamp((.35 - dy / l1) / .8)), out = Math.tanh(side * dx / (l1 * .5)), near = ss(clamp((.8 - d / max) / .4)) * (1 - ss(clamp((out - .5) / .5))), W = want ? [S[0] + want[0], S[1] + want[1]] : [S[0] + side * l1 * lerp(lerp(.3 - .24 * out, .66, near), 1.0, up), S[1] + l1 * lerp(lerp(.93, .72, near), .5, up)];
  let E = W; const pull = (C, r) => { const a = E[0] - C[0], b = E[1] - C[1], m = Math.hypot(a, b); if (m > r) E = [C[0] + a / m * r, C[1] + b / m * r]; };
  for (let i = 0; i < 40; i++) { pull(H, l2); pull(S, l1); }
  // a bone may be foreshortened a little, not cut in half: then the elbow goes out towards the place where both bones have their full length (same side, so it cannot jump)
  const ux = dx / d, uy = dy / d, sg = (E[0] - S[0]) * -uy + (E[1] - S[1]) * ux, m = Math.min(Math.hypot(E[0] - S[0], E[1] - S[1]) / l1, Math.hypot(E[0] - H[0], E[1] - H[1]) / l2), inw = side * dx > 0 ? ss(clamp(side * dx / 30)) * ss(clamp((dy + 30) / 40)) : 0; let k = ss(clamp((.92 - m) / .3)) * ss(clamp(Math.abs(sg) / (l1 * .3))) * .85 * (1 - .75 * near);
  if (!want) k *= 1 - inw * ss(clamp(side * uy * Math.sign(sg) / .35));   // a hand out at the side: the elbow stays under the shoulder, it never crosses the chest
  if (k > 0 && d > Math.abs(l1 - l2) + 4) { const a = clamp((l1 * l1 - l2 * l2 + d * d) / (2 * d), -l1, l1), h = Math.sqrt(Math.max(0, l1 * l1 - a * a)) * Math.sign(sg); E = mix2(E, [S[0] + ux * a - uy * h, S[1] + uy * a + ux * h], k); }
  return { E, H };
}
// shoulder, hand → shoulder (it rises with the hand), elbow, wrist, hand and its angle. A pure function of the pose, and smooth: tools/ik.mjs looks for places where a small move of the hand throws the elbow
export function armIK(sh, hp, side, { a1, a2, r0 = 25, wr = r0 * .95, k: vk = 0, a = {}, L = 1, cup = null }) {
      // which way the fore-arm goes. A hand right in front of its elbow points at us and has no direction of its own: it is drawn turned up and in
    const toHand = (E, H) => { const x = H[0] - E[0], y = H[1] - E[1], m = Math.hypot(x, y), soft = Math.max(0, 40 - m); return [Math.atan2(y - soft * .6, x - side * soft), m]; };
  const rise = ss(clamp((sh[1] - hp[1] + 20) / 150)) * 13; sh = [sh[0] - side * rise * .35, sh[1] - rise];   // the shoulder goes up with a raised hand
    // the bones end at the wrist, the palm goes on from there; the hand may bend at the wrist, but no further than a wrist can
    const l1 = a1 * .92, l2 = a1 + a2 + 4 - r0 * .95 - l1, want = a.e ? [a.e[0] * L, a.e[1] * L] : cup ? [side * l1 * lerp(.2, .85, cup.k), l1 * lerp(.95, .62, cup.k)] : null; let T_ = hp;
    if (!cup && !want && !a.exact) {   // hands held right in front of their own shoulder meet a little further in; a fore-arm that points at us is still a fore-arm
      const dx = hp[0] - sh[0], dy = hp[1] - sh[1], f = ss(clamp((.62 - Math.hypot(dx, dy) / (l1 + l2)) / .2)) * ss(clamp((dy - 30) / 25)) * (1 - ss(clamp((side * dx - 8) / 56))) * (1 - vk); T_ = [hp[0] - side * f * 24, hp[1] + f * 4];
const E0 = solveArm(sh, T_, l1, l2 + wr, side, null).E, [c, m] = toHand(E0, T_), add = Math.min(15, Math.max(0, wr + l2 * .74 - m)) * (1 - vk); T_ = [T_[0] + Math.cos(c) * add, T_[1] + Math.sin(c) * add];
    }
    let { E, H } = solveArm(sh, T_, l1, l2 + wr, side, want); const fa0 = toHand(E, H)[0];
    const ang = a.ang == null ? fa0 : fa0 + clamp(wrap(a.ang - fa0), -1.35, 1.35), Wr = [H[0] - Math.cos(ang) * wr, H[1] - Math.sin(ang) * wr];   // the wrist, and the elbow brought back to where both bones reach it: a projection again, so nothing jumps
    const pull = (C, r) => { const x = E[0] - C[0], y = E[1] - C[1], m = Math.hypot(x, y); if (m > r) E = [C[0] + x / m * r, C[1] + y / m * r]; }; for (let n = 0; n < 24; n++) { pull(Wr, l2); pull(sh, l1); }
    H = [Wr[0] + Math.cos(ang) * wr, Wr[1] + Math.sin(ang) * wr];
  return { sh, E, H, Wr, ang };
}
// hip, ankle, two equal bones; the knee bends to the side the body faces (a little outwards from the front, where it points at us)
export function solveLeg(A, B, l, d, k, sx) {
  const max = l * 1.97; let dx = B[0] - A[0], dy = B[1] - A[1], m = Math.hypot(dx, dy) || 1; if (m > max) { B = [A[0] + dx / m * max, A[1] + dy / m * max]; dx = B[0] - A[0]; dy = B[1] - A[1]; m = max; }
  const h = Math.sqrt(Math.max(0, l * l - m * m / 4)), nx = dy / m, ny = -dx / m, s = (nx >= 0 ? 1 : -1), f = lerp(sx * .42, d, k); return { K: [A[0] + dx / 2 + nx * s * h * f, A[1] + dy / 2 + ny * s * h * f], B };
}
// one silhouette for a limb: ink both bones, then paint both, so that no line crosses the joint; a sharply folded one keeps its crease
export function limb(A, K, B, w0, w1, w2, col) {
  const Q = [noodle(A, K, 0, w0, w1), noodle(K, B, 0, w1, w2)], fold = ((K[0] - A[0]) * (B[0] - K[0]) + (K[1] - A[1]) * (B[1] - K[1])) / ((Math.hypot(K[0] - A[0], K[1] - A[1]) || 1) * (Math.hypot(B[0] - K[0], B[1] - K[1]) || 1)) < -.3;
  if (fold) { shape(Q[0], { fill: col, boil: .4 }); shape(Q[1], { fill: col, boil: .4 }); fillOnly(ell(K[0], K[1], w1 * .5 - 4, w1 * .5 - 4, 16), col, { boil: 0 }); return Q; }
  for (const q of Q) shape(q, { fill: col, lw: S.lw * 1.75, boil: .4 }); for (const q of Q) fillOnly(q, col, { boil: .4 }); return Q;
}
// the same for an arm, in two passes: the hand is inked and painted between them. shade: a narrow band on the side away from the light
export function armLimb(A, K, B, w0, w1, w2, col, colS) {
  const Q = [noodle(A, K, 0, w0, w1), noodle(K, B, 0, w1, w2)], ink = q => shape(q, { fill: col, lw: S.lw * 1.75, boil: .4 }), band = (a, b, wa, wb) => () => { if (!colS) return; const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1; let nx = -dy / l, ny = dx / l, c = nx * -.78 + ny * .62; if (c < 0) { nx = -nx; ny = -ny; c = -c; } const k = .5 - .24 * c, e = 40, x = dx / l * 9, y = dy / l * 9; flat([[a[0] + nx * wa * k - x, a[1] + ny * wa * k - y], [b[0] + nx * wb * k + x, b[1] + ny * wb * k + y], [b[0] + nx * e + x, b[1] + ny * e + y], [a[0] + nx * e - x, a[1] + ny * e - y]], colS); };
  const paint = (q, i) => fillOnly(q, col, { boil: .4, shade: i ? band(K, B, w1, w2) : band(A, K, w0, w1) });
  const fold = ((K[0] - A[0]) * (B[0] - K[0]) + (K[1] - A[1]) * (B[1] - K[1])) / ((Math.hypot(K[0] - A[0], K[1] - A[1]) || 1) * (Math.hypot(B[0] - K[0], B[1] - K[1]) || 1)) < -.3;
  // between: what lies over the upper arm but under a fore-arm folded back over it (the sleeve)
  return { fold, ink: between => { ink(Q[0]); if (fold || between) paint(Q[0], 0); if (between) between(); ink(Q[1]); }, paint: between => { if (!fold && !between) paint(Q[0], 0); paint(Q[1], 1); if (fold || between) fillOnly(ell(K[0], K[1], w1 * .5 - 3, w1 * .5 - 3, 16), col, { boil: 0 }); } };
}
// a shoe seen from the side (len 1) or from the front (len near 0); d the way the toes point; a pitch, toes down > 0
export function foot(x, y, d, len, a, P, isT) {
  push(); translate(x, y); scale(d, 1); rotate(a); if (isT && !P.boots) { slipper(0, 0, len); pop(); return; }
  const L = lerp(20, 44, len), B = lerp(21, 24, len), c = P.boots ?? C.shoe;
  if (P.heels && len > .3) { shape([[-B + 1, 4], [-B + 13, 6], [-B + 9, 21], [-B + 3, 21]], { fill: INK, lw: 3 }); shape(sp([[-B, 6], [-B, -4], [6, -8], [L - 8, 8], [L, 19], [L - 16, 21], [2, 12]]), { fill: c }); }
  else shape(sp([[-B, 20], [-B, -2], [lerp(-2, 8, len), -7], [L, lerp(5, 8, len)], [L, 21]]), { fill: c, shade: () => flat(rect(-60, 13, 130, 20), P.boots ? INK : C.shoeS) });
  pop();
}
// walking and running as the viewer sees them: from the side the feet travel, from the front they lift and come nearer
function gaitOf(P, v, D, isT) {
  const G = P.gait, s = Math.sin(G.ph), c = Math.cos(G.ph), run = G.kind === 'run', toUs = P.back ? -1 : 1, leg = q => {   // q +1 / −1: this leg's half of the stride
    const f = q * s, up = Math.max(0, q * c), side = run ? [f * 74 * v.d, -up * 58 - 4 + (f < -.4 ? (f + .4) * 34 : 0)] : [f * G.amp * v.d, -up * G.lift], front = run ? [-q * 5, -up * 52 + f * 7 * toUs] : [-q * 1, -up * G.lift * .8 + f * 6 * toUs];
    return { d: [lerp(front[0], side[0], v.k), lerp(front[1], side[1], v.k)], a: (run ? f < 0 ? -f * .75 : -f * .32 * (1 - up) : f < 0 ? -f * .42 * (1 - up * .5) : -f * .3 * (1 - up)) * v.k };
  };
  const arm = (side, q) => {   // q +1: this hand is forward
    const f = (q * s + 1) / 2, L = isT ? .8 : 1; if (run) { const pr = { h: [v.d * lerp(-34, 58, f) * L, lerp(66, 10, f)], e: [v.d * lerp(-62, 10, f), lerp(26, 70, f)] }, fr = { h: [side * lerp(26, -10, f), lerp(74, 14, f)], e: [side * lerp(40, 30, f), lerp(44, 68, f)] }; return { h: mix2(fr.h, pr.h, v.k), e: mix2(fr.e, pr.e, v.k), pose: 'fist', s: lerp(1 + .14 * (f - .5) * toUs, 1, v.k) }; }
    const rest = D.a1 + D.a2 - 12, pr = [v.d * lerp(-46, 50, f), rest - 10 - Math.abs(f - .5) * 26], fr = [side * lerp(20, 8, f), rest - lerp(4, 26, f)]; return { h: mix2(fr, pr, v.k), pose: 'relax' };
  };
  return { L: leg(1), R: leg(-1), armL: arm(-1, -1), armR: arm(1, 1), lean: run ? .17 * v.d * v.k + .03 * s * (1 - v.k) : .03 * v.d * v.k, headTilt: run ? -.09 * v.d * v.k : 0 };
}
export const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
const inside = (p, Q) => { let c = false; for (let i = 0, j = Q.length - 1; i < Q.length; j = i++) if ((Q[i][1] > p[1]) !== (Q[j][1] > p[1]) && p[0] < (Q[j][0] - Q[i][0]) * (p[1] - Q[i][1]) / (Q[j][1] - Q[i][1]) + Q[i][0]) c = !c; return c; };
const mix2 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
export function person(P) {
  const who = P.who, D = P.dim ? { ...DIM[who], ...P.dim } : DIM[who], [skin, skinS] = P.skinCol ?? SKIN[who], isT = who === 'thay', f = P.face ?? 1, v = viewOf(P), amp0 = S.amp, U = shirtOf(P);
  if (P.gait) { const G = gaitOf(P, v, D, isT); P = { ...P, gL: G.L, gR: G.R, armL: P.armL && !P.armL.auto ? P.armL : G.armL, armR: P.armR && !P.armR.auto ? P.armR : G.armR, lean: (P.lean || 0) + G.lean, headTilt: (P.headTilt || 0) + G.headTilt }; }
  S.amp = amp0 * .5;   // people keep a calmer line than the scenery: a face must not wobble
  push(); translate(P.x, P.y + (P.bob || 0)); if (P.rot) rotate(P.rot); scale((P.s ?? 1) * f, (P.s ?? 1) * (P.sq ?? 1));
  const hipY = -D.leg, shY = -(D.leg + D.tor), bx = chestX(P), tw = lerp(1, .8, v.k), pant = P.pants ?? (isT ? C.trouT : C.pants), pantS = P.pantsS ?? (isT ? C.trouTs : C.pantsS), w0 = isT ? 46 : 48, w2 = isT ? 38 : 40, hx = D.hip * .5 * lerp(1, .26, v.k), LL = (D.leg - 34) / 2;
  const order = v.d > 0 || v.k < .3 ? [-1, 1] : [1, -1];   // far limb first
  let drop = 0;
  if (P.kneel && !P.only) {   // on one knee: the near foot planted ahead, the far knee on the floor and its shin behind
    const l = Math.max(LL, 46), d = v.d, k = lerp(.4, 1, v.k), hy = -(l + 22); drop = D.leg + hy; const near = order[1], far = order[0], A = [far * hx, hy + 8], B = [near * hx, hy + 6];
    limb(A, [A[0] - d * 8 * k, -22], [A[0] - d * (l * .98) * k, -17], w0, w2 + 4, w2 - 4, pantS); foot(A[0] - d * (l + 12) * k, -31, d, v.k, 1.2 * k, P, isT);
    const K = [B[0] + d * l * .96 * k + (1 - k) * near * 16, hy + 4 + (1 - k) * 12]; limb(B, K, [K[0] + d * 4, -20], w0, w2 + 6, w2, pant); foot(K[0] + d * 4, -20, d, lerp(.3, 1, v.k), 0, P, isT);
  }
  if (drop) translate(0, drop);
  if (P.cape && !P.only) P.cape(P, D);
  if (!P.sit && !P.kneel && !P.noLegs && !P.only) for (const sx of order) {
    const lg = (sx < 0 ? P.legL : P.legR) || [0, 0], G = sx < 0 ? P.gL : P.gR, own = sx < 0 ? P.legL : P.legR, dd = G && !own ? G.d : lg, A = [sx * hx, hipY + 14], B0 = [sx * D.hip * .56 * lerp(1, .3, v.k) + dd[0], -20 + dd[1]], { K, B } = solveLeg(A, B0, LL * (G || own ? 1.03 : 1.006), v.d, v.k, sx); if (globalThis.RIG) RIG.push([who + (P.seed ?? ''), sx < 0 ? 'legL' : 'legR', K[0] - A[0], K[1] - A[1], B[0] - A[0], B[1] - A[1], v.b, !!P.back]);
    limb(A, K, B, w0, (w0 + w2) / 2, w2, sx === order[0] ? pantS : pant); const air = own ? clamp(-own[1] / 60) : 0; foot(B[0], B[1], v.k > .25 ? v.d : sx, v.k > .25 ? lerp(.35, 1, v.k) : .35, G && !own ? G.a : air * .45 * (v.k > .25 ? 1 : .4), P, isT);
  }
  push(); translate(0, hipY); rotate(P.lean ?? 0); translate(0, -hipY);
  // shoulders (rig 4): two points on a chest that turns. The nearer one is on the side we look at, the other goes behind the far edge; they never pass each other.
  // Only when the body is in profile (k > .8) both lie in the middle, and the arm on the side of the face is taken for the near one, as every scene has it
  const th = v.k * Math.PI / 2, near = P.back ? v.d : -v.d, kp = ss(clamp((v.k - .8) / .15)), shw = D.sh * (isT ? 1.08 : 1.12), shx = sx => lerp(sx * shw * Math.cos(th) + v.d * (sx === near ? -3 : 8) * Math.sin(th), sx === order[1] ? -4 * v.d : 13 * v.d, kp), shB = [shx(-1), shY + 34], shF = [shx(1), shY + 34],
    shOld = sx => [lerp(sx * D.sh * 1.02, sx === order[1] ? -4 * v.d : 13 * v.d, v.k), shY + 34], profile_ = v.k > .87, aorder = profile_ ? order : [-near, near],   /* shOld: where hands are measured from, so that a hand that touches something still touches it */ rest = D.a1 + D.a2 - 12, slv = P.sleeveLong;
  const sh_ = a => a?.lips ? { pose: 'point', ang: -Math.PI / 2, front: true, h: [0, -50], ...a } : a, armB = { h: [-12, rest], ...(sh_(P.armL) || { pose: 'relax' }) }, armF = { h: [12, rest], ...(sh_(P.armR) || { pose: 'relax' }) };
  // the mouth, seen from the body: the cup is placed from here so that the straw always ends between the lips
  const headAt = [5 + (P.headX || 0), shY - D.neck * D.head + (P.headDy || 0)], hr = P.headTilt ?? 0, hsc = D.head * (P.headS ?? 1), mo = (MOUTH[who] ?? MOUTH.extra)(P), mouthAt = [headAt[0] + (mo[0] * Math.cos(hr) - mo[1] * Math.sin(hr)) * hsc, headAt[1] + (mo[0] * Math.sin(hr) + mo[1] * Math.cos(hr)) * hsc];
  // short sleeve: orange with a green cuff for the students, cream for thầy. It is sewn to the shirt: over the shirt only a thin seam closes it, the heavy line is kept for the outside of the arm
  const sleeve = (sh, E, over) => {
    const dx = E[0] - sh[0], dy = E[1] - sh[1], l = Math.hypot(dx, dy) || 1, ux = dx / l, uy = dy / l, n = Math.max(32, Math.min(l * .66, D.a1 * .5)), m = [sh[0] + ux * n, sh[1] + uy * n], own = !P.sleeve && !isT, base = P.sleeve ?? (isT ? C.shirtT : U.sleeve), cf = P.sleeve ? P.cuff ?? '#fff' : isT ? C.shirtTs : U.cuff, b0 = 25, b1 = 20.5, a0 = Math.atan2(uy, ux) + Math.PI / 2, cap = arc(sh[0], sh[1], b0, b0, a0, a0 + Math.PI, 18), c1 = [m[0] + uy * b1, m[1] - ux * b1], c2 = [m[0] - uy * b1, m[1] + ux * b1];
    // across(a, b): a band across the sleeve, from a to b units before its hem
    const across = (a, b, col) => flat([[-a, 60], [-a, -60], [-b, -60], [-b, 60]].map(([p, w]) => [m[0] + ux * p + uy * w, m[1] + uy * p - ux * w]), col);
    shape([...cap, c1, c2], { fill: base, boil: .4, stroke: !over, shade: () => {
      if (own && U.sleeveS) { const s = uy * .78 + ux * .62 < 0 ? -1 : 1, p = (u, w) => [sh[0] + ux * u - uy * w * s, sh[1] + uy * u + ux * w * s]; flat([p(-40, 9), p(n + 20, 7), p(n + 20, 60), p(-40, 60)], U.sleeveS); }
      else across(11, -30, cf); if (own && U.stripe) across(13.5, 7.5, U.stripe); } });
    if (!over) return; const inn = p => inside(p, tor), i0 = cap.findIndex(inn); let i1 = -1; cap.forEach((p, i) => { if (inn(p)) i1 = i; });
    if (i0 < 0) { stroke([...cap, c1, c2, cap[0]], S.lw, { boil: .4 }); return; }
    stroke([...cap.slice(i1), c1, c2, ...cap.slice(0, i0 + 1)], S.lw, { boil: .4 }); if (own && U.seam) {   // on the shirt the seam is a thread, near its edge the outline of the shoulder
      const deep = cap.map(p => inn(p) && inn([sh[0] + (p[0] - sh[0]) * 1.5, sh[1] + (p[1] - sh[1]) * 1.5])), d0 = deep.indexOf(true), d1 = deep.lastIndexOf(true); if (d0 < 0) return stroke(cap.slice(i0, i1 + 1), S.lw * .5, { boil: .4 });
      st(cap.slice(d0, d1 + 1), U.seam, S.lw * .55, { boil: .4 }); if (d0 > i0) stroke(cap.slice(i0, d0 + 1), S.lw * .8, { boil: .4 }); if (i1 > d1) stroke(cap.slice(d1, i1 + 1), S.lw * .8, { boil: .4 }); return; }
    const sm_ = P.sleeve && P.tunicS && !isT ? P.tunicS : null, c_ = cap.slice(i0, i1 + 1); if (sm_) st(c_, sm_, S.lw * .7, { boil: .4 }); else stroke(c_, S.lw * .5, { boil: .4 });   // a coloured shirt has its seam in its own darker colour, not a ring of ink
  };
  const place = (shN, a, side) => { const L = isT ? 1.25 : 1, so = shOld(side), sh = a.cup ? mix2(so, shN, .5) : a.exact || a.front || a.pose === 'grip' && !a.hold && !a.behind && !a.under ? so : shN; let hp = [sh[0] + a.h[0] * L, sh[1] + a.h[1] * L], cup = null;   // a gesture is measured from its own shoulder; what touches something (exact, front, a cup, a closed hand with nothing of its own in it) stays where it always was
    // Thầy's arms are long: at rest they hang straight down. Half bent they stood out like the handles of a jug
    if (isT && !a.cup && !a.exact && !a.hold && !a.behind) { const hg = ss(clamp((a.h[1] - 100) / 34)) * ss(clamp((36 - Math.abs(a.h[0])) / 12)); hp[1] = lerp(hp[1], sh[1] + D.a1 + D.a2 + 6, hg); hp[0] = lerp(hp[0], sh[0] + side * 6, hg); }
    // a hand thrown up goes past the head on the outside, never into the hair behind it (front: true or exact: 1 keep it where it was said)
    if (!a.front && !a.exact && !a.back && !P.back && !P.only) { const u = ss(clamp((-a.h[1] * L - 96) / 34)) * (1 - v.k * .7), min = (isT ? 104 : 118) * D.head + 22 - D.sh; if (u > 0 && side * a.h[0] * L < min) hp[0] = sh[0] + side * lerp(side * a.h[0] * L, min, u); }
    if (a.lips) { const r = isT ? 28 : 25; hp = [mouthAt[0] - (a.lips === true ? 0 : a.lips) + side * r * .82, mouthAt[1] + r * 1.55]; }   // sh! the finger stands on the lips
    if (a.cup) {   // k 0: held in front of the chest … 1: at the lips
      const c = a.cup, k = c.k ?? 0, s = c.s ?? .92, ca = lerp(.07, .02, k) * side, off = strawTip(0, 0, s, ca, side), low = [sh[0] + side * 42 + (c.dx || 0), sh[1] + (isT ? 84 : 70) + (c.dy || 0)], sip = [mouthAt[0] - off[0], mouthAt[1] - off[1]], at = [lerp(low[0], sip[0], k), lerp(low[1], sip[1], k)]; cup = { at, s, ca, c, k }; hp = [at[0] + side * 13, at[1] + 20]; }
    return { hp, cup }; };
  const arm = (sh, a, side, over) => {
    // a closed hand closes round what it holds: the thing is drawn first and the fingers over it (cover: true for something that really hides the hand)
    if (a.hold && !a.behind && !a.cover && (a.pose === 'grip' || a.pose === 'fist')) a = { ...a, behind: a.hold, hold: null };
    const z = a.s ?? 1, { hp, cup } = place(sh, a, side), L = isT && !cup ? 1.25 : 1, r = (isT ? 28 : 25) * z, wr = r * .95;
    let E, H, Wr, ang; ({ sh, E, H, Wr, ang } = armIK(sh, hp, side, { a1: D.a1, a2: D.a2, r0: isT ? 28 : 25, wr, k: v.k, a, L, cup }));
    if (globalThis.RIG) RIG.push([who + (P.seed ?? ''), side < 0 ? 'armL' : 'armR', E[0] - sh[0], E[1] - sh[1], H[0] - sh[0], H[1] - sh[1], v.b, !!P.back]);
    const tx_ = Math.sin(ang), ty_ = -Math.cos(ang), flip = a.flip ?? (-side * tx_ - ty_ * .6 >= 0 ? 1 : -1), pose = a.pose ?? 'open', aA = a.ang ?? ang, wz = z > 1 ? .4 + .6 * z : z;
    if (P.only === 'hands') { if (a.pose === 'grip' || a.pose === 'fist') hand(H[0], H[1], ang, r, skin, pose, 5.5, flip); return; }   // fingers over the edge of something that hides the arm
    if (cup) milktea(cup.at[0], cup.at[1], cup.s, { a: cup.ca, level: cup.c.level ?? .7, suck: cup.c.suck ?? 0, mir: side, noStraw: cup.c.noStraw });
    if (a.under) a.under(H[0], H[1], aA);
    const lb = armLimb(sh, E, Wr, 31, slv ? 31 : 28, (slv ? 28 : 21) * wz, slv ?? skin, slv ? P.sleeveLongS ?? P.tunicS : skinS);
    if (slv) {   // a long sleeve: the hand comes out of a cuff
      lb.ink(); lb.paint();
      if (over) {   // sewn on: over the jacket the round end of the arm is a seam, not a heavy line
        const R0 = 19.5, l = Math.hypot(E[0] - sh[0], E[1] - sh[1]) || 1, ux = (E[0] - sh[0]) / l, uy = (E[1] - sh[1]) / l, a0 = Math.atan2(uy, ux) + Math.PI * .44, cap = arc(sh[0], sh[1], R0, R0, a0, a0 + Math.PI * 1.12, 40).filter(p => inside([sh[0] + (p[0] - sh[0]) * 1.22, sh[1] + (p[1] - sh[1]) * 1.22], tor));
        if (cap.length > 5) { fillOnly([...cap, sh], slv, { boil: 0 }); const sm_ = P.sleeveLongS ?? P.tunicS; if (sm_) st(cap, sm_, S.lw * .7, { boil: .4 }); else stroke(cap, S.lw * .5, { boil: .4 }); } }
      if (a.behind) a.behind(H[0], H[1], aA); hand(H[0], H[1], ang, r, skin, pose, 5.5, flip);
      push(); translate(Wr[0], Wr[1]); rotate(Math.atan2(Wr[1] - E[1], Wr[0] - E[0])); shape(rr(-9, -17 * wz, 15, 34 * wz, 5), { fill: P.cuffLong ?? slv, lw: 5, boil: .4 }); pop();
    } else if (a.behind) { lb.ink(); lb.paint(); if (!P.noSleeve) sleeve(sh, E, over); a.behind(H[0], H[1], aA); hand(H[0], H[1], ang, r, skin, pose, 5.5, flip, { ink() {}, paint: () => fillOnly(noodle(mix2(Wr, E, .1), Wr, 0, 20 * wz, 19 * wz), skin, { boil: .3 }) }); }
    else {   // a hand folded back over its own sleeve lies on top of it
      const ux = E[0] - sh[0], uy = E[1] - sh[1], lu = ux * ux + uy * uy || 1, q = clamp(((H[0] - sh[0]) * ux + (H[1] - sh[1]) * uy) / lu, -.2, .66), over_ = !P.noSleeve && Math.hypot(H[0] - sh[0] - ux * q, H[1] - sh[1] - uy * q) < r + 34, sl = over_ ? () => sleeve(sh, E, over) : null;
      hand(H[0], H[1], ang, r, skin, pose, 5.5, flip, { ink: () => lb.ink(sl), paint: () => lb.paint(sl) }); if (!over_ && !P.noSleeve) sleeve(sh, E, over);
    }
    if (a.hold) a.hold(H[0], H[1], aA);
  };
  // belly 0 … 1: a full stomach under the shirt. The shirt itself swells, one outline from shoulder to hem, and is gathered again at the hips; seen from the side it swells forwards
  const w = (D.sh + 14) * tw, hw = (D.hip + 12) * lerp(1, .84, v.k), bl = P.belly ? P.belly * (1 + .025 * Math.sin((P.t || 0) * 3)) : 0, by = shY + D.tor * .69, bs = sx => w * .92 + bl * 27 * lerp(1, sx === v.d ? 1.8 : .1, v.k);
  const flank = q => [[q * lerp(w * .9, bs(q), .5), shY + D.tor * .42], [q * bs(q), by], [q * lerp(hw, bs(q), .74), shY + D.tor * .94], [q * (hw + 5), hipY + 13], [q * (hw + 1), hipY + 27]];
  const tor = bl ? sp([[-30, shY - 6], [-w * .86, shY + 16], ...flank(-1), [0, hipY + 34], ...flank(1).reverse(), [w * .86, shY + 16], [30, shY - 6]]) : sp([[-30, shY - 6], [-w * .86, shY + 16], [-w * .92, shY + D.tor * .55], [-hw, hipY + 20], [0, hipY + 28], [hw, hipY + 20], [w * .92, shY + D.tor * .55], [w * .86, shY + 16], [30, shY - 6]]);
  const both = sx => { if ((sx < 0 ? armB : armF).hide) return; const ov = !P.back && !P.only && front(sx); sx < 0 ? arm(shB, armB, -1, ov) : arm(shF, armF, 1, ov); };
  if (P.only === 'arms' || P.only === 'hands') { both(-1); both(1); pop(); pop(); S.amp = amp0; return; }
  // an arm goes behind the body only if it is the far one and its hand is not in front of the chest (or if it says so)
  const front = sx => { const a = sx < 0 ? armB : armF; if (a.back) return false; if (sx === aorder[1] || v.k < .1) return true; if (profile_ && !a.front && !a.cup) return false; if (a.front || a.cup || !profile_ && (a.hold || a.behind)) return true; const { hp } = place(sx < 0 ? shB : shF, a, sx); return Math.abs(hp[0]) < D.sh * .9 && hp[1] < hipY - 10 || a.h[1] < 20 && a.h[0] * sx < 40; };
  if (P.noArms) { /* drawn later, over the desk */ } else if (P.back) { both(-1); both(1); } else for (const sx of aorder) if (!front(sx)) both(sx);
  // torso
  const sd = P.back ? 1 : v.b < -.5 ? 1 : -1;   // sd: the side in shadow is the one turned away
  if (P.under) P.under(P, D); const shadeT = c => flat(sp([[sd * (w + 20), shY - 20], [sd * w * .54, shY], [sd * w * .58, hipY + 45], [sd * (w + 20), hipY + 50]]), c);
  if (isT) {
    shape(tor, { fill: P.tunic ?? C.vestT, shade: () => { shadeT(P.tunicS ?? C.vestTs); if (!P.back && !P.tunic) flat([[-36 + bx * .5, shY - 20], [40 + bx * .5, shY - 20], [6 + bx, shY + 108]], C.shirtT); } });
    if (!P.back && !P.tunic) {
      push(); translate(bx, 0); stroke([[-36, shY - 2], [6, shY + 108], [6, hipY + 26]], 5); stroke([[40, shY - 2], [6, shY + 108]], 5);
      shape([[-8, shY + 8], [16, shY + 8], [20, shY + 78], [5, shY + 98], [-9, shY + 78]], { fill: C.tie, lw: 5 }); shape(rr(-9, shY - 2, 27, 20, 5), { fill: C.tie, lw: 5 });
      for (const k of [132, 164, 196]) dot(16, shY + k, 4.5, '#e9c9a0'); pop();
      if (v.k < .6) { shape(rr(-w * .72, shY + 72, 34, 8, 3), { fill: C.vestTs, lw: 4 }); shape(rr(-w * .72 + 8, shY + 48, 9, 28, 4), { fill: '#fff', lw: 4 }); }   // chalk in the pocket
    }
  } else {
    // the shade of a round belly runs down the dark side and on under it, thinner and thinner; the hem below it lies in its shadow
    const o = bs(sd), n = bs(-sd), shadeB = c => flat(sp([[sd * (w + 24), shY - 20], [sd * w * .56, shY], [sd * w * .6, shY + D.tor * .36], [sd * o * .74, by - 8], [sd * o * .62, by + 24], [sd * o * .2, hipY - 4], [-sd * n * .4, hipY - 5], [-sd * n * .8, by + 26], [-sd * (n + 8), by + 14], [-sd * n * .9, hipY + 60], [sd * o * .9, hipY + 60], [sd * (o + 30), by]]), c);
    shape(tor, { fill: P.tunic ?? U.shirt, shade: () => { (bl ? shadeB : shadeT)(P.tunicS ?? U.shirtS); if (P.tunic) return; U.hem?.(P, D, hw); if (P.back) U.back?.(P, D); else U.chest?.(P, D, bx, v); } });
    if (bl) st(sp([[-(hw + 3), hipY + 7], [-hw * .6, hipY + 15], [2, hipY + 18], [hw * .6, hipY + 15], [hw + 3, hipY + 7]], false), INK, 4);   // where the belly ends and the hem begins
    if (!P.tunic && !P.back) { push(); translate(bx, 0); if (U.placket) U.placket(shY); else { shape(rr(-9, shY + 14, 26, 70, 4), { fill: C.blue, lw: 4.5 }); dot(4, shY + 36, 3.5, '#fff'); dot(4, shY + 60, 3.5, '#fff'); } pop(); if (P.stain) { push(); if (U.chest) translate(-7 * tw, 27);   // below the print of the faculty's shirt
      shape(sp([[-48, shY + 96], [-22, shY + 78], [4, shY + 98], [16, shY + 126], [-14, shY + 142], [-44, shY + 128]].map(([x, y]) => [x * tw, y])), { fill: '#c98f55', lw: 0.01, stroke: false }); dot(26 * tw, shY + 140, 6, '#c98f55'); dot(-52 * tw, shY + 146, 4, '#c98f55'); pop(); } }
  }
  if (P.emblem) P.emblem(P, D);
  // neck
  shape(noodle([2, shY + (P.back ? -10 : 8)], [4, shY - 26], 0, 34, 34), { fill: skin, lw: 5.5, shade: () => flat(rect(-40, shY - 24, 80, 14), skinS) });
  if (P.back && P.tunic && !P.collar && !P.cape) shape(rr(-32, shY - 14, 68, 26, 10), { fill: P.collarB ?? P.tunic, lw: 5 });
  if (!P.tunic || P.collar) {
    if (isT) { if (!P.back) { shape([[-32, shY - 8], [-4, shY + 6], [-16, shY + 26], [-38, shY + 8]], { fill: C.shirtT, lw: 5 }); shape([[38, shY - 8], [12, shY + 6], [24, shY + 26], [44, shY + 8]], { fill: C.shirtT, lw: 5 }); } else shape(rr(-34, shY - 12, 72, 22, 8), { fill: C.shirtT, lw: 5 }); }
    else if (P.back) shape(rr(-36, shY - 12, 74, 26, 9), { fill: U.collar, lw: 5, shade: () => U.stripe && flat(rect(-60, shY + 2, 120, 5.5), U.stripe) });
    else if (U.neck && !P.collar) U.neck(shY);
    else for (const [a, b, c, d] of [[-34, 0, -14, -46], [40, 8, 22, 52]]) shape([[a, shY - 12], [b, shY + 10], [c, shY + 36], [d, shY + 10]], { fill: U.collar, lw: 5, shade: () => {   // the line runs beside the outer edge of the flap
      if (!U.stripe) return; const x = c - d, l = Math.hypot(x, 26), n = [26 / l * Math.sign(x), -Math.abs(x) / l], e = (u, w) => [lerp(d, c, u) + n[0] * w, shY + lerp(10, 36, u) + n[1] * w]; flat([e(-.5, 5), e(1.5, 5), e(1.5, 10.5), e(-.5, 10.5)], U.stripe); } });
  }
  // arms raised past the chin go up beside the head, not across the face (say front: true for a hand that must cover it)
  const high = sx => { const a = sx < 0 ? armB : armF; return !a.front && !a.cup && a.h[1] * (isT ? 1.25 : 1) < -112; };
  if (!P.back && !P.noArms) for (const sx of aorder) if (front(sx) && high(sx)) both(sx);
  // head
  push(); translate(...headAt); rotate(hr); scale(hsc);
  const sipping = P.strawOnly || [armF, armB].some(a => a.cup && (a.cup.k ?? 0) > .93); HEAD[who](sipping ? { ...P, sipping } : P); if (P.hat) P.hat(P);
  if (P.sweat != null) { const u = P.sweat % 1; sweat(-104, -40 + u * 46, 1.1); sweat(110, -60 + ((u + .5) % 1) * 46, .9); }
  pop();
  if (P.strawOnly) { const [dx, dy, tea] = P.strawOnly.length ? P.strawOnly : [34, 66]; straw(mouthAt[0] + dx, mouthAt[1] + dy, mouthAt[0], mouthAt[1], 13, tea); }   // [dx, dy, tea]: where it comes from, for a cup held away from the chest
  if (P.mid) P.mid(P, D);
  if (!P.back && !P.noArms) for (const sx of aorder) if (front(sx) && !high(sx)) both(sx);
  if (P.over) P.over(P, D);
  pop(); pop(); S.amp = amp0;
}
function slipper(x, y, len = 1) {   // honeycomb plastic slippers
  const L = lerp(.62, 1, len), q = a => a.map(([a, b]) => [x + a * L, y + b]); shape(sp(q([[-30, 20], [-28, 8], [46, 8], [52, 21]])), { fill: C.slipS });
  shape(sp(q([[-18, 14], [-14, -8], [14, -14], [44, 4], [50, 14]])), { fill: C.slip }); for (const [a, b] of [[-2, -2], [11, -4], [24, 1], [5, 7], [18, 7], [31, 8]]) dot(x + a * L, y + b, 3.4, '#8d7430');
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
