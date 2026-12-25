// story.js — the single timeline of episode 9.1
export const PLAN = [
  ['rags', 'room', { pre: .35, vo: ['a1'], post: .25 }],
  ['proud', 'room', { pre: .15, vo: ['a2'], post: 1.2 }],
  ['yen', 'room', { pre: .45, vo: ['b1'], post: 1.1 }],
  ['wear', 'page', { pre: .2, vo: ['b2'], post: .6 }],
  ['wall', 'room', { pre: .25, vo: ['c1', 'c2'], at: { c2: .05 }, post: .3 }],
  ['floor', 'room', { pre: .15, vo: ['c3', 'c4'], at: { c4: .05 }, post: .3 }],
  ['hole', 'room', { pre: .3, vo: ['c5'], post: .55 }],
  ['khoa', 'room', { pre: .5, vo: ['c6'], post: .4 }],
  ['door', 'room', { pre: .1, vo: ['d1'], post: .3 }],
  ['ghost', 'room', { pre: .45, vo: ['d2'], post: .35 }],
  ['again', 'room', { min: 3.3 }],
];
