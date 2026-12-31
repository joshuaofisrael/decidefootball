#!/usr/bin/env python3
"""Decide Football pre-publish legal hold gate."""
import glob
import hashlib
import html
import os
import re
import sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REQUIRED_LEGAL = (
    "about/index.html",
    "contact/index.html",
    "privacy/index.html",
    "terms/index.html",
    "editorial-policy/index.html",
    "image-policy/index.html",
)
LEGAL_TOP = {"about", "contact", "privacy", "terms", "editorial-policy", "image-policy", "newsletter"}


def visible(raw):
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).strip()


def is_lookup(rel, text):
    lower = text.lower()
    return (
        "ifab-law-" in rel
        or "ifab-var-" in rel
        or "format-explained" in rel
        or "how-many-substitutes" in rel
        or "laws of the game" in lower
        or "video assistant referee" in lower
    )


def scan(raw, rel):
    text = visible(raw)
    top = rel.split("/")[0]
    legal = top in LEGAL_TOP or rel == "404.html"
    lookup = is_lookup(rel, text)
    found = []

    # Accusatory / criminal wording outside rules explainers
    if not lookup:
        for match in re.finditer(
            r"\b(fraud\w*|scam\w*|corrupt(ion|ly)?|embezzl\w*|arrested|indicted|charged with|convicted|lawsuits?|sued|suing|dishonest\w*|cover[ -]?up|criminal|bribe\w*|negligen\w*|cheat(s|ed|ing)?|rip[ -]?off)\b",
            text,
            re.I,
        ):
            found.append((1, match.group(0), "keyword tripwire; review"))
            break

    # Giving regulated advice (not football "on medical advice")
    advice = re.search(
        r"\b(guaranteed returns?|tax advice|legal advice|you should (sue|claim compensation)|this is (not )?medical advice|our medical advice)\b",
        text,
        re.I,
    )
    if advice:
        found.append((5, advice.group(0), "regulated-advice tripwire; review"))

    # False endorsement claims — skip IFAB “approved by The IFAB” kit language
    if not lookup:
        for match in re.finditer(
            r"\b(official partner|endorsed by|in partnership with|certified by|100% (safe|accurate)|guaranteed (best|pass|score))\b",
            text,
            re.I,
        ):
            found.append((7, match.group(0), "endorsement tripwire; review"))
            break

    if not legal:
        email = re.search(r"[\w.+-]+@[\w-]+\.[a-z][\w.]+", text)
        if email and email.group(0) != "hello@decidefootball.com":
            found.append((2, email.group(0), "unexpected email address"))

    remote = re.search(
        r"""<(?:img|source|video)[^>]+src=["'](https?://[^"']+)""", raw, re.I
    )
    if remote:
        found.append((3, remote.group(1), "remote image or video"))

    if lookup and "/news/" in rel:
        official = False
        for url in re.findall(r'href="(https?://[^"]+)"', raw):
            host = (urlparse(url).hostname or "").lower()
            if any(
                host.endswith(h)
                for h in (
                    "theifab.com",
                    "downloads.theifab.com",
                    "uefa.com",
                    "fifa.com",
                    "premierleague.com",
                )
            ):
                official = True
                break
        if not official:
            found.append(
                (4, "(no official source URL)", "lookup page cites no IFAB/UEFA/FIFA/PL source")
            )
    return text, found


def main(argv):
    if not argv or argv[0] != "check":
        print(__doc__)
        return 2
    bad = 0
    count = 0
    for rel in REQUIRED_LEGAL:
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            bad += 1
            print("HOLD_REVIEW HIGH", rel, "legal page missing")
    home = os.path.join(ROOT, "index.html")
    if os.path.isfile(home):
        home_html = open(home, encoding="utf-8").read()
        if 'href="/editorial-policy/"' not in home_html:
            bad += 1
            print("HOLD_REVIEW HIGH", "index.html", "editorial policy not linked")
        if 'href="/about/"' not in home_html or 'href="/privacy/"' not in home_html:
            bad += 1
            print("HOLD_REVIEW HIGH", "index.html", "about/privacy not linked")
    for path in sorted(glob.glob(os.path.join(ROOT, "**/*.html"), recursive=True)):
        if "/_build/" in path or "/_data/" in path:
            continue
        rel = os.path.relpath(path, ROOT)
        raw = open(path, encoding="utf-8").read()
        text, found = scan(raw, rel)
        digest = hashlib.sha256(text.encode()).hexdigest()
        count += 1
        if found:
            bad += 1
            print("HOLD_REVIEW", rel, "sha256", digest[:12])
            for rule, excerpt, why in found:
                print(f"  rule {rule}: {excerpt!r} {why}")
    print(f"legal gate: {count} pages checked, {bad} HOLD_REVIEW")
    return 3 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
