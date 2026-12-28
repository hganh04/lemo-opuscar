// ma.js — the picture for "dự án ma" (a plan everybody has heard of and nobody has ever seen), asked for by the owner on 28 December 2026.
// The words come from advertised estates that do not exist, so that is what Linh sees: an empty plot, the frame of a house that was never finished, and a board on which thầy sells milk tea for the whole class. The two letters of MA arrive with her word; then the drink itself comes out from behind the board.
// Used by D_.ma and by the last cup in D_.window in main.js.
import { clamp, lerp, seg, ss, eo, eio, back, hash, TAU } from '/core/lib.js';
import * as Tn from '../engine/toon.js'; import { BG, BA, popS } from '../engine/core.js'; import { person, milktea, C } from '../engine/chars.js'; import * as Z from '../engine/cast1.js'; import * as F from '../engine/film.js';
const { W, H, INK, push, pop, translate, rotate, scale, reset, shape, fillOnly, stroke, ell, arc, rr, rect, quad, dot, text, st, flat, sp, group, alpha } = Tn, PI = Math.PI, no = { stroke: false, boil: 0 };
const SKY = ['#3b2a63', '#5b3672', '#8d4478', '#c95f6f', '#f08a5e', '#ffb868', '#ffdd98'], MINT = '#c8ffe4', MINTS = '#7fe0b8', HZ = 1235;

// ———— the drink's ghost: origin = middle of the cup, wave 0 … 1: how far the arms are up, o: mouth ————
export function ghostCup(x, y, s, t, { o = .4, wave = 1, look = [0, 0], a = .93 } = {}) {
  alpha(.16, () => fillOnly(ell(x, y - 4 * s, 118 * s, 128 * s, 72), MINT, no)); alpha(.16, () => fillOnly(ell(x, y - 4 * s, 88 * s, 102 * s, 72), MINT, no));
  F.sheet(() => group(x, y, .07 * Math.sin(t * 2.1), s, s, () => {
    const w = k => Math.sin(t * 5 + k * 1.7) * 6;
    shape([[-9, -56], [-34, -118], [-21, -123], [4, -58]], { fill: '#f3ffe0', lw: 4.5 });
    for (const k of [-1, 1]) { const up = wave, hx = k * (62 + 6 * Math.sin(t * 7 + k)), hy = lerp(34, -26, up) + 5 * Math.sin(t * 7 + k * 2); shape(sp([[k * 30, -14], [k * 52, hy - 2], [hx + k * 8, hy - 15], [hx + k * 13, hy + 1], [hx, hy + 13], [k * 48, hy + 20], [k * 30, 18]]), { fill: MINT, lw: 5 }); }
    shape(sp([[-40, -54], [40, -54], [37, 10], [38, 78 + w(0)], [22, 60 + w(1)], [8, 84 + w(2)], [-8, 62 + w(3)], [-23, 85 + w(4)], [-38, 64 + w(5)], [-37, 10]], true, 6), { fill: MINT, lw: 5.5, shade: () => { flat([[14, -60], [60, -60], [60, 110], [10, 110]], MINTS); for (let i = 0; i < 6; i++) dot(-21 + (i % 3) * 20 + (i > 2 ? 9 : 0), 50 - Math.floor(i / 3) * 13, 4.6, '#3f8f74'); } });
    shape(arc(0, -54, 41, 25, PI, TAU, 18), { fill: '#eafff5', lw: 5 }); shape(rr(-45, -60, 90, 12, 5), { fill: '#fff', lw: 5 });
    for (const k of [-1, 1]) { shape(ell(k * 16, -20, 11.5, 14, 18), { fill: '#fff', lw: 4 }); dot(k * 16 + look[0] * 5, -19 + look[1] * 6, 5); st([[k * 25, -42], [k * 8, -38]], INK, 4); }
    shape(ell(0, 9, 8, 4 + 10 * o, 16), { fill: '#24574a', lw: 4 });
  }), { alpha: a });   // one sheet, so that nothing shows through itself
}

