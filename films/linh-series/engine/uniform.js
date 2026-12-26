// uniform.js — what the class wears. The page's address chooses it: index.html?ao=luat (events.mjs, still.mjs, video.mjs: --q 'ao=luat'); without it, the orange sleeves of every episode so far.
//   cam   white polo, orange sleeves with a green cuff, blue collar
//   luat  the faculty's polo: white, one blue line round the collar and the sleeves, KHOA LUẬT on the wearer's left chest, the round emblem on the back
// person() in chars.js asks U for the colours and calls U.chest / U.back for the prints. A costume (tunic, sleeve) still wins over the uniform.
import * as T from './toon.js'; import { clamp, lerp, ss } from '/core/lib.js';
const NAVY = '#1b3270', LINE = '#2459ad', SEAM = '#8791ab', PF = 'Montserrat';
export const SETS = {
  cam: { shirt: '#fdfcf7', shirtS: '#d9dfea', sleeve: '#f47a20', cuff: '#0e9f4f', collar: '#2b3f9b', slv: ['#f47a20', '#cf5d10', '#0e9f4f'], icon: '#f47a20' },
  luat: { shirt: '#ffffff', shirtS: '#d3dbec', sleeve: '#ffffff', sleeveS: '#d3dbec', cuff: '#ffffff', stripe: LINE, collar: '#ffffff', slv: ['#ffffff', '#d3dbec', '#ffffff'], icon: LINE, placket, chest, back },
};
export let U = SETS.cam; export const wear = id => { U = SETS[id] ?? SETS.cam; };
const want = new URLSearchParams(location.search).get('ao'); if (want) wear(want);
if (U.chest) { const f = new FontFace(PF, `url(${new URL('../fonts/Montserrat.ttf', import.meta.url)})`, { weight: '100 900' }); await f.load(); document.fonts.add(f); }

