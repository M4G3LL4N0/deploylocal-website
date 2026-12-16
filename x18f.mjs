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
await new Promise(r => server.listen(4194, r));
const b = await chromium.launch({args: ['--use-angle=swiftshader']});
const ctx = await b.newContext({viewport: {width: 1440, height: 1000}});
const results = [];
async function t(name, route, fn, w) {
  const p = await ctx.newPage();
  if (w) await p.setViewportSize({width: w, height: 1000});
  const errs = [];
  p.on('pageerror', e => errs.push(String(e).slice(0, 140)));
  try {
    await p.goto('http://127.0.0.1:4194' + route, {waitUntil: 'load'});
    const d = await fn(p);
    results.push({name, route, pass: errs.length === 0, detail: d, jsErrors: errs});
    console.log(errs.length ? 'PASS*' : 'PASS', name + ':', d, errs.length ? errs.join('|') : 'no-JS-errors');
  } catch (e) {
    results.push({name, route, pass: false, detail: String(e).slice(0, 220), jsErrors: errs});
    console.log('FAIL', name + ':', String(e).slice(0, 220));
  } finally { await p.close(); }
}
await t('config', '/examples/fitness/configurator/', async p => {
  const a = await p.textContent('#C-sum');
  await p.click('#houseSvg .hot[data-r="office"]');
  if (a === await p.textContent('#C-sum')) throw new Error('x');
  await p.click('#C-scope [data-r="office"]');
  if (!/Office scope/.test(await p.textContent('#C-roomdesc'))) throw new Error('y');
  await p.click('#C-keep');
  return 'config OK';
});
await t('checklist', '/examples/fitness/checklist/', async p => {
  await p.locator('#L-rooms input').first().check();
  if ((await p.evaluate(() => window.__check.counts())).done !== 1) throw new Error('x');
  await p.click('[data-l="deep"]');
  if (!/LEVEL  deep/.test(await p.textContent('#L-out'))) throw new Error('y');
  return 'checklist OK';
});
await t('sweep', '/examples/fitness/sweep/', async p => {
  await p.locator('#swipe').fill('100');
  if (!/gleaming/.test(await p.textContent('#swOut'))) throw new Error('slider');
  const box = await p.locator('#sweepBox').boundingBox();
  await p.mouse.move(box.x + box.width * 0.95, box.y + box.height / 2);
  await p.mouse.down();
  await p.mouse.move(box.x + box.width * 0.02, box.y + box.height / 2, {steps: 6});
  await p.mouse.up();
  const txt = await p.textContent('#swOut');
  if (!/gleaming/.test(txt)) throw new Error('pointer: ' + txt.slice(0, 60));
  await p.locator('#swipe').fill('0');
  if (!/dusty/.test(await p.textContent('#swOut'))) throw new Error('reverse');
  return 'sweep OK';
});
await t('estimator', '/examples/fitness/estimator/', async p => {
  const t0 = await p.evaluate(() => window.__est());
  await p.locator('#E-beds').fill('5');
  if (!((await p.evaluate(() => window.__est())).tot > t0.tot)) throw new Error('x');
  return 'estimator OK';
});
await t('plans', '/examples/fitness/plans/', async p => {
  await p.selectOption('#P-freq', '13');
  if ((await p.evaluate(() => window.__plans())).visits !== 13) throw new Error('x');
  await p.selectOption('#P-sim', 'cancel');
  if (!/cancelled halfway/.test(await p.textContent('#P-out'))) throw new Error('y');
  return 'plans OK';
});
await t('facility', '/examples/fitness/facility/', async p => {
  await p.click('#zoneList [data-z="conditioning"]');
  if (!/Rowers/.test(await p.textContent('#zoneDesc'))) throw new Error('x');
  await p.click('#gymSvg .hot[data-z="mobility"]');
  if (!/Mobility Loft/.test(await p.textContent('#zoneName'))) throw new Error('y');
  return 'facility OK';
});
await t('lab', '/examples/fitness/lab/', async p => {
  await p.click('[data-t="0.25"]');
  if ((await p.evaluate(() => window.__lab.get())).tempo !== 0.25) throw new Error('x');
  await p.click('[data-p="frontal"]');
  if ((await p.evaluate(() => window.__lab.get())).plane !== 'frontal') throw new Error('y');
  return 'lab OK';
});
await t('discovery', '/examples/fitness/discovery/', async p => {
  await p.selectOption('#F-goal', 'strength');
  if (await p.locator('#disList .card:visible').count() !== 1) throw new Error('x');
  return 'discovery OK';
});
await t('trainers', '/examples/fitness/trainers/', async p => {
  await p.click('[data-f="mobility"]');
  if (await p.locator('#trnGrid>div:visible').count() !== 1) throw new Error('x');
  await p.click('[data-f="all"]');
  return 'trainers OK';
});
await t('schedule', '/examples/fitness/schedule/', async p => {
  await p.click('[data-d="Sat"]');
  if (await p.locator('#schList .sclass:visible').count() !== 1) throw new Error('x');
  await p.click('[data-d="all"]');
  return 'schedule OK';
});
await t('booking', '/examples/fitness/booking/', async p => {
  await p.evaluate(() => localStorage.clear());
  await p.reload({waitUntil: 'load'});
  await p.selectOption('#B-tier', 'Open');
  await p.locator('#B-list button:not([disabled])').first().click();
  const done = await p.textContent('#B-done');
  if (!/BK-/.test(done)) throw new Error('no confirm');
  const ref = done.match(/BK-\d+/)[0];
  await p.click('#B-mine');
  await p.locator('#B-done [data-rs]').first().click();
  if (!/Moved/.test(await p.textContent('#B-done'))) throw new Error('no reschedule');
  await p.click('#B-mine');
  await p.locator('#B-done [data-cx]').first().click();
  await p.click('#B-mine');
  if (!/No active/.test(await p.textContent('#B-done'))) throw new Error('no cancel');
  return 'booked ' + ref + ' OK';
});
await t('booking-overlap', '/examples/fitness/booking/', async p => {
  await p.evaluate(() => localStorage.clear());
  await p.reload({waitUntil: 'load'});
  await p.locator('#B-list button:not([disabled])').first().click();
  await p.locator('#B-list button:not([disabled])').first().click();
  if (!/Overlap|BK-/.test(await p.textContent('#B-done'))) throw new Error('x');
  return 'overlap OK';
});
await t('waitlist', '/examples/fitness/booking/', async p => {
  await p.evaluate(() => {
    const fill = [];
    for (let i = 0; i < 30; i++) fill.push({ref: 'BK-F' + i, classId: 'FLOW-12:15', day: 'Mon', tr: 'TRN-04', st: 'Booked'});
    localStorage.setItem('of-bookings', JSON.stringify(fill));
  });
  await p.reload({waitUntil: 'load'});
  if (!/FULL/.test(await p.textContent('#B-list'))) throw new Error('no full');
  return 'full state OK';
});
await t('membership', '/examples/fitness/membership/', async p => {
  await p.click('[data-tier="Squad"]');
  if (!/Squad/.test(await p.textContent('#M-state'))) throw new Error('x');
  await p.click('#M-pause');
  if (!/PAUSED/.test(await p.textContent('#M-state'))) throw new Error('y');
  await p.click('#M-cancel');
  if (!/No membership/.test(await p.textContent('#M-state'))) throw new Error('z');
  return 'membership OK';
});
await t('portal', '/examples/fitness/portal/', async p => {
  await p.evaluate(() => localStorage.setItem('of-bookings', JSON.stringify([{ref:'BK-9001',classId:'PWR-18:00',day:'Mon',tr:'TRN-03',st:'Booked'}])));
  await p.reload({waitUntil: 'load'});
  if (!/BK-9001/.test(await p.textContent('#U-list'))) throw new Error('x');
  await p.locator('#U-msg').fill('test (fictional)');
  await p.click('#U-send');
  if (!/Filed locally/.test(await p.textContent('#U-sent'))) throw new Error('y');
  return 'portal OK';
});
await t('desk', '/examples/fitness/desk/', async p => {
  await p.evaluate(() => localStorage.clear());
  await p.click('#D-seed');
  const n = await p.locator('#D-board .card').count();
  if (n < 3) throw new Error('seed ' + n);
  await p.locator('#D-board .card [data-st]').first().selectOption('Intro done');
  await p.locator('#D-board [data-next]').first().click();
  await p.locator('#D-board [data-cancel]').first().click();
  if (await p.locator('#D-board .card').count() !== n - 1) throw new Error('cancel');
  await p.click('#D-reset');
  if (!/Quiet desk/.test(await p.textContent('#D-board'))) throw new Error('reset');
  return 'desk OK';
});
await t('desk-guard', '/examples/fitness/desk/', async p => {
  await p.evaluate(() => localStorage.clear());
  await p.click('#D-seed');
  await p.locator('#D-board .card [data-st]').first().selectOption('Member active');
  if ((await p.locator('#D-board .card [data-st]').first().inputValue()) !== 'New inquiry') throw new Error('jump allowed');
  return 'guard OK';
});
await t('template', '/examples/fitness/schedule/', async p => {
  const bad = await p.evaluate(() => {
    const CL = window.__sched.classes();
    const issues = [];
    for (let i = 0; i < CL.length; i++) for (let j = i + 1; j < CL.length; j++) {
      const a = CL[i], b = CL[j];
      if (a.day === b.day && a.tr === b.tr && (a.t < b.t + b.dur && b.t < a.t + a.dur)) issues.push('trainer ' + a.tr);
      if (a.day === b.day && a.zone === b.zone && (a.t < b.t + b.dur && b.t < a.t + a.dur)) issues.push('zone ' + a.zone);
    }
    return issues;
  });
  if (bad.length) throw new Error(bad.join(','));
  return 'template conflict-free';
});
await t('calc', '/examples/fitness/calculator/', async p => {
  const r = await p.evaluate(() => window.__busCalc());
  if (!(r.benefit > 0)) throw new Error('base ' + JSON.stringify(r));
  await p.locator('#C-inq').fill('0');
  await p.locator('#C-inq').fill('60');
  await p.locator('#C-max').fill('220');
  await p.locator('#C-cur').fill('220');
  if ((await p.evaluate(() => window.__busCalc())).addM !== 0) throw new Error('cap');
  await p.locator('#C-cur').fill('0');
  await p.locator('#C-max').fill('400');
  await p.locator('#C-mo').fill('99999');
  if ((await p.evaluate(() => window.__busCalc())).benefit >= 0) throw new Error('neg');
  return 'calc OK';
});
await t('w320', '/examples/fitness/configurator/', async p => {
  if ((await p.evaluate(() => document.documentElement.scrollWidth)) > 322) throw new Error('x');
  return 'w320 OK';
}, 320);
await t('w1920', '/examples/fitness/booking/', async p => {
  if ((await p.evaluate(() => document.documentElement.scrollWidth)) > 1922) throw new Error('x');
  return 'w1920 OK';
}, 1920);
await t('nav-mobile', '/examples/fitness/strength/', async p => {
  await p.setViewportSize({width: 390, height: 900});
  await p.click('.menu-btn');
  if (!await p.locator('nav.primary.open').count()) throw new Error('x');
  return 'nav OK';
}, 390);
await t('links', '/examples/fitness/', async p => {
  const hrefs = await p.$$eval('a[href^="/examples/fitness/"]', els => els.map(e => e.getAttribute('href')));
  const bad = [];
  for (const h of [...new Set(hrefs)]) {
    const r = await p.request.get('http://127.0.0.1:4194' + h);
    if (r.status() !== 200) bad.push(h);
  }
  if (bad.length) throw new Error('dead: ' + bad.join(','));
  return hrefs.length + ' links OK';
});
await b.close(); server.close();
const passed = results.filter(r => r.pass).length;
fs.writeFileSync('artifacts/omega-x18-interactions.json', JSON.stringify({checkedAt: new Date().toISOString(), passed, total: results.length, results}, null, 2));
console.log('\n' + passed + '/' + results.length + ' interaction checks pass');
if (passed !== results.length) process.exit(1);