// ———— a yellow helmet for the duck that guards the plot ————
const cap = (x, y) => { shape(sp([[x - 47, y - 16], [x - 40, y - 50], [x, y - 68], [x + 40, y - 50], [x + 47, y - 16]]), { fill: '#ffd23f', lw: 5.5, shade: () => flat(rect(x + 14, y - 80, 50, 80), '#e0a81e') }); shape(rr(x - 58, y - 22, 116, 13, 6), { fill: '#ffd23f', lw: 5 }); };

// ———— what thầy sells: a tower with a straw ————
function tower(t) {
  flat(rect(-440, -300, 900, 640), '#a9def2', { boil: 0 }); fillOnly(ell(-330, -120, 58, 58, 24), '#fff3b0', no); for (const [x, y, s] of [[-250, -205, 1], [40, -150, .8]]) for (const [a, b, r] of [[-46, 6, 34], [0, -10, 46], [48, 8, 32]]) fillOnly(ell(x + a * s, y + b * s, r * 1.3 * s, r * s, 20), '#eaf8fd', no);
  for (let i = 0; i < 9; i++) flat(rect(-440 + i * 104, 60 - 70 * hash(i + 4), 86, 300), i % 2 ? '#8cc8e0' : '#9bd2e8', { boil: 0 }); flat(rect(-440, 150, 900, 200), '#86c96a', { boil: 0 });
  milktea(-178, -2, 2.6, { level: .82 }); for (let r = 0; r < 4; r++) for (let i = 0; i < 4; i++) flat(rect(-250 + i * 40 + r * 3, -78 + r * 34, 22, 18), (i + r) % 3 ? '#fff0b8' : '#8a5a34', { boil: 0 });
  for (const [x, s] of [[-372, 1], [-322, .7], [-32, .8], [14, 1.05]]) { st([[x, 180], [x, 130]], '#7a4a2a', 9 * s); shape(ell(x, 112, 34 * s, 42 * s, 18), { fill: '#4fae4a', lw: 4.5 }); }
}

// ———— the board: 900 × 660, origin in its middle. k: the letters MA, 0 … 1 ————
function board(t, k, Thay) {
  shape(rr(-462, -342, 924, 684, 10), { fill: '#7c6656', lw: 9 }); Tn.weight(1, () => shape(rect(-440, -320, 880, 640), { fill: '#a9def2', lw: 6, shade: () => {
    tower(t); (() => person({ ...Thay, x: 262, y: 414, s: .8 }))();
    flat(rect(-450, -330, 900, 190), '#c4262f', { boil: 0 }); flat(rect(-450, 176, 900, 160), '#fff6dd', { boil: 0 }); st([[-450, 176], [450, 176]], INK, 6); st([[-450, -140], [450, -140]], INK, 6);
    alpha(.13, () => flat(rect(-450, -330, 900, 670), '#6b4a4f', { boil: 0 })); for (let i = 0; i < 6; i++) st([[-420 + i * 158, 320], [-428 + i * 158 + 14 * hash(i), 320 - 60 - 120 * hash(i * 3)]], 'rgba(122,72,40,.34)', 7 + 8 * hash(i + 2), { boil: 0 });
  } }));
  text('DỰ ÁN', -112, -228, { font: BG(136), fill: '#fff', outlineW: 14 });
  if (k > 0) { const j = Math.sin(t * 9) * .02; for (const [ch, x, d] of [['M', 208, 0], ['A', 336, .22]]) { const p = clamp((k - d) / (1 - d)); if (p > 0) group(x, -226 + 7 * Math.sin(t * 3.4 + x), (x > 250 ? .07 : -.07) + j, back(p, 2.4), null, () => { text(ch, 0, 0, { font: BG(168), fill: MINT, outlineW: 18 }); for (const [dx, l] of [[-41, 26], [40, 38]]) { const y1 = 56 + l + 5 * Math.sin(t * 4 + dx); stroke([[dx, 60], [dx, y1]], 21, { boil: 0 }); st([[dx, 44], [dx, y1]], MINT, 11, { boil: 0 }); } }); } }
  else alpha(.5, () => st([[148, -176], [392, -176]], '#fff', 8, { boil: .3 }));
  text('TRÀ SỮA CHO CẢ LỚP', 0, 229, { font: BG(62), fill: '#c4262f' }); text('Chủ đầu tư: THẦY', 0, 291, { font: BA(50), fill: INK });
  // one corner has come loose and flaps
  const f = 18 * Math.sin(t * 6) + 8 * Math.sin(t * 13); shape([[-440, -320], [-346 - f * .3, -320], [-440, -226 + f]], { fill: '#7c6656', lw: 5 }); shape(sp([[-346, -320], [-440, -226], [-368 + f, -238 + f * .8]], true, 4), { fill: '#efe3cf', lw: 5.5 });
}

