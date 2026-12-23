#!/usr/bin/env python3
"""Checks for the formation-matchups lab after a site build."""
import json
import os
import re
import tactics_lab

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

tactics_lab.assert_complete()
page = open("tactics-lab/formation-matchups/index.html", encoding="utf-8").read()
assert "https://decidefootball.com/tactics-lab/formation-matchups/" in page
assert 'id="lab-pitch"' in page
assert 'id="lab-data"' in page
assert "/assets/tactics-lab.js" in page
assert "without the board" in page.lower() or "Without the board" in page
assert "googletagmanager.com/gtag/js?id=G-TNS68J7G3M" in page
assert "static.cloudflareinsights.com/beacon.min.js" in page
assert "adsbygoogle" not in page
assert "AI-generated" not in page
for label in ("4-3-3", "4-2-3-1", "4-4-2", "3-5-2", "3-4-3", "4-1-4-1"):
    assert label in page, label
for label in ("Protect a lead", "Chase a goal", "Face a low block", "Face a high press"):
    assert label in page, label
assert page.count("<h3>") >= 24
m = re.search(r'<script type="application/json" id="lab-data">(.*?)</script>', page, re.S)
assert m, "missing lab data"
payload = json.loads(m.group(1))
assert len(payload["principles"]) == 12
assert len(payload["matchups"]) == 24
js = open("assets/tactics-lab.js", encoding="utf-8").read()
for needle in ("pointerdown", "Download SVG", "lab-png", "replaceState", "ArrowLeft"):
    assert needle in js or needle in page, needle
assert "Download SVG" in page and "Download PNG" in page and "Copy link" in page

home = open("index.html", encoding="utf-8").read()
assert 'href="/tactics-lab/formation-matchups/"' in home
gloss = open("tactics-glossary/index.html", encoding="utf-8").read()
assert 'href="/tactics-lab/formation-matchups/"' in gloss
tactics = open("category/tactics/index.html", encoding="utf-8").read()
assert 'href="/tactics-lab/formation-matchups/"' in tactics
for slug in (
    "what-is-a-false-nine",
    "double-pivot-explained",
    "arteta-demands-more-chaotic-arsenal-attacks",
    "arteta-anfield-game-plan-havertz",
    "tuchel-tells-england-attack-spain-nations-league",
):
    html = open(f"news/{slug}/index.html", encoding="utf-8").read()
    assert "/tactics-lab/formation-matchups/" in html, slug
sitemap = open("sitemap.xml", encoding="utf-8").read()
assert "https://decidefootball.com/tactics-lab/formation-matchups/" in sitemap
assert open("robots.txt", encoding="utf-8").read().startswith("User-agent: *")
assert open("CNAME", encoding="utf-8").read().strip() == "decidefootball.com"
print("tactics lab checks passed")
