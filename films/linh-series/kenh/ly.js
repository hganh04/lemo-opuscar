// ly.js — the sign of the channel "Sai Một Ly": a cup of milk tea that tips over, with a pen for a straw
import { TAU, lerp } from '/core/lib.js'; import * as Tn from '../engine/toon.js'; import { C, eye, mouth } from '../engine/chars.js';
const { INK, shape, flat, sp, st, group, ell, arc, rr, rect, dot, alpha } = Tn, PI = Math.PI;
export const BLUE = '#2b3f9b', BLUE2 = '#3550b8', NAVY = '#1d2b73', YEL = '#ffd23f', YELS = '#e9a91c', CREAM = '#fff6dd', RED = '#e0341f';
// a fountain pen lying along x: the nib's tip at 0,0, the barrel runs to the right
export function pen(L, w = 60, { lw = 16, col = YEL, colS = YELS, cap = true } = {}) {
  const n = w * 1.5;
  shape([[n + w * .34, -w * .36], [n + w * .34, w * .36], [n - w * .1, w * .36], [n - w * .1, -w * .36]], { fill: '#3a2f55', lw });
  shape(sp([[0, 0], [n * .34, -w * .3], [n * .8, -w * .5], [n, -w * .34], [n, w * .34], [n * .8, w * .5], [n * .34, w * .3]], true, 5), { fill: '#f3f1fb', lw, shade: () => flat(rect(-20, w * .12, n + 40, w), '#bdb8d8') });
  st([[n * .16, 0], [n * .62, 0]], INK, lw * .5); dot(n * .66, 0, w * .1);
  shape(rr(n + w * .3, -w / 2, L - n - w * .3, w, w * .2), { fill: col, lw, shade: () => { flat(rect(0, w * .14, L * 2, w), colS); flat(rect(0, -w * .34, L * 2, w * .14), '#fff0a8'); } });
  shape(rect(n + w * .3, -w / 2, w * .34, w), { fill: '#fff', lw: lw * .8, shade: () => flat(rect(0, w * .14, L * 2, w), '#cfc9e4') });
  if (cap) shape(rr(L - w * .3, -w / 2, w * .3, w, w * .14), { fill: RED, lw: lw * .8 });
}
// the cup. 0,0 = its middle, 1 unit = 1 px at s 1 (body 430 high). a: how far it tips; the tea stays level
export function ly(a, { own = a, lw = 18, level = .74, face, label, back, lid = true, pearls = 9 } = {}) {
  const B = [[-178, -190], [178, -190], [132, 238], [-132, 238]];
  group(0, 0, own, 1, 1, () => {   // own: the turn still to be made, when what it hangs on has turned already
    if (lid) shape(arc(0, -196, 176, 118, PI, TAU, 30), { fill: '#dfeaf6', lw, shade: () => { flat(rect(60, -400, 200, 260), '#b9cbe6'); flat(sp([[-120, -230], [-92, -280], [-60, -296], [-84, -256], [-98, -222]]), '#ffffff'); } });
    back?.();
    shape(B, { fill: '#f4f7fb', lw, shade: () => {
      const yl = 238 - 430 * level;
      group(0, 0, -a, 1, 1, () => { flat(rect(-600, yl, 1200, 1200), C.tea); flat(rect(-600, yl, 1200, 22), '#efc596'); });
      flat([[90, -300], [260, -300], [260, 400], [52, 400]], 'rgba(80,30,20,.2)');
      const d = Math.sign(a) || 1, P = []; for (let r = 0, i = 0; i < pearls; r++) for (let k = 0; k < 4 - (r > 1 ? r - 1 : 0) && i < pearls; k++, i++) P.push([d * (96 - k * 60 - (r % 2) * 28) + (d > 0 ? 0 : 0), 202 - r * 50]);
      for (const [x, y] of P) { if (Tn.zoom() < .6) { dot(x, y, 28, C.pearl); dot(x - 9, y - 10, 6, '#cbb9b3'); continue; } shape(ell(x, y, 27, 27, 20), { fill: C.pearl, stroke: false }); flat(ell(x - 9, y - 10, 7, 5, 10), 'rgba(255,255,255,.7)'); }
      flat([[-150, -220], [-112, -220], [-84, 260], [-116, 260]], 'rgba(255,255,255,.5)');
    } });
    label?.(); face?.();
    shape(rr(-200, -222, 400, 50, 22), { fill: '#ffffff', lw, shade: () => flat(rect(-220, -194, 440, 40), '#c9d6ea') });
  });
}
export const rays = (cx, cy, R, a, b, n = 12, r0 = 0) => { flat(rect(cx - R, cy - R, 2 * R, 2 * R), a, { boil: 0 }); for (let i = 0; i < n; i++) { const c = r0 + i / n * TAU; flat([[cx, cy], [cx + Math.cos(c) * R * 1.5, cy + Math.sin(c) * R * 1.5], [cx + Math.cos(c + PI / n) * R * 1.5, cy + Math.sin(c + PI / n) * R * 1.5]], b, { boil: 0 }); } };
export { C, eye, mouth };
