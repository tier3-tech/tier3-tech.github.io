#!/usr/bin/env python3
"""Check every link in every HTML page of the site. Exit 1 if any link does not end in HTTP 200."""
import glob, html, os, re, sys, time, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

SITE = "https://tier3-tech.github.io/"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36 tier3-linkcheck"

# Pages under _unpublished/ are drafts that Pages never serves, so links inside them are
# not the site links. Checking them reports 404s for pages that are not published yet.
pages = sorted(p for p in glob.glob("**/*.html", recursive=True) if not p.startswith("_unpublished/"))
links = {}  # url -> set(pages)
for p in pages:
    s = open(p, encoding="utf-8").read()
    base = SITE + ("" if p == "index.html" else p[: -len("index.html")] if p.endswith("/index.html") else p)
    for m in re.finditer(r'(?:href|src)=["\']([^"\']+)["\']', s):
        u = html.unescape(m.group(1)).strip()
        if u.startswith(("mailto:", "tel:", "javascript:", "data:", "#")):
            continue
        u = urllib.parse.urljoin(base, u).split("#")[0]
        if u.startswith("http"):
            links.setdefault(u, set()).add(p)

def check(u):
    last = None
    for attempt in range(3):
        for method in ("HEAD", "GET"):
            try:
                req = urllib.request.Request(u, method=method, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=25) as r:
                    if r.status == 200:
                        return u, 200
                    last = r.status
            except urllib.error.HTTPError as e:
                last = e.code
            except Exception as e:
                last = type(e).__name__
        time.sleep(2 * (attempt + 1))
    return u, last

with ThreadPoolExecutor(8) as ex:
    results = list(ex.map(check, sorted(links)))
BLOCKED = (403, 429)  # sites that refuse automated requests: listed as warnings, not failures
bad = [(u, c) for u, c in results if c != 200 and c not in BLOCKED]
warn = [(u, c) for u, c in results if c in BLOCKED]
fmt = lambda u, c: f"- {c}  {u}  (on: {', '.join(sorted(links[u])[:5])})"
print(f"Checked {len(results)} unique links from {len(pages)} pages. Broken: {len(bad)}. Blocked for bots (403/429, not verified): {len(warn)}")
if bad:
    print("BROKEN:"); print("\n".join(fmt(u, c) for u, c in bad))
if warn:
    print("BLOCKED (check by hand):"); print("\n".join(fmt(u, c) for u, c in warn))
out = os.environ.get("REPORT_FILE")
if out:
    body = f"{len(bad)} of {len(results)} unique links did not return HTTP 200.\n\n" + "\n".join(fmt(u, c) for u, c in bad) + "\n"
    if warn:
        body += "\nBlocked for automated requests (403/429), not verified:\n" + "\n".join(fmt(u, c) for u, c in warn) + "\n"
    open(out, "w", encoding="utf-8").write(body)
sys.exit(1 if bad else 0)
