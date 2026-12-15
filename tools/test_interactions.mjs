#!/usr/bin/env node
/**
 * Functional interaction tests for rebuilt example sites.
 * Exercises the signature interactions and asserts synthetic state changes.
 * Usage: node tools/test_interactions.mjs --site site-source --out artifacts/muse-interactions.json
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
const OUT = path.resolve(ROOT, get('--out', 'artifacts/muse-interactions.json'));
const PORT = 4183;
const MIME = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.woff2': 'font/woff2' };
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
    await page.goto(`http://127.0.0.1:${PORT}${route}`, { waitUntil: 'load', timeout: 30000 });
    const detail = await fn(page);
    results.push({ name, route, pass: true, detail, jsErrors: errors });
    console.log(`PASS ${name}: ${detail}`);
  } catch (e) {
    results.push({ name, route, pass: false, detail: String(e).slice(0, 200), jsErrors: errors });
    console.log(`FAIL ${name}: ${String(e).slice(0, 160)}`);
  } finally { await page.close(); }
}

await test('hvac-season-tabs', '/examples/hvac/', async p => {
  await p.click('#tab-heat');
  const open = await p.getAttribute('#panel-heat', 'class');
  const tab = await p.getAttribute('#tab-heat', 'aria-selected');
  if (!open.includes('open') || tab !== 'true') throw new Error('heat panel did not open');
  return 'heat panel opens, aria-selected=true';
});
await test('hvac-intake', '/examples/hvac/', async p => {
  await p.selectOption('#symptom', 'Unusual system noise');
  await p.click('#service-form button[type=submit]');
  const t = await p.textContent('#result');
  if (!t.includes('Unusual system noise') || !t.includes('not a diagnosis')) throw new Error('unexpected handoff: ' + t);
  return 'handoff previews selection + disclaimer';
});
await test('hvac-menu', '/examples/hvac/', async p => {
  await p.setViewportSize({ width: 390, height: 844 });
  await p.click('.menu');
  const open = await p.getAttribute('#nav', 'class');
  if (!open.includes('open')) throw new Error('menu did not open');
  return 'mobile nav opens at 390px';
});
await test('plumbing-path-tabs', '/examples/plumbing/', async p => {
  await p.click('#tab-planned');
  const open = await p.getAttribute('#panel-planned', 'class');
  if (!open.includes('open')) throw new Error('planned panel did not open');
  return 'planned path opens';
});
await test('plumbing-intake-queue', '/examples/plumbing/', async p => {
  await p.selectOption('#lane', 'Drain or sewer');
  await p.click('#intake button[type=submit]');
  const rows = await p.locator('#queue tr').count();
  const hand = await p.textContent('#handoff');
  if (rows !== 1 || !hand.includes('Drain or sewer')) throw new Error('queue/handoff wrong');
  await p.click('#reset');
  const rows2 = await p.locator('#queue tr').count();
  if (rows2 !== 0) throw new Error('reset failed');
  return 'submit queues 1 ticket; reset clears';
});
await test('plumbing-calc', '/examples/plumbing/', async p => {
  await p.fill('#c-req', '100');
  const out = await p.textContent('#c-out');
  if (!out.includes('6,750')) throw new Error('calc wrong: ' + out);
  return 'calculator recomputes ($6,750)';
});
await test('roofing-slider', '/examples/roofing/', async p => {
  await p.locator('#slider').fill('80');
  const clip = await p.evaluate(() => getComputedStyle(document.querySelector('.compare .after')).clipPath);
  if (!clip.includes('80%')) throw new Error('clip did not follow: ' + clip);
  return 'before/after follows slider to 80%';
});
await test('roofing-filter', '/examples/roofing/', async p => {
  await p.click('.chips button[data-f="metal"]');
  const visible = await p.locator('.job:not(.hide)').count();
  if (visible !== 2) throw new Error('expected 2 metal jobs, got ' + visible);
  return 'filter shows 2 metal jobs';
});
await test('roofing-intake', '/examples/roofing/', async p => {
  await p.fill('#zip', '40210');
  await p.click('#intake button[type=submit]');
  const items = await p.locator('#checklist li').count();
  const hand = await p.textContent('#handoff');
  if (items !== 5 || !hand.includes('40210')) throw new Error('checklist/handoff wrong');
  return '5-item photo checklist + handoff with ZIP';
});

await browser.close();
server.close();
const passed = results.filter(r => r.pass).length;
fs.mkdirSync(path.dirname(OUT), { recursive: true });
fs.writeFileSync(OUT, JSON.stringify({ checkedAt: new Date().toISOString(), passed, total: results.length, results }, null, 2));
console.log(`\n${passed}/${results.length} interaction tests pass`);
process.exit(passed === results.length ? 0 : 1);
