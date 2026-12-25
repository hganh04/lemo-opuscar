// worlds.js — the chalk portal, the imagined worlds and their props. Stage: 1080×1920, figures stand around y = 1400.
import { clamp, lerp, hash, vnoise, seg, ss, eo, back, TAU } from '/core/lib.js';
import { W, H, INK, S, g, push, pop, translate, rotate, scale, reset, shape, fillOnly, stroke, ell, arc, spline, rr, rect, noodle, quad, dot, text, st, flat, sp, weight, group, alpha, screenRect, bands } from './toon.js';
import { C, hand, eye, mouth, milktea } from './chars.js';

// ———— 2D camera with parallax ————
let V = { x: 540, y: 960 };
export function cam2(cx = 540, cy = 960, z = 1, { rot = 0, shake = 0, t = 0 } = {}) {
  reset(); translate(W / 2, H / 2); if (shake) { const f = Math.floor(t * 24); translate((hash(f) - .5) * shake * 2, (hash(f + 77) - .5) * shake * 2); }
  scale(z); if (rot) rotate(rot); translate(-cx, -cy); V = { x: cx, y: cy };
}
export function layer(k, fn) { push(); translate((V.x - 540) * (1 - k), (V.y - 960) * (1 - k)); fn(); pop(); }   // k 1 = moves with the figures, 0 = fixed to the lens
const X0 = -900, X1 = 1980;
const no = { boil: 0 };

// ———— the portal: a spiral of chalk ————
export const PINK = ['#ff4f86', '#ff86ad', '#ffc2d5', '#fff1f5'];
// chalk line of the spiral, drawn from the rim inwards as p goes 0..1
export function chalkSpiral(cx, cy, r, p, { turns = 3.2, lw = 9 } = {}) {
  const n = Math.floor(150 * clamp(p)); if (n < 2) return; const pts = [];
  for (let i = 0; i <= n; i++) { const u = i / 150, a = -TAU / 4 + u * turns * TAU, q = r * (1 - u * .94); pts.push([cx + Math.cos(a) * q, cy + Math.sin(a) * q]); }
  st(pts, 'rgba(255,79,134,.35)', lw * 2.6); st(pts, PINK[1], lw); st(pts, PINK[3], lw * .38);
  return pts[pts.length - 1];
}
export function portal(cx, cy, r, t, { open = 1, spin = 1, glow = 1 } = {}) {
  if (open <= .002) return; const R = r * open;
  push(); translate(cx, cy);
  if (glow) { fillOnly(ell(0, 0, R * 1.5, R * 1.5, 40), 'rgba(255,79,134,.16)', { boil: .6 }); fillOnly(ell(0, 0, R * 1.24, R * 1.24, 40), 'rgba(255,79,134,.22)', { boil: .6 }); }
  const rim = []; for (let i = 0; i < 26; i++) { const a = i / 26 * TAU, k = 1 + .06 * (vnoise(i * 2.1 + t * 4) - .5) * 2 + .03 * Math.sin(a * 7 - t * 5); rim.push([Math.cos(a) * R * k, Math.sin(a) * R * k]); }
  shape(sp(rim, true, 5), {
    fill: PINK[0], lw: 8, shade: () => {
      for (let k = 0; k < 6; k++) {
        const A = [], B = []; for (let j = 0; j <= 20; j++) { const u = j / 20, q = R * (1.05 - u), a = k / 6 * TAU + u * 4.4 - t * 2.4 * spin, w = .52 * (1 - u * .5); A.push([Math.cos(a) * q, Math.sin(a) * q]); B.push([Math.cos(a + w) * q, Math.sin(a + w) * q]); }
        flat([...A, ...B.reverse()], k % 2 ? PINK[1] : PINK[2], { boil: .5 });
      }
      for (let k = 0; k < 3; k++) { const L = []; for (let j = 0; j <= 26; j++) { const u = j / 26, q = R * (1 - u), a = k / 3 * TAU + .3 + u * 4.4 - t * 2.4 * spin; L.push([Math.cos(a) * q, Math.sin(a) * q]); } st(L, PINK[3], 4.5); }
      flat(ell(0, 0, R * .24, R * .24, 24), PINK[3]);
    },
  });
  for (let i = 0; i < 16; i++) { const a = hash(i) * TAU - t * (1.2 + hash(i + 4) * 2), d = R * (1.04 + .34 * ((t * .7 + hash(i + 9)) % 1)); dot(Math.cos(a) * d, Math.sin(a) * d, 4 + hash(i + 2) * 5, i % 3 ? PINK[2] : '#fff'); }
  pop();
}
// full-frame swirl, u 0..1..0
export function swirl(u, t) { if (u <= 0) return; reset(); portal(540, 960, 1500 * Math.pow(u, .65), t, { spin: 2.4, glow: 0 }); if (u > .93) screenRect(PINK[3], .75); }

