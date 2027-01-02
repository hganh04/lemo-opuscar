// core.js — what every episode shares: voices to mouths, figures that live, cameras on rails, captions word by word, titles, the frame itself
import { clamp, lerp, seg, ss, eo, ei, eio, back, hash, track, TAU } from '/core/lib.js';
import * as Tn from './toon.js'; import * as F from './film.js'; import * as R from './room.js';
import { person } from './chars.js'; import { nowIn } from './uniform.js'; import { act, q, q12, mixP, EASE } from './act.js';
const { W, H, INK, push, pop, translate, rotate, scale, reset, shape, fillOnly, text, rr, st, sp } = Tn;
export { q };
export const BG = z => `400 ${z}px Bungee`, BA = z => `800 ${z}px "Baloo 2"`, VT = z => `400 ${z}px VT323`;
const J = async (f, d) => { try { const r = await fetch(f); if (r.ok) return await r.json(); } catch (e) { } return d; };
export const X = { LINE: {}, DURS: {}, LIPS: {}, WORDS: {}, SH: {}, VO: {}, DUR: 1, TX: [] };
export async function load(PLAN) {
  const L = await J('lines.json', []); X.LINE = Object.fromEntries(L.map(l => [l.id, l])); X.DURS = await J('voice/dur.json', {}); X.LIPS = await J('voice/lips.json', {}); X.WORDS = await J('voice/words.json', {});
  for (const l of L) X.DURS[l.id] ??= +(capOf(l).length * .06 + .3).toFixed(2);
  const fr = x => Math.round(x * 24) / 24; let t = 0;
  for (const [id, world, o] of PLAN) {   // shots laid end to end from the lengths of the recorded lines; o.at: {line: seconds after the previous one ends}
    const t0 = t; let u = t0 + (o.pre || 0); for (const v of o.vo || []) { u += (o.at?.[v] ?? 0); X.VO[v] = fr(u); u = X.VO[v] + X.DURS[v] + (o.gap ?? .22); } if (o.vo?.length) u -= (o.gap ?? .22);
    t = fr(Math.max(u + (o.post || 0), t0 + (o.min || 0))); X.SH[id] = { id, world, t0, t1: t, d: t - t0 };
  }
  X.DUR = t; for (const f of ['800 50px "Baloo 2"', '700 50px "Baloo 2"', '400 60px Bungee', '400 40px VT323']) await document.fonts.load(f, 'Ắếợ');
}
export const capOf = l => l.cap || l.say, vo = id => X.VO[id], vEnd = id => X.VO[id] + X.DURS[id], inV = (id, u) => X.VO[id] + X.DURS[id] * u;
export const shotAt = t => Object.values(X.SH).find(s => t >= s.t0 && t < s.t1) || Object.values(X.SH).at(-1);
export const popS = (t, t0, d = .24, s = 2) => t < t0 ? 0 : back(clamp((q(t) - t0 + .083) / d), s);