const frameHouse = (x, y, s) => group(x, y, 0, s, s, () => { const c = '#7f6a86', d = '#5f4d70'; for (let f = 0; f < 3; f++) { for (const k of [0, 1, 2]) shape(rect(k * 150 - 14, -(f + 1) * 170, 28, 170), { fill: c, lw: 5, shade: () => flat(rect(k * 150 + 2, -(f + 1) * 170, 20, 170), d) }); shape(rect(-40, -(f + 1) * 170 - 20, 380 - f * 70, 24), { fill: c, lw: 5 }); } for (const k of [0, 1]) for (const j of [-7, 7]) st(quad([k * 150 + j, -530], [k * 150 + j * 1.6, -580], [k * 150 + j * 3, -612 - 10 * j * k], 6), '#6b3a2e', 5); });
const weeds = (t, y, n, col, k, sd) => { for (let i = 0; i < n; i++) { const x = -60 + (i + hash(i * 3 + sd) * .8) * 1220 / n, h = (50 + 90 * hash(i * 7 + sd)) * k, b = 12 * Math.sin(t * 2.4 + i) + 16; for (const d of [-1, 0, 1]) shape([[x + d * 8 - 6, y], [x + d * 22 + b * (.6 + .4 * hash(i + d)), y - h * (1 - .22 * Math.abs(d))], [x + d * 8 + 6, y]], { fill: col[(i + d + 3) % col.length], lw: 4 * Math.min(1, k) }); } };
export const tumble = (t, u, y) => { if (u < 0 || u > 1.05) return; const x = lerp(-160, 1240, u), h = Math.abs(Math.sin(u * PI * 3.2)) * 74; alpha(.25, () => fillOnly(ell(x, y + 6, 62 - h * .3, 10, 20), '#2a1836', no)); group(x, y - 66 - h, u * 15, 1, 1, () => { for (let i = 0; i < 7; i++) { const a = i * .9; stroke(ell(Math.cos(a) * 11, Math.sin(a) * 11, 62 - i * 5, 44 + i * 2, 20, a).map(p => { const c = Math.cos(a), s = Math.sin(a); return [p[0] * c - p[1] * s, p[0] * s + p[1] * c]; }), 8, { boil: .8 }); } for (let i = 0; i < 7; i++) { const a = i * .9; st(ell(Math.cos(a) * 11, Math.sin(a) * 11, 62 - i * 5, 44 + i * 2, 20, a).map(p => { const c = Math.cos(a), s = Math.sin(a); return [p[0] * c - p[1] * s, p[0] * s + p[1] * c]; }), i % 2 ? '#c99a5a' : '#a87840', 4, { boil: .8 }); } }); };