// ———— 1 · palace of empty promises ————
const PA = { wall: '#5c3a93', wallS: '#4a2c7a', trim: '#f0b63a', trimS: '#c78c1f', pil: '#e8dcf5', pilS: '#bfaedb', carpet: '#b3263c', carpetS: '#8c1a2e', floor: '#3a2263', win: '#ffd98a' };
export function palace(t, { dead = false } = {}) {
  layer(.55, () => {
    flat(rect(X0, -900, X1 - X0, 2300), PA.wall, no);
    for (let x = -700; x < 1900; x += 90) flat(rect(x, -900, 34, 2300), PA.wallS, no);
    for (const x of [-150, 1230]) { shape([...arc(x, 420, 130, 190, Math.PI, TAU, 24), [x + 130, 900], [x - 130, 900]], { fill: PA.win, lw: 8, shade: () => { flat(ell(x - 20, 360, 70, 70), '#fff3cf'); } }); stroke([[x, 232], [x, 900]], 7); stroke([[x - 130, 560], [x + 130, 560]], 7); }
  });
  layer(.75, () => {
    for (const x of [90, 990]) { shape(rect(x - 62, -900, 124, 2200), { fill: PA.pil, lw: 7, shade: () => { flat(rect(x - 62, -900, 40, 2300), PA.pilS); st([[x + 14, -900], [x + 14, 1300]], PA.pilS, 6); } }); shape(rr(x - 90, 1200, 180, 90, 10), { fill: PA.trim, lw: 7 }); shape(rr(x - 86, 60, 172, 54, 10), { fill: PA.trim, lw: 7 }); }
    // banners with the royal arms: a cup of milk tea
    for (const x of [290, 790]) { const sw = Math.sin(t * 1.4 + x) * 5; shape([[x - 74, 90], [x + 74, 90], [x + 74 + sw, 480], [x + sw, 560], [x - 74 + sw, 480]], { fill: PA.carpet, lw: 6.5, shade: () => flat([[x - 80, 80], [x - 40, 80], [x - 40 + sw, 600], [x - 90 + sw, 600]], PA.carpetS) }); shape(ell(x + sw * .4, 300, 56, 56, 28), { fill: PA.trim, lw: 5.5 }); milktea(x + sw * .4, 314, .5); }
    stroke([[200, 90], [380, 90]], 10); stroke([[700, 90], [880, 90]], 10);
  });
  flat(rect(X0, 1290, X1 - X0, 1400), PA.floor, no); stroke([[X0, 1290], [X1, 1290]], 7);
  for (let i = -8; i < 9; i++) st([[540 + i * 130, 1290], [540 + i * 330, 2300]], '#4d3180', 4);
  for (const y of [1370, 1480, 1640, 1860]) st([[X0, y], [X1, y]], '#4d3180', 4);
  shape([[410, 1290], [670, 1290], [960, 2300], [120, 2300]], { fill: PA.carpet, lw: 7, shade: () => { flat([[410, 1290], [430, 1290], [190, 2300], [110, 2300]], PA.trim); flat([[650, 1290], [672, 1290], [980, 2300], [890, 2300]], PA.trim); } });
}
export function throne(x, y, s = 1) {
  group(x, y, 0, s, s, () => {
    for (const k of [0, 1, 2]) shape(rr(-330 + k * 46, -46 - k * 44, 660 - k * 92, 50, 8), { fill: k % 2 ? PA.pilS : PA.pil, lw: 7 });
    shape(sp([[-150, -130], [-176, -560], [-120, -720], [0, -790], [120, -720], [176, -560], [150, -130]]), { fill: PA.trim, lw: 8, shade: () => flat(sp([[-220, -100], [-130, -100], [-150, -560], [-90, -740], [-220, -700]]), PA.trimS) });
    shape(sp([[-108, -140], [-124, -540], [-80, -660], [0, -706], [80, -660], [124, -540], [108, -140]]), { fill: PA.carpet, lw: 7, shade: () => flat(sp([[-150, -120], [-70, -120], [-84, -540], [-40, -700], [-160, -660]]), PA.carpetS) });
    for (const [a, b] of [[-50, -560], [50, -560], [0, -480], [-56, -400], [56, -400], [0, -320]]) dot(a, b, 8, PA.trim);
    for (const k of [-1, 1]) { shape(ell(k * 150, -740, 34, 34, 20), { fill: PA.trim, lw: 7 }); shape(rr(k * 176 - 34, -300, 68, 170, 12), { fill: PA.trim, lw: 7 }); shape(ell(k * 176, -306, 44, 34, 20), { fill: PA.trim, lw: 7 }); }
    shape(rr(-150, -190, 300, 70, 14), { fill: PA.carpet, lw: 7 });
  });
}
export const crown = (P) => {   // drawn in head space
  shape([[-74, -116], [-92, -200], [-44, -156], [0, -222], [46, -156], [94, -200], [76, -116]], { fill: PA.trim, lw: 6.5, shade: () => flat([[-100, -220], [-52, -220], [-48, -100], [-100, -100]], PA.trimS) });
  shape(rr(-80, -132, 160, 30, 8), { fill: PA.trim, lw: 6 }); for (const [x, y, c] of [[-44, -117, '#3fb6c9'], [0, -117, '#c62f49'], [46, -117, '#3fb6c9']]) shape(ell(x, y, 9, 9, 12), { fill: c, lw: 4 });
  for (const [x, y] of [[-92, -206], [0, -230], [94, -206]]) shape(ell(x, y, 11, 11, 12), { fill: '#fff', lw: 5 });
};
export const royalCape = (P, D) => {
  const y = -(D.leg + D.tor); const w = Math.sin((P.t || 0) * 2) * 6;
  shape(sp([[-60, y + 6], [-124, y + 80], [-168 + w, -30], [-120 + w, -6], [130 + w, -6], [172 + w, -34], [126, y + 80], [66, y + 6]]), { fill: PA.carpet, lw: 7, shade: () => flat(sp([[-200, 0], [-120, y], [-90, y + 100], [-110, 10]]), PA.carpetS) });
  shape(rr(-168 + w, -44, 336, 40, 18), { fill: '#fbf7ee', lw: 6 }); for (let i = 0; i < 7; i++) dot(-140 + i * 46 + w, -24, 5);
};
export const furCollar = (P, D) => { const y = -(D.leg + D.tor); shape(sp([[-86, y + 22], [-60, y - 14], [0, y + 14], [66, y - 14], [92, y + 22], [60, y + 58], [4, y + 72], [-54, y + 58]]), { fill: '#fbf7ee', lw: 6 }); for (const [a, b] of [[-56, 28], [-24, 44], [4, 50], [34, 44], [64, 28]]) dot(a, y + b, 5); };
export const knightHelm = (P) => {
  shape(sp([[-104, 40], [-114, -50], [-70, -132], [6, -152], [80, -130], [118, -50], [106, 40], [92, 40], [94, -30], [60, -58], [-56, -58], [-84, -30], [-88, 40]]), { fill: '#b9c4d4', lw: 7, shade: () => flat(sp([[-130, 60], [-120, -80], [-60, -150], [-40, -120], [-90, -40], [-80, 60]]), '#8f9db3') });
  shape(sp([[-100, -58], [-84, -116], [0, -134], [92, -112], [106, -56], [60, -82], [0, -92], [-60, -82]]), { fill: '#d9e1ec', lw: 6 }); for (const x of [-40, 0, 40]) stroke([[x + 4, -112], [x + 4, -98]], 5);
  shape(sp([[0, -146], [-30, -200], [-90, -214], [-130, -180], [-90, -170], [-50, -150], [-20, -134]]), { fill: '#e0482f', lw: 6 });
};
export const armour = { tunic: '#b9c4d4', tunicS: '#8f9db3', sleeveLong: '#c9d3e0', pants: '#8f9db3', pantsS: '#74839b', boots: '#b9c4d4' };
export const armourMark = (P, D) => { const y = -(D.leg + D.tor) + 86; shape([[-32, y - 34], [36, y - 34], [36, y + 10], [2, y + 46], [-32, y + 10]], { fill: '#f47a20', lw: 5.5 }); shape([[-32, y - 34], [2, y - 34], [2, y + 46], [-32, y + 10]], { fill: '#0e9f4f', lw: 5 }); };
// half of a kingdom, on parchment, torn down the middle
export function halfMap(x, y, s = 1, a = 0) {
  group(x, y, a, s, s, () => {
    shape([[-150, -110], [110, -118], [94, -84], [118, -50], [92, -14], [116, 24], [90, 58], [112, 104], [-146, 112]], {
      fill: '#f3e2b3', lw: 6.5, shade: () => {
        flat(sp([[-120, -70], [-30, -90], [70, -70], [150, 0], [60, 70], [-60, 80], [-126, 30]]), '#b9cf7a'); st(sp([[-90, 90], [-50, 20], [10, 0], [40, -90]], false), '#6fb3d9', 9);
        for (const [a, b] of [[-70, -30], [-46, -40], [-20, -24]]) shape([[a - 18, b + 16], [a, b - 18], [a + 18, b + 16]], { fill: '#9b8cc0', lw: 4 });
      },
    });
    shape(rr(28, -20, 34, 40, 3), { fill: '#e7e0f0', lw: 4 }); shape([[22, -20], [45, -46], [68, -20]], { fill: PA.carpet, lw: 4 });
  });
}

