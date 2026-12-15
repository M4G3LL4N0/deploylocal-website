#!/usr/bin/env node
/**
 * Build browsable contact sheets from captured screenshots.
 * Output: screenshots/contact-sheets/<viewport>.html (+ index.html)
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SHOTS = path.join(ROOT, 'screenshots');
const OUT = path.join(SHOTS, 'contact-sheets');
fs.mkdirSync(OUT, { recursive: true });

const viewports = fs.readdirSync(SHOTS, { withFileTypes: true })
  .filter(e => e.isDirectory() && e.name !== 'contact-sheets' && e.name !== 'scroll')
  .map(e => e.name);

let index = '<!doctype html><meta charset="utf-8"><title>DeployLocal OMEGA VI contact sheets</title><style>body{font:16px system-ui;margin:2rem}a{display:block;padding:.4rem 0}</style><h1>Contact sheets</h1>';
for (const vp of viewports) {
  const files = fs.readdirSync(path.join(SHOTS, vp)).filter(f => f.endsWith('.png')).sort();
  const cards = files.map(f => `<figure style="margin:0"><a href="../${vp}/${f}"><img loading="lazy" src="../${vp}/${f}" style="width:100%;display:block;border:1px solid #ccc"></a><figcaption style="font:13px system-ui;padding:.35rem 0">${f.replace(/\.png$/, '')}</figcaption></figure>`).join('\n');
  const html = `<!doctype html><meta charset="utf-8"><title>${vp} contact sheet</title>
<style>body{font-family:system-ui;margin:1.5rem;background:#f6f6f4;color:#111}h1{font-size:1.2rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1rem}</style>
<h1>DeployLocal OMEGA VI - ${vp} contact sheet (${files.length} captures)</h1><div class="grid">${cards}</div>`;
  fs.writeFileSync(path.join(OUT, `${vp}.html`), html);
  index += `<a href="${vp}.html">${vp} (${files.length})</a>`;
  console.log(`${vp}: ${files.length} captures`);
}
fs.writeFileSync(path.join(OUT, 'index.html'), index);
console.log(`wrote ${OUT}`);
