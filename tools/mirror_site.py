#!/usr/bin/env python3
"""Mirror the deployed DeployLocal public site into a local static tree.

Recovery note: the OMEGA IV checkpoint archives were not present on any
accessible machine, and the production static source directory was not
recoverable. The deployed public site is therefore the authoritative
artifact. This script fetches it deterministically from the sitemap.
"""
import os
import re
import sys
import time
import urllib.parse
import urllib.request

BASE = "https://www.deploylocal.app"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site-recovered")
UA = "DeployLocal-OMEGA-VI-Recovery/1.0"
seen = set()


def fetch(url: str, binary: bool = False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
        ctype = r.headers.get("Content-Type", "")
        status = r.status
    return status, ctype, data


def local_path(url: str) -> str:
    p = urllib.parse.urlparse(url)
    path = p.path
    if path.endswith("/") or path == "":
        path += "index.html"
    if not os.path.splitext(path)[1]:
        path += "/index.html" if not path.endswith("/") else "index.html"
    return os.path.join(OUT, path.lstrip("/"))


def save(url: str, data: bytes):
    dest = local_path(url)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if dest not in seen:
        with open(dest, "wb") as f:
            f.write(data)
        seen.add(dest)
    return dest


def queue_sitemap():
    _, _, data = fetch(BASE + "/sitemap.xml")
    urls = re.findall(r"<loc>([^<]+)</loc>", data.decode("utf-8", "replace"))
    return [u.strip() for u in urls]


def extract_assets(html: str, page_url: str):
    refs = set()
    for m in re.finditer(r'(?:href|src|poster)="([^"]+)"', html):
        raw = m.group(1).strip()
        if raw.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
            continue
        absu = urllib.parse.urljoin(page_url, raw)
        if urllib.parse.urlparse(absu).netloc != urllib.parse.urlparse(BASE).netloc:
            continue
        absu = absu.split("#")[0]
        refs.add(absu)
    # srcset
    for m in re.finditer(r'srcset="([^"]+)"', html):
        for part in m.group(1).split(","):
            raw = part.strip().split(" ")[0]
            if raw:
                absu = urllib.parse.urljoin(page_url, raw)
                if urllib.parse.urlparse(absu).netloc == urllib.parse.urlparse(BASE).netloc:
                    refs.add(absu)
    return refs


def main():
    os.makedirs(OUT, exist_ok=True)
    pages = queue_sitemap()
    print(f"sitemap: {len(pages)} pages")
    queue = list(pages)
    fetchable = set(queue)
    failures = []
    while queue:
        url = queue.pop(0)
        if url in seen:
            continue
        try:
            status, ctype, data = fetch(url)
        except Exception as e:  # noqa: BLE001
            failures.append((url, str(e)))
            continue
        save(url, data)
        if "text/html" in ctype:
            html = data.decode("utf-8", "replace")
            for ref in extract_assets(html, url):
                if ref not in fetchable and ref not in seen:
                    fetchable.add(ref)
                    queue.append(ref)
        time.sleep(0.02)
    print(f"saved {len(seen)} resources to {OUT}")
    if failures:
        print("FAILURES:")
        for u, e in failures:
            print(" ", u, e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
