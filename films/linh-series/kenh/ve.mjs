// ve.mjs <view> <out.png> <w> <h> [extra query]: draws one picture of the channel (kenh.html?v=<view>) straight from the canvas, with its transparency
import { createRequire } from 'node:module'; import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..'), require = createRequire(root + '/package.json'); let pw; for (const m of ['playwright', 'playwright-core']) try { pw = require(m); break; } catch { }
const mt = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.ttf': 'font/ttf' };
const s = http.createServer((q, r) => fs.readFile(path.join(root, decodeURIComponent(q.url.split('?')[0])), (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': mt[path.extname(q.url.split('?')[0])] || 'application/octet-stream' }); r.end(b); })).listen(0);
const [, , v, out, w, h, more = ''] = process.argv, b = await pw.chromium.launch(), pg = await b.newPage({ viewport: { width: 800, height: 600 } });
pg.on('pageerror', e => { console.log('ERR', e.stack); process.exitCode = 1; }); pg.on('console', m => m.type() === 'error' && !/favicon|404/.test(m.text()) && console.log(m.text()));
await pg.goto(`http://localhost:${s.address().port}/films/linh-series/kenh/kenh.html?v=${v}&w=${w}&h=${h}${more}`); await pg.waitForFunction(() => window.READY, null, { timeout: 30000 });
fs.writeFileSync(out, Buffer.from((await pg.evaluate(() => document.getElementById('c').toDataURL('image/png'))).split(',')[1], 'base64')); await b.close(); s.close();
