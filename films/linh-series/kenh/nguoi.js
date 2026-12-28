// the people on the cover. The students wear the shirt with orange sleeves: no name of a school on a channel's own cover
import { person, VY, C } from '../engine/chars.js'; import { CUP, SIP } from '../engine/core.js'; import * as Tn from '../engine/toon.js';
const t = 1.3, scream = { o: 1, sm: -.4 };
export { person };
export const CUPS = {
  linh: { who: 'linh', t, ao: 'cam', turn: .55, body: .7, lean: -.1, brow: 1, look: [.7, .2], mouth: scream, armL: { h: [-104, -40], pose: 'open' }, armR: { h: [100, -62], pose: 'open' }, legL: [-26, 0], legR: [26, 0], sweat: 1 },
  khoa: { who: 'khoa', t, ao: 'cam', turn: .5, body: .3, brow: 1, look: [.8, 0], mouth: scream, armL: { h: [-78, -100], pose: 'open' }, armR: { h: [30, 120], pose: 'relax' } },
  minh: { who: 'minh', t, ao: 'cam', turn: .4, body: .3, brow: .8, look: [.7, 0], mouth: { o: .5, sm: -.3 }, armR: { h: [30, 118], pose: 'relax' }, armL: { h: [-62, -112], pose: 'grip', hold: (x, y) => Tn.group(x, y, -.12, 1, 1, () => { Tn.shape(Tn.rect(-62, -132, 116, 146), { fill: '#fffef9', lw: 6 }); Tn.text('HỢP ĐỒNG', -4, -106, { font: '400 17px Bungee' }); for (let i = 0; i < 3; i++) Tn.st([[-46, -80 + i * 20], [38, -80 + i * 20]], '#b9b4cf', 5); }) } },
  thay: { who: 'thay', t, turn: -.35, body: -.2, lid: .42, look: [-.6, .1], armL: SIP(), armR: { h: [12, 140], pose: 'relax' } },
  vy: { who: 'vy', t, ...VY, turn: -.5, body: -.3, lid: .34, look: [-.7, .1], mouth: { sm: .5 }, armL: { h: [-40, 60], pose: 'relax' }, armR: { h: [40, 60], pose: 'relax' } },
};
