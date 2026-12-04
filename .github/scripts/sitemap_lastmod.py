#!/usr/bin/env python3
"""Set <lastmod> on every <url> in sitemap.xml to the date of the last commit that touched that page's file."""
import os, re, subprocess, sys

PREFIX = "https://tier3-tech.github.io/"
s = open("sitemap.xml", encoding="utf-8").read()
s = re.sub(r"<lastmod>.*?</lastmod>", "", s)
count = 0
def add(m):
    global count
    url = m.group(1)
    path = url[len(PREFIX):]
    f = path + "index.html" if path == "" or path.endswith("/") else path
    if not os.path.exists(f):
        sys.exit(f"sitemap URL has no file in the repo: {url} -> {f}")
    d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", f], capture_output=True, text=True, check=True).stdout.strip()
    if not re.fullmatch(r"\d{4}-\d\d-\d\d", d):
        sys.exit(f"no git history for {f}")
    count += 1
    return f"<url><loc>{url}</loc><lastmod>{d}</lastmod></url>"
s = re.sub(r"<url><loc>(.*?)</loc></url>", add, s)
open("sitemap.xml", "w", encoding="utf-8").write(s)
print(f"lastmod set on {count} URLs")