// printed ink does not boil: plain canvas, in the place and the angle of the cloth. Never mirrored, whatever way the figure is flipped
function print(x, y, sx, sy, fn) { T.push(); T.translate(x, y); const m = T.getM(), g = T.g; T.pop(); g.save(); g.setTransform(...m); if (m[0] * m[3] - m[1] * m[2] < 0) g.scale(-1, 1); g.scale(sx, sy); g.fillStyle = g.strokeStyle = NAVY; g.lineCap = g.lineJoin = 'round'; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; fn(g); g.restore(); }
const poly = (g, p) => { g.beginPath(); p.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.fill(); };
// one line of capitals exactly w wide, its baseline at y; cap: height of the capitals
function row(g, str, y, w, cap, wt) { g.font = `${wt} 100px ${PF}`; const k = cap / 70, m = g.measureText(str).width; g.save(); g.translate(0, y); g.scale(w / m, k); g.fillText(str, 0, 0); g.restore(); }
const spark = (g, x, y, r) => poly(g, [0, 1, 2, 3, 4, 5, 6, 7].map(i => { const a = i * Math.PI / 4, q = i % 2 ? r * .3 : r; return [x + Math.sin(a) * q, y - Math.cos(a) * q]; }));
// the print on the chest, 100 wide, its middle at 0, 0
function mark(g) { row(g, 'KHOA LUẬT', -6, 100, 12.4, 800); g.lineWidth = 1; g.beginPath(); g.moveTo(-50, -1.4); g.lineTo(50, -1.4); g.stroke(); row(g, 'TRƯỜNG ĐẠI HỌC KINH TẾ', 9.4, 100, 6.4, 700); row(g, 'ĐẠI HỌC ĐÀ NẴNG', 19.8, 69, 6.4, 700); spark(g, -42, 16.6, 3.4); spark(g, 42, 16.6, 3.4); }
// letters on a circle, spread from a0 to a1. dir 1: over the top, feet inwards; −1: along the bottom, feet outwards
function ring(g, str, r, a0, a1, cap, wt, dir) {
  let z = cap / .7; g.font = `${wt} 100px ${PF}`; const arc_ = Math.abs(a1 - a0) * (r + dir * cap * .5), cs = [...str], at = cs.map((c, i) => g.measureText(cs.slice(0, i).join('')).width + g.measureText(c).width / 2), W = g.measureText(str).width; z = Math.min(z, arc_ / W * 100); const gap = (arc_ - W * z / 100) / Math.max(1, cs.length - 1); g.font = `${wt} ${z}px ${PF}`;
  cs.forEach((c, i) => { const a = lerp(a0, a1, (at[i] * z / 100 + gap * i) / arc_); g.save(); g.translate(Math.cos(a) * r, Math.sin(a) * r); g.rotate(a + dir * Math.PI / 2); g.fillText(c, 0, 0); g.restore(); });
}
const D2 = Math.PI / 180, bez = (p, u) => { const v = 1 - u, k = [v * v * v, 3 * v * v * u, 3 * v * u * u, u * u * u]; return [0, 1].map(d => p.reduce((s, q, i) => s + q[d] * k[i], 0)); };
function leaf(g, x, y, a, l) { g.save(); g.translate(x, y); g.rotate(a); g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(l * .5, -l * .42, l, 0); g.quadraticCurveTo(l * .5, l * .42, 0, 0); g.fill(); g.restore(); }
// the emblem of the back: its outer circle has a radius of 100, the motto runs outside it (up to 120)
function emblem(g) {
  g.lineWidth = 2.2; for (const r of [99, 74]) { g.beginPath(); g.arc(0, 0, r, 0, 7); g.stroke(); }
  g.beginPath(); g.arc(0, 0, 100, 8 * D2, 172 * D2); g.arc(0, 0, 73, 172 * D2, 8 * D2, true); g.closePath(); g.fill();
  ring(g, 'TỰ CHỦ - NHÂN VĂN - LẼ PHẢI', 106, -163 * D2, -17 * D2, 14.4, 700, 1); ring(g, 'UNIVERSITY OF ECONOMICS', 80.5, -160 * D2, -20 * D2, 11.2, 600, 1);
  g.fillStyle = '#fff'; ring(g, 'FACULTY OF LAW', 92.5, 131 * D2, 49 * D2, 11.6, 700, -1); g.fillStyle = NAVY;
  for (const s of [-1, 1]) {   // laurel, scales
    const B = [[-15, 44], [-52, 30], [-62, -14], [-32, -44]]; g.save(); g.scale(-s, 1); g.lineWidth = 1.4; g.beginPath(); g.moveTo(...B[0]); g.bezierCurveTo(...B[1], ...B[2], ...B[3]); g.stroke();
    for (let i = 0; i < 8; i++) { const u = .1 + i * .118, [x, y] = bez(B, u), [x2, y2] = bez(B, u + .02), a = Math.atan2(y2 - y, x2 - x); leaf(g, x, y, a - .75, 15 - i * .3); leaf(g, x, y, a + .75, 14 - i * .3); } leaf(g, ...bez(B, .98), -.95, 13); g.restore();
    g.lineWidth = 1.1; g.beginPath(); g.moveTo(s * 18, -25); g.lineTo(s * 8, 5); g.moveTo(s * 18, -25); g.lineTo(s * 28, 5); g.stroke(); g.beginPath(); g.arc(s * 18, 4.4, 10.5, 0, Math.PI); g.closePath(); g.save(); g.translate(0, 2.4); g.scale(1, .45); g.restore(); g.save(); g.beginPath(); g.ellipse(s * 18, 5, 10.8, 4.6, 0, 0, Math.PI); g.closePath(); g.fill(); g.restore();
  }
  g.lineWidth = 2.6; g.beginPath(); g.moveTo(-25, -25); g.quadraticCurveTo(0, -29, 25, -25); g.stroke(); g.beginPath(); g.arc(0, -29.5, 2.6, 0, 7); g.fill(); poly(g, [[-2.2, -27], [2.2, -27], [2.8, 6], [1.5, 16], [2.6, 24], [1, 32], [-1, 32], [-2.6, 24], [-1.5, 16], [-2.8, 6]]);
  g.beginPath(); g.roundRect(-18.5, 32, 37, 26, 4); g.fill(); g.fillStyle = '#fff'; poly(g, [[-13, 36], [0, 39.5], [13, 36], [13, 49], [0, 53.5], [-13, 49]]); g.fillStyle = NAVY; g.font = `800 9.6px ${PF}`; g.fillText('UDN', 0, 47.6);
}
// —— on the body. bx: the middle of the chest (chestX), v: viewOf(P) ——
// the wearer's left is on the right of the picture. The body turned that way: the print goes round the ribs and out of sight; the other way it stays to the profile, narrower
function chest(P, D, bx, v) {
  const q = T.mirrored() ? -1 : 1, far = v.b * q; if (far > 1) return; const w = D.sh * .69, o = D.sh * .4, k = far > 0 ? lerp(1, .5, ss(clamp((far - .3) / .7))) : lerp(1, .72, v.k), off = far > 0 ? lerp(o, 36, ss(clamp((far - .3) / .7))) : lerp(o, 4, v.k);   // below the placket, clear of an arm that hangs down
  print(bx + q * off, -(D.leg + D.tor) + 95, w / 100 * k, w / 100, mark);
}
function back(P, D) { const r = D.sh * .76; print(0, -(D.leg + D.tor) + 30 + r * 1.2, r / 100, r / 100, emblem); }
function placket(y) { T.shape(T.rr(-6, y + 14, 20, 60, 3), { fill: '#fff', lw: 3.6, line: SEAM, boil: .3 }); for (const d of [38, 58]) { T.dot(4, y + d, 3.7, SEAM); T.dot(4, y + d, 2.1, '#fff'); } }