// ———————————————— figures ————————————————
const ALIAS = {}; export const alias = (a, b) => { ALIAS[a] = b; };
export function talk(who, t) {
  const tq = q12(t);
  for (const [id, t0] of Object.entries(X.VO)) { const w = X.LINE[id].who; if ((ALIAS[w] || w) !== who) continue; const D = X.DURS[id];
    if (tq >= t0 - .02 && tq < t0 + D) { const k = Math.max(0, Math.floor((tq - t0) * 24)), L = X.LIPS[id], av = (A, r) => { let s = 0, n = 0; for (let i = -r; i <= r; i++) { s += A[k + i] ?? 0; n++; } return s / n; };
      // four clean mouth shapes, chosen from the smoothed voice: a mouth that follows every wobble of the signal looks broken
      const v = L ? av(L.o, 1) : .5 + .5 * Math.sin(tq * 21), o = v < .13 ? 0 : v < .4 ? .3 : v < .72 ? .62 : 1, b = L ? av(L.b, 3) : .5; return { on: true, id, o, w: (b > .4 ? 1.1 : .86) - (o === 1 ? .06 : 0), t0, k: ss(clamp(Math.min((tq - t0) / .25, (t0 + D - tq) / .25))) }; } }
  return { on: false, o: 0, w: 1, k: 0 };
}
const SEED = { linh: 3, khoa: 17, minh: 26, thay: 9, ship: 33, extra: 5, sau: 12, yen: 21, vy: 8, ma: 7, young: 14, chu: 28 }, BL = { linh: 34, khoa: 41, minh: 37, thay: 46, ship: 39 };
// free hands move from pose to pose and rest there; they never wave about on a sine
const GEST = [[34, 92], [60, 36], [44, 70], [68, 8], [40, 84], [62, 46]], HANG = [12, 140];
function gesture(tq, t0, off, side, k) { const P = .82, i = Math.floor((tq - t0) / P), u = ss(clamp(((tq - t0) / P - i) / .36)), g_ = n => n < 0 ? HANG : GEST[(n + off) % GEST.length], a = mixP(g_(i - 1), g_(i), u), r = mixP(HANG, a, k); return { h: [side * r[0], r[1]], pose: k > .4 ? 'open' : 'relax' }; }
// o: a pose (often from act()). still: a deliberate freeze. loud: how wide the mouth goes. mute: do not speak even if there is a line
export function fig(who, t, o = {}) {
  const off = SEED[who] ?? 5, tq = q(t), m = o.mute ? { on: false, o: 0, w: 1, k: 0 } : talk(who, t), live = o.still ? 0 : 1, M = o.mouth || {}, k = Math.floor(t * 12) + off, n = BL[who] ?? 40;
  const w1 = Math.sin(tq * 1.4 + off), w3 = Math.sin(tq * .9 + off), P = { who, t, ...o }, G = m.on && live && !o.noGest && !o.gait ? m.k : 0;
  P.blink = !o.happy && !o.noBlink && !o.still && (k % n === 0 || k % n === 1);
  const free = a => !a || (a.h && !a.hide && Math.abs(a.h[0]) < 26 && a.h[1] > 108 && !a.hold && !a.behind && !a.cup && !a.back);
  if (G > 0 && !o.back && !o.sit && !o.kneel) { if (free(o.armL)) P.armL = gesture(tq, m.t0, off, -1, G); if (free(o.armR)) P.armR = gesture(tq, m.t0 - .3, off + 2, 1, G); }
  P.sq = (o.sq ?? 1) * (1 + live * .006 * Math.sin(tq * 2.4 + off)); P.lean = (o.lean || 0) + live * .01 * w1; P.turnHead = (o.turnHead || 0) + live * .035 * w3; P.turn = (o.turn ?? .3) + live * .035 * w3; if (o.dir == null) P.body = o.body ?? o.turn ?? .3;
  P.headTilt = (o.headTilt || 0) + (m.on ? live * m.k * .024 * Math.sin(tq * 2.6 + off) : 0);
  P.mouth = m.on ? { o: Math.min(1.2, m.o * (o.loud ?? 1.1)), w: m.w * (M.w && M.w > 1 ? M.w : 1), sm: (M.sm ?? .3) * (m.o > .5 ? .5 : .8), skew: (M.skew || 0) * .5 } : M; return P;
}
// the milk tea in somebody's hand. k 0: in front of the chest, 1: the straw between the lips (person() works out where that is). act() may go from CUP() to SIP(): the arm travels
export const CUP = (o = {}) => ({ h: [0, 0], pose: 'grip', cup: { k: 0, suck: 0, level: .7, ...o } }), SIP = (o = {}) => CUP({ k: 1, suck: 1, ...o });
export const seatOf = (who, P, y = 0) => { const [x, z] = R.SEAT(...R.MAIN[who]); return P.desk ? [R.actor(x, z, { ...P, sit: true, noArms: true }, y), { x, z: R.ROWS[0] + .1, draw: () => R.put(x, z, { ...P, sit: true, only: 'arms' }, y) }] : [R.actor(x, z, { ...P, sit: true }, y)]; };
export const mood = {   // the class
  idle: t => n => ({ look: [Math.sin(q(t) * .7 + n) * .3, 0] }), storm: t => n => ({ brow: .8, eyeS: 1.06, look: [-.8, 0], mouth: { sm: -.5 } }),
  gasp: (t, t0) => n => { const k = eo(seg(q(t), t0 + hash(n) * .12, t0 + .2 + hash(n) * .12)); return { eyeS: 1 + .2 * k, pupil: 5.5 - 1.5 * k, brow: k, browUp: k, mouth: { o: .75 * k, sm: -.2, w: .75 }, y: .05 * k * Math.exp(-seg(t, t0, t0 + 1) * 3), headTilt: (hash(n + 3) - .5) * .12 * k }; },
  cheer: t => n => { const a = Math.abs(Math.sin(q(t) * 8 + n)); return { happy: true, mouth: { o: 1, sm: 1, w: 1.2 }, y: .03 + a * .17, armR: { h: [84, -92 - a * 18], pose: hash(n) > .5 ? 'fist' : 'open' }, armL: { h: [-84, -96 - a * 14], pose: hash(n + 5) > .5 ? 'fist' : 'open' }, sq: 1 + a * .04 }; },
};

