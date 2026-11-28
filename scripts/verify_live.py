#!/usr/bin/env python3
"""Verify the deployed guide in a mobile viewport (430x932) and save screenshots.

Usage: python3 scripts/verify_live.py [BASE_URL]
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "https://kjs508077-commits.github.io/Hyehwa-guide/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT.parent.parent / "downloads"
LANGS = ["ko", "en", "zh", "ja"]

EXPECT = {
    "ko": dict(brand="혜화문명동", trash="기본은 베란다에 모아 두기", place="위치 — 큰방 커튼 뒤 베란다"),
    "en": dict(brand="Hyehwamun Myeongdong", trash="By default, just keep it on the balcony", place="Where — the balcony behind the big room curtain"),
    "zh": dict(brand="惠化门明洞", trash="默认只需放在阳台上", place="位置 — 大房间窗帘后的阳台"),
    "ja": dict(brand="恵化門明洞", trash="基本はバルコニーにまとめておくだけ", place="場所 — 大きな部屋のカーテンの後ろのバルコニー"),
}

report = []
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

    for code in LANGS:
        page.goto(BASE, wait_until="networkidle")
        page.evaluate("localStorage.setItem('hyehwa:lang', '%s')" % code)
        page.goto(BASE, wait_until="networkidle")
        page.wait_for_timeout(900)

        brand = page.inner_text("#topTitle").strip()
        doc_title = page.title()
        hero_title = page.inner_text(".hero h1").strip()

        home_png = OUT / ("hyehwa-guide-updated-%s.png" % code)
        page.screenshot(path=str(home_png))
        broken = page.evaluate(
            "Array.from(document.images).filter(i => i.getAttribute('src') && i.complete && i.naturalWidth === 0).length")

        # trash page
        page.evaluate("HyehwaGuide.go('trash')")
        page.wait_for_timeout(700)
        trash_default = page.inner_text(".pad .card h3").strip()
        trash_text = page.inner_text("#app")
        trash_png = OUT / ("hyehwa-guide-trash-%s.png" % code)
        page.screenshot(path=str(trash_png), full_page=True)
        outside_ok = ("19:00" in trash_text) and ("21:00" in trash_text)

        # guide page -> laundry accordion
        page.evaluate("HyehwaGuide.go('guide')")
        page.wait_for_timeout(500)
        page.click('.acc-head[data-key="laundry"]')
        page.wait_for_timeout(600)
        card = page.locator('.acc[data-key="laundry"]')
        card.scroll_into_view_if_needed()
        page.wait_for_timeout(300)
        place_title = page.inner_text('.acc[data-key="laundry"] .card h3').strip()
        card_text = page.inner_text('.acc[data-key="laundry"]')
        laundry_png = OUT / ("hyehwa-guide-laundry-%s.png" % code)
        card.screenshot(path=str(laundry_png))

        ok = {
            "brand": brand == EXPECT[code]["brand"],
            "docTitle": EXPECT[code]["brand"].replace(" ", "") in doc_title.replace(" ", ""),
            "heroTitle": EXPECT[code]["brand"].replace(" ", "") in hero_title.replace(" ", ""),
            "trashDefault": EXPECT[code]["trash"] in trash_default,
            "trashOutside": outside_ok,
            "laundryPlace": EXPECT[code]["place"] in place_title,
            "laundryBalcony": "베란다" in card_text or "バルコニー" in card_text or "阳台" in card_text or "balcony" in card_text,
            "images": broken == 0,
        }
        report.append({
            "lang": code, "brand": brand, "docTitle": doc_title, "hero": hero_title,
            "trashDefault": trash_default, "place": place_title,
            "brokenImages": broken, "checks": ok,
            "png": [str(home_png), str(trash_png), str(laundry_png)],
        })

    browser.close()

for r in report:
    bad = [k for k, v in r["checks"].items() if not v]
    print("%-3s brand=%s | trash=%s | place=%s | broken=%d | %s" % (
        r["lang"], r["brand"], r["trashDefault"][:28], r["place"][:26], r["brokenImages"],
        "OK" if not bad else "FAIL:" + ",".join(bad)))
    for p_ in r["png"]:
        print("    ", p_)
print("console/page errors:", errors if errors else "none")
