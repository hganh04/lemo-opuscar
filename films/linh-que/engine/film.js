// film.js — the camera department: depth of field, shutter blur, light on figures, grading, impact frames, hand-held.
import { clamp, lerp, hash, vnoise, track, ss } from '/core/lib.js';
import * as Tn from './toon.js';
const { W, H } = Tn;
const mk = (k = 1) => { const c = document.createElement('canvas'); c.width = Math.round(W / k); c.height = Math.round(H / k); return c.getContext('2d'); };
const POOL = [], SC = { 1: [mk(1), mk(1)], 2: [mk(2), mk(2)], 4: [mk(4), mk(4)] }, ACC = mk(); let used = 0;
const raw = c => { c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over'; c.filter = 'none'; return c; };
const copy = (dst, src, w, h, fl = 'none') => { raw(dst); dst.globalCompositeOperation = 'copy'; dst.filter = fl; dst.drawImage(src, 0, 0, w, h); raw(dst); };

// blur what is on the canvas so far; r in pixels
export function blurSelf(r, clear = false) {
  if (r < .8) return; const ctx = Tn.g, k = r > 9 ? 4 : r > 2.4 ? 2 : 1, [a, b] = SC[k], w = a.canvas.width, h = a.canvas.height;
  copy(a, ctx.canvas, w, h); copy(b, a.canvas, w, h, `blur(${(r / k).toFixed(2)}px)`);
  ctx.save(); raw(ctx); if (clear) ctx.globalCompositeOperation = 'copy'; ctx.drawImage(b.canvas, 0, 0, W, H); ctx.restore();
}
// draw fn on its own sheet, then lay it over the picture
export function sheet(fn, { blur = 0, alpha = 1, after, mode = 'source-over' } = {}) {
  const L = POOL[used] ??= mk(); used++; raw(L); L.clearRect(0, 0, W, H); const back = Tn.target(L); fn(); if (after) after(L); if (blur) blurSelf(blur, true); Tn.target(back); used--;
  const g = Tn.g; g.save(); raw(g); g.globalAlpha = alpha; g.globalCompositeOperation = mode; g.drawImage(L.canvas, 0, 0); g.restore();
}
// light on whatever fn draws: shadow side, tint, and a hard rim. dir −1 light from the left, +1 from the right; rim {col, w, dx, dy}
export function lit(fn, { shade, dir = -1, from = .35, to = .75, tint, rim } = {}) {
  sheet(fn, { after: L => {
    raw(L); L.globalCompositeOperation = 'source-atop';
    if (tint) { L.fillStyle = tint; L.fillRect(0, 0, W, H); }
    if (shade) { const gr = L.createLinearGradient(dir < 0 ? 0 : W, 0, dir < 0 ? W : 0, 0); gr.addColorStop(clamp(from), 'rgba(0,0,0,0)'); gr.addColorStop(clamp(to), shade); L.fillStyle = gr; L.fillRect(0, 0, W, H); }
    if (rim) { const [a] = SC[1]; copy(a, L.canvas, W, H); a.globalCompositeOperation = 'source-in'; a.fillStyle = rim.col; a.fillRect(0, 0, W, H); a.globalCompositeOperation = 'destination-out'; a.drawImage(L.canvas, rim.dx ?? -dir * (rim.w ?? 9), rim.dy ?? (rim.w ?? 9) * .7); raw(a); raw(L); L.globalAlpha = rim.a ?? 1; L.drawImage(a.canvas, 0, 0); }
    raw(L);
  } });
}
// circle of confusion in pixels at depth d, focused at f0
const coc = (d, o) => clamp(Math.abs(1 / o.focus - 1 / Math.max(.2, d)) * o.ap - (o.safe ?? 1.2), 0, o.max ?? 26);
// things sorted far → near: everything behind the focus is blurred in steps, what stands in front is blurred on its own sheet
export function throughLens(items, o, draw) {
  if (!o || !(o.ap > 0)) { for (const e of items) draw(e); return; }
  const far = items.filter(e => e.d >= o.focus - .001), near = items.filter(e => e.d < o.focus - .001); let cur = coc(o.back ?? 9, o);
  for (const e of far) { const c = coc(e.d, o); if (cur > .9 && c < cur * .62) { blurSelf(Math.sqrt(cur * cur - c * c)); cur = c; } draw(e); }
  if (cur > .9 && !far.length) blurSelf(cur);
  const sharp = near.filter(e => coc(e.d, o) < 1.6), soft = near.filter(e => coc(e.d, o) >= 1.6);
  for (const e of sharp) draw(e);
  if (soft.length) { const m = soft.reduce((s, e) => s + coc(e.d, o), 0) / soft.length; sheet(() => { for (const e of soft) draw(e); }, { blur: m }); }
}
// shutter: n pictures inside one frame, averaged
export function exposure(t, n, shutter, draw) {
  if (n <= 1) return draw(t); const g = Tn.g;
  for (let i = 0; i < n; i++) { draw(t + ((i + .5) / n - .5) * shutter); raw(ACC); ACC.globalAlpha = 1 / (i + 1); ACC.drawImage(g.canvas, 0, 0); }
  g.save(); raw(g); g.drawImage(ACC.canvas, 0, 0); g.restore();
}
export function grade({ mul, mulA = 1, scr, scrA = 1, vig = 0, vigCol = '18,10,40', sat } = {}) {
  const g = Tn.g; g.save(); raw(g);
  if (sat != null && sat < 1) { g.globalCompositeOperation = 'saturation'; g.globalAlpha = 1 - sat; g.fillStyle = '#808080'; g.fillRect(0, 0, W, H); }
  if (mul) { g.globalCompositeOperation = 'multiply'; g.globalAlpha = mulA; g.fillStyle = mul; g.fillRect(0, 0, W, H); }
  if (scr) { g.globalCompositeOperation = 'screen'; g.globalAlpha = scrA; g.fillStyle = scr; g.fillRect(0, 0, W, H); }
  if (vig) { raw(g); const r = g.createRadialGradient(W / 2, H * .46, W * .55, W / 2, H * .46, H * .68); r.addColorStop(0, `rgba(${vigCol},0)`); r.addColorStop(1, `rgba(${vigCol},${vig})`); g.fillStyle = r; g.fillRect(0, 0, W, H); }
  g.restore();
}
// impact frame: the picture for one drawing in two inks
export function impact({ inv = false, ink = '#1b1422', paper = '#ffffff' } = {}) {
  const g = Tn.g, [a] = SC[1]; copy(a, g.canvas, W, H, `grayscale(1) contrast(7)${inv ? ' invert(1)' : ''}`); g.save(); raw(g); g.drawImage(a.canvas, 0, 0);
  g.globalCompositeOperation = 'lighten'; g.fillStyle = ink; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'multiply'; g.fillStyle = paper; g.fillRect(0, 0, W, H); g.restore();
}
// colour planes out of register
export function split(dx, dy = 0) {
  if (Math.abs(dx) + Math.abs(dy) < .6) return; const g = Tn.g, [a, b] = SC[1]; copy(a, g.canvas, W, H); g.save(); raw(g); g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  for (const [c, k] of [['#ff0000', -1], ['#00ff00', 0], ['#0000ff', 1]]) { copy(b, a.canvas, W, H); b.globalCompositeOperation = 'multiply'; b.fillStyle = c; b.fillRect(0, 0, W, H); raw(b); g.globalCompositeOperation = 'lighter'; g.drawImage(b.canvas, dx * k, dy * k); }
  g.restore();
}
// push the finished picture around: zoom, roll, slide (whip pans, crash zooms on flat artwork)
export function reframe({ z = 1, rot = 0, x = 0, y = 0, cx = W / 2, cy = H / 2 } = {}) { const g = Tn.g, [a] = SC[1]; copy(a, g.canvas, W, H); g.save(); raw(g); g.translate(cx + x, cy + y); g.rotate(rot); g.scale(z, z); g.translate(-cx, -cy); g.drawImage(a.canvas, 0, 0); g.restore(); }
export function flash(col, a) { if (a <= 0) return; const g = Tn.g; g.save(); raw(g); g.globalAlpha = Math.min(1, a); g.fillStyle = col; g.fillRect(0, 0, W, H); g.restore(); }
export function bars(k, col = '#0d0a14') { if (k <= 0) return; const g = Tn.g, h = 170 * k; g.save(); raw(g); g.fillStyle = col; g.fillRect(0, 0, W, h); g.fillRect(0, H - h * 1.1, W, h * 1.1); g.restore(); }
// an operator breathing: metres and radians
export const hand = (t, a = 1) => { const n = (k, f) => (vnoise(t * f + k * 31.7) - .5) * 2; return { x: (n(1, .5) * .7 + n(2, 1.6) * .3) * .03 * a, y: (n(3, .6) * .7 + n(4, 1.9) * .3) * .022 * a, yaw: (n(5, .55) + n(6, 2.3) * .3) * .009 * a, pitch: (n(7, .6) + n(8, 2.1) * .3) * .008 * a, roll: n(9, .45) * .008 * a }; };
