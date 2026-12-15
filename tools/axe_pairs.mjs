#!/usr/bin/env node
/**
 * Emit axe colour-contrast failures as machine-readable pairs.
 * Usage: node tools/axe_pairs.mjs --site site-source --route /examples/hvac/ [--out file]
 */
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const args = process.argv.slice(2);
const get = (f, d) => (args.indexOf(f) >= 0 ? args[args.indexOf(f) + 1] : d);
const SITE = path.resolve(ROOT, get('--site', 'site-source'));
const ROUTE = get('--route', '/');
const OUT = get('--out', '');
const PORT = 4178;
const axeSource = fs.readFileSync(path.join(ROOT, 'node_modules/axe-core/axe.min.js'), 'utf8');
const MIME = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.woff2': 'font/woff2', '.json': 'application/json', '.xml': 'application/xml', '.webmanifest': 'application/manifest+json' };

const server = http.createServer((req, res) => {
  let p = new URL(req.url, 'http://x').pathname;
  let f = path.join(SITE, p);
  if (p.endsWith('/')) f = path.join(f, 'index.html');
  if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
  if (!f.startsWith(SITE) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] ?? 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
});
await new Promise(r => server.listen(PORT, r));

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
await page.goto(`http://127.0.0.1:${PORT}${ROUTE}`, { waitUntil: 'load' });
await page.addScriptTag({ content: axeSource });
const nodes = await page.evaluate(async () => {
  const r = await window.axe.run(document, { runOnly: ['color-contrast'] });
  return r.violations.flatMap(v => v.nodes.map(n => {
    const d = (n.any && n.any[0] && n.any[0].data) || {};
    return {
      selector: n.target.join(' '),
      html: (n.html || '').slice(0, 160),
      fg: d.fgColor, bg: d.bgColor, ratio: d.contrastRatio,
      fontSize: d.fontSize, fontWeight: d.fontWeight,
      expected: d.expectedContrastRatio,
    };
  }));
});
await browser.close();
server.close();
const result = { route: ROUTE, checkedAt: new Date().toISOString(), count: nodes.length, nodes };
if (OUT) fs.writeFileSync(path.resolve(ROOT, OUT), JSON.stringify(result, null, 2));
console.log(JSON.stringify(result, null, 2));
