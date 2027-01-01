#!/usr/bin/env python3
"""axe-core scan on home + 2 key pages via Playwright CDN inject."""
from __future__ import annotations

import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    "/",
    "/news/mauricio-pochettino-starts-andrey-santos-manchester-united-sunderland-premier-league/",
    "/privacy/",
]


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def log_message(self, *args):
        pass


def main():
    httpd = ThreadingHTTPServer(("127.0.0.1", 8766), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        for path in PAGES:
            page.goto(f"http://127.0.0.1:8766{path}", wait_until="networkidle")
            page.add_script_tag(
                url="https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.2/axe.min.js"
            )
            page.wait_for_function("() => typeof axe !== 'undefined'")
            res = page.evaluate(
                """async () => {
                  const r = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa'] } });
                  return {
                    violations: r.violations.map(v => ({
                      id: v.id, impact: v.impact, help: v.help, nodes: v.nodes.length
                    })),
                    passes: r.passes.length,
                    incomplete: r.incomplete.length
                  };
                }"""
            )
            results.append({"path": path, **res})
            print(path, "violations", len(res["violations"]), [v["id"] for v in res["violations"]])
        browser.close()
    httpd.shutdown()
    (ROOT / "tests" / "a11y_results.json").write_text(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
