// chup.mjs <page.html[?query]> <out.png> <w> <h> [scale]: a picture of a page
import { createRequire } from 'node:module'; import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..'), require = createRequire(root + '/package.json'); let pw; for (const m of ['playwright', 'playwright-core']) try { pw = require(m); break; } catch { }
const mt = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.ttf': 'font/ttf', '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml' };
const s = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': mt[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); }).listen(0);
const [, , page, out, w, h, k = 1] = process.argv, b = await pw.chromium.launch(), pg = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: +k });
pg.on('pageerror', e => { console.log('ERR', e.stack); process.exitCode = 1; }); await pg.goto(page.startsWith('file:') ? page : `http://localhost:${s.address().port}/films/linh-series/kenh/${page}`);
await pg.evaluate(() => document.fonts.ready); await pg.waitForFunction(() => window.READY !== false, null, { timeout: 30000 }); await pg.waitForTimeout(150); await pg.screenshot({ path: out, omitBackground: true }); await b.close(); s.close();
