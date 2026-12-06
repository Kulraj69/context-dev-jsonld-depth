# context-dev-jsonld-depth

Small script that reports how deeply nested a page's JSON-LD is, using [Context.dev](https://www.context.dev)'s keyless scrape API (no API key, rate limited, not billed per their docs: https://docs.context.dev/keyless.md).

Why: Yoast, WooCommerce and All in One SEO pages nest JSON-LD 9 to 10 levels. A fixed-depth response validator rejected those valid 200 responses in the Context.dev Convex component ([issue #10](https://github.com/context-dot-dev/convex-component/issues/10), [PR #13](https://github.com/context-dot-dev/convex-component/pull/13)). This tool lets you check a page's depth.

## Use

```
python jsonld_depth.py https://yoast.com/ https://example.com
```

Output, from a real run:

```
https://yoast.com/: 1 JSON-LD block(s), max depth 6
https://example.com: 0 JSON-LD block(s), max depth 0
```

Pages deeper than 7 levels are flagged. Python 3 standard library only.

## Tests

```
pip install pytest && pytest -q
```

The 2 unit tests cover the depth function and JSON-LD extraction on a fixed HTML string. They do not call the API. The live run above is the only API check, on those two pages.

## Scope and AI assistance

Minimal tool, not a crawler: one request per URL, `application/ld+json` blocks only, invalid JSON blocks are skipped. Written with an AI assistant; tests and live run executed by me.
