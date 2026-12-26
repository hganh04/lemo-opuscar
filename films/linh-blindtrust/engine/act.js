// act.js — acting: pose to pose with anticipation, overshoot and overlap (eyes lead, head follows, arms drag), walks, runs, falls
import { clamp, lerp, ss, eo, ei, hash, TAU } from '/core/lib.js';
// bodies move on ones (24 drawings a second: the owner wants it as smooth as it can be); lips and the boil stay on twos
export const q = t => Math.floor(t * 24 + 1e-6) / 24, q12 = t => Math.floor(t * 12 + 1e-6) / 12;
// a small wind-up, a quick travel that still gets its in-betweens, a small overshoot, and rest
export const snap = u => u <= 0 ? 0 : u >= 1 ? 1 : u < .16 ? -.05 * Math.sin(u / .16 * Math.PI) : u < .72 ? 1.05 * ss((u - .16) / .56) : 1 + .05 * Math.cos((u - .72) / .28 * Math.PI / 2);
export const EASE = { snap, soft: ss, out: eo, in: ei, lin: u => clamp(u) };
export function mixP(a, b, k) {
  if (a === b) return b; if (typeof a === 'number' && typeof b === 'number') return lerp(a, b, k);
  if (Array.isArray(a) && Array.isArray(b)) return b.map((x, i) => mixP(a[i] ?? x, x, k));
  if (a && b && typeof a === 'object' && typeof b === 'object') { const o = {}; for (const n of new Set([...Object.keys(a), ...Object.keys(b)])) o[n] = n in a && n in b ? mixP(a[n], b[n], k) : k > .5 ? b[n] : a[n]; return o; }
  return k > .5 ? b : a;
}
const REST = { armL: { h: [-12, 140], pose: 'relax' }, armR: { h: [12, 140], pose: 'relax' }, lean: 0, headTilt: 0, look: [0, 0], brow: 0, browUp: 0, lid: 0, turn: .3, bob: 0, eyeS: 1, sq: 1, mouth: { o: 0, sm: .3, w: 1, skew: 0 } };
// keys: [[time, pose, seconds = .42, ease = 'snap'], …]; every pose is the change against the one before it
// (a hand needs three drawings to cross the picture, or it seems to jump: that is the .4)
function at(t, keys, rest) { let P = { ...REST, ...rest, ...keys[0][1] }; P.mouth = { ...REST.mouth, ...(rest?.mouth || {}), ...(keys[0][1].mouth || {}) }; for (let i = 1; i < keys.length; i++) { const [t0, K, d = .42, e = 'snap'] = keys[i]; if (t < t0) break; const N = { ...P, ...K, mouth: { ...P.mouth, ...(K.mouth || {}) } }; P = mixP(P, N, EASE[e]((t - t0) / (e === 'snap' ? Math.max(d, .4) : d))); } return P; }
export function act(t, keys, rest = {}) {
  const T = q(t), b = at(T, keys, rest), e = at(T + .09, keys, rest), h = at(T - .03, keys, rest), a = at(T - .07, keys, rest);
  return { ...b, look: e.look, lid: e.lid, brow: e.brow, browUp: e.browUp, eyeS: e.eyeS, headTilt: h.headTilt - (b.lean - h.lean) * .8, turn: h.turn, armL: a.armL, armR: a.armR };
}
// Walking and running: only the phase is said here (one stride = 2π); person() turns it into legs, feet, arms and lean for the side the body faces, seen from wherever the camera is.
// Spread the result first and your own arms after it: an arm you give replaces the swinging one.
export function walkP(ph, { amp = 34, lift = 24, arms = 1 } = {}) { const s = Math.abs(Math.sin(ph)); return { gait: { kind: 'walk', ph, amp, lift }, bob: -7 * (1 - s), ...(arms ? { armL: { auto: 1, h: [-14, 140] }, armR: { auto: 1, h: [14, 140] } } : {}) }; }
export function runP(ph) { return { gait: { kind: 'run', ph }, bob: -Math.abs(Math.sin(ph)) * 20, armL: { auto: 1, h: [-30, 60] }, armR: { auto: 1, h: [30, 60] } }; }
// arms and legs of somebody thrown about in the air
export const flail = (t, k = 1, n = 0) => { const a = q(t) * 15 + n * 2; return { armL: { h: [-96 - 14 * Math.cos(a), -58 + Math.sin(a) * 46 * k], pose: 'open' }, armR: { h: [96 + 14 * Math.cos(a + 1.7), -58 + Math.sin(a + 1.7) * 46 * k], pose: 'open' }, legL: [-20 + Math.sin(a + .6) * 22 * k, -26 - 14 * Math.cos(a + .6)], legR: [22 + Math.sin(a + 2.4) * 22 * k, -22 - 14 * Math.cos(a + 2.4)], headTilt: Math.sin(a * .5) * .1 }; };
export const land = (t, t0) => { const u = t - t0; return u < 0 || u > .7 ? 1 : 1 - .26 * Math.exp(-u * 7.5) * Math.cos(u * 25); };
export const shiver = (t, a = 1) => (hash(Math.floor(t * 24)) - .5) * a;
