// Loads each listed page from a temporary static server and fails on any <img> that does not decode.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { chromium } from 'playwright';
const root = path.resolve('site-source'); const list = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n');
const types = { '.html':'text/html', '.js':'text/javascript', '.css':'text/css', '.webp':'image/webp', '.svg':'image/svg+xml', '.png':'image/png', '.jpg':'image/jpeg', '.json':'application/json' };
const srv = http.createServer((q, r) => { let p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (fs.existsSync(p) && fs.statSync(p).isDirectory()) p = path.join(p, 'index.html'); if (!p.startsWith(root) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const port = srv.address().port; const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1280, height: 900 } });
let bad = 0, imgs = 0;
for (const f of list) { const url = `http://127.0.0.1:${port}/${f.replace(/index\.html$/, '')}`; await pg.goto(url, { waitUntil: 'load' });
  const res = await pg.evaluate(async () => { const all = [...document.images]; for (const i of all) { i.loading = 'eager'; } await Promise.all(all.map(i => i.decode().catch(() => {}))); return all.filter(i => /\.webp/.test(i.currentSrc || i.src)).map(i => ({ src: i.currentSrc || i.src, ok: i.complete && i.naturalWidth > 0 })); });
  imgs += res.length; for (const x of res) if (!x.ok) { bad++; console.log('BROKEN', f, x.src); } }
console.log(JSON.stringify({ pages: list.length, webpImages: imgs, broken: bad })); await b.close(); srv.close(); process.exit(bad ? 1 : 0);
