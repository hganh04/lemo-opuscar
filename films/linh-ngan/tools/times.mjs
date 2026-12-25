// times.mjs <film dir>: shot, start, length (same arithmetic as engine/core.js)
import fs from 'node:fs'; const F = process.argv[2], { PLAN } = await import(F + '/story.js'); const L = JSON.parse(fs.readFileSync(F + '/lines.json')), D = fs.existsSync(F + '/voice/dur.json') ? JSON.parse(fs.readFileSync(F + '/voice/dur.json')) : {};
for (const l of L) D[l.id] ??= +((l.cap || l.say).length * .06 + .3).toFixed(2); const fr = x => Math.round(x * 24) / 24; let t = 0; const out = [], VO = {};
for (const [id, w, o] of PLAN) { const t0 = t; let u = t0 + (o.pre || 0); for (const v of o.vo || []) { u += (o.at?.[v] ?? 0); VO[v] = fr(u); u = VO[v] + D[v] + (o.gap ?? .22); } if (o.vo?.length) u -= (o.gap ?? .22); t = fr(Math.max(u + (o.post || 0), t0 + (o.min || 0))); out.push(`${id} ${t0.toFixed(3)} ${(t - t0).toFixed(3)}`); }
console.log(out.join('\n')); console.error('total', t.toFixed(2));
