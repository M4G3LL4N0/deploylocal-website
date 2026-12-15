#!/usr/bin/env python3
"""Recover a Vercel deployment's file tree with exact bytes.

Usage:
  python3 tools/recover_deployment.py [--deployment dpl_...] [--limit N] [--dry-run]

Reads the Vercel CLI credential from the local CLI auth store. The token is
never printed. Paths are validated before writing. Every file is hashed and
checked for its expected type.
"""
import argparse
import base64
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
import time
import urllib.parse
import urllib.request

DEPLOYMENT = "dpl_CzawCcLWXRSkb4RPapuB54zoPtVU"
TEAM = "team_Lz4OCU2eTnruvq8tL9XUVkUZ"
API = "https://api.vercel.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "deployment-recovery")
AUTH = os.path.expanduser("~/Library/Application Support/com.vercel.cli/auth.json")

BINARY_EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico", ".woff", ".woff2",
              ".ttf", ".otf", ".avif", ".mp4", ".pdf", ".zip"}
TEXT_EXT = {".html", ".htm", ".css", ".js", ".mjs", ".json", ".svg", ".md", ".txt",
            ".xml", ".webmanifest", ".map", ".csv", ".ts", ".tsx", ".jsx"}


def token():
    with open(AUTH) as f:
        d = json.load(f)
    t = d.get("token")
    if not t:
        sys.exit("no Vercel token available")
    return t


def api_get(path, tok, retries=3):
    url = API + path
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {tok}",
        "User-Agent": "DeployLocal-OMEGA-VII-Recovery/1.0",
    })
    last = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 * (attempt + 1))
    raise last


def flatten(node, prefix=""):
    """Yield (path, uid) for files in a Vercel file tree."""
    name = node.get("name", "")
    path = os.path.join(prefix, name) if prefix else name
    if node.get("type") == "directory":
        for child in node.get("children", []) or []:
            yield from flatten(child, path)
    else:
        yield path, node.get("uid"), node


def safe_relpath(p):
    p = p.replace("\\", "/")
    if p.startswith("/") or re.match(r"^[A-Za-z]:", p):
        return None
    parts = [x for x in p.split("/") if x not in ("", ".")]
    if any(x == ".." for x in parts):
        return None
    return "/".join(parts)


def webp_size(b):
    if len(b) < 30 or b[:4] != b"RIFF" or b[8:12] != b"WEBP":
        return None
    chunk = b[12:16]
    if chunk == b"VP8X":
        w = 1 + int.from_bytes(b[24:27], "little")
        h = 1 + int.from_bytes(b[27:30], "little")
        return w, h
    if chunk == b"VP8 ":
        w, h = struct.unpack("<HH", b[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if chunk == b"VP8L":
        bits = int.from_bytes(b[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    return None


def validate(rel, data):
    issues = []
    ext = os.path.splitext(rel)[1].lower()
    if ext in (".png",) and not data.startswith(b"\x89PNG\r\n\x1a\n"):
        issues.append("png-magic")
    if ext in (".jpg", ".jpeg") and not data.startswith(b"\xff\xd8"):
        issues.append("jpeg-magic")
    if ext == ".webp":
        size = webp_size(data)
        if not size:
            issues.append("webp-header")
        elif size[0] < 10 or size[1] < 10:
            issues.append(f"webp-implausible-size {size}")
    if ext in (".html", ".htm"):
        low = data.lower()
        if b"<html" not in low and b"<!doctype" not in low:
            issues.append("html-missing-document")
        if b"</html>" not in low:
            issues.append("html-incomplete")
    if ext in (".js", ".mjs"):
        tmp = os.path.join("/tmp", "recover-check-" + hashlib.sha1(rel.encode()).hexdigest() + ".js")
        with open(tmp, "wb") as f:
            f.write(data)
        r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
        if r.returncode != 0:
            lines = [ln for ln in r.stderr.strip().splitlines() if ln.strip()]
            issues.append("js-syntax: " + (lines[0] if lines else "unknown"))
        os.unlink(tmp)
    return issues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--deployment", default=DEPLOYMENT)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    tok = token()
    listing = api_get(f"/v6/deployments/{args.deployment}/files?teamId={TEAM}", tok)
    entries = []
    for node in listing:
        entries.extend(list(flatten(node)))
    print(f"inventory: {len(entries)} files")

    os.makedirs(OUT, exist_ok=True)
    inventory = []
    for path, uid, node in entries:
        rel = safe_relpath(path)
        inventory.append({"path": path, "safePath": rel, "uid": uid, "mode": node.get("mode")})
    with open(os.path.join(OUT, "_inventory.json"), "w") as f:
        json.dump(inventory, f, indent=2)

    unsafe = [i for i in inventory if not i["safePath"]]
    if unsafe:
        print(f"REFUSING {len(unsafe)} unsafe paths")
        for i in unsafe:
            print("  unsafe:", i["path"])

    manifest = {"deployment": args.deployment, "team": TEAM, "recoveredAt": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "inventoryCount": len(entries), "files": [], "failures": [], "unsafePaths": [i["path"] for i in unsafe]}

    done = 0
    for item in inventory:
        rel = item["safePath"]
        if not rel:
            continue
        if args.limit and done >= args.limit:
            break
        dest = os.path.join(OUT, rel)
        if os.path.exists(dest):
            with open(dest, "rb") as f:
                data = f.read()
        else:
            try:
                resp = api_get(f"/v7/deployments/{args.deployment}/files/{item['uid']}?teamId={TEAM}", tok)
                raw = resp.get("data", "")
                # The Vercel contents endpoint base64-encodes every file,
                # text and binary alike. Decode exactly once.
                data = base64.b64decode(raw)
            except Exception as e:  # noqa: BLE001
                manifest["failures"].append({"path": rel, "uid": item["uid"], "error": str(e)[:200]})
                print("FAIL", rel, str(e)[:80])
                continue
            if not args.dry_run:
                os.makedirs(os.path.dirname(dest) or OUT, exist_ok=True)
                with open(dest, "wb") as f:
                    f.write(data)
        sha = hashlib.sha256(data).hexdigest()
        issues = validate(rel, data)
        manifest["files"].append({"path": rel, "bytes": len(data), "sha256": sha, "issues": issues})
        if issues:
            print("ISSUE", rel, issues)
        done += 1
        if done % 25 == 0:
            print(f"  {done} recovered")
        time.sleep(0.05)

    manifest["recoveredCount"] = len(manifest["files"])
    manifest["failureCount"] = len(manifest["failures"])
    manifest["issueCount"] = sum(1 for f in manifest["files"] if f["issues"])
    with open(os.path.join(OUT, "_recovery-manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    print(f"recovered={manifest['recoveredCount']} failures={manifest['failureCount']} issues={manifest['issueCount']}")


if __name__ == "__main__":
    main()
