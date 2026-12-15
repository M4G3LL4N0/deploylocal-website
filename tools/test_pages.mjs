#!/usr/bin/env node
/**
 * Accessibility + basic interaction checks for the recovered site.
 * Usage: node tools/test_pages.mjs --routes flagship|all
 * Output: artifacts/accessibility.json
 */
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const axeSource = fs.readFileSync(path.join(ROOT, 'node_modules/axe-core/axe.min.js'), 'utf8');
const PORT = 4174;
const args = process.argv.slice(2);
const get = (f, d) => (args.indexOf(f) >= 0 ? args[args.indexOf(f) + 1] : d);
const SITE = path.resolve(ROOT, get('--site', 'site-recovered'));
const OUTFILE = path.resolve(ROOT, get('--out', 'artifacts/accessibility.json'));
const routesArg = get('--routes', 'flagship');

const FLAGSHIPS = ['/', '/portfolio/', '/pricing/', '/automation-lab/',
  '/examples/remodeling/', '/examples/hvac/', '/examples/auto-detailing/',
  '/examples/restaurants/', '/examples/med-spas/', '/examples/accounting/'];

function routes() {
  if (routesArg === 'flagship') return FLAGSHIPS;
  if (routesArg !== 'all') return routesArg.split(',').map(s => s.trim()).filter(Boolean);
  const xml = fs.readFileSync(path.join(SITE, 'sitemap.xml'), 'utf8');
  return [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => new URL(m[1]).pathname)
    .filter(p => !p.startsWith('/privacy') && !p.startsWith('/terms'));
}

const MIME = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.webmanifest': 'application/manifest+json', '.json': 'application/json', '.xml': 'application/xml', '.ico': 'image/x-icon' };

const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  let file = path.join(SITE, p);
  if (p.endsWith('/')) file = path.join(file, 'index.html');
  if (!fs.existsSync(file) && fs.existsSync(file + '.html')) file += '.html';
  if (!file.startsWith(SITE) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(file)] ?? 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});
await new Promise(r => server.listen(PORT, r));

const browser = await chromium.launch();
const results = [];
for (const route of routes()) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  await page.goto(`http://127.0.0.1:${PORT}${route}`, { waitUntil: 'load', timeout: 30000 });
  await page.addScriptTag({ content: axeSource });
  const axe = await page.evaluate(async () => {
    const r = await window.axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } });
    return r.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.length }));
  });
  const nav = await page.evaluate(() => document.querySelectorAll('a').length);
  results.push({ route, violations: axe, links: nav });
  console.log(`${route} violations=${axe.length} ${axe.map(v => v.id + ':' + v.nodes).join(' ') || ''}`);
  await page.close();
}
await browser.close();
server.close();
const total = results.reduce((n, r) => n + r.violations.length, 0);
fs.mkdirSync(path.join(ROOT, 'artifacts'), { recursive: true });
fs.writeFileSync(OUTFILE, JSON.stringify({ checkedAt: new Date().toISOString(), routes: results.length, totalViolations: total, results }, null, 2));
console.log(`\n${results.length} routes, ${total} violation types`);
