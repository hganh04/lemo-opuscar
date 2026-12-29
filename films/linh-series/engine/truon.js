// truon.js — somebody crawling low on elbows and knees, from the side, to the right, with the bones of the cast (big head, short arms and legs). truon(P, x, y, s, ph)
// P as for person() (face, words, look); (x, y) is the floor under the hip; ph in cycles, one cycle = left and right once. The elbow that is down stays where it is on the floor while the body comes over it: move the floor by tien(ph).
import * as Tn from './toon.js'; import { C, DIM, HEAD, SKIN, hand, armLimb, limb, sweat } from './chars.js'; import { shirtOf } from './uniform.js';
const { S, push, pop, translate, rotate, scale, shape, fillOnly, ell, noodle, st, flat, sp } = Tn, lerp = (a, b, k) => a + (b - a) * k, cl = x => Math.max(0, Math.min(1, x)), ss = k => k * k * (3 - 2 * k), PI = Math.PI;
const ST = .6, FW = 50, BK = -42, V = (FW - BK) / ST;   // the share of a cycle an elbow is down, how far in front of the shoulder it lands, how far behind it leaves
const nhip = ph => ph - .034 * Math.sin(4 * PI * ph);    // two pulls in a cycle: a surge, then a short rest
export const BUOC = V, tien = ph => V * nhip(ph);        // how far the body has come, in units of the figure
const buoc = p => { p = ((p % 1) + 1) % 1; if (p < ST) return { d: lerp(FW, BK, p / ST), up: 0, w: Math.min(1, Math.sin(p / ST * PI) * 1.6) }; const k = (p - ST) / (1 - ST); return { d: lerp(BK, FW, ss(k)), up: Math.sin(k * PI), w: 0 }; };
const pose = (who, ph) => {
  const D = DIM[who] ?? DIM.extra, q = nhip(ph), n = buoc(q), f = buoc(q + .5), kn = buoc(q + .5), kf = buoc(q), L = D.a1 + 4, h = o => Math.sqrt(Math.max(400, L * L - o.d * o.d)), w = n.w + f.w || 1, sy = -(12 + (h(n) * n.w + h(f) * f.w) / w), roll = Math.sin(2 * PI * q), hy = -53 - 5 * Math.cos(4 * PI * q + .6), len = D.tor * .84;
  const C_ = [Math.sqrt(Math.max(1, len * len - (sy - hy) ** 2)), sy - 4], hd = [C_[0] + D.neck * .84, C_[1] - 74 + 3 * roll]; return { D, n, f, kn, kf, sy, hy, C_, hd, roll, q };
};
export const dauTruon = (ph, x, y, s, who = 'linh') => { const { hd } = pose(who, ph); return [x + hd[0] * s, y + hd[1] * s]; };
export function truon(P, x, y, s = 1, ph = 0) {
  const who = P.who, U = shirtOf(P), [skin, skinS] = P.skinCol ?? SKIN[who], pant = P.pants ?? C.pants, pantS = P.pantsS ?? C.pantsS, amp0 = S.amp, { D, n, f, kn, kf, hy, C_, hd, roll } = pose(who, ph); S.amp = amp0 * .5; push(); translate(x, y); scale(s);
  fillOnly(ell(70, 4, 190, 17, 30), 'rgba(40,4,24,.24)', { boil: 0 }); fillOnly(ell(C_[0] + 70, 12, 120, 12, 24), 'rgba(40,4,24,.2)', { boil: 0 });
  const chan = (k, dy, col) => {   // hip, a knee on the floor that is pulled up and pushes back, a shin that follows, the toes behind
    const A = [6, hy + 14 + dy * .4], K = [k.d * 1.02 - 14, -20 + dy - 12 * k.up], a = lerp(.02, .22, cl((k.d + 42) / 92)) + .34 * k.up, F = [K[0] - Math.cos(a) * 58, K[1] + 4 - Math.sin(a) * 58 * .6]; limb(A, K, F, 60, 50, 40, col);
    const u = [F[0] - K[0], F[1] - K[1]], l = Math.hypot(...u) || 1, ax = u[0] / l, ay = u[1] / l, W = (p, q) => [F[0] + ax * p + ay * q, F[1] + ay * p - ax * q];   // p along the shin, q to the floor
    shape(sp([W(-6, -23), W(14, -24), W(24, -10), W(25, 14), W(16, 33), W(2, 33), W(-4, 12)], true, 4), { fill: P.boots ?? C.shoe, boil: .4, shade: () => flat([W(17, -40), W(40, -40), W(40, 50), W(15, 50)], P.boots ? '#1b1426' : C.shoeS) }); };
  const tay = (o, sh, dy, far) => {
    const E = [sh[0] + o.d, -13 + dy - 30 * o.up], a = lerp(.03, -.42, o.up), r = 21, H = [E[0] + Math.cos(a) * (D.a2 - 2), E[1] + Math.sin(a) * (D.a2 - 2)], W0 = [H[0] - Math.cos(a) * r * .8, H[1] - Math.sin(a) * r * .8], L = armLimb(sh, E, W0, 42, 34, 23, far ? skinS : skin, skinS), dx = E[0] - sh[0], dy_ = E[1] - sh[1], l = Math.hypot(dx, dy_) || 1, vx = dx / l, vy = dy_ / l, m = Math.min(l * .7, 48), M = [sh[0] + vx * m, sh[1] + vy * m];
    L.ink(); hand(H[0], H[1], a, r, far ? skinS : skin, o.up > .15 ? 'open' : 'relax', 5.5, -1, { ink: () => {}, paint: () => L.paint() });
    const cap = Array.from({ length: 13 }, (_, i) => { const t = Math.atan2(vx, -vy) + i / 12 * PI; return [sh[0] + Math.cos(t) * 30, sh[1] + Math.sin(t) * 30]; }), band = (p, q, col) => flat([[p, 60], [p, -60], [q, -60], [q, 60]].map(([b, w]) => [M[0] - vx * b + vy * w, M[1] - vy * b - vx * w]), col);
    shape([[sh[0] - vy * 30, sh[1] + vx * 30], ...cap, [sh[0] + vy * 30, sh[1] - vx * 30], [M[0] + vy * 26, M[1] - vx * 26], [M[0] - vy * 26, M[1] + vx * 26]], { fill: far ? U.shirtS : U.sleeve, boil: .4, shade: () => { band(11, -30, U.cuff); if (U.stripe) band(14, 7.5, U.stripe); } });
    if (!far) { const c = cap.slice(3, -3); st(c, U.shirt, 9); st(c, U.seam ?? U.shirtS, 3); } };   // sewn to the shirt: a seam, no ring of ink
  chan(kf, -12, pantS); tay(f, [C_[0] + 18, C_[1] + 8], -11, true);
  // seat and back: one round loaf, higher where the elbow holds it
  const g = [C_[0], C_[1] - hy], gl = Math.hypot(...g), ux = g[0] / gl, uy = g[1] / gl, on = (u, v) => [ux * u - uy * v, hy + uy * u + ux * v], r = 5 * roll;
  shape(sp([on(-46, -6), on(-34, -42), on(4, -56 + r), on(46, -50), on(52, 46), on(10, 50), on(-32, 34)], true, 5), { fill: pant, shade: () => flat([on(-90, 16), on(120, 20), on(120, 90), on(-90, 90)], pantS) });
  shape(sp([on(26, -53 + r), on(gl * .55, -58), on(gl - 4, -57), on(gl + 34, -40), on(gl + 44, 0), on(gl + 26, 40), on(gl - 14, 52), on(gl * .5, 53), on(28, 50), on(18, 0)], true, 5), { fill: U.shirt, shade: () => { flat(sp([on(-10, 20), on(gl * .5, 14 - r), on(gl + 70, 20), on(gl + 70, 110), on(-10, 110)]), U.shirtS); if (U.stripe) st(sp([on(36, -70), on(27, 0), on(38, 66)], false), U.stripe, 6); st(sp([on(gl * .42, -34), on(gl * .42 + 10, -12), on(gl * .42 + 4, 12)], false), U.shirtS, 5); } });
  chan(kn, 10, pant);
  { const N = on(gl + 26, -20), h2 = [hd[0] - 14, hd[1] + 40]; shape(noodle(N, h2, 0, 46, 44), { fill: skinS, boil: .4 }); shape(sp([on(gl + 8, -60), on(gl + 38, -50), on(gl + 52, -14), on(gl + 40, 20), on(gl + 18, 12), on(gl + 14, -24)], true, 4), { fill: U.collar, lw: 5, boil: .4, shade: () => U.stripe && st(sp([on(gl + 30, -58), on(gl + 44, -14), on(gl + 32, 26)], false), U.stripe, 6) }); }
  push(); translate(hd[0], hd[1]); rotate((P.headTilt || 0) + .035 * roll); scale(D.head * (P.headS ?? 1)); HEAD[who](P); if (P.hat) P.hat(P); if (P.sweat != null) { const u = P.sweat % 1; sweat(-104, -40 + u * 46, 1.1); } pop();
  if (globalThis.RIG) RIG.push([who + '~', 'armR', n.d * s, (-13 - C_[1]) * s, (n.d + D.a2) * s, (-13 - C_[1]) * s, 1]);
  tay(n, [C_[0] + 2, C_[1] + 18], 9, false); pop(); S.amp = amp0;
}
