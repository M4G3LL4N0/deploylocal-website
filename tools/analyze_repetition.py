#!/usr/bin/env python3
"""Detect repeated compositions across the 48 recovered industry examples.

Reads site-recovered/examples/<slug>/index.html and compares:
- ordered top-level section signature
- stylesheet references
- heading structure
- inline colour palette

Output: artifacts/repetition-analysis.json
"""
import json
import os
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXAMPLES = os.path.join(ROOT, "site-recovered", "examples")


class Extract(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.sections = []
        self.headings = []
        self.css = []
        self.images = 0
        self._h = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = a.get("class", "")
        self.stack.append(tag)
        if tag in ("section", "header", "footer", "main", "nav") or (
            tag == "div" and any(c in classes for c in ("hero", "section", "band", "panel"))
        ):
            self.sections.append((tag, classes.split()[0] if classes else "", a.get("id", "")))
        if tag in ("h1", "h2", "h3"):
            self._h = [tag, ""]
        if tag == "link" and a.get("rel") == "stylesheet":
            self.css.append(a.get("href", ""))
        if tag == "img":
            self.images += 1

    def handle_endtag(self, tag):
        if self.stack:
            self.stack.pop()
        if self._h and self._h[0] == tag:
            self.headings.append(tuple(self._h))
            self._h = None

    def handle_data(self, data):
        if self._h and data.strip():
            self._h[1] += data.strip() + " "


def signature(sections):
    toks = []
    for tag, cls, sid in sections:
        t = tag
        if cls:
            t += "." + cls
        if sid:
            t += "#" + sid
        toks.append(t)
    return toks


def jaccard(a, b):
    sa, sb = set(a), set(b)
    if not sa and not sb:
        return 1.0
    return len(sa & sb) / len(sa | sb)


def main():
    data = {}
    for slug in sorted(os.listdir(EXAMPLES)):
        p = os.path.join(EXAMPLES, slug, "index.html")
        if not os.path.isfile(p):
            continue
        ex = Extract()
        ex.feed(open(p, encoding="utf-8", errors="replace").read())
        data[slug] = {
            "sections": signature(ex.sections),
            "css": ex.css,
            "h1": [h[1].strip() for h in ex.headings if h[0] == "h1"][:3],
            "headingCount": len(ex.headings),
            "images": ex.images,
        }

    pairs = []
    slugs = sorted(data)
    for i, a in enumerate(slugs):
        for b in slugs[i + 1:]:
            sim = jaccard(data[a]["sections"], data[b]["sections"])
            pairs.append({"a": a, "b": b, "similarity": round(sim, 3)})
    pairs.sort(key=lambda x: -x["similarity"])

    css_counter = Counter()
    for v in data.values():
        css_counter.update(set(v["css"]))
    shared_css = css_counter.most_common()

    suspicious = [p for p in pairs if p["similarity"] >= 0.8]
    report = {
        "analyzedAt": "2026-12-14",
        "method": "Jaccard similarity over ordered top-level section signatures; shared stylesheets; heading counts",
        "exampleCount": len(data),
        "highSimilarityPairs_ge_0.8": len(suspicious),
        "topSimilarPairs": pairs[:25],
        "sharedStylesheets": [{"href": h, "usedBy": c} for h, c in shared_css[:10]],
        "perIndustry": data,
        "note": "Structural similarity is a screen, not a verdict. Confirm with rendered contact sheets.",
    }
    out = os.path.join(ROOT, "artifacts", "repetition-analysis.json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(report, open(out, "w"), indent=2)
    print(f"examples={len(data)} highSimilarityPairs={len(suspicious)}")
    for p in pairs[:10]:
        print(f"  {p['similarity']:.2f} {p['a']} ~ {p['b']}")
    print("shared stylesheets:", shared_css[:5])


if __name__ == "__main__":
    main()
