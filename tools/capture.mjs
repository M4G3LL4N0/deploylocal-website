#!/usr/bin/env node
/**
 * Deterministic screenshot capture for the recovered DeployLocal site.
 *
 * Usage:
 *   node tools/capture.mjs --viewport desktop [--routes all|flagship|/path,/path]
 *   node tools/capture.mjs --viewport mobile --routes all
 *
 * Output: screenshots/<viewport>/<route-slug>.png (full page)
 * Evidence log: screenshots/<viewport>/capture-report.json
 */
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const PORT = 4173;

const args = process.argv.slice(2);
const get = (flag, fallback) => {
  const i = args.indexOf(flag);
  return i >= 0 ? args[i + 1] : fallback;
};
const SITE = path.resolve(ROOT, get('--site', 'site-recovered'));
const OUTROOT = path.resolve(ROOT, get('--out', 'screenshots'));
const viewportName = get('--viewport', 'desktop');
const routesArg = get('--routes', 'flagship');
const VIEWPORTS = {
  desktop: { width: 1440, height: 1000 },
  mobile: { width: 390, height: 844 },
  tablet: { width: 768, height: 1024 },
};
const viewport = VIEWPORTS[viewportName] ?? VIEWPORTS.desktop;

const FLAGSHIPS = [
  '/', '/portfolio/', '/pricing/', '/automation-lab/',
  '/examples/remodeling/', '/examples/hvac/', '/examples/auto-detailing/',
  '/examples/restaurants/', '/examples/med-spas/', '/examples/accounting/',
  '/industries/remodeling/', '/industries/hvac/', '/industries/auto-detailing/',
  '/industries/restaurants/', '/industries/med-spas/', '/industries/accounting/',
];

function routesFromSitemap() {
  const xml = fs.readFileSync(path.join(SITE, 'sitemap.xml'), 'utf8');
  return [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)]
    .map(m => new URL(m[1]).pathname)
    .filter(p => fs.existsSync(path.join(SITE, p.replace(/^\//, ''), p.endsWith('/') ? 'index.html' : '')))
    .filter(p => !p.startsWith('/privacy') && !p.startsWith('/terms'));
}

function resolveRoutes() {
  if (routesArg === 'all') return routesFromSitemap();
  if (routesArg === 'flagship') return FLAGSHIPS;
  return routesArg.split(',').map(s => s.trim()).filter(Boolean);
}

const MIME = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp',
  '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.woff2': 'font/woff2',
  '.webmanifest': 'application/manifest+json', '.json': 'application/json',
  '.xml': 'application/xml', '.ico': 'image/x-icon', '.avif': 'image/avif',
};

function startServer() {
  return new Promise(resolve => {
    const server = http.createServer((req, res) => {
      let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
      let file = path.join(SITE, p);
      if (p.endsWith('/')) file = path.join(file, 'index.html');
      if (!fs.existsSync(file) && fs.existsSync(file + '.html')) file += '.html';
      if (!file.startsWith(SITE) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
        res.writeHead(404); res.end('not found'); return;
      }
      res.writeHead(200, { 'Content-Type': MIME[path.extname(file)] ?? 'application/octet-stream' });
      fs.createReadStream(file).pipe(res);
    });
    server.listen(PORT, () => resolve(server));
  });
}

const slug = r => (r === '/' ? 'home' : r.replace(/^\/|\/$/g, '').replace(/[^a-z0-9-]+/gi, '-'));

(async () => {
  const routes = resolveRoutes();
  const outDir = path.join(OUTROOT, viewportName);
  fs.mkdirSync(outDir, { recursive: true });
  const server = await startServer();
  const browser = await chromium.launch();
  const context = await browser.newContext({ viewport, deviceScaleFactor: 1, reducedMotion: 'reduce' });
  const report = [];
  let failed = 0;
  for (const route of routes) {
    const page = await context.newPage();
    const consoleErrors = [];
    const pageErrors = [];
    page.on('console', m => { if (m.type() === 'error') consoleErrors.push(m.text()); });
    page.on('pageerror', e => pageErrors.push(String(e)));
    try {
      const resp = await page.goto(`http://127.0.0.1:${PORT}${route}`, { waitUntil: 'networkidle', timeout: 30000 });
      await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
      await page.waitForTimeout(400);
      await page.evaluate(() => window.scrollTo(0, 0));
      await page.waitForTimeout(200);
      const file = path.join(outDir, `${slug(route)}.png`);
      await page.screenshot({ path: file, fullPage: true });
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      const entry = {
        route, status: resp?.status(), screenshot: path.relative(ROOT, file),
        horizontalOverflow: overflow, consoleErrors, pageErrors,
      };
      if (resp?.status() !== 200 || pageErrors.length || overflow > 0) failed++;
      report.push(entry);
      console.log(`${resp?.status()} ${route} overflow=${overflow} errors=${pageErrors.length + consoleErrors.length}`);
    } catch (err) {
      failed++;
      report.push({ route, error: String(err) });
      console.log(`ERROR ${route}: ${err.message}`);
    } finally {
      await page.close();
    }
  }
  await browser.close();
  server.close();
  fs.writeFileSync(path.join(outDir, 'capture-report.json'), JSON.stringify({ viewport: viewportName, capturedAt: new Date().toISOString(), total: routes.length, failed, routes: report }, null, 2));
  console.log(`\n${routes.length - failed}/${routes.length} captured cleanly to screenshots/${viewportName}/`);
  process.exit(failed ? 1 : 0);
})();
