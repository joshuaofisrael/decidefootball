#!/usr/bin/env python3
"""Decide Football static-site checks."""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

issues = []

def fail(msg):
    issues.append(msg)
    print("FAIL", msg)

# Required files
for path in (
    "index.html",
    "laws/index.html",
    "formats/index.html",
    "archive/index.html",
    "sitemap.xml",
    "robots.txt",
    "llms.txt",
    "ads.txt",
    "_redirects",
    "articles.json",
    "about/index.html",
    "privacy/index.html",
    "editorial-policy/index.html",
):
    if not os.path.isfile(path):
        fail(f"missing {path}")

# Analytics / ads invariants
home = open("index.html", encoding="utf-8").read()
if "G-TNS68J7G3M" not in home:
    fail("GA4 measurement id missing from homepage")
if "9c4f710ff2a04acb99c29039ac218aea" not in home:
    fail("Cloudflare beacon token missing from homepage")
if "adsbygoogle" in home.lower() or "ca-pub-" in home:
    fail("AdSense script unexpectedly present")
if open("ads.txt", encoding="utf-8").read().strip():
    fail("ads.txt must stay empty until AdSense approval")

# Legacy guide redirects preserved
redir = open("_redirects", encoding="utf-8").read()
for line in (
    "/guide/start-sit/ /404.html 404",
    "/guide/bowl-schedule-2026-how-to-watch/ /404.html 404",
    "/guide/christmas-nfl-how-to-watch/ /404.html 404",
    "/guide/nfl-playoffs-2027-schedule-how-to-watch/ /404.html 404",
    "/start-sit/ /404.html 404",
):
    if line not in redir:
        fail(f"legacy redirect missing: {line}")

articles = json.load(open("articles.json", encoding="utf-8"))
lookups = [a for a in articles if a.get("lookup")]
if len(lookups) < 20:
    fail(f"expected at least 20 lookup pages, found {len(lookups)}")

for a in lookups:
    path = f"news/{a['slug']}/index.html"
    if not os.path.isfile(path):
        fail(f"lookup page missing: {path}")
        continue
    raw = open(path, encoding="utf-8").read()
    if '"@type": "Thing"' not in raw and '"@type":"Thing"' not in raw:
        fail(f"about Thing attribute missing: {a['slug']}")
    if not a.get("about"):
        fail(f"articles.json missing about for {a['slug']}")
    if not a.get("sources"):
        fail(f"no sources for {a['slug']}")
    for _name, url in a["sources"]:
        if not url.startswith("https://"):
            fail(f"non-https source on {a['slug']}: {url}")

# Folded news directories must be gone
fold = json.load(open("_data/fold_plan.json", encoding="utf-8"))
for item in fold["fold"]:
    slug = item["from"].rstrip("/").split("/")[-1]
    if os.path.isdir(f"news/{slug}"):
        fail(f"folded news directory still present: {slug}")
    if f'{item["from"]} {item["to"]} 301' not in redir:
        fail(f"fold redirect missing for {item['from']}")

# Ranking URLs that must remain
for slug in (
    "ifab-law-11-offside-explained",
    "ifab-law-12-handball-explained",
    "ifab-var-protocol-explained",
    "how-many-substitutes-can-a-manager-make",
    "what-is-a-false-nine",
    "double-pivot-explained",
):
    if not os.path.isfile(f"news/{slug}/index.html"):
        fail(f"ranking URL removed: {slug}")

# Broken internal links in a sample of pages
href_re = re.compile(r'href="(/[^"#?]*)"')
checked = 0
for path in ["index.html", "laws/index.html", "formats/index.html"] + sorted(
    glob.glob("news/*/index.html")
)[:40]:
    raw = open(path, encoding="utf-8").read()
    for href in set(href_re.findall(raw)):
        if href.endswith(".xml") or href.endswith(".csv") or href.endswith(".css") or href.endswith(".png") or href.endswith(".webp") or href.endswith(".svg"):
            target = href.lstrip("/")
            if not os.path.exists(target):
                fail(f"missing asset {href} from {path}")
            continue
        target = href.lstrip("/")
        if target == "" or target == "feed.xml":
            continue
        if not target.endswith("/") and "." not in os.path.basename(target):
            target = target + "/"
        file_target = "index.html" if target in ("", "/") else (
            target + "index.html" if target.endswith("/") else target
        )
        if target.startswith("news/") and "/404" in path:
            continue
        if not os.path.exists(file_target) and href not in ("/404.html",):
            # redirects may cover some; allow known redirect sources only via fold plan
            if not any(item["from"].rstrip("/") == href.rstrip("/") for item in fold["fold"]):
                if not href.startswith("/league/") and not href.startswith("/category/"):
                    fail(f"broken link {href} from {path}")
    checked += 1

print(f"checked {checked} html files, {len(lookups)} lookups")
if issues:
    print(f"issues {len(issues)}")
    return_code = 1
else:
    print("issues 0")
    return_code = 0
sys.exit(return_code)
