#!/usr/bin/env python3
"""Open the deployed guide in a mobile viewport (430x932) and save one screenshot.

Usage: python3 scripts/live_check.py [BASE_URL] [OUT_PNG]
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "https://kjs508077-commits.github.io/Hyehwa-guide/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT.parent.parent / "downloads" / "hyehwa-guide-live-check.png"

errors = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(
        viewport={"width": 430, "height": 932},
        device_scale_factor=2,
        is_mobile=True,
        has_touch=True,
        user_agent=("Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) "
                    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1"),
    )
    page = ctx.new_page()
    page.on("console", lambda m: errors.append("console:" + m.type + ":" + m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append("pageerror:" + str(e)))
    resp = page.goto(BASE, wait_until="networkidle")
    page.wait_for_timeout(1000)
    broken = page.evaluate(
        "Array.from(document.images).filter(i => i.complete && i.naturalWidth === 0 && i.getAttribute('src')).length")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(OUT))
    print("url:", page.url)
    print("http:", resp.status if resp else None)
    print("title:", page.title())
    print("brand:", page.inner_text("#topTitle").strip())
    print("hero:", page.inner_text(".hero h1").strip())
    print("images with broken src:", broken)
    print("viewport:", page.viewport_size)
    print("saved:", OUT)
    print("console/page errors:", errors if errors else "none")
    browser.close()