// ———— 2 · the castle that costs a peppercorn ————
const CA = { sky: ['#ffc83d', '#ffd45e', '#ffe085', '#ffebad', '#fff4d0'], hill: '#a6c04a', hillS: '#87a336', hill2: '#c6d670', path: '#ecd9a0', stone: '#8fa3c4', stoneS: '#6f84a8', roof: '#d9542b', roofS: '#b23e1b', wood: '#9a6238' };
export function valley(t) {
  flat(rect(X0 - 900, -3000, X1 - X0 + 1800, 6000), CA.sky.at(-1), no); flat(rect(X0 - 600, 1420, X1 - X0 + 1200, 2200), CA.hill2, no);   // nothing black behind the hills when the camera tilts
  layer(.2, () => { bands(CA.sky, -900, 1080, X0, X1); shape(ell(860, 250, 92, 92, 40), { fill: '#fff8e0', lw: 6 }); });
  layer(.35, () => { for (const [x, y, s, v] of [[150, 330, 1, 9], [720, 500, .75, 14], [1300, 260, 1.1, 7]]) { const cx = ((x + t * v + 700) % 2700) - 700; shape(sp([[cx - 110 * s, y], [cx - 90 * s, y - 40 * s], [cx - 40 * s, y - 50 * s], [cx, y - 86 * s], [cx + 56 * s, y - 54 * s], [cx + 108 * s, y - 40 * s], [cx + 120 * s, y]]), { fill: '#fff', lw: 6 }); } });
  layer(.6, () => { shape(sp([[X0, 1500], [X0, 1040], [-200, 960], [200, 1040], [640, 900], [1100, 1010], [1500, 930], [X1, 1040], [X1, 1500]]), { fill: CA.hill2, lw: 6 }); for (let i = 0; i < 9; i++) { const x = -300 + i * 210 + hash(i) * 80, y = 1010 + hash(i + 5) * 40; shape(ell(x, y - 40, 34, 46, 18), { fill: CA.hillS, lw: 5 }); stroke([[x, y - 10], [x, y + 20]], 7); } });
}
export function castle(x, y, s = 1, t = 0, { a = 0, face: fc = null } = {}) {
  group(x, y, a, s, s, () => {
    const tower = (tx, w, h, r) => { shape(rect(tx - w / 2, -h, w, h), { fill: CA.stone, lw: 7, shade: () => { flat(rect(tx - w / 2, -h, w * .34, h), CA.stoneS); for (let i = 0; i < 6; i++) stroke([[tx - w * .1 + hash(i + tx) * w * .4, -h + 40 + i * h * .14], [tx + w * .1 + hash(i + tx) * w * .4, -h + 40 + i * h * .14]], 3.5); } });
      shape([[tx - w * .66, -h], [tx, -h - r], [tx + w * .66, -h]], { fill: CA.roof, lw: 7, shade: () => flat([[tx - w, -h + 10], [tx - w * .2, -h - r], [tx - w * .2, -h + 10]], CA.roofS) });
      const f = Math.sin(t * 6 + tx) * 8; stroke([[tx, -h - r], [tx, -h - r - 60]], 6); shape([[tx, -h - r - 60], [tx + 62, -h - r - 44 + f], [tx, -h - r - 26]], { fill: '#2f8f8a', lw: 5 });
      shape([...arc(tx + 4, -h + 92, 20, 26, Math.PI, TAU, 12), [tx + 24, -h + 132], [tx - 16, -h + 132]], { fill: '#33405e', lw: 5 }); };
    tower(-210, 120, 430, 150); tower(210, 120, 430, 150); tower(0, 170, 640, 210);
    const cren = [[-270, 0], [-270, -270]]; for (let i = 0; i < 9; i++) { const q = -270 + i * 60; cren.push([q, -270 - (i % 2 ? 0 : 36)], [q + 60, -270 - (i % 2 ? 0 : 36)]); } cren.push([270, -270], [270, 0]);
    shape(cren, { fill: CA.stone, lw: 7, shade: () => { flat(rect(-280, -320, 110, 330), CA.stoneS); for (let i = 0; i < 16; i++) { const a_ = -240 + hash(i * 3) * 460, b = -240 + hash(i * 7) * 220; stroke([[a_, b], [a_ + 34, b]], 3.5); } } });
    shape([...arc(0, -110, 62, 70, Math.PI, TAU, 18), [62, 0], [-62, 0]], { fill: CA.wood, lw: 7, shade: () => { for (const q of [-36, -10, 16, 42]) stroke([[q, -190], [q, 0]], 3.5); } }); dot(34, -70, 6, '#f3d27a');
    if (fc) { eye(-150, -170, 32, 34, { ...fc, skin: CA.stone }); eye(150, -170, 32, 34, { ...fc, skin: CA.stone }); mouth(0, -226, 60, fc.mouth || { o: .5, sm: -1 }); }
  });
}
export function meadow() {
  shape(sp([[X0, 2600], [X0, 1330], [-100, 1290], [540, 1262], [1180, 1290], [X1, 1330], [X1, 2600]]), { fill: CA.hill, lw: 7 });
  shape(sp([[470, 1268], [610, 1268], [700, 1420], [900, 1700], [1000, 2400], [80, 2400], [180, 1700], [380, 1420]]), { fill: CA.path, lw: 6 });
  for (let i = 0; i < 26; i++) { const x = X0 + hash(i * 2.3) * (X1 - X0), y = 1340 + hash(i * 5.1) * 520; if (Math.abs(x - 540) < 120 + (y - 1262) * .75) continue; stroke([[x - 12, y - 20], [x - 4, y]], 4.5, { line: CA.hillS }); stroke([[x + 8, y - 24], [x + 2, y]], 4.5, { line: CA.hillS }); }
}
export function saleSign(x, y, s = 1, t = 0) {
  group(x, y, Math.sin(t * 1.3) * .012, s, s, () => {
    shape(rect(-14, -120, 28, 250), { fill: CA.wood, lw: 6 });
    shape(rr(-215, -330, 430, 230, 12), { fill: '#f3dfae', lw: 7, shade: () => flat(rect(-220, -330, 40, 240), '#d9bf83') });
    text('BÁN LÂU ĐÀI', 0, -272, { font: '400 48px Bungee', fill: CA.roofS }); text('GIÁ: 1 HẠT TIÊU', 0, -190, { font: '800 50px "Baloo 2"', fill: INK }); st([[-150, -228], [150, -228]], CA.wood, 5);
    for (const [a, b] of [[-196, -312], [196, -312], [-196, -118], [196, -118]]) dot(a, b, 6);
  });
}
export function peppercorn(x, y, r = 10, sparkle = 0, t = 0) {
  shape(sp([[x - r, y], [x - r * .8, y - r * .75], [x, y - r * 1.02], [x + r * .85, y - r * .7], [x + r, y + r * .1], [x + r * .6, y + r * .85], [x - r * .1, y + r], [x - r * .8, y + r * .65]]), { fill: '#4a352c', lw: r > 40 ? 8 : 5, shade: () => { flat(ell(x - r * .4, y + r * .3, r * .9, r * .9), '#32231d'); if (r > 40) for (const [a, b, c, d] of [[-.5, -.5, -.1, -.2], [.1, -.7, .5, -.35], [-.2, .1, .25, .35], [.4, 0, .75, .15], [-.65, .2, -.35, .5]]) stroke(quad([x + a * r, y + b * r], [x + (a + c) / 2 * r, y + (b + d) / 2 * r - r * .14], [x + c * r, y + d * r], 8), 6); } });
  if (r > 40) flat(ell(x - r * .3, y - r * .5, r * .2, r * .12), '#8a6b5c');
  if (sparkle > 0) for (let i = 0; i < 4; i++) { const a = i * TAU / 4 + .6, d = r * 1.75, q = r * .28 * sparkle * (1 + .3 * Math.sin(t * 9 + i)); star4(x + Math.cos(a) * d, y + Math.sin(a) * d, q, '#fff'); }
}
export const star4 = (x, y, r, col = '#fff') => shape([[x, y - r], [x + r * .26, y - r * .26], [x + r, y], [x + r * .26, y + r * .26], [x, y + r], [x - r * .26, y + r * .26], [x - r, y], [x - r * .26, y - r * .26]], { fill: col, lw: 4.5 });
export const dukeHat = () => {
  shape(sp([[-128, -78], [-60, -104], [60, -104], [136, -82], [124, -62], [0, -78], [-118, -60]]), { fill: '#2f6f6a', lw: 6.5 }); shape(sp([[-78, -92], [-70, -164], [0, -186], [74, -164], [80, -92]]), { fill: '#2f6f6a', lw: 6.5, shade: () => flat(rect(-90, -122, 200, 20), '#f0b63a') });
  shape(sp([[60, -110], [110, -190], [176, -214], [160, -160], [104, -104]]), { fill: '#fdf6e3', lw: 6 }); stroke(quad([70, -108], [110, -160], [162, -200], 8), 4);
};
export const ruff = (P, D) => { const y = -(D.leg + D.tor); for (let i = 0; i < 7; i++) shape(ell(-58 + i * 20, y + 4 + Math.sin(i / 6 * Math.PI) * 12, 17, 20, 14), { fill: '#fff', lw: 5 }); };
export const curlyMoustache = (P) => { const fx = (P.turn ?? .35) * 22; stroke(sp([[fx + 4, 50], [fx + 26, 58], [fx + 52, 50], [fx + 54, 34], [fx + 42, 36]], false), 7); stroke(sp([[fx + 4, 50], [fx - 18, 58], [fx - 44, 50], [fx - 46, 34], [fx - 34, 36]], false), 7); };
export const travelCape = (col = '#2f8f8a', colS = '#226b67') => (P, D) => { const y = -(D.leg + D.tor), w = Math.sin((P.t || 0) * 3) * 8; shape(sp([[-54, y + 4], [-104, y + 90], [-150 + w, -44], [-60 + w, -34], [70 + w * .5, -44], [80, y + 60], [50, y + 4]]), { fill: col, lw: 6.5, shade: () => flat(sp([[-190, 0], [-110, y], [-70, y + 90], [-110, 0]]), colS) }); };
// balance: tilt 0 = level
export function balance(x, y, s, tilt, t) {
  group(x, y, 0, s, s, () => {
    shape(sp([[-130, 0], [-110, -34], [0, -52], [110, -34], [130, 0]]), { fill: '#d99b2b', lw: 7 }); shape(rect(-15, -560, 30, 520), { fill: '#f0b63a', lw: 7, shade: () => flat(rect(-15, -560, 10, 520), '#c78c1f') });
    push(); translate(0, -560); rotate(tilt); shape(rr(-310, -14, 620, 28, 12), { fill: '#f0b63a', lw: 7 }); pop(); shape(ell(0, -560, 34, 34, 22), { fill: '#d99b2b', lw: 7 });
    for (const k of [-1, 1]) { const ax = k * 296 * Math.cos(tilt), ay = -560 + k * 296 * Math.sin(tilt); stroke([[ax, ay], [ax - 96, ay + 210]], 5); stroke([[ax, ay], [ax + 96, ay + 210]], 5); shape([...arc(ax, ay + 210, 118, 50, 0, Math.PI, 20)], { fill: '#d99b2b', lw: 7 });
      if (k < 0) castle(ax, ay + 214, .34, t); else peppercorn(ax, ay + 188, 22, .9, t); }
  });
}

