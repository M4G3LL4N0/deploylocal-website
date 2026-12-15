#!/usr/bin/env node
/**
 * Functional interaction tests for the Common Grounds Coffee demonstration.
 * Exercises every simulated workflow and asserts deterministic state changes.
 * Usage: node tools/test_coffee_interactions.mjs
 */
import { chromium } from 'playwright';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SITE = path.join(ROOT, 'site-source');
const OUT = path.join(ROOT, 'artifacts/omega-x11-interactions.json');
const PORT = 4184;
const MIME = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg' };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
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

await test('menu-tabs', '/examples/coffee-shops/menu/', async p => {
  await p.click('#mt-filter');
  const sel = await p.getAttribute('#mt-filter', 'aria-selected');
  const hidden = await p.getAttribute('#m-espresso', 'hidden');
  if (sel !== 'true' || hidden === null) throw new Error('filter tab did not switch');
  return 'filter tab selected, espresso panel hidden';
});

await test('ticket-builder', '/examples/coffee-shops/order/', async p => {
  const before = await p.textContent('[data-ticket-total]');
  await p.click('[data-group="drink"] .chip[data-value="latte"]');
  await p.click('[data-group="size"] .chip[data-value="l"]');
  await p.click('[data-group="extra"] .chip[data-value="bun"]');
  const after = await p.textContent('[data-ticket-total]');
  const rows = await p.locator('[data-ticket-items] .t-row').count();
  if (before !== '$3.00') throw new Error('unexpected start total ' + before);
  if (after !== '$11.75') throw new Error('unexpected total ' + after);
  if (rows !== 5) throw new Error('expected 5 ticket rows, got ' + rows);
  await p.click('[data-ticket-send]');
  const state = await p.textContent('[data-ticket-state]');
  if (!/Sent to barista/.test(state)) throw new Error('send state missing: ' + state);
  if (!(await p.isDisabled('[data-ticket-send]'))) throw new Error('send not disabled after send');
  await p.click('[data-ticket-reset]');
  const reset = await p.textContent('[data-ticket-total]');
  if (reset !== '$3.00') throw new Error('reset failed: ' + reset);
  return '3 choices -> $11.75, sent state, reset to $3.00';
});

await test('brew-lab', '/examples/coffee-shops/brew/', async p => {
  const body0 = await p.textContent('[data-p-body]');
  await p.locator('[data-grind]').fill('90');
  await p.locator('[data-temp]').fill('95');
  const body1 = await p.textContent('[data-p-body]');
  const grind = await p.textContent('[data-grind-out]');
  if (body0 === body1) throw new Error('profile did not change');
  if (!grind.includes('90')) throw new Error('grind output not updated: ' + grind);
  return `body ${body0} -> ${body1} at 90 μm / 95°C`;
});

await test('loyalty-card', '/examples/coffee-shops/loyalty/', async p => {
  for (let i = 0; i < 8; i++) await p.click('[data-loyalty-buy]');
  const note = await p.textContent('[data-loyalty-note]');
  if (!/reward unlocked/.test(note)) throw new Error('reward not reached: ' + note);
  const on = await p.locator('.stamp.on').count();
  if (on !== 8) throw new Error('expected 8 filled stamps, got ' + on);
  await p.click('[data-loyalty-reset]');
  const note2 = await p.textContent('[data-loyalty-note]');
  if (!/0 of 9/.test(note2)) throw new Error('reset failed: ' + note2);
  return '8 purchases -> reward, reset -> 0 of 9';
});

await test('event-filter', '/examples/coffee-shops/events/', async p => {
  await p.click('[data-event-filter] button[data-filter="cupping"]');
  const visible = await p.locator('[data-event]:not([hidden])').count();
  const hidden = await p.locator('[data-event="class"][hidden]').count();
  if (visible !== 2) throw new Error('expected 2 cuppings, got ' + visible);
  if (hidden !== 2) throw new Error('classes not hidden');
  return 'cupping filter shows 2 events, hides classes';
});

await test('bean-explorer', '/examples/coffee-shops/coffee/', async p => {
  await p.click('[data-bean-filter="decaf"]');
  const visible = await p.locator('[data-bean]:not([hidden])').count();
  await p.click('[data-bean-filter="all"]');
  await p.fill('[data-bean-search]', 'jasmine');
  const searched = await p.locator('[data-bean]:not([hidden])').count();
  if (visible !== 1) throw new Error('decaf filter expected 1, got ' + visible);
  if (searched !== 1) throw new Error('jasmine search expected 1, got ' + searched);
  return 'decaf -> 1 bean; search jasmine -> 1 bean';
});

