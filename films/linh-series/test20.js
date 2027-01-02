// test sheets of the season "Đồng bào": node films/linh-series/tools/snap.mjs "test20.html?v=0" out.png 1900 1500
import * as Q from './engine/kit.js'; import * as N from './engine/cast20.js'; import * as Z15 from './engine/cast15.js';
const { Tn, person, fig } = Q, cv = document.getElementById('c'); cv.width = innerWidth; cv.height = innerHeight; const g = Tn.init(cv); for (const f of ['800 40px "Baloo 2"', '400 40px Bungee', '400 40px VT323']) await document.fonts.load(f, 'Ắế');
const v = +(new URLSearchParams(location.search).get('v') ?? 0), t = 1.3; Tn.frame(t); g.fillStyle = '#a9c4cf'; g.fillRect(0, 0, cv.width, cv.height);
const P = (who, o, dress, x, y, s) => { Tn.reset(); person({ ...fig(who, t, { mute: true, noGest: true, ...o }), ...dress, x, y, s }); };
const L = [
  [['nam', { }, { ...N.NAM, NL: 1 }], ['nam', { turn: -.8, body: -.8, happy: true, mouth: { o: .6, sm: 1 } }, { ...N.TAPDE, }], ['co', {}, N.aoCo()], ['co', { turn: 1, body: 1, mouth: { o: .5 } }, N.aoCo()], ['bn', {}, N.BN], ['bn', { happy: true, mouth: { sm: 1 } }, N.BN], ['can', { brow: -.6 }, N.CANBO], ['can', { brow: 1, tired: 1, mouth: { o: .4, sm: -.4 } }, N.CANBO], ['dn', { mouth: { o: .8 } }, N.HOA('#c2325a', '#8e1f40')], ['dn2', {}, N.HOA('#3f5fa8', '#2c4580')], ['dn3', {}, N.BEO], ['me2', {}, N.ME2]],
  [['toa', {}, N.AOTOA], ['doi', { mouth: { sm: .8, skew: .5 } }, N.SUITe('#4b3f72', '#352c54', '#d8a62f')], ['phu', {}, N.SUITe('#a8496a', '#7f3450', '#fff')], ['bhn', {}, N.baba('#5d3a4f', '#432838')], ['kieu', {}, N.KHOAC], ['bong', {}, N.BLU], ['ti', {}, N.AOTHUN('#2f8f6b', '#1f6b4f')], ['ghe', {}, N.AOTHUN('#4a6a8a', '#33506c')], ['bnl', {}, N.DOSV], ['bna', { turn: -.6, body: -.6 }, N.DOSV], ['kid0', {}, N.DOSV], ['kid1', { back: true }, N.DOSV]],
  N.DAN_.map((w, i) => [w, { turn: [0, .5, -.5, 1][i % 4], body: [0, .5, -.5, 1][i % 4] }, i % 2 ? N.HOA(['#c96a4a', '#5a8f6a', '#7a5fb0'][i % 3], ['#9a4c32', '#406b4e', '#5a4488'][i % 3]) : N.AOTHUN(['#4f86c6', '#d9853b', '#5a9a5a'][i % 3], ['#37669c', '#a8622a', '#417341'][i % 3])]),
][v];
L.forEach(([w, o, d], i) => P(w, o, d, 170 + (i % 6) * 312, 690 + Math.floor(i / 6) * 720, 1.3)); window.READY = true;
