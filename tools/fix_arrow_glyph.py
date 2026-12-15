#!/usr/bin/env python3
"""Replace the text arrow glyph (U+2197) with an inline SVG arrow.

The text glyph depends on a system fallback font and renders as a square
("tofu") where none of the available fonts contain it. An inline SVG renders
identically everywhere, inherits currentColor, and is hidden from assistive
technology.

Usage: python3 tools/fix_arrow_glyph.py --site site-source [--dry-run]
Idempotent: pages that already use .omega-arrow are skipped.
"""
import argparse
import os
import re

ARROW = '\u2197'
SVG = ('<svg class="omega-arrow" viewBox="0 0 12 12" aria-hidden="true" '
       'focusable="false"><path d="M2.5 9.5 9.5 2.5M4.2 2.5h5.3v5.3"/></svg>')
CSS = ('.omega-arrow{width:.62em;height:.62em;display:inline-block;'
       'vertical-align:-.02em;fill:none;stroke:currentColor;stroke-width:1.5;'
       'stroke-linecap:round;stroke-linejoin:round}')


def replace_text_nodes(html):
    """Replace ARROW only outside tags and comments."""
    out = []
    i = 0
    n = 0
    in_tag = False
    while i < len(html):
        ch = html[i]
        if in_tag:
            out.append(ch)
            if ch == '>':
                in_tag = False
            i += 1
            continue
        if ch == '<':
            # comment?
            if html.startswith('<!--', i):
                j = html.find('-->', i)
                j = len(html) - 3 if j < 0 else j
                out.append(html[i:j + 3])
                i = j + 3
                continue
            in_tag = True
            out.append(ch)
            i += 1
            continue
        if ch == ARROW:
            out.append(SVG)
            n += 1
            i += 1
            continue
        out.append(ch)
        i += 1
    return ''.join(out), n


def ensure_css(html):
    if '.omega-arrow{' in html:
        return html
    m = re.search(r'</style>', html)
    if m:
        return html[:m.start()] + CSS + html[m.start():]
    # no style block: add one before </head>
    block = '<style>' + CSS + '</style>'
    if '</head>' in html:
        return html.replace('</head>', block + '</head>', 1)
    return block + html


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--site', default='site-source')
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()
    files = arrows = 0
    for root, _, fs in os.walk(args.site):
        for f in fs:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f)
            s = open(p, encoding='utf-8').read()
            if 'omega-arrow' in s:
                continue
            new, n = replace_text_nodes(s)
            if not n:
                continue
            new = ensure_css(new)
            files += 1
            arrows += n
            if not args.dry_run:
                open(p, 'w', encoding='utf-8').write(new)
    print(f"{'would replace' if args.dry_run else 'replaced'} {arrows} arrows across {files} files")


if __name__ == '__main__':
    main()
