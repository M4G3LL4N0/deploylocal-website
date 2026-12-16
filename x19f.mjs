import { chromium } from 'playwright';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const SITE = path.join(process.cwd(), 'site-source');
const MIME = {'.html':'text/html','.css':'text/css','.js':'text/javascript','.svg':'image/svg+xml','.jpg':'image/jpeg'};
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  let f = path.join(SITE, p);
  if (p.endsWith('/')) f = path.join(f, 'index.html');
  if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
  if (!f.startsWith(SITE) || !fs.existsSync(f)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, {'Content-Type': MIME[path.extname(f)] || 'text/html'});
  fs.createReadStream(f).pipe(res);
});
await new Promise(r => server.listen(4195, r));
const b = await chromium.launch({args: ['--use-angle=swiftshader']});
const ctx = await b.newContext({viewport: {width: 1440, height: 1000}});
const results = [];
async function t(name, route, fn, w) {
  const p = await ctx.newPage();
  if (w) await p.setViewportSize({width: w, height: 1000});
  const errs = [];
  p.on('pageerror', e => errs.push(String(e).slice(0, 140)));
  try {
    await p.goto('http://127.0.0.1:4195' + route, {waitUntil: 'load'});
    const d = await fn(p);
    results.push({name, route, pass: errs.length === 0, detail: d, jsErrors: errs});
    console.log(errs.length ? 'PASS*' : 'PASS', name + ':', d, errs.length ? errs.join('|') : 'no-JS-errors');
  } catch (e) {
    results.push({name, route, pass: false, detail: String(e).slice(0, 220), jsErrors: errs});
    console.log('FAIL', name + ':', String(e).slice(0, 220));
  } finally { await p.close(); }
}
await t('discovery', '/examples/pool-services/discovery/', async p => {
  await p.click('#dq-want button[data-v="build"]');
  await p.click('#dq-own button[data-v="none"]');
  await p.click('#dqf, #dq button[type="submit"]');
  const out = await p.textContent('#dq-out');
  if (!/studio/.test(out)) throw new Error('route: ' + out.slice(0, 80));
  if (!/\/examples\/pool-services\/studio\//.test(await p.getAttribute('#dq-go', 'href'))) throw new Error('go link');
  return 'discovery OK';
});
await t('estimator', '/examples/pool-services/estimator/', async p => {
  const t0 = await p.textContent('#E-out');
  await p.click('label:has(#E-pump)');
  const t1 = await p.textContent('#E-out');
  if (t0 === t1) throw new Error('no change');
  if (!/Pump replacement/.test(t1)) throw new Error('line');
  if (!/ROUTE ROOM/.test(t1)) throw new Error('capacity');
  return 'estimator OK';
});
await t('booking-flow', '/examples/pool-services/booking/', async p => {
  await p.selectOption('#B-svc', 'repair');
  const slot = p.locator('#B-slots button:not([disabled])').first();
  await slot.click();
  await p.fill('#B-name', 'Fictional Guest');
  await p.click('#bq button[type="submit"]');
  const out = await p.textContent('#B-out');
  if (!/SURVEY BOOKED/.test(out)) throw new Error('confirm: ' + out.slice(0, 80));
  const m = out.match(/WR-[A-Z0-9]+/);
  if (!m) throw new Error('no ref');
  const day = out.match(/20\d\d-\d\d-\d\d/)[0];
  await p.click('#B-manage .sclass button');
  const out2 = await p.textContent('#B-out');
  const day2 = out2.match(/20\d\d-\d\d-\d\d/)[0];
  if (day2 === day) throw new Error('date did not move');
  if (!/concrete/.test(out2)) throw new Error('no concrete note');
  return 'booking OK ' + m[0] + ' ' + day + '->' + day2;
});
await t('booking-conflict', '/examples/pool-services/booking/', async p => {
  await p.evaluate(() => localStorage.setItem('wren-bookings-v1', JSON.stringify([{ref: 'WR-TAKEN', svc: 'care', day: document.querySelector('#B-day').value, slot: '08:00', name: 'Taken', status: 'booked'}])));
  await p.reload({waitUntil: 'load'});
  const dis = await p.locator('#B-slots button[disabled]').count();
  if (dis < 1) throw new Error('taken slot not disabled');
  return 'conflict OK';
});
await t('portal-sync', '/examples/pool-services/portal/', async p => {
  await p.evaluate(() => { localStorage.setItem('wren-plan-v1', 'weekly'); localStorage.setItem('wren-bookings-v1', JSON.stringify([{ref: 'WR-SYNC1', svc: 'care', day: '2026-12-21', slot: '09:30', name: 'Sync Guest', status: 'booked'}])); });
  await p.reload({waitUntil: 'load'});
  if (!/WEEKLY/.test(await p.textContent('#P-plan'))) throw new Error('plan');
  if (!/WR-SYNC1/.test(await p.textContent('#P-books'))) throw new Error('booking');
  await p.click('#P-books .sclass button');
  if (!/2026-12-2/.test(await p.textContent('#P-books'))) throw new Error('resched');
  return 'portal OK';
});
await t('schedule', '/examples/pool-services/schedule/', async p => {
  const n = await p.locator('.sclass').count();
  if (n !== 10) throw new Error('windows: ' + n);
  return 'schedule OK';
});
await t('plans', '/examples/pool-services/plans/', async p => {
  await p.click('[data-plan="fortnightly"]');
  if (!/FORTNIGHTLY/.test(await p.textContent('#PLN-out'))) throw new Error('plan');
  return 'plans OK';
});
await t('lab', '/examples/pool-services/lab/', async p => {
  const t0 = await p.textContent('#L-out');
  await p.locator('#L-gal').fill('36000');
  const t1 = await p.textContent('#L-out');
  if (t0 === t1) throw new Error('turnover static');
  await p.locator('#B-ph').fill('8.6');
  if (!/OUT OF BAND/.test(await p.textContent('#B-out'))) throw new Error('band');
  return 'lab OK';
});
await t('studio', '/examples/pool-services/studio/', async p => {
  await p.click('#S-fin button[data-v="pebble"]');
  const out = await p.textContent('#S-out');
  if (!/Pebble/.test(out)) throw new Error('finish');
  if (!/horizon/.test(out)) throw new Error('range');
  return 'studio OK';
});
await t('configurator', '/examples/pool-services/configurator/', async p => {
  await p.waitForTimeout(1500);
  const gl = await p.evaluate(() => !!document.querySelector('#GL') && !document.querySelector('#GL').hidden || !document.querySelector('#GL-fallback').hidden);
  if (!gl) throw new Error('neither canvas nor fallback');
  await p.click('#G-fin button[data-v="quartz"]');
  if (!/QUARTZ/.test(await p.textContent('#G-out'))) throw new Error('readout');
  await p.click('#G-cop button[data-v="slate"]');
  if (!/SLATE/.test(await p.textContent('#G-out'))) throw new Error('coping');
  return 'configurator OK';
});
await t('desk', '/examples/pool-services/desk/', async p => {
  await p.fill('#gatecode', '0000');
  await p.click('#gatef button[type="submit"]');
  if (!(await p.locator('#ops').isHidden())) throw new Error('gate opened on wrong code');
  await p.fill('#gatecode', '1901');
  await p.click('#gatef button[type="submit"]');
  if (await p.locator('#ops').isHidden()) throw new Error('gate shut');
  const rows = await p.locator('#D-route .sclass').count();
  if (rows !== 10) throw new Error('route rows: ' + rows);
  return 'desk OK';
});
await t('calculator', '/examples/pool-services/calculator/', async p => {
  const t0 = await p.evaluate(() => window.__wrenCalc());
  await p.locator('#C-inq').fill('80');
  const t1 = await p.evaluate(() => window.__wrenCalc());
  if (!(t1.intro > t0.intro)) throw new Error('math static');
  if (!/VISIT LOAD/.test(await p.textContent('#C-out'))) throw new Error('load');
  return 'calculator OK';
});
await t('checklist', '/examples/pool-services/checklist/', async p => {
  await p.locator('#kq input').first().check();
  if (!/1 \/ 24/.test(await p.textContent('#K-out'))) throw new Error('count');
  return 'checklist OK';
});
await t('sweep', '/examples/pool-services/sweep/', async p => {
  const btns = p.locator('#SW-list .sclass button');
  if (await btns.nth(1).isDisabled() !== true) throw new Error('order not enforced');
  await btns.first().click();
  if (!/1 \/ 8/.test(await p.textContent('#SW-out'))) throw new Error('progress');
  if (await btns.nth(1).isDisabled() === true) throw new Error('step 2 still locked');
  return 'sweep OK';
});
await t('concepts', '/examples/pool-services/concepts/still-water.html', async p => {
  if (!/STILL WATER/.test(await p.content())) throw new Error('A');
  await p.goto('http://127.0.0.1:4195/examples/pool-services/concepts/night-swim.html', {waitUntil: 'load'});
  if (!/NIGHT SWIM/.test(await p.content())) throw new Error('B');
  return 'concepts OK';
});
await t('index-water', '/examples/pool-services/', async p => {
  const cv = await p.locator('#water-cv').count();
  if (cv !== 1) throw new Error('canvas');
  return 'index OK';
});
await t('menu-mobile', '/examples/pool-services/', async p => {
  await p.click('.menu-btn');
  if (!/open/.test(await p.getAttribute('nav.primary', 'class'))) throw new Error('menu');
  return 'menu OK';
}, 390);
await t('gallery', '/examples/pool-services/gallery/', async p => {
  const imgs = await p.locator('img.frame').count();
  if (imgs < 1) throw new Error('frames');
  return 'gallery OK';
});
fs.writeFileSync('artifacts/omega-x19-interactions.json', JSON.stringify(results, null, 1));
const fails = results.filter(r => !r.pass);
console.log('TOTAL', results.length, 'FAILS', fails.length);
await b.close(); server.close();
process.exit(fails.length ? 1 : 0);
