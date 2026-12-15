#!/usr/bin/env python3
"""Apply AA-compliant contrast overrides generated from axe results.

Usage:
  python3 tools/fix_contrast.py --site site-source --routes-file /tmp/routes.txt
  python3 tools/fix_contrast.py --site site-source --route /examples/hvac/

For each route it runs tools/axe_pairs.mjs, computes a minimally adjusted
foreground colour that meets WCAG AA against the measured background, and
writes a single <style id="omega-a11y"> block before </head>. Re-running
replaces the block, so the operation is idempotent.
"""
import argparse
import colorsys
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def hex_rgb(h):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_hex(rgb):
    return '#%02x%02x%02x' % tuple(max(0, min(255, round(c))) for c in rgb)


def lum(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return .2126 * r + .7152 * g + .0722 * b


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + .05) / (lo + .05)


def adjust(fg_hex, bg_hex, target):
    fg = hex_rgb(fg_hex); bg = hex_rgb(bg_hex)
    if ratio(fg, bg) >= target:
        return rgb_hex(fg)
    h, l, s = colorsys.rgb_to_hls(*(c / 255 for c in fg))
    direction = -1 if lum(bg) > .4 else 1
    best = fg
    for step in range(1, 101):
        nl = l + direction * step / 100
        if not 0 <= nl <= 1:
            break
        cand = tuple(c * 255 for c in colorsys.hls_to_rgb(h, nl, s))
        best = cand
        if ratio(cand, bg) >= target:
            return rgb_hex(cand)
    return rgb_hex(best)


def adjust_bg(bg_hex, fg_hex, target, direction=-1):
    bg = hex_rgb(bg_hex); fg = hex_rgb(fg_hex)
    h, l, s = colorsys.rgb_to_hls(*(c / 255 for c in bg))
    best = bg
    for step in range(1, 101):
        nl = l + direction * step / 100
        if not 0 <= nl <= 1:
            break
        cand = tuple(c * 255 for c in colorsys.hls_to_rgb(h, nl, s))
        best = cand
        if ratio(fg, cand) >= target:
            return rgb_hex(cand)
    return rgb_hex(best)


def axe_pairs(site, route):
    out = subprocess.run(
        ['node', os.path.join(ROOT, 'tools/axe_pairs.mjs'), '--site', site, '--route', route],
        capture_output=True, text=True, cwd=ROOT)
    if out.returncode != 0:
        return None
    return json.loads(out.stdout)


def html_file_for(site, route):
    rel = route.strip('/')
    for cand in (os.path.join(site, rel, 'index.html'), os.path.join(site, rel + '.html'), os.path.join(site, 'index.html')):
        if os.path.isfile(cand):
            return cand
    return None


def apply(site, route, dry=False):
    pairs = axe_pairs(site, route)
    if not pairs:
        return None
    f = html_file_for(site, route)
    if not f:
        return None
    nodes = pairs.get('nodes', [])
    src = open(f, encoding='utf-8').read()
    old = re.search(r'<style id="omega-a11y">(.*?)</style>', src, re.S)
    rules = {}
    if old:
        for sel, decl in re.findall(r'([^{}]+)\{([^{}]*)\}', old.group(1)):
            rules[sel.strip()] = decl.strip()
    for n in nodes:
        if not n.get('fg') or not n.get('bg'):
            continue
        try:
            target = float(n.get('expected') or 4.5)
        except ValueError:
            target = 4.5
        new = adjust(n['fg'], n['bg'], target)
        decl = f"color:{new} !important;opacity:1 !important"
        # If the foreground is already at an extreme (e.g. white text on a
        # coloured button), darken the background instead.
        if ratio(hex_rgb(new), hex_rgb(n['bg'])) < target:
            newbg = adjust_bg(n['bg'], n['fg'], target)
            decl += f";background-color:{newbg} !important"
        rules[n['selector']] = decl
    block = '<style id="omega-a11y">' + ''.join(f"{k}{{{v}}}" for k, v in rules.items()) + '</style>'
    src = re.sub(r'<style id="omega-a11y">.*?</style>', '', src, flags=re.S)
    if rules:
        if '</head>' in src:
            src = src.replace('</head>', block + '</head>', 1)
        else:
            src = block + src
    if not dry:
        open(f, 'w', encoding='utf-8').write(src)
    return {'route': route, 'nodes': len(nodes), 'rules': len(rules)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--site', default='site-source')
    ap.add_argument('--route', action='append', default=[])
    ap.add_argument('--routes-file')
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()
    routes = list(args.route)
    if args.routes_file:
        routes += [ln.strip() for ln in open(args.routes_file) if ln.strip()]
    if not routes:
        sys.exit('no routes')
    results = []
    for r in routes:
        res = apply(args.site, r, args.dry_run)
        print(res or f"{r}: no result")
        results.append(res)
    json.dump(results, open('/tmp/fix_contrast_results.json', 'w'), indent=2)


if __name__ == '__main__':
    main()
