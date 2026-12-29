// profile.js — a head seen exactly from the side, for close-ups: forehead, nose, lips that stand out from the edge of the face, chin, jaw.
// Origin: the front of the mouth. The face looks to the right (scale(-1, 1) for the other way). About 1400 units from the forehead to the neck.
import { clamp, lerp } from '/core/lib.js';
import { INK, push, pop, translate, rotate, scale, shape, fillOnly, stroke, ell, quad, dot, st, flat, sp } from './toon.js';
// o 0..1 the mouth opens (the jaw turns about its hinge, the upper lip hardly moves), sm smile, lid 0..1, look −1 back … 1 ahead, blink
export function profile({ o = 0, sm = 0, lid = .4, look = .6, lookY = 0, blink = false, skin = '#ffdcc2', skinS = '#eab594', lip = '#d81f3c', lipL = '#e9405a', lidC = '#d9a0ad', hair = '#16121f', hairL = '#3d3658', brow = 0, mole = true, ring = '#f0b93a', lw = 9 } = {}) {
  const th = o * .15, ph = [-640, -270], J = (x, y, w = 1) => { const a = th * w, c = Math.cos(a), s = Math.sin(a), dx = x - ph[0], dy = y - ph[1]; return [ph[0] + dx * c - dy * s, ph[1] + dx * s + dy * c]; }, up = o * 7, cor = [-214 - sm * 20, 20 - sm * 30 + o * 14];
  const bridge = [[-236, -1240], [-196, -1010], [-168, -850], [-160, -772], [-190, -690], [-178, -628], [-118, -506], [-44, -392], [22, -322], [44, -290], [32, -262], [-8, -244], [-58, -230], [-70, -204], [-62, -160 - up], [-42, -116 - up]], upLip = [[-42, -116 - up], [-6, -88 - up], [16, -58 - up], [10, -26 - up], [-24, -4 - up * .4]], line = [[-24, -4 - up * .4], [-84, 4 - up * .3], [-150, 8], cor];
  const loLip = [J(-24, 0), J(4, 22), J(8, 52), J(-10, 84), J(-46, 106)], chin = [J(-46, 106), J(-84, 142), J(-78, 190), J(-64, 246), J(-84, 306), J(-142, 352), J(-262, 384), J(-400, 424, .7), [-470, 520], [-476, 760], [-452, 1160], [-460, 1700]], loLine = [J(-24, 0), J(-84, 12, .9), J(-150, 18, .6), cor];
  const S = (a, c = false) => sp(a, c, 7), back = [[-1300, 1700], [-1300, -1240]];
  // skin: jaw and neck, the dark of the mouth, then the upper face over it
  shape([...S(loLine).reverse(), ...S(loLip), ...S(chin), ...back, [-700, -200]], { fill: skin, stroke: false, boil: .4, shade: () => { flat(S([J(-120, 356), J(-260, 372), J(-420, 380, .7), [-560, 300], [-700, 420], [-700, 1700], [-430, 1700], [-440, 1100], [-470, 700], [-470, 520], [-390, 430]], true), skinS); } });
  if (o > .04) shape([...S(line), ...S(loLine).reverse()], { fill: '#4a1a2a', lw: 4, shade: () => { flat([[-20, -30], [-46, 26 - up], [-190, 30], [-190, -30]], '#fff'); flat(S([J(-60, 20), J(-120, 6), J(-190, 14, .7), J(-180, 60), J(-60, 60)], true), '#e8637a'); } });
  shape([...S(bridge), ...S(upLip), ...S(line), [-700, 20], [-1300, -100], [-1300, -1240]], { fill: skin, stroke: false, boil: .4, shade: () => { flat(S([[-190, -690], [-178, -628], [-118, -506], [-150, -470], [-214, -610]], true), skinS); } });
  flat(S([[-1300, -420], [-660, -430], [-500, -290], [-446, -90], [-452, 120], [-520, 300], [-700, 400], [-1300, 420]], true), skinS);
  // lips
  shape([...S(upLip), ...S(line), ...S([cor, [-150, -40 - up * .5], [-92, -92 - up], [-66, -100 - up], [-42, -116 - up]])], { fill: lip, lw: lw * .8, boil: .5 });
  shape([...S(loLip), ...S([J(-46, 106), J(-108, 98, .9), J(-172, 62, .6), cor]), ...S(loLine).reverse()], { fill: lipL, lw: lw * .8, boil: .5, shade: () => flat(ell(...J(-34, 52), 30, 14, 20), '#ff9aa8') });
  st(quad(cor, [cor[0] - 12, cor[1] - 6 - sm * 8], [cor[0] - 24, cor[1] - 2 - sm * 22], 6), INK, lw * .7);
  // the edge of the face, inked once
  stroke(S(bridge), lw); stroke(S(chin), lw);
  // nostril and wing of the nose
  stroke(S([[-64, -236], [-92, -258], [-96, -300], [-70, -322]]), lw * .75); shape(S([[-40, -262], [-18, -272], [2, -266], [-16, -254]], true), { fill: '#7a3b34', lw: 3 });
  if (mole) dot(-118, -150, 8, '#5b2a30');
  // eye: a wedge, open to the front
  if (blink || lid > .95) stroke(S([[-352, -606], [-290, -580], [-214, -590], [-176, -612]]), lw * 1.3); else {
    const y = lerp(-664, -596, lid); shape(S([[-206, -640], [-214, -600], [-240, -570], [-300, -572], [-352, -600], [-310, -640], [-250, -660]], true), { fill: '#fff', lw: lw * .6, shade: () => { fillOnly(ell(-258 + look * 34, -608 + lookY * 16, 17, 34, 22), INK, { boil: 0 }); flat([[-380, -760], [-150, -760], [-150, y], [-380, y + 16]], lidC); } });
    st(S([[-366, -596], [-306, y - 2 + 14], [-240, y - 4], [-200, y + 6], [-160, y - 20]]), INK, lw * 1.35); st([[-206, y + 4], [-168, y - 42]], INK, lw * .8);
  }
  st(S([[-372, -742 - brow * 10], [-300, -790 - brow * 16], [-226, -790 - brow * 10], [-172, -764 + brow * 6]]), hair, lw * 1.9);
  // hair swept back, ear and ring
  shape(S([[-230, -1300], [-262, -1080], [-330, -900], [-470, -760], [-560, -640], [-590, -420], [-700, -330], [-1300, -300], [-1300, -1300]], true), { fill: hair, lw });
  st(S([[-330, -1180], [-470, -980], [-660, -840], [-900, -760]]), hairL, 16); st(S([[-420, -1240], [-600, -1040], [-860, -930]]), hairL, 11);
  shape(S([[-560, -470], [-620, -540], [-690, -520], [-706, -430], [-660, -330], [-606, -290], [-580, -330], [-590, -400]], true), { fill: skin, lw: lw * .9 }); st(S([[-600, -470], [-650, -490], [-670, -430], [-634, -370]]), skinS, 9); if (ring) st(ell(-604, -210, 40, 66, 30).concat([[-564, -210]]), ring, 15);
}
