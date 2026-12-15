#!/usr/bin/env node
/**
 * Functional tests for shared site systems (outside Muse-owned pages):
 * portfolio search/filter, automation-lab tabs + simulations, pricing CTAs.
 * Usage: node tools/test_site_systems.mjs --site site-source --out artifacts/site-systems.json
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
const OUT = path.resolve(ROOT, get('--out', 'artifacts/site-systems.json'));
const PORT = 4184;
const MIME = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.woff2': 'font/woff2', '.json': 'application/json', '.xml': 'application/xml', '.webmanifest': 'application/manifest+json' };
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
const results = [];
async function test(name, route, fn) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  try {
    await page.goto(`http://127.0.0.1:${PORT}${route}`, { waitUntil: 'networkidle', timeout: 30000 });
    const detail = await fn(page);
    results.push({ name, route, pass: true, detail, jsErrors: errors });
    console.log(`PASS ${name}: ${detail}`);
  } catch (e) {
    results.push({ name, route, pass: false, detail: String(e).slice(0, 250), jsErrors: errors });
    console.log(`FAIL ${name}: ${String(e).slice(0, 180)}`);
  } finally { await page.close(); }
}

await test('portfolio-renders-cards', '/portfolio/', async p => {
  await p.waitForFunction(() => document.querySelectorAll('.industry-card').length > 0, null, { timeout: 10000 });
  const n = await p.locator('.industry-card').count();
  return `${n} cards rendered`;
});
await test('portfolio-search-filters', '/portfolio/', async p => {
  await p.waitForFunction(() => document.querySelectorAll('.industry-card').length > 0, null, { timeout: 10000 });
  await p.fill('#search', 'roofing');
  await p.waitForTimeout(300);
  const n = await p.locator('.industry-card').count();
  const txt = await p.textContent('#result-count');
  if (n < 1) throw new Error('search returned 0 cards');
  return `${n} cards for "roofing"; count="${txt.trim()}"`;
});
await test('portfolio-card-links', '/portfolio/', async p => {
  await p.waitForFunction(() => document.querySelectorAll('.industry-card').length > 0, null, { timeout: 10000 });
  const bad = await p.evaluate(() => [...document.querySelectorAll('.card-actions')].flatMap(d => [...d.querySelectorAll('a')]).filter(a => a.textContent.includes('<svg')).length);
  if (bad > 0) throw new Error(`${bad} links show raw SVG markup`);
  const open = await p.evaluate(() => [...document.querySelectorAll('.card-actions a[target="_blank"]')].length);
  return `no raw markup; ${open} new-tab demo links`;
});
await test('portfolio-show-all', '/portfolio/', async p => {
  await p.waitForFunction(() => document.querySelectorAll('.industry-card').length > 0, null, { timeout: 10000 });
  const before = await p.locator('.industry-card').count();
  await p.click('#show-all');
  await p.waitForTimeout(300);
  const after = await p.locator('.industry-card').count();
  if (after <= before) throw new Error(`show-all did not expand (${before} -> ${after})`);
  return `${before} -> ${after} cards`;
});
await test('autolab-tabs', '/automation-lab/', async p => {
  await p.click('#tab-booking');
  const sel = await p.getAttribute('#tab-booking', 'aria-selected');
  const vis = await p.evaluate(() => getComputedStyle(document.getElementById('booking')).display);
  if (sel !== 'true') throw new Error('booking tab not selected');
  return `booking tab selected; panel display=${vis}`;
});
await test('autolab-reception-sim', '/automation-lab/', async p => {
  await p.selectOption('#reception-q', 'smell');
  await p.click('button[data-action="reception"]');
  const out = await p.textContent('#reception-out');
  if (!out.includes('gas utility') && !out.includes('emergency')) throw new Error('gas-safety branch wrong: ' + out.slice(0, 120));
  await p.selectOption('#reception-q', 'hot');
  await p.click('button[data-action="reception"]');
  const out2 = await p.textContent('#reception-out');
  if (!out2.includes('No diagnosis')) throw new Error('hot branch wrong');
  return 'gas-safety + hot branches answer safely';
});
await test('autolab-booking-sim', '/automation-lab/', async p => {
  await p.click('#tab-booking');
  await p.selectOption('#book-service', 'Repair assessment');
  await p.click('button[data-action="booking"]');
  const out = await p.textContent('#booking-out');
  if (!out.includes('Repair assessment') || !out.includes('fictional')) throw new Error('booking out wrong: ' + out.slice(0, 120));
  return 'booking preview echoes service + fictional disclaimer';
});
await test('autolab-restaurant-math', '/automation-lab/', async p => {
  await p.click('#tab-restaurant');
  await p.selectOption('#food-item', '8');
  await p.click('button[data-action="restaurant"]');
  const out = await p.textContent('#restaurant-out');
  if (!out.includes('$8.00') || !out.includes('Not placed')) throw new Error('order math wrong: ' + out.slice(0, 120));
  return 'order total $8.00 reconciles with $8 item; not placed';
});
await test('autolab-estimate-no-price', '/automation-lab/', async p => {
  const tabs = await p.locator('[role=tab]').count();
  const estimateTab = p.locator('[role=tab]', { hasText: /stimat/i });
  if (await estimateTab.count() > 0) {
    await estimateTab.first().click();
    await p.click('button[data-action="estimate"]');
    const out = await p.textContent('#estimate-out');
    if (!out.includes('written proposal')) throw new Error('estimate promises price: ' + out.slice(0, 120));
    return 'estimate defers price to written proposal';
  }
  return `no estimate tab (${tabs} tabs); skipped`;
});
await test('pricing-ctas', '/pricing/', async p => {
  const links = await p.locator('a[href*="#contact"], a[href*="mailto:"]').count();
  if (links < 1) throw new Error('no contact CTA on pricing');
  return `${links} contact CTAs`;
});
await test('sitemap-has-industries-hub', '/sitemap.xml', async p => {
  const txt = await p.content();
  if (!txt.includes('deploylocal.app/industries/</loc>')) throw new Error('industries hub missing from sitemap');
  return 'industries hub present in sitemap';
});
await test('privacy-route', '/privacy', async p => {
  const title = await p.title();
  const body = await p.textContent('main, body');
  if (!/privacy/i.test(title)) throw new Error('wrong title: ' + title);
  if (!/privacy notice/i.test(body)) throw new Error('policy content missing');
  return `200, title="${title}", policy body present`;
});
await test('terms-route', '/terms', async p => {
  const title = await p.title();
  const body = await p.textContent('main, body');
  if (!/terms/i.test(title)) throw new Error('wrong title: ' + title);
  if (!/terms of service/i.test(body)) throw new Error('terms content missing');
  return `200, title="${title}", terms body present`;
});
await test('footer-policy-links-resolve', '/', async p => {
  const hrefs = await p.evaluate(() => [...document.querySelectorAll('footer a')].map(a => a.getAttribute('href')).filter(h => h && /privacy|terms/.test(h)));
  if (!hrefs.includes('/privacy') || !hrefs.includes('/terms')) throw new Error('footer links: ' + hrefs.join(','));
  for (const h of ['/privacy', '/terms']) {
    const r = await p.goto('http://127.0.0.1:4184' + h);
    if (!r || r.status() !== 200) throw new Error(h + ' did not resolve');
  }
  return 'footer links /privacy + /terms both resolve 200';
});
await test('demos-noindexed', '/demos/voltworks/', async p => {
  const robots = await p.getAttribute('meta[name="robots"]', 'content');
  if (!robots || !robots.includes('noindex')) throw new Error('demos page indexable: ' + robots);
  const img = await p.getAttribute('.hero-photo img', 'src');
  if (!img || img.includes('unsplash.com')) throw new Error('hero still hotlinked: ' + img);
  return `robots=${robots}; hero=${img}`;
});

await browser.close();
server.close();
const passed = results.filter(r => r.pass).length;
fs.mkdirSync(path.dirname(OUT), { recursive: true });
fs.writeFileSync(OUT, JSON.stringify({ checkedAt: new Date().toISOString(), passed, total: results.length, results }, null, 2));
console.log(`\n${passed}/${results.length} site-system tests pass`);
process.exit(passed === results.length ? 0 : 1);