await test('subscription-planner', '/examples/coffee-shops/subscribe/', async p => {
  const t0 = await p.textContent('[data-sub-total]');
  await p.selectOption('[data-sub-bags]', '1');
  await p.selectOption('[data-sub-freq]', '30');
  const t1 = await p.textContent('[data-sub-total]');
  if (t0 === t1) throw new Error('planner did not recompute');
  return `${t0} -> ${t1} with 1 bag / 30 days`;
});

await test('cafe-calculator', '/examples/coffee-shops/calculator/', async p => {
  const n0 = await p.textContent('[data-out="net"]');
  await p.fill('[name="orders"]', '300');
  const n1 = await p.textContent('[data-out="net"]');
  const margin = await p.textContent('[data-out="margin"]');
  if (n0 === n1) throw new Error('net did not change');
  if (!/%/.test(margin)) throw new Error('margin missing');
  return `net ${n0} -> ${n1} at 300 orders/day (margin ${margin})`;
});

await test('dashboard-rail', '/examples/coffee-shops/dashboard/', async p => {
  const ready0 = await p.textContent('[data-dash-ready]');
  await p.click('.order[data-state="brewing"] button');
  const readyCount = await p.locator('.order[data-state="ready"]').count();
  const ready1 = await p.textContent('[data-dash-ready]');
  if (readyCount !== 2) throw new Error('expected 2 ready orders, got ' + readyCount);
  if (ready0 === ready1) throw new Error('ready counter did not change');
  return `brewing order advanced; ready ${ready0} -> ${ready1}`;
});

await test('journal-filter', '/examples/coffee-shops/journal/', async p => {
  await p.click('[data-journal-filter] button[data-filter="brew"]');
  const visible = await p.locator('[data-post]:not([hidden])').count();
  if (visible !== 2) throw new Error('expected 2 brew posts, got ' + visible);
  return 'brew filter shows 2 posts';
});

await test('contact-form-validation', '/examples/coffee-shops/contact/', async p => {
  await p.click('form[data-form] button[type=submit]');
  const bad = await p.textContent('[data-form-status]');
  if (!/highlighted/.test(bad)) throw new Error('empty form not rejected: ' + bad);
  await p.fill('#k-name', 'Alex');
  await p.fill('#k-email', 'alex@example.com');
  await p.fill('#k-msg', 'Do you roast decaf on Fridays?');
  await p.click('form[data-form] button[type=submit]');
  const ok = await p.textContent('[data-form-status]');
  if (!/simulated contact form/.test(ok)) throw new Error('success message missing: ' + ok);
  return 'empty -> rejected; valid -> simulated success';
});

await test('mobile-nav', '/examples/coffee-shops/', async p => {
  await p.setViewportSize({ width: 390, height: 844 });
  await p.click('.menu-btn');
  const open = await p.getAttribute('#primary-navigation', 'class');
  const expanded = await p.getAttribute('.menu-btn', 'aria-expanded');
  if (!open.includes('open') || expanded !== 'true') throw new Error('mobile nav did not open');
  return 'mobile nav opens at 390px with aria-expanded=true';
});

await test('width-sweep', '/examples/coffee-shops/order/', async p => {
  const widths = [320, 390, 430, 768, 1024, 1440, 1920];
  const bad = [];
  for (const w of widths) {
    await p.setViewportSize({ width: w, height: 900 });
    const over = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    if (over > 1) bad.push(`${w}px:${over}`);
  }
  if (bad.length) throw new Error('overflow at ' + bad.join(','));
  return 'no horizontal overflow at 320/390/430/768/1024/1440/1920';
});

await browser.close();
server.close();
const passed = results.filter(r => r.pass).length;
fs.mkdirSync(path.dirname(OUT), { recursive: true });
fs.writeFileSync(OUT, JSON.stringify({ checkedAt: new Date().toISOString(), passed, total: results.length, results }, null, 2));
console.log(`\n${passed}/${results.length} interaction tests pass`);
process.exit(passed === results.length ? 0 : 1);