// ———————————————— the plot. u: seconds of the shot, o.word: when "ma" is said, o.boo: when it comes out, o.end: length; o.people(u): the three, seen from behind ————————————————
export function site(t, u, { word, boo, end, Thay, people, lit = f => f() }) {
  const layer = (k, fn) => { const z = 1 + .1 * k * ss(seg(u, 0, end)) + .16 * k * (1 - eo(seg(u, 0, .32))); reset(); push(); translate(540, 900); scale(z); translate(-540, -900); fn(); pop(); }, hit = u > word ? Math.exp(-(u - word) * 6) : 0;
  reset(); SKY.forEach((c, i) => fillOnly(rect(-20, i * (HZ / SKY.length) - 10, W + 40, HZ / SKY.length + 20), c, no)); fillOnly(ell(250, HZ - 30, 150, 150, 40), '#fff0bf', no);
  layer(.25, () => { for (let i = 0; i < 12; i++) { const x = -80 + i * 108, h = 70 + 190 * hash(i * 5 + 2); flat(rect(x, HZ - h, 92, h + 20), i % 2 ? '#a8557c' : '#9a4c7a', { boil: 0 }); for (let j = 0; j < 5; j++) if (hash(i * 9 + j) > .55) flat(rect(x + 14 + (j % 2) * 40, HZ - h + 18 + j * 24, 16, 12), '#ffd98a', { boil: 0 }); } });
  layer(.5, () => { fillOnly(rect(-300, HZ - 6, 1700, 900), '#8f6a55', no); frameHouse(-60, HZ + 12, .86); weeds(t, HZ + 14, 22, ['#9c7a48', '#b08a50', '#86683f'], .55, 1); });
  layer(.8, () => {
    // it waits behind the board and looks over the edge first
    const r = seg(u, boo, boo + .5), up = back(clamp(r), 1.4), gx = 726 + 26 * Math.sin(t * 1.5), gy = lerp(640, 372, up) + 12 * Math.sin(t * 2.6); if (u > boo) ghostCup(gx, gy, 1.85, t, { o: u > boo + .28 ? .75 + .2 * Math.sin(t * 9) : .1, wave: seg(u, boo + .2, boo + .5), look: [-.5, .7] });
    for (const x of [230, 850]) { shape(rect(x - 17, 1040, 34, 262), { fill: '#6d4a3a', lw: 7, shade: () => flat(rect(x + 2, 1040, 24, 270), '#4e3230') }); } st([[230, 1130], [850, 1250]], INK, 24, { boil: .4 }); st([[230, 1130], [850, 1250]], '#6d4a3a', 13, { boil: .4 });
    push(); translate(540, 800); scale(.95); rotate(-.022 + .008 * Math.sin(t * 2.2) + .03 * hit * Math.sin((u - word) * 30)); board(t, seg(u, word, word + .3), Thay); pop();
  });
  layer(1, () => { fillOnly(sp([[-200, 1330], [200, 1296], [620, 1312], [1300, 1290], [1300, 2300], [-200, 2300]], true, 6), '#7a5648', no); for (let i = 0; i < 18; i++) flat(ell(-40 + 1160 * hash(i * 3), 1380 + 460 * hash(i * 7), 26 + 40 * hash(i), 6 + 7 * hash(i + 5), 14), i % 2 ? '#6a483e' : '#8b6652', { boil: 0 }); weeds(t, 1332, 13, ['#a08040', '#c09a52', '#7f8a48'], .8, 7); tumble(t, (u - .12) / 1.75, 1392); });
  layer(.95, () => { for (const [x, w] of [[180, 92], [440, 92], [700, 92], [946, 110]]) alpha(.26, () => fillOnly(ell(x + 10, x > 900 ? 1686 : 1654, w, 17, 30), '#2a1430', no)); lit(() => people(u)); for (const [x, y, a] of [[904, 1668, 0], [984, 1668, 0], [942, 1632, .04]]) group(x, y, a, 1, 1, () => shape(rr(-40, -19, 80, 38, 5), { fill: '#c9603c', lw: 5.5, shade: () => flat(rect(4, -20, 50, 40), '#a04628') })); const j = u > boo + .16 && u < boo + .5 ? Math.sin((u - boo - .16) / .34 * PI) : 0; lit(() => Z.vit(942, 1616 - 60 * j, .9, { a: -.5 - .5 * seg(u, .3, .6), t, badge: 1, wings: j, o: j, look: [-.6, u > boo + .1 ? -.9 : -.5], lid: u < boo ? .42 : 0, hat: cap })); });
  layer(1.7, () => weeds(t, 2010, 9, ['#5c4a3c', '#6b563f', '#54503a'], 1.9, 21));
}