// ———— 3 · stone age ————
export function stoneAge(t) {
  layer(.2, () => { bands(['#7a1f2b', '#a32f2a', '#c9482b', '#e4682f', '#f28a3a'], -500, 1200, X0, X1); shape(ell(250, 520, 130, 130, 40), { fill: '#ffd36a', lw: 6 }); });
  layer(.5, () => { shape([[420, 1250], [700, 640], [760, 660], [820, 634], [890, 652], [1240, 1250]], { fill: '#5b2b33', lw: 7, shade: () => { flat([[400, 1250], [700, 620], [740, 700], [600, 1250]], '#451f27'); st(sp([[790, 640], [780, 760], [830, 860], [800, 1000]], false), '#ffb03a', 20); st(sp([[730, 655], [700, 780], [720, 860]], false), '#ffb03a', 13); } });
    for (let i = 0; i < 5; i++) { const u = (t * .3 + i / 5) % 1; shape(ell(780 + Math.sin(i * 2 + u * 3) * 60, 600 - u * 430, 50 + u * 70, 40 + u * 56, 20), { fill: i % 2 ? '#8a5a5e' : '#a3726f', lw: 6 }); }
    shape(sp([[-900, 1300], [-500, 1040], [-100, 1120], [200, 1060], [420, 1300]]), { fill: '#6d3438', lw: 6 }); });
  shape(sp([[X0, 2600], [X0, 1270], [200, 1240], [900, 1256], [X1, 1230], [X1, 2600]]), { fill: '#b0643a', lw: 7 }); for (let i = 0; i < 14; i++) { const x = -300 + hash(i * 3.3) * 1700, y = 1320 + hash(i * 6.1) * 500; shape(ell(x, y, 26 + hash(i) * 22, 14 + hash(i) * 8, 16), { fill: '#8f4c2c', lw: 5 }); }
}
export const furTunic = { noSleeve: true, tunic: '#d99a45', tunicS: '#b47a30', pants: '#e9b183', pantsS: '#c98a5c', boots: '#8f5a34' };
export const furSpots = (P, D) => { const y = -(D.leg + D.tor); for (const [a, b] of [[-34, 40], [10, 60], [40, 30], [-20, 100], [30, 110], [-50, 130], [0, 142]]) shape(ell(a, y + b, 10, 7, 10), { fill: '#5b3420', lw: 0.01, stroke: false }); };
export const bone = (x, y, s = 1, a = 0) => group(x, y, a, s, s, () => { shape(sp([[-52, -9], [-66, -22], [-80, -10], [-74, 0], [-82, 12], [-66, 22], [-52, 9], [52, 9], [66, 22], [82, 12], [74, 0], [80, -10], [66, -22], [52, -9]]), { fill: '#fbf3de', lw: 5.5 }); });
export const meat = (x, y, s = 1, a = 0) => group(x, y, a, s, s, () => { bone(0, 0, 1.25); shape(sp([[-62, 0], [-44, -52], [10, -62], [58, -40], [64, 8], [40, 50], [-16, 56], [-54, 38]]), { fill: '#b84a32', lw: 6.5, shade: () => { flat(ell(-20, 30, 70, 40), '#8f3424'); flat(ell(-10, -30, 26, 9), '#e08a68'); } }); });
export const fire = (x, y, s = 1, t = 0) => group(x, y, 0, s, s, () => { const w = k => Math.sin(Math.floor(t * 12) * 1.9 + k) * 7; shape(sp([[-34, 0], [-46, -38], [-24 + w(0), -70], [-18, -48], [4 + w(1), -122], [20, -66], [36 + w(2), -82], [44, -34], [32, 0]]), { fill: '#ff8a1f', lw: 6 }); shape(sp([[-18, -2], [-20, -30], [2 + w(3), -72], [18, -32], [16, -2]]), { fill: '#ffe27a', lw: 4.5 }); });
export const torch = (x, y, s, t, a = 0) => group(x, y, a, s, s, () => { shape([[-9, 90], [9, 90], [14, -20], [-14, -20]], { fill: '#7a4a2a', lw: 5.5 }); fire(0, -14, 1, t); });