// ———————————————— cameras ————————————————
// {p: [x, y, z], at: [x, y, z], f, roll}. hh: how much the operator breathes; shake: pixels
export function shoot(t, c, { hh = 1, shake = 0, ox = 0, oy = 0 } = {}) {
  const h = F.hand(t, hh), dx = c.at[0] - c.p[0], dy = c.at[1] - c.p[1], dz = c.at[2] - c.p[2]; R.cam3(c.p[0] + h.x, Math.max(.06, c.p[1] + h.y), c.p[2], Math.atan2(dx, -dz) + h.yaw, Math.atan2(dy, Math.hypot(dx, dz)) + h.pitch, c.f ?? 1200, { roll: (c.roll || 0) + h.roll, shake, t, ox, oy });
}
export const rail = (t, keys) => { let c = keys[0][1]; for (let i = 1; i < keys.length; i++) { const [a] = keys[i - 1], [b, K, e = 'io'] = keys[i]; if (t >= b) c = { ...c, ...K }; else { if (t > a) c = mixP({ roll: 0, ...c }, { roll: 0, ...c, ...K }, (e === 'io' ? eio : e === 'soft' ? ss : e === 'out' ? eo : e === 'in' ? ei : EASE[e] || (u => u))((t - a) / (b - a))); break; } } return c; };
export const glide = (t, keys) => { const v = track(keys.map(([k, c]) => [k, [...c.p, ...c.at, c.f ?? 1200, c.roll || 0]]))(t); return { p: v.slice(0, 3), at: v.slice(3, 6), f: v[6], roll: v[7] }; };   // one smooth move through every key
export const vertigo = (tgt, dir, d0, d1, f0, k, o = {}) => { const d = lerp(d0, d1, k); return { p: [tgt[0] + dir[0] * d, tgt[1] + (dir[1] || 0) * d, tgt[2] + dir[2] * d], at: tgt, f: f0 * d / d0, ...o }; };   // the subject keeps its size, the world does not
export const orbit = (c, r, a, h, f = 1200, o = {}) => ({ p: [c[0] + Math.sin(a) * r, h, c[2] + Math.cos(a) * r], at: c, f, ...o });
export const hitShake = (t, t0, a = 26, k = 9) => t < t0 ? 0 : a * Math.exp(-(t - t0) * k);

