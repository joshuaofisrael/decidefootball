#!/usr/bin/env python3
"""Link check for changed Dec 31 pages + legal pages."""
from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UA = "DecideFootballLegalGateBot/1.0 (+https://decidefootball.com; legal-gate review)"
PAGES = [
    "news/mauricio-pochettino-starts-andrey-santos-manchester-united-sunderland-premier-league/index.html",
    "news/xabi-alonso-starts-chizaram-ezenwata-debut-ipswich-chelsea-premier-league/index.html",
    "privacy/index.html",
    "terms/index.html",
    "image-policy/index.html",
]


def check(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return {"url": url, "status": r.status, "final": r.geturl()}
    except urllib.error.HTTPError as e:
        return {"url": url, "status": e.code, "final": url, "error": str(e)}
    except Exception as e:
        return {"url": url, "status": None, "error": str(e)}


def main():
    urls = set()
    for rel in PAGES:
        html = (ROOT / rel).read_text(errors="ignore")
        for u in re.findall(r'href="(https?://[^"]+)"', html):
            if "decidefootball.com" in u:
                continue
            urls.add(u)
    # always include known official checks
    urls.update(
        [
            "https://www.sportsmole.co.uk/football/man-utd/relegation-battle/news/amads-future-becomes-clear-as-poch-confirms-man-utd-xi-for-sunderland-clash_612123.html",
            "https://www.skysports.com/football/news/13626750/man-utd-2-0-sunderland-bruno-fernandes-scores-after-penalty-miss-as-united-ease-relegation-fears-with-back-to-back-wins",
            "https://www.chelseafc.com/en/news/article/alonso-on-ezenwata-trust-and-joao-pedro-caution",
            "https://www.chelseafc.com/en/news/article/match-report-ipswich-town-0-4-chelsea",
            "https://www.manutd.com/en/news",
        ]
    )
    results = [check(u) for u in sorted(urls)]
    (ROOT / "tests" / "link_check_results.json").write_text(json.dumps(results, indent=2))
    for r in results:
        print(r["status"], r["url"][:120])


if __name__ == "__main__":
    main()
