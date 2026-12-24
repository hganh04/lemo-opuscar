// act.js — acting: pose to pose with anticipation, overshoot and overlap (eyes lead, head follows, arms drag), walks, runs, falls
import { clamp, lerp, ss, eo, ei, hash, TAU } from '/core/lib.js';
export const q = t => Math.floor(t * 12 + 1e-6) / 12;
export const snap = u => u <= 0 ? 0 : u >= 1 ? 1 : u < .2 ? -.11 * Math.sin(u / .2 * Math.PI) : 1 - Math.exp(-5.4 * (u - .2) / .8) * Math.cos(6.6 * (u - .2) / .8) * (1 - (u - .2) / .8 * .9) - .0;
export const EASE = { snap, soft: ss, out: eo, in: ei, lin: u => clamp(u) };
export function mixP(a, b, k) {
  if (a === b) return b; if (typeof a === 'number' && typeof b === 'number') return lerp(a, b, k);
  if (Array.isArray(a) && Array.isArray(b)) return b.map((x, i) => mixP(a[i] ?? x, x, k));
  if (a && b && typeof a === 'object' && typeof b === 'object') { const o = {}; for (const n of new Set([...Object.keys(a), ...Object.keys(b)])) o[n] = n in a && n in b ? mixP(a[n], b[n], k) : k > .5 ? b[n] : a[n]; return o; }
  return k > .5 ? b : a;
}
const REST = { armL: { h: [-16, 128], bend: -12 }, armR: { h: [16, 128], bend: 12 }, lean: 0, headTilt: 0, look: [0, 0], brow: 0, browUp: 0, lid: 0, turn: .3, bob: 0, eyeS: 1, sq: 1, mouth: { o: 0, sm: .3, w: 1, skew: 0 } };
// keys: [[time, pose, seconds = .42, ease = 'snap'], …]; every pose is the change against the one before it
function at(t, keys, rest) { let P = { ...REST, ...rest, ...keys[0][1] }; P.mouth = { ...REST.mouth, ...(rest?.mouth || {}), ...(keys[0][1].mouth || {}) }; for (let i = 1; i < keys.length; i++) { const [t0, K, d = .42, e = 'snap'] = keys[i]; if (t < t0) break; const N = { ...P, ...K, mouth: { ...P.mouth, ...(K.mouth || {}) } }; P = mixP(P, N, EASE[e]((t - t0) / d)); } return P; }
export function act(t, keys, rest = {}) {
  const T = q(t), b = at(T, keys, rest), e = at(T + .09, keys, rest), h = at(T - .03, keys, rest), a = at(T - .07, keys, rest);
  return { ...b, look: e.look, lid: e.lid, brow: e.brow, browUp: e.browUp, eyeS: e.eyeS, headTilt: h.headTilt - (b.lean - h.lean) * .8, turn: h.turn, armL: a.armL, armR: a.armR };
}
// one stride = 2π of phase. Returns legs, arms, bob, lean
export function walkP(ph, { amp = 30, lift = 18, arms = 1 } = {}) {
  const s = Math.sin(ph), c = Math.cos(ph); return { legL: [s * amp, -Math.max(0, c) * lift, Math.max(0, c) * 14], legR: [-s * amp, -Math.max(0, -c) * lift, Math.max(0, -c) * 14], bob: -Math.abs(s) * 8, ...(arms ? { armL: { h: [-16 - s * 34 * arms, 122 - Math.abs(s) * 12], bend: -18 }, armR: { h: [16 + s * 34 * arms, 122 - Math.abs(s) * 12], bend: 18 } } : {}) };
}
export function runP(ph, { dir = 1 } = {}) {
  const s = Math.sin(ph), c = Math.cos(ph); return { legL: [s * 78, -Math.max(0, c) * 62 - 6, 24 + Math.max(0, c) * 34], legR: [-s * 78, -Math.max(0, -c) * 62 - 6, 24 + Math.max(0, -c) * 34], bob: -Math.abs(c) * 26, lean: .2 * dir + .04 * s, headTilt: -.1 * dir, armL: { h: [-s * 66, 58 - Math.abs(s) * 18], bend: -44, pose: 'fist' }, armR: { h: [s * 66, 58 - Math.abs(s) * 18], bend: 44, pose: 'fist' }, sq: 1 + .04 * Math.abs(c) };
}
// arms and legs of somebody thrown about in the air
export const flail = (t, k = 1, n = 0) => { const a = q(t) * 17 + n * 2; return { armL: { h: [-88, -40 + Math.sin(a) * 60 * k], bend: -26, pose: 'open' }, armR: { h: [88, -40 + Math.sin(a + 1.7) * 60 * k], bend: 26, pose: 'open' }, legL: [-26 + Math.sin(a + .6) * 26 * k, -24, 18], legR: [30 + Math.sin(a + 2.4) * 26 * k, -8, 18], headTilt: Math.sin(a * .5) * .12 }; };
export const land = (t, t0) => { const u = t - t0; return u < 0 || u > .7 ? 1 : 1 - .26 * Math.exp(-u * 7.5) * Math.cos(u * 25); };
export const shiver = (t, a = 1) => (hash(Math.floor(t * 24)) - .5) * a;