// ———————————————— type ————————————————
export function lbl(id, str, x, y, o = {}) { const f = o.font || BA(50), g = Tn.g; g.setTransform(1, 0, 0, 1, 0, 0); g.font = f; const w = g.measureText(str).width, z = +f.match(/(\d+(?:\.\d+)?)px/)[1], [a, b] = Tn.tx(x, y), k = Tn.zoom(); text(o.show ?? str, x, y, { ...o, font: f }); const ax = o.align === 'left' ? 0 : -w * k / 2; if (id) X.TX.push({ id, text: str, x0: a + ax, y0: b - z * k / 2, x1: a + ax + w * k, y1: b + z * k / 2, ...(o.pass ? { pass: true } : {}) }); }
// a card that pops in: big Bungee on a plate
export function card(t, t0, str, x, y, { fill = '#fff6dd', ink = INK, size = 92, rot = -.03, t1 = 1e9, id, pad = 60, plate = true, outline, pass, d = .24 } = {}) {
  if (card.off) return;   // a cover has its own words
  const a = popS(t, t0, d) * (1 - ei(seg(t, t1 - .14, t1))); if (a <= 0) return; const g = Tn.g; g.setTransform(1, 0, 0, 1, 0, 0); g.font = BG(size); const ls = str.split('\n'), w = Math.max(...ls.map(l => g.measureText(l).width)) + pad * 2, h = ls.length * size * 1.12 + pad * .95;
  reset(); push(); translate(x, y); scale(a); rotate(rot); if (plate) shape(rr(-w / 2, -h / 2, w, h, 28), { fill, lw: 10 }); ls.forEach((l, i) => text(l, 0, (i - (ls.length - 1) / 2) * size * 1.12 + size * .06, { font: BG(size), fill: ink, outlineW: outline ? 26 : 0, outlineCol: outline ?? INK })); pop(); if (id !== null) X.TX.push({ id: id ?? 'card' + str, text: str.replace('\n', ' '), x0: x - w / 2, y0: y - h / 2, x1: x + w / 2, y1: y + h / 2, ...(pass ? { pass } : {}) });
}
export function placeTag(t, a, b, code, desc, bg = '#ffffff', fg = INK, o = {}) {
  if (t < a || t >= b) return; const u = t - a, n = Math.floor(u * 34), g = Tn.g; reset(); translate(56, o.y ?? 150); scale(popS(t, a, .2)); g.setTransform(1, 0, 0, 1, 0, 0); g.font = VT(66); const w1 = g.measureText('▶ ' + code).width; g.font = VT(52); const w = Math.max(w1, g.measureText(desc).width) + 56;
  shape(rr(0, 0, w, 138, 14), { fill: bg, lw: 7 }); text((o.sym ?? '▶') + ' ' + code.slice(0, n) + (n < code.length && Math.floor(t * 6) % 2 ? '█' : ''), 24, 44, { font: VT(66), fill: fg, align: 'left' }); text(desc.slice(0, Math.max(0, n - code.length)), 26, 100, { font: VT(52), fill: fg, align: 'left' }); X.TX.push({ id: 'tag' + code + desc, text: code + desc, x0: 56, y0: 150, x1: 56 + w, y1: 288, ...(o.pass ? { pass: true } : {}) });
}
export function seriesTitle(t, t0, line, out = 1, y0 = 520) {
  if (t < t0) return; const a = popS(t, t0, .25), b = popS(t, t0 + .3, .25), g = Tn.g; reset(); translate(540, y0); scale(out); push(); scale(a); rotate(-.045);
  const pl = sp([[-470, -170], [-300, -206], [0, -190], [320, -214], [474, -160], [488, 20], [462, 160], [200, 176], [-120, 164], [-440, 184], [-486, 40]]); push(); translate(14, 18); fillOnly(pl, INK); pop(); shape(pl, { fill: '#2b3f9b', lw: 11 });
  for (const [dx, dy, f] of [[10, 11, '#f47a20'], [0, 0, '#fff6dd']]) { text('LINH ĐI', dx, -92 + dy, { font: BG(148), fill: f, outlineW: 24 }); text('THỰC TẬP', dx, 66 + dy, { font: BG(148), fill: f, outlineW: 24 }); }
  pop(); push(); translate(0, 238); scale(b); rotate(.02); g.setTransform(1, 0, 0, 1, 0, 0); let z = 60; g.font = BG(z); while (g.measureText(line).width > 860) { z -= 2; g.font = BG(z); } const w = g.measureText(line).width + 76; shape(rr(-w / 2, -54, w, 108, 26), { fill: '#ffd23f', lw: 9 }); text(line, 0, 4, { font: BG(z), fill: INK }); pop();
  X.TX.push({ id: 'title', text: 'LINH ĐI THỰC TẬP ' + line, x0: 60, y0: y0 - 210, x1: 1020, y1: y0 + 300 });
}