// ———— 4 · undersea ————
export function undersea(t) {
  layer(.2, () => bands(['#2f8fd0', '#2579bd', '#1c63a6', '#164f8d', '#113d73'], -500, 1500, X0, X1));
  layer(.3, () => { for (let i = 0; i < 4; i++) fillOnly([[60 + i * 300, -500], [190 + i * 300, -500], [40 + i * 300 - 260, 1500], [-190 + i * 300 - 260, 1500]], 'rgba(180,230,255,.10)', no); });
  layer(.6, () => { for (const [x, h, c] of [[60, 420, '#0f6a63'], [170, 300, '#148074'], [930, 460, '#0f6a63'], [1040, 320, '#148074']]) { const p = []; for (let i = 0; i <= 8; i++) p.push([x + Math.sin(t * 1.8 + i * .8 + x) * 20 * (i / 8), 1360 - h * i / 8]); const L = p.map(([a, b], i) => [a - 26 * (1 - i / 8.5), b]), R = p.map(([a, b], i) => [a + 26 * (1 - i / 8.5), b]).reverse(); shape(sp([...L, ...R]), { fill: c, lw: 6 }); } });
  shape(sp([[X0, 2600], [X0, 1390], [100, 1350], [600, 1380], [1100, 1346], [X1, 1390], [X1, 2600]]), { fill: '#e3cd92', lw: 7 });
  for (let i = 0; i < 10; i++) { const x = -200 + hash(i * 3.7) * 1500, y = 1440 + hash(i * 6.3) * 380; shape(sp([[x - 22, y], [x, y - 24], [x + 22, y], [x, y + 9]]), { fill: ['#f5a742', '#f2efe2', '#9bd46a'][i % 3], lw: 5 }); }
  for (let i = 0; i < 16; i++) { const u = (t * (.12 + hash(i) * .12) + hash(i + 3)) % 1, x = hash(i + 7) * 1080 + Math.sin(t * 2 + i) * 14, r = 7 + hash(i + 1) * 15; shape(ell(x, 1500 - u * 1700, r, r, 14), { fill: 'rgba(210,240,255,.35)', lw: 4, line: '#d8f2ff' }); }
}
export function shark(x, y, s, t, { o = .8, look = [0, 0], happy = false } = {}) {
  group(x, y + Math.sin(t * 2.4) * 10, Math.sin(t * 2.4 + 1) * .02, s, s, () => {
    const tl = Math.sin(Math.floor(t * 12) / 12 * 8) * 30;
    shape(sp([[-330, 0], [-430, -120 + tl], [-460, -130 + tl], [-420, 0], [-470, 100 + tl], [-430, 100 + tl]]), { fill: '#7f95ad', lw: 7 });
    shape([[-40, -150], [10, -290], [110, -140]], { fill: '#7f95ad', lw: 7 });
    shape(sp([[-380, 0], [-220, -110], [0, -168], [210, -150], [360, -60], [390, 10], [330, 90], [160, 140], [-40, 130], [-230, 70]]), { fill: '#93a9c0', lw: 8, shade: () => { flat(sp([[-400, 30], [-200, 50], [40, 60], [250, 40], [420, 30], [380, 200], [-300, 200]]), '#eef3f6'); } });
    shape(sp([[20, 110], [-40, 210], [90, 140]]), { fill: '#7f95ad', lw: 7 }); for (const k of [0, 26, 52]) stroke(quad([90 + k, -40], [74 + k, 0], [90 + k, 44], 8), 5);
    eye(268, -76, 32, 34, { look, happy, pupil: 6, skin: '#93a9c0' });
    const h = 74 * o; shape(sp([[210, 30], [300, 12], [384, 8], [352, 30 + h * .7], [280, 40 + h]]), { fill: '#4a1a2a', lw: 7, shade: () => { flat(ell(290, 34 + h, 60, 30), '#e8637a'); for (let i = 0; i < 6; i++) { const a = 214 + i * 29; flat([[a, 28 - i * 4], [a + 28, 24 - i * 4], [a + 14, 56 - i * 4]], '#fff'); stroke([[a, 28 - i * 4], [a + 14, 56 - i * 4], [a + 28, 24 - i * 4]], 3.5); } } });
  });
}
export const divingHelm = () => { const P = arc(0, -10, 130, 134, 0, TAU, 44); shape(P, { fill: 'rgba(200,240,255,.28)', lw: 7 }); st(arc(-40, -56, 60, 56, Math.PI * 1.02, Math.PI * 1.42, 10), '#fff', 9); shape(rr(-88, 104, 176, 34, 12), { fill: '#f0b63a', lw: 6.5 }); };
export const brush = (x, y, s = 1, a = 0) => group(x, y, a, s, s, () => { shape(rr(-20, -9, 170, 18, 8), { fill: '#35c06a', lw: 5.5 }); shape(rr(120, -34, 56, 30, 5), { fill: '#fff', lw: 5.5 }); for (const k of [132, 146, 160]) stroke([[k, -32], [k, -10]], 3); });

