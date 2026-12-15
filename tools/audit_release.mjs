#!/usr/bin/env node
/**
 * Release gate summary for the OMEGA VI workspace.
 * Reads the manifest, captures and validation artifacts and reports what is
 * actually proven. Exits non-zero while the release is not ready.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = p => (fs.existsSync(path.join(ROOT, p)) ? fs.readFileSync(path.join(ROOT, p), 'utf8') : null);
const readJson = p => (read(p) ? JSON.parse(read(p)) : null);

const manifest = readJson('docs/omega/DEPLOYLOCAL_OMEGA_VI_TASKS.json');
const desktop = readJson('screenshots/desktop/capture-report.json');
const mobile = readJson('screenshots/mobile/capture-report.json');
const routes = readJson('artifacts/route-validation.json');

const checks = [];
const add = (name, ok, detail) => checks.push({ name, ok, detail });

add('manifest covers 48 industries', manifest?.industries?.length === 48, `${manifest?.industries?.length ?? 0}/48`);
add('desktop captures exist', !!desktop, desktop ? `${desktop.total} routes, ${desktop.failed} failed` : 'missing');
add('mobile captures exist', !!mobile, mobile ? `${mobile.total} routes, ${mobile.failed} failed` : 'missing');
add('route validation', routes?.pass === true, routes ? `${routes.deadLinks.length} dead links, ${routes.metadataIssues.length} metadata issues` : 'missing');
add('48/48 desktop full-page captures', desktop?.total >= 101, `${desktop?.total ?? 0}/103 deployed routes`);
add('48/48 mobile full-page captures', mobile?.total >= 101, `${mobile?.total ?? 0}/103 deployed routes`);
add('source reconstruction complete', false, 'production source not recovered');
add('independent creative approval', false, 'no independent reviewer available in this session');
add('privacy and terms routes resolve', false, '/privacy and /terms return 404 in production');

const ready = checks.every(c => c.ok);
const report = { checkedAt: new Date().toISOString(), ready, checks };
fs.mkdirSync(path.join(ROOT, 'artifacts'), { recursive: true });
fs.writeFileSync(path.join(ROOT, 'artifacts', 'release-audit.json'), JSON.stringify(report, null, 2));

for (const c of checks) console.log(`${c.ok ? 'PASS' : 'FAIL'}  ${c.name} - ${c.detail}`);
console.log(`\nRELEASE READY: ${ready ? 'YES' : 'NO'}`);
process.exit(ready ? 0 : 1);
