#!/usr/bin/env python3
"""Inventory legal pages and spot-check required disclosures."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "about/index.html",
    "contact/index.html",
    "privacy/index.html",
    "terms/index.html",
    "editorial-policy/index.html",
    "image-policy/index.html",
]


def text_of(html: str) -> str:
    html = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def main():
    issues = []
    for rel in REQUIRED:
        p = ROOT / rel
        if not p.exists():
            issues.append(f"missing {rel}")
            continue
        raw = p.read_text(errors="ignore")
        t = text_of(raw)
        if "Joshua Israel Ventures LLC" not in t and rel.startswith(("privacy", "terms", "about")):
            # about may only say Decide Football; privacy/terms must name LLC
            if rel.startswith(("privacy", "terms")) and "Joshua Israel Ventures LLC" not in t:
                issues.append(f"{rel}: LLC operator not named")
        if "googletagmanager.com/gtag/js" in raw.split("</head>")[0]:
            issues.append(f"{rel}: unconditional gtag in head")
        if rel.startswith("privacy"):
            for needle in ["Accept", "Reject", "G-TNS68J7G3M", "does not currently show ads"]:
                if needle not in t and needle not in raw:
                    issues.append(f"{rel}: missing '{needle}'")
        if rel.startswith("terms"):
            if "fantasy" not in t.lower():
                issues.append(f"{rel}: fantasy disclaimer missing")
        if rel.startswith("image-policy"):
            if "crest" not in t.lower() or "footage" not in t.lower():
                issues.append(f"{rel}: crest/footage language missing")
        if rel.startswith("editorial"):
            if "Reported" not in t and "reported" not in t:
                issues.append(f"{rel}: reported/announced labels missing")
        print("OK", rel)
    # consent assets
    for rel in ("assets/consent.js", "assets/consent.css", "license-manifest.csv", "CORRECTIONS_LOG.md"):
        if not (ROOT / rel).exists():
            issues.append(f"missing {rel}")
        else:
            print("OK", rel)
    if issues:
        print("ISSUES:")
        for i in issues:
            print("-", i)
        return 1
    print("legal_pages_check: 0 issues")
    return 0


if __name__ == "__main__":
    sys.exit(main())