// ———— 5 · orbit ————
export function orbit(t) {
  layer(.1, () => { flat(rect(X0, -900, X1 - X0, 3600), '#15153a', no); for (let i = 0; i < 70; i++) dot(hash(i * 2.1) * 1500 - 210, hash(i * 4.7) * 2100 - 90, 2 + hash(i) * 3.5, Math.sin(t * 4 + i) > .7 ? '#fff' : '#a9b2e6'); });
  layer(.3, () => { shape(ell(840, 430, 190, 190, 50), { fill: '#e8a33b', lw: 7, shade: () => { flat(rect(600, 380, 500, 36), '#c97f22'); flat(rect(600, 470, 500, 52), '#f4c46c'); flat(ell(750, 480, 160, 220), 'rgba(90,40,10,.25)'); } }); const r = arc(840, 440, 310, 62, -.35, Math.PI + .35, 40); stroke(r, 26); st(r, '#f7dfa4', 14); });
  layer(.7, () => { shape(ell(540, 2050, 1150, 700, 70), { fill: '#8fc93a', lw: 8, shade: () => { flat(ell(240, 1700, 360, 130), '#6da426'); flat(ell(900, 1540, 260, 70), '#6da426'); } }); for (const [x, y, r] of [[200, 1560, 62], [820, 1500, 44], [560, 1660, 74]]) shape(ell(x, y, r, r * .34, 24), { fill: '#6da426', lw: 5.5 }); });
}
export const spaceSuit = { tunic: '#f3f5fa', tunicS: '#c9d1e2', sleeveLong: '#f3f5fa', pants: '#f3f5fa', pantsS: '#c9d1e2', boots: '#f47a20' };
export function alien(x, y, s, t, { o = 0, look = [0, 0], arm = [80, -40], happy = false } = {}) {   // a shy one-eyed blob
  group(x, y, 0, s, s, () => {
    const b = Math.sin(t * 3) * 6; shape(noodle([54, -170], [54 + arm[0], -170 + arm[1]], -16, 26, 20), { fill: '#7f5be0', lw: 6 });
    shape(sp([[-110, 0], [-124, -90], [-104, -230 + b], [-30, -310 + b], [50, -304 + b], [112, -220 + b], [122, -90], [108, 0], [54, 12], [0, 0], [-54, 12]]), { fill: '#7f5be0', lw: 7, shade: () => { flat(sp([[-140, 20], [-60, 20], [-80, -220], [-20, -320], [-150, -300]]), '#6340bd'); for (const [a, c, r] of [[60, -60, 16], [84, -110, 10], [20, -34, 9]]) flat(ell(a, c, r, r), '#a88af2'); } });
    for (const k of [-1, 1]) { stroke(sp([[k * 26, -300 + b], [k * 44, -350 + b], [k * 66, -364 + b]], false), 6); shape(ell(k * 70, -368 + b, 13, 13, 12), { fill: '#ffe27a', lw: 5 }); }
    eye(8, -196 + b, 56, 58, { look, pupil: 9, skin: '#7f5be0', happy }); mouth(8, -100 + b, 54, { o, sm: 1 }); flat(ell(-60, -130 + b, 16, 9), '#ff9d7a'); flat(ell(78, -130 + b, 16, 9), '#ff9d7a');
  });
}
export const bubbleSay = (x, y, w, h, tx, ty, lines, size = 44) => { shape([...rr(x, y, w, h, 34)], { fill: '#fff', lw: 6.5 }); const bx = clamp(tx, x + 60, x + w - 60), by = ty > y ? y + h : y; shape([[bx - 24, by], [tx, ty], [bx + 24, by]], { fill: '#fff', lw: 6.5 }); fillOnly(rect(bx - 30, ty > y ? by - 12 : by, 60, 12), '#fff', no); lines.forEach((l, i) => text(l, x + w / 2, y + h / 2 + (i - (lines.length - 1) / 2) * size * 1.08 + 3, { font: `800 ${size}px "Baloo 2"`, fill: INK })); };

