// sign.js — the signature of the series: at the end of every film the duck hops in, quacks once, and wears a tag that fits that film.
//   import { vitKy } from './engine/sign.js'; vitKy({ tag: 'CON NỢ\nSỐ 5', x: 760, y: 1660 });
// tag: one or two lines (\n), ≤ 9 letters a line. in: seconds before the end (or t0: a time), out: when it goes (default: with the film). x, y: its feet; s: size; pose: options of vit() (happy, closed, sad: -1 is cross, wings, legs …)
// swim: it floats instead of standing. drop: it falls in from above. The quack is the sound event 'vitQuac' (audio/foley.py).
import { K, X, clamp, lerp, eo, back, seg, reset, push, pop, translate, scale, rotate, flat, ell, st, INK, alpha } from './kit.js'; import { vit } from './cast1.js';
let D = null; const T = o => o.t0 ?? (o.dur ?? X.DUR) - (o.in ?? 2);
export function vitKy(o) { D = o; X.sign = signAt; X.signEv = () => [{ type: 'vitQuac', t: +(T(o) + .44).toFixed(3), v: o.v ?? 1 }, { type: 'pop', t: +(T(o) + .02).toFixed(3), v: .6 }]; }
export function signAt(t) {
  if (!D) return; const o = D, t0 = T(o), u = t - t0; if (u < 0 || t >= (o.out ?? 1e9)) return; const { x = 540, y = 1660, s = 2, a = -.12, pose = {} } = o;
  const j = clamp(u / .34), up = o.drop ? -(1 - j) * (y + 60) : (1 - j) * (1 - j) * (2100 - y + 260 * s) - Math.sin(j * Math.PI) * 120, land = u > .34 ? Math.exp(-(u - .34) * 11) * Math.cos((u - .34) * 26) : 0, q = u > .44 && u < .74 ? Math.sin((u - .44) / .3 * Math.PI) : 0, sw = u > .3 ? .2 * Math.exp(-(u - .3) * 2.6) * Math.sin((u - .3) * 13) : .16, tq = Math.floor(t * 12) / 12;
  reset(); if (!o.swim && j > .5) alpha(.22 * (j - .5) * 2, () => flat(ell(x, y + 6, 92 * s, 17 * s, 30), '#140c26'));
  push(); translate(x, y + up + (o.swim ? Math.sin(t * 2.4) * 9 : 0)); scale(1 + .09 * land, 1 - .11 * land); if (o.swim) rotate(.03 * Math.sin(t * 1.9)); const bl = !pose.closed && !pose.happy && (u % 1.5 > 1.28 && u % 1.5 < 1.38); vit(0, 0, s, { a, t, look: [0, 0], ...pose, closed: pose.closed || bl, wings: Math.max(pose.wings ?? 0, j < 1 ? .8 * (1 - j) + .3 : .5 * q), o: q, neck: 1 + .22 * q, tag: o.tag, swing: sw, legs: !o.swim }); pop();
  if (o.swim) { reset(); for (const [d, w] of [[0, 112], [22, 74]]) st([...Array(13)].map((_, i) => [x + (i / 6 - 1) * w * s, y - 12 * s + d + Math.sin(i * 1.1 + t * 4) * 5]), '#d9d4ff', 7); }
}
