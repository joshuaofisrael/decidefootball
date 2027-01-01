#!/usr/bin/env python3
"""Consent gate test: local branch + live baseline. Geo-IP cannot be simulated."""
from __future__ import annotations

import json
import re
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TRACK = re.compile(
    r"(googletagmanager|google-analytics|googleads|pagead2|adsbygoogle|doubleclick|fundingchoices|cloudflareinsights)",
    re.I,
)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def log_message(self, *args):
        pass


def serve():
    httpd = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd


def capture(page):
    reqs = []

    def on_req(req):
        u = req.url
        if TRACK.search(u):
            reqs.append(u)

    page.on("request", on_req)
    return reqs


def snapshot(page, reqs, label):
    cookies = page.context.cookies()
    ls = page.evaluate("() => Object.assign({}, localStorage)")
    return {
        "label": label,
        "tracking_requests": list(reqs),
        "cookies": [{"name": c["name"], "domain": c["domain"]} for c in cookies],
        "localStorage": ls,
        "banner_visible": page.locator("#df-consent:not([hidden])").count() > 0
        if page.locator("#df-consent").count()
        else False,
        "accept_reject_equal": bool(
            page.locator("#df-consent-accept").count()
            and page.locator("#df-consent-reject").count()
        )
        if page.locator("#df-consent").count()
        else False,
        "cookie_settings_present": page.locator("#df-cookie-settings").count() > 0,
    }


def new_context(browser, locale, tz, headers=None, gpc=False):
    context = browser.new_context(
        locale=locale,
        timezone_id=tz,
        extra_http_headers=headers or {},
    )
    if gpc:
        # Sec-GPC is not readable from page JS on a static host; browsers expose GPC via navigator.
        context.add_init_script(
            "Object.defineProperty(navigator, 'globalPrivacyControl', { get: () => true });"
        )
    return context


def run_local(browser, locale, tz, headers=None, gpc=False):
    context = new_context(browser, locale, tz, headers=headers, gpc=gpc)
    page = context.new_page()
    reqs = capture(page)
    out = {
        "locale": locale,
        "timezone": tz,
        "headers": headers or {},
        "gpc_navigator": gpc,
        "steps": [],
    }
    page.goto("http://127.0.0.1:8765/", wait_until="networkidle")
    page.wait_for_timeout(800)
    out["steps"].append(snapshot(page, reqs, "before_interaction"))
    # Reject path (fresh)
    if page.locator("#df-consent-reject").count() and page.locator("#df-consent:not([hidden])").count():
        page.locator("#df-consent-reject").click()
        page.wait_for_timeout(500)
        out["steps"].append(snapshot(page, reqs, "after_reject"))
        # withdraw / reopen
        page.locator("#df-cookie-settings").click()
        page.wait_for_timeout(200)
        out["steps"].append(snapshot(page, reqs, "after_open_settings"))
        page.locator("#df-consent-reject").click()
        page.wait_for_timeout(200)
        out["steps"].append(snapshot(page, reqs, "after_withdraw_reject"))
    elif gpc:
        out["steps"].append(snapshot(page, reqs, "after_reject"))
    context.close()

    # Accept path in a fresh context
    context = new_context(browser, locale, tz, headers=headers, gpc=gpc)
    page = context.new_page()
    reqs = capture(page)
    page.goto("http://127.0.0.1:8765/", wait_until="networkidle")
    page.wait_for_timeout(500)
    if gpc:
        # Attempt Accept via Cookie settings; GPC must keep analytics off.
        page.locator("#df-cookie-settings").click()
        page.wait_for_timeout(200)
        page.locator("#df-consent-accept").click()
        page.wait_for_timeout(1500)
        out["steps"].append(snapshot(page, reqs, "after_accept_attempt_under_gpc"))
    elif page.locator("#df-consent-accept").count():
        page.locator("#df-consent-accept").click()
        page.wait_for_timeout(1500)
        out["steps"].append(snapshot(page, reqs, "after_accept"))
    context.close()
    return out