// ———— 6 · inside the spiral ————
export function tunnel(t) {
  reset(); flat(rect(-50, -50, 1180, 2020), PINK[0], no); push(); translate(540, 900);
  for (let k = 0; k < 9; k++) { const A = [], B = []; for (let j = 0; j <= 26; j++) { const u = j / 26, q = 1500 * Math.pow(1 - u, 1.35) + 10, a = k / 9 * TAU + u * 3.4 - t * .9, w = .36; A.push([Math.cos(a) * q, Math.sin(a) * q]); B.push([Math.cos(a + w) * q, Math.sin(a + w) * q]); } flat([...A, ...B.reverse()], [PINK[1], '#ff6a99', PINK[2]][k % 3], { boil: .6 }); }
  for (let k = 0; k < 4; k++) { const L = []; for (let j = 0; j <= 30; j++) { const u = j / 30, q = 1500 * Math.pow(1 - u, 1.35), a = k / 4 * TAU + .2 + u * 3.4 - t * .9; L.push([Math.cos(a) * q, Math.sin(a) * q]); } st(L, PINK[3], 6); }
  flat(ell(0, 0, 70, 70, 24), PINK[3]);
  for (let i = 0; i < 26; i++) { const u = (t * .32 + hash(i)) % 1, q = 60 + u * u * 1200, a = hash(i + 5) * TAU - t * .5 + u; dot(Math.cos(a) * q, Math.sin(a) * q, 3 + u * 9, i % 2 ? '#fff' : PINK[2]); }
  pop();
}
export const eraser = (x, y, s = 1, a = 0) => group(x, y, a, s, s, () => { shape(rr(-70, -30, 140, 34, 8), { fill: '#c98a52', lw: 6 }); shape(rr(-70, 2, 140, 26, 5), { fill: '#4a5168', lw: 6, shade: () => flat(rect(-70, 18, 140, 14), '#e8edf0') }); });

// ———— verdicts ————
export function stamp(x, y, s, p, str, ok, rot = -.09) {   // p 0..1: slams down
  if (p <= 0) return; const k = lerp(2.2, 1, eo(p)); g.setTransform(1, 0, 0, 1, 0, 0); g.font = '400 84px Bungee';
  const w = g.measureText(str).width + 90, col = ok ? '#0e9f4f' : '#e0341f'; group(x, y, rot, s * k, s * k, () => { shape(rr(-w / 2, -76, w, 152, 18), { fill: '#fffaf0', line: col, lw: 14 }); text(str, 0, 6, { font: '400 84px Bungee', fill: col }); });
}
