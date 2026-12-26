// story.js — the single timeline. Shots are laid end to end from the lengths of the recorded lines; picture, subtitles, score and foley all read it.
export const q = t => Math.floor(t * 24 + 1e-6) / 24, q12 = t => Math.floor(t * 12 + 1e-6) / 12;   // bodies on ones, lips on twos
// [shot, world, { pre: seconds before the first line, vo: [lines], gap, post, min }]
export const PLAN = [
  ['slam', 'class', { pre: .34, vo: ['a1'], post: .18 }],
  ['sip', 'class', { pre: .85, vo: ['a2'], post: .3 }],
  ['gasp', 'class', { min: 1.35 }],
  ['sue', 'class', { pre: .12, vo: ['a3'], post: .25 }],
  ['calm', 'class', { pre: .25, vo: ['a4'], post: .15 }],
  ['write', 'class', { pre: .45, vo: ['a5'], post: 1.25, min: 4.2 }],
  ['guess', 'class', { pre: .35, vo: ['a6'], post: .4 }],
  ['title', 'class', { min: 4.25 }],
  ['circle', 'class', { pre: .25, vo: ['b1'], post: .35 }],
  ['open', 'class', { min: 2.7 }],
  ['pWide', 'palace', { pre: 1.35, vo: ['c1'], post: .3 }],
  ['pGift', 'palace', { pre: .55, vo: ['c2'], post: .7 }],
  ['pKing', 'palace', { pre: .95, vo: ['c3'], post: .35 }],
  ['pKhoa', 'palace', { pre: .3, vo: ['c4'], post: .2 }],
  ['pSnail', 'palace', { min: 2.1 }],
  ['quiz', 'palace', { pre: .55, vo: ['d1'], post: 5.35 }],
  ['reason', 'palace', { pre: .3, vo: ['d2'], post: .55 }],
  ['cTilt', 'castle', { pre: 1.5, vo: ['e1'], post: .3 }],
  ['cCorn', 'castle', { min: 1.5 }],
  ['cTrade', 'castle', { pre: .3, vo: ['e2'], post: 1.75 }],
  ['cScale', 'castle', { pre: .3, vo: ['e3'], post: 1.05 }],
  ['cSneeze', 'castle', { pre: .3, vo: ['e4'], post: 1.25 }],
  ['stone', 'stone', { pre: .3, vo: ['f1'], post: .7, min: 2 }],
  ['sea', 'sea', { pre: .25, vo: ['f2'], post: .45, min: 1.9 }],
  ['orbit', 'orbit', { pre: .25, vo: ['f3'], post: .5, min: 2 }],
  ['def', 'spiral', { pre: .5, vo: ['g1'], post: 1.1 }],
  ['prov', 'spiral', { pre: .35, vo: ['g2'], post: 1.45 }],
  ['askVN', 'spiral', { pre: .2, vo: ['h1'], post: .45 }],
  ['land', 'home', { pre: 2.0, vo: ['h2'], post: .5 }],
  ['here', 'home', { pre: .45, vo: ['h3'], post: .9 }],
  ['screen', 'home', { pre: .95, vo: ['h4'], post: .7 }],
  ['sad', 'home', { pre: .4, vo: ['h5'], post: 1.15 }],
  ['idea', 'home', { min: 1.35 }],
  ['tray', 'home', { min: 1.2 }],
  ['offer', 'home', { pre: .45, vo: ['i1'], post: .15 }],
  ['yes', 'home', { pre: .45, vo: ['i2'], post: .1 }],
  ['silence', 'home', { min: 2.4 }],
  ['gotcha', 'home', { pre: .3, vo: ['i3'], post: .25 }],
  ['verdict', 'home', { min: 1.9 }],
  ['cheer', 'home', { min: 2.3 }],
  ['wallet', 'home', { pre: 1.35, vo: ['i4'], post: .6 }],
  ['wipe', 'storm', { min: 3.2 }],
  ['phone', 'storm', { pre: .6, vo: ['j1'], post: .95 }],
  ['window', 'storm', { min: 2.0 }],
  ['ask', 'storm', { pre: .3, vo: ['j2'], post: .5 }],
  ['end', 'storm', { pre: .5, vo: ['j3'], post: 2.6 }],
];
export function build(dur) {
  const F = x => Math.round(x * 24) / 24, SH = {}, VO = {}; let t = 0;
  for (const [id, world, o] of PLAN) {
    const t0 = t; let u = t0 + (o.pre || 0);
    for (const v of o.vo || []) { VO[v] = F(u); u = VO[v] + dur[v] + (o.gap || .3); }
    if (o.vo) u -= (o.gap || .3);
    t = F(Math.max(u + (o.post || 0), t0 + (o.min || 0)));
    SH[id] = { id, world, t0, t1: t, d: t - t0 };
  }
  return { SH, VO, DUR: t };
}
// swirl wipes are centred on the cut into these shots: half width in seconds
export const WIPES = { pWide: .24, cTilt: .22, stone: .18, def: .2, land: .2 };
export const TAGS = {
  pWide: ['VŨ TRỤ 01', 'VƯƠNG QUỐC HỨA SUÔNG', '#f0b63a', '#1b1422', 'pKing'], cTilt: ['VŨ TRỤ 02', 'LÂU ĐÀI HẠT TIÊU', '#d9542b', '#ffffff', 'cCorn'],
  stone: ['VŨ TRỤ 03', 'THỜI ĐỒ ĐÁ', '#7a1f2b', '#ffffff', 'sea'], sea: ['VŨ TRỤ 04', 'ĐÁY BIỂN', '#f0b63a', '#1b1422', 'orbit'], orbit: ['VŨ TRỤ 05', 'NGOÀI KHÔNG GIAN', '#8fc93a', '#1b1422', 'def'],
  land: ['VŨ TRỤ 06', 'VIỆT NAM · PHÒNG A203', '#7fd8d1', '#1b1422', 'here'], wipe: ['30 PHÚT SAU…', 'BẢNG ĐÃ GẦN SẠCH', '#ffffff', '#1b1422', 'phone'],
};
