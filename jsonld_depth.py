#!/usr/bin/env python3
"""Report how deeply nested a page's JSON-LD is, using Context.dev's keyless scrape API.

Context: Convex component validators capped API responses at 7 levels, but
Yoast/WooCommerce/AIOSEO JSON-LD nests 9-10 levels (context-dot-dev/convex-component#10).
Usage: python jsonld_depth.py URL [URL ...]
No API key needed (keyless scrape, rate limited, never billed). Stdlib only.
"""
import json, re, sys, urllib.request

API = "https://api.context.dev/v1/web/scrape"
LD = re.compile(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', re.S | re.I)


def depth(v):
    if isinstance(v, dict):
        return 1 + max((depth(x) for x in v.values()), default=0)
    if isinstance(v, list):
        return 1 + max((depth(x) for x in v), default=0)
    return 0


def scrape_html(url):
    body = json.dumps({"url": url, "formats": {"html": True}}).encode()
    req = urllib.request.Request(API, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        d = json.load(r)
    return (d.get("html") or {}).get("data") or ""


def blocks(html):
    out = []
    for m in LD.finditer(html):
        try:
            out.append(json.loads(m.group(1)))
        except ValueError:
            pass
    return out


def main(urls):
    for u in urls:
        b = blocks(scrape_html(u))
        ds = [depth(x) for x in b]
        flag = "  <-- exceeds 7 levels" if ds and max(ds) > 7 else ""
        print(f"{u}: {len(b)} JSON-LD block(s), max depth {max(ds, default=0)}{flag}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