// ———————————————— captions: the word being said lights up ————————————————
export const WHO = { linh: ['LINH', '#f47a20'], khoa: ['KHOA', '#0e9f4f'], minh: ['MINH', '#8a5a2a'], thay: ['THẦY', '#7d3757'], app: ['APP', '#3b6fd6'], narrator: ['NGƯỜI DẪN', '#2b3f9b'], vy: ['LUẬT SƯ VY', '#b5162f'], ship: ['ANH SHIPPER', '#e0432f'], sau: ['CÔ BA', '#8e5bb8'], yen: ['YÊN', '#5a7fd0'], young: ['THẦY, NĂM 20 TUỔI', '#7d3757'], chu: ['CHÚ TIỆM XE', '#41628a'], ghe: ['CHÚ CHÈO GHE', '#5a4a3a'], xuong: ['BỘ XƯƠNG', '#8a7a4a'], trum: ['ÔNG TRÙM', '#8c1f34'], tu: ['CHÚ TƯ', '#c95a0c'], dau: ['CÔ DÂU', '#d0588a'], bup: ['BÚP BÊ', '#cf7415'], mat: ['???', '#2b3350'], khach: ['ANH KHÁCH', '#7a5230'], me: ['MẸ', '#8a5fb0'], ghiam: ['BẢN GHI ÂM', '#d8323f'] };
let SUBS = []; export const subs = () => SUBS;
export function layCaptions(cut = {}) {   // cut: {line: time} clears a caption before a silent beat
  const order = Object.entries(X.VO).sort((a, b) => a[1] - b[1]); SUBS = [];
  order.forEach(([id, t0], i) => { const L = X.LINE[id], d = X.DURS[id], parts = capOf(L).split('|').map(x => x.trim()), all = parts.map(p => p.split(/\s+/)), n = all.flat().join('').length, next = order[i + 1]?.[1] ?? X.DUR, W_ = X.WORDS[id]; let c = 0;
    const at = u => { if (!W_ || !W_.length) return t0 + d * u; const x = u * W_.at(-1)[1]; let p = [0, 0, 0]; for (const w of W_) { if (x <= w[1] + 1e-6) return t0 + lerp(w[2] ?? p[2], w[3], clamp((x - p[1]) / Math.max(1e-6, w[1] - p[1]))); p = [0, w[1], w[3]]; } return t0 + W_.at(-1)[3]; };   // word timings: [_, share of letters so far, start, end]
    all.forEach((ws, j) => { const a = j ? at(c / n) : t0, w = ws.map(x => { const s = at(c / n); c += x.length; return { x, s }; }), last = j === all.length - 1, e = last ? Math.min(Math.max(t0 + d + .4, a + Math.max(.9, ws.join(' ').length / 18)), next - .02, cut[id] ?? 1e9) : at(c / n); SUBS.push({ id: id + (all.length > 1 ? '.' + j : ''), who: L.who, t0: a, t1: e, words: w, text: ws.join(' ') }); }); });
}
const TERMS = ['execute the agreement', 'execute', 'the agreement', 'perform', 'without prejudice', 'time is of the essence', 'fun run', 'fun ruin', 'due date', 'no consideration no contract', 'consideration', 'act of god', 'god', 'force majeure', 'jointly and severally liable', 'jointly and severally', 'jointly', 'severally', 'liable', 'power of attorney', 'power', 'attorney', 'liquidated damages', 'liquidated', 'damages', 'quiet enjoyment', 'quiet', 'enjoyment', 'grace period', 'grace', 'golden parachute', 'golden', 'parachute', 'blind trust', 'blind', 'trust', 'silent partner', 'silent', 'partner', 'cooling-off period', 'skeleton argument', 'invitation to treat', 'invitation', 'treat', 'frustration', 'default', 'third party', 'remedy', 'fair wear and tear', 'good faith', 'under duress', 'under the dress', 'red herring', 'time-barred', 'time bar', 'survival clause', 'class action', ...(globalThis.EN_TERMS || [])].map(x => x.split(' ')), clean = x => x.toLowerCase().replace(/[“”"'.,…!?:]/g, '');
const marks = s => s.en ??= (() => { const w = s.words.map(x => clean(x.x)), M = new Set(); for (const T of TERMS) for (let i = 0; i + T.length <= w.length; i++) if (T.every((x, j) => x === w[i + j])) T.forEach((_, j) => M.add(i + j)); return M; })();
export function captions(t, { y = 1500, size = 66, max = 940, pop_ = .13, gap = 1 } = {}) {
  const s = SUBS.find(x => t >= x.t0 && t < x.t1); if (!s) return; const g = Tn.g; g.setTransform(1, 0, 0, 1, 0, 0); g.font = BA(size); const sp_ = g.measureText(' ').width * gap, wd = s.words.map(w => g.measureText(w.x).width), tot = wd.reduce((a, b) => a + b, 0) + sp_ * (wd.length - 1), lines = [];
  if (tot <= max) lines.push([0, wd.length]); else { let best = null; for (let i = 1; i < wd.length; i++) { const a = wd.slice(0, i).reduce((x, y) => x + y + sp_, -sp_), b = wd.slice(i).reduce((x, y) => x + y + sp_, -sp_), m = Math.max(a, b); if (!best || m < best[0]) best = [m, i]; } lines.push([0, best[1]], [best[1], wd.length]); }
  const [nm, col] = WHO[s.who], y0 = y - (lines.length - 1) * size * .56, p = /\.[1-9]/.test(s.id) ? 1 : back(seg(t, s.t0, s.t0 + .12), 2); reset(); g.font = BA(34); const nw = g.measureText(nm).width + 46;
  X.CAP = [[540 - nw / 2, y0 - size * 1.2 - 28, 540 + nw / 2, y0 - size * 1.2 + 28]];   // for tools/seen.mjs: the name, then the lines
  push(); translate(540, y0 - size * 1.2); scale(p); shape(rr(-nw / 2, -28, nw, 56, 18), { fill: col, lw: 5.5 }); text(nm, 0, 3, { font: BA(34), fill: '#fff' }); pop();
  let k = -1; s.words.forEach((w, i) => { if (t >= w.s - .03) k = i; });
  lines.forEach(([a, b], li) => { const w = wd.slice(a, b).reduce((x, y) => x + y + sp_, -sp_), fit = Math.min(1, max / w); let x = 540 - w * fit / 2; const yy = y0 + li * size * 1.12; (X.CAP ??= []).push([540 - w * fit / 2, yy - size * .5, 540 + w * fit / 2, yy + size * .45]);
    for (let i = a; i < b; i++) { const on = i === k, z = on ? 1 + pop_ * Math.exp(-(t - s.words[i].s) * 9) : 1, en = s.enOk !== false && isEn(s, i) && marks(s).has(i); reset(); translate(x + wd[i] * fit / 2, yy); scale(z * fit); text(s.words[i].x, 0, 0, { font: BA(size), fill: on ? '#ffe14a' : en ? '#8df1ff' : '#ffffff', outlineW: 18 }); x += (wd[i] + sp_) * fit; } });
}
const isEn = (s, i) => { const L = X.LINE[s.id.split('.')[0]]; return !!(L.parts || L.en); };

// ———————————————— the frame ————————————————
// film: {shots: {id: (t, tq, s) => …}, blur: [[t0, t1, samples, shutter]], over: t => …, pal}
let FILM = null;
export function roll(film) {
  FILM = film; const draw = t => { t = clamp(t, 0, X.DUR - 1e-4); X.TX = []; const s = shotAt(t); nowIn(s); const b = (film.blur?.() || []).find(b => t >= b[0] && t < b[1]);
    F.exposure(t, b ? b[2] : 1, b ? (b[3] ?? 1 / 24) : 0, u => { u = clamp(u, s.t0, s.t1 - 1e-4); X.TX = []; Tn.frame(t); R.setPal(R.DAY); film.shots[s.id](u, q(u), s); }); reset(); film.over?.(t, s); reset(); X.sign?.(t); reset(); if (!film.noCap?.(t) && !/poster|nocap/.test(location.search)) captions(t, film.cap?.(t, s)); reset(); film.top?.(t, s); };
  window.render = draw; window.DUR = +X.DUR.toFixed(3); window.SH = X.SH; window.TEXTS = t => { draw(t); return X.TX.map(x => ({ ...x })); }; window.CAPS = t => { X.CAP = []; draw(t); return X.CAP; };
  window.EV = X.signEv ? [...film.events(), ...X.signEv()].sort((a, b) => a.t - b.t) : film.events(); draw(parseFloat(new URLSearchParams(location.search).get('t') ?? '1')); window.READY = true;
}
export function baseEvents() { const ev = []; for (const [id, t] of Object.entries(X.VO)) ev.push({ type: 'vo', t: +t.toFixed(3), id, who: X.LINE[id].who }); for (const x of SUBS) ev.push({ type: 'sub', t: +x.t0.toFixed(3), t1: +x.t1.toFixed(3), text: x.text }); for (const x of Object.values(X.SH)) ev.push({ type: 'shot', t: +x.t0.toFixed(3), id: x.id, world: x.world, d: +x.d.toFixed(3) }); return ev; }
