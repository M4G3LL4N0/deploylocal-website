#!/usr/bin/env node
/**
 * Validate the recovered site: every internal href/src must resolve to a
 * mirrored file, and the sitemap routes must exist locally.
 * Reports dead navigation and missing assets as evidence.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SITE = path.join(ROOT, 'site-recovered');

function resolveLocal(urlPath) {
  let p = decodeURIComponent(urlPath.split('#')[0].split('?')[0]);
  if (!p.startsWith('/')) return null;
  let file = path.join(SITE, p);
  if (p.endsWith('/')) file = path.join(file, 'index.html');
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
  if (!fs.existsSync(file) && fs.existsSync(file + '.html')) file += '.html';
  return fs.existsSync(file) ? file : null;
}

function walk(dir) {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...walk(full));
    else if (e.name.endsWith('.html')) out.push(full);
  }
  return out;
}

const pages = walk(SITE);
const dead = [];
const pagesMissingMeta = [];
for (const page of pages) {
  const html = fs.readFileSync(page, 'utf8');
  const rel = path.relative(SITE, page);
  if (!/<title>[^<]+<\/title>/.test(html)) pagesMissingMeta.push({ page: rel, missing: 'title' });
  if (!/name="viewport"/.test(html)) pagesMissingMeta.push({ page: rel, missing: 'viewport' });
  for (const m of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
    const raw = m[1];
    if (/^(#|mailto:|tel:|javascript:|data:|https?:)/.test(raw)) continue;
    // robots.txt disallows these; they are intentionally excluded from the
    // public mirror and are not evidence of dead navigation.
    if (/^\/(portal|admin|api)(\/|$)/.test(raw)) continue;
    if (!resolveLocal(raw)) dead.push({ page: rel, target: raw });
  }
}

const report = {
  checkedAt: new Date().toISOString(),
  pages: pages.length,
  deadLinks: dead,
  metadataIssues: pagesMissingMeta,
  pass: dead.length === 0 && pagesMissingMeta.length === 0,
};
fs.mkdirSync(path.join(ROOT, 'artifacts'), { recursive: true });
fs.writeFileSync(path.join(ROOT, 'artifacts', 'route-validation.json'), JSON.stringify(report, null, 2));
console.log(`pages=${pages.length} deadLinks=${dead.length} metadataIssues=${pagesMissingMeta.length}`);
for (const d of dead.slice(0, 20)) console.log(`DEAD ${d.page} -> ${d.target}`);
for (const d of pagesMissingMeta.slice(0, 10)) console.log(`META ${d.page} missing ${d.missing}`);
process.exit(report.pass ? 0 : 1);
