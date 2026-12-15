#!/usr/bin/env python3
"""Sitemap vs source-tree consistency + local asset reference check.

Usage: python3 tools/check_site_integrity.py --site site-source
Output: artifacts/site-integrity.json
"""
import argparse
import json
import os
import re
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def collect_html(site):
    out = []
    for root, _, files in os.walk(site):
        for f in files:
            if f.endswith(('.html', '.htm')):
                out.append(os.path.join(root, f))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--site', default='site-source')
    ap.add_argument('--exclude', default='')
    args = ap.parse_args()
    site = os.path.join(ROOT, args.site)
    excluded = {e.strip() for e in args.exclude.split(',') if e.strip()}

    def is_excluded(path):
        rel = os.path.relpath(path, site)
        return any(rel == e or rel.startswith(e.rstrip('/') + '/') for e in excluded)

    sm_path = os.path.join(site, 'sitemap.xml')
    sm = open(sm_path, encoding='utf-8').read()
    urls = re.findall(r'<loc>([^<]+)</loc>', sm)
    routes = []
    for u in urls:
        p = urllib.parse.urlparse(u.strip()).path
        routes.append(p)

    def resolve(route):
        rel = route.lstrip('/')
        cands = [os.path.join(site, rel, 'index.html'),
                 os.path.join(site, rel + '.html'),
                 os.path.join(site, 'index.html') if rel == '' else None]
        for c in cands:
            if c and os.path.isfile(c):
                return os.path.relpath(c, site)
        return None

    missing_routes = [(r, resolve(r) is None) for r in routes]
    unmapped = [r for r, miss in missing_routes if miss]

    pages = [p for p in collect_html(site) if not is_excluded(p)]
    # orphan pages: html files not reachable from sitemap (excluding redirect stubs is fine, report only)
    mapped = {resolve(r) for r in routes if resolve(r)}
    orphans = sorted(os.path.relpath(p, site) for p in pages if os.path.relpath(p, site) not in mapped)

    # asset references
    missing_assets = []
    exts = ('.png', '.jpg', '.jpeg', '.webp', '.svg', '.css', '.js', '.woff', '.woff2', '.json', '.xml', '.ico', '.webmanifest')
    for p in pages:
        rel = os.path.relpath(p, site)
        s = open(p, encoding='utf-8', errors='replace').read()
        refs = set()
        for m in re.finditer(r'(?:href|src)="([^"]+)"', s):
            refs.add(m.group(1))
        for m in re.finditer(r'srcset="([^"]+)"', s):
            for part in m.group(1).split(','):
                t = part.strip().split(' ')
                if t and t[0]:
                    refs.add(t[0])
        for m in re.finditer(r'url\((/[^)]+)\)', s):
            refs.add(m.group(1))
        for raw in refs:
            if raw.startswith(('#', 'mailto:', 'tel:', 'javascript:', 'data:', 'http://', 'https://', '//')):
                continue
            if raw in ('/',):
                continue
            # internal route link?
            if not os.path.splitext(raw.split('#')[0].split('?')[0])[1]:
                # route link: check it resolves to a page
                route = urllib.parse.urljoin('/' + os.path.dirname(rel) + '/', raw).split('#')[0].split('?')[0]
                if resolve(route) is None:
                    # allow clean-url .html mapping check
                    if not os.path.isfile(os.path.join(site, route.lstrip('/'), 'index.html')):
                        missing_assets.append({'page': rel, 'ref': raw, 'kind': 'route'})
                continue
            target = urllib.parse.urljoin('/' + os.path.dirname(rel) + '/', raw).split('#')[0].split('?')[0]
            fp = os.path.join(site, target.lstrip('/'))
            if os.path.splitext(target)[1].lower() in exts and not os.path.isfile(fp):
                missing_assets.append({'page': rel, 'ref': raw, 'kind': 'asset'})

    # external dependencies
    externals = set()
    for p in pages:
        s = open(p, encoding='utf-8', errors='replace').read()
        for m in re.finditer(r'(?:href|src)="((?:https?:)?//[^"]+)"', s):
            externals.add(m.group(1))

    report = {
        'site': args.site,
        'sitemapUrls': len(urls),
        'unmappedRoutes': unmapped,
        'orphanPages': orphans,
        'missingRefs': missing_assets,
        'externalDeps': sorted(externals),
    }
    out = os.path.join(ROOT, 'artifacts', 'site-integrity.json')
    json.dump(report, open(out, 'w'), indent=2)
    print(f"sitemap={len(urls)} unmapped={len(unmapped)} orphans={len(orphans)} missingRefs={len(missing_assets)}")
    for r in unmapped[:20]:
        print('  UNMAPPED', r)
    for m in missing_assets[:30]:
        print('  MISSING', m['kind'], m['page'], '->', m['ref'])
    print('external:', sorted(externals))


if __name__ == '__main__':
    main()
