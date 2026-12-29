// snap.mjs <page under films/linh-series or films/FILM> <out.png> <w> <h>   (FILM=linh-x to look at a film's own page)
import { createRequire } from "node:module"; import http from "node:http"; import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../.."), require = createRequire(root + "/package.json"); let pw; for (const m of ["playwright", "playwright-core"]) try { pw = require(m); break; } catch {}
const mt = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".ttf": "font/ttf" };
const s = http.createServer((q, r) => fs.readFile(path.join(root, decodeURIComponent(q.url.split("?")[0])), (e, b) => { r.writeHead(e ? 404 : 200, { "content-type": mt[path.extname(q.url.split("?")[0])] || "application/octet-stream" }); r.end(b); })).listen(0);
const [, , page, out, w, h] = process.argv, b = await pw.chromium.launch(process.env.PLAYWRIGHT_CHROME ? { executablePath: process.env.PLAYWRIGHT_CHROME } : {}), pg = await b.newPage({ viewport: { width: +w, height: +h } });
pg.on("pageerror", e => console.log("ERR", e.stack)); pg.on("console", m => console.log(m.text())); await pg.goto(`http://localhost:${s.address().port}/films/${process.env.FILM || "linh-series"}/${page}`);
await pg.waitForFunction(() => window.READY, null, { timeout: 30000 }).catch(() => console.log("not ready")); await pg.screenshot({ path: out }); await b.close(); s.close();