def run_live(browser):
    context = browser.new_context(locale="en-US", timezone_id="America/New_York")
    page = context.new_page()
    reqs = capture(page)
    page.goto("https://decidefootball.com/", wait_until="networkidle")
    page.wait_until = None
    page.wait_for_timeout(1200)
    snap = snapshot(page, reqs, "live_first_load_no_interaction")
    # live has no #df-consent today
    snap["has_local_consent_ui"] = page.locator("#df-consent").count() > 0
    context.close()
    return snap


def main():
    httpd = serve()
    results = {
        "note": "Real geo-IP cannot be simulated; EEA-like run uses de-DE / Europe/Berlin locale only.",
        "local": {},
        "live_baseline": None,
    }
    with sync_playwright() as p:
        browser = p.chromium.launch()
        results["local"]["us"] = run_local(browser, "en-US", "America/New_York")
        results["local"]["eea_like"] = run_local(browser, "de-DE", "Europe/Berlin")
        results["local"]["gpc"] = run_local(
            browser,
            "en-US",
            "America/New_York",
            headers={"Sec-GPC": "1"},
            gpc=True,
        )
        results["gpc_note"] = (
            "Sec-GPC request header is not readable from first-party JS on this static host; "
            "the gate honors navigator.globalPrivacyControl (injected in the GPC test). "
            "Real geo-IP cannot be simulated."
        )
        results["live_baseline"] = run_live(browser)
        browser.close()
    httpd.shutdown()

    def nonessential_before_accept(run):
        for step in run["steps"]:
            if step["label"] == "before_interaction":
                return [u for u in step["tracking_requests"] if "consent.js" not in u]
            if step["label"] == "after_reject":
                # after reject should still have zero gtag/beacon
                bad = [
                    u
                    for u in step["tracking_requests"]
                    if re.search(r"gtag/js|google-analytics|beacon\.min|pagead|doubleclick", u, re.I)
                ]
                step["reject_violations"] = bad
        return []

    summary = {}
    for name, run in results["local"].items():
        before = None
        reject_bad = []
        gpc_accept_bad = []
        for step in run["steps"]:
            if step["label"] == "before_interaction":
                before = [
                    u
                    for u in step["tracking_requests"]
                    if re.search(r"gtag/js|google-analytics|beacon\.min|pagead|doubleclick", u, re.I)
                ]
            if step["label"] == "after_reject":
                reject_bad = [
                    u
                    for u in step["tracking_requests"]
                    if re.search(r"gtag/js|google-analytics|beacon\.min|pagead|doubleclick", u, re.I)
                ]
            if step["label"] == "after_accept_attempt_under_gpc":
                gpc_accept_bad = [
                    u
                    for u in step["tracking_requests"]
                    if re.search(r"gtag/js|google-analytics|beacon\.min|pagead|doubleclick", u, re.I)
                ]
        summary[name] = {
            "tracking_before_accept": before,
            "tracking_after_reject_cumulative": reject_bad,
            "tracking_after_gpc_accept_attempt": gpc_accept_bad if name == "gpc" else None,
            "pass_before": before == [],
            "pass_reject": reject_bad == [],
            "pass_gpc_blocks_accept": (gpc_accept_bad == []) if name == "gpc" else True,
        }
    results["summary"] = summary
    live_track = [
        u
        for u in results["live_baseline"]["tracking_requests"]
        if re.search(r"gtag/js|google-analytics|beacon\.min|pagead|doubleclick", u, re.I)
    ]
    results["live_baseline"]["nonessential_on_first_load"] = live_track

    out = ROOT / "tests" / "consent_results.json"
    out.write_text(json.dumps(results, indent=2))
    print(json.dumps({"summary": summary, "live_first_load": live_track}, indent=2))
    ok = all(
        v["pass_before"] and v["pass_reject"] and v.get("pass_gpc_blocks_accept", True)
        for v in summary.values()
    )
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
