#!/usr/bin/env node
/**
 * Scroll-checkpoint captures for animated routes.
 * Usage: node tools/capture_scroll.mjs --routes flagship --viewpoint desktop
 * Output: screenshots/scroll/<slug>/<percent>.png
 */
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SITE = path.join(ROOT, 'site-recovered');
const PORT = 4176;
const args = process.argv.slice(2);
const get = (f, d) => (args.indexOf(f) >= 0 ? args[args.indexOf(f) + 1] : d);
const routesArg = get('--routes', 'flagship');
const view = get('--viewport', 'desktop');
const VPS = { desktop: { width: 1440, height: 1000 }, mobile: { width: 390, height: 844 } };
const FLAGSHIPS = ['/', '/portfolio/', '/automation-lab/', '/examples/remodeling/', '/examples/hvac/', '/examples/auto-detailing/', '/examples/restaurants/', '/examples/med-spas/', '/examples/accounting/'];
const CHECKPOINTS = [0, 0.25, 0.5, 0.75, 1];

const MIME = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.woff2': 'font/woff2', '.json': 'application/json', '.xml': 'application/xml', '.webmanifest': 'application/manifest+json' };
const server = http.createServer((req, res) => {
  let p = new URL(req.url, 'http://x').pathname;
  let f = path.join(SITE, p);
  if (p.endsWith('/')) f = path.join(f, 'index.html');
  if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
  if (!fs.existsSync(f) || !f.startsWith(SITE)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(f)] ?? 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
});
await new Promise(r => server.listen(PORT, r));

const browser = await chromium.launch();
const context = await browser.newContext({ viewport: VPS[view], reducedMotion: 'no-preference' });
const routes = routesArg === 'flagship' ? FLAGSHIPS : routesArg.split(',');
const report = [];
for (const route of routes) {
  const page = await context.newPage();
  await page.goto(`http://127.0.0.1:${PORT}${route}`, { waitUntil: 'networkidle', timeout: 30000 });
  const height = await page.evaluate(() => document.documentElement.scrollHeight);
  const slug = route === '/' ? 'home' : route.replace(/^\/|\/$/g, '').replace(/[^a-z0-9-]+/gi, '-');
  const dir = path.join(ROOT, 'screenshots', 'scroll', slug);
  fs.mkdirSync(dir, { recursive: true });
  for (const cp of CHECKPOINTS) {
    const y = Math.round((height - VPS[view].height) * cp);
    await page.evaluate(v => window.scrollTo(0, v), Math.max(0, y));
    await page.waitForTimeout(500);
    const file = path.join(dir, `${String(cp * 100).padStart(3, '0')}.png`);
    await page.screenshot({ path: file });
    const state = await page.evaluate(() => ({
      scrollY: Math.round(window.scrollY),
      stuck: document.querySelectorAll('[style*="position: sticky"], .sticky').length,
      visibleText: document.body.innerText.length,
    }));
    report.push({ route, checkpoint: cp, file: path.relative(ROOT, file), ...state });
  }
  console.log(`${route} height=${height} checkpoints=${CHECKPOINTS.length}`);
  await page.close();
}
await browser.close();
server.close();
fs.writeFileSync(path.join(ROOT, 'screenshots', 'scroll', `report-${view}.json`), JSON.stringify(report, null, 2));
console.log(`done: ${report.length} checkpoint captures`);
