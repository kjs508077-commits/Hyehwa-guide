#!/usr/bin/env python3
"""Verify the walking-route video block on the deployed guide (mobile viewport 430x932).

Usage: python3 scripts/verify_way_video.py [BASE_URL]
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "https://kjs508077-commits.github.io/Hyehwa-guide/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT.parent.parent / "downloads"
LANGS = ["ko", "en", "zh", "ja"]
VIDEO_ID = "PcwylFau_mM"

EXPECT = {
    "ko": ("오시는 길 영상", "영상 재생", "YouTube에서 보기"),
    "en": ("Walking route video", "Play video", "Watch on YouTube"),
    "zh": ("到达路线视频", "播放视频", "在 YouTube 观看"),
    "ja": ("道順の動画", "動画を再生", "YouTubeで見る"),
}

errors = []
rows = []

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
        # a distinct query string forces a full reload (a bare hash change would not)
        page.goto(BASE + "?lang=" + code + "#way", wait_until="networkidle")
        page.wait_for_timeout(1200)

        title, play, external = EXPECT[code]
        block = page.locator(".videobox").first
        block.scroll_into_view_if_needed()
        page.wait_for_timeout(700)

        box_text = page.inner_text("#app")
        # poster image actually decoded
        poster = page.evaluate("""() => {
            const img = document.querySelector('.videobox img');
            if (!img) return null;
            return {src: img.getAttribute('src'), w: img.naturalWidth, h: img.naturalHeight, complete: img.complete};
        }""")
        ext_href = page.get_attribute(".videobox ~ .btns a.btn", "href")

        png = OUT / ("hyehwa-guide-way-video%s.png" % ("" if code == "ko" else "-" + code))
        page.locator(".videobox").first.scroll_into_view_if_needed()
        page.wait_for_timeout(300)
        page.screenshot(path=str(png))

        # play: the poster is replaced by a YouTube iframe
        if code == "ko":
            page.click(".playbtn")
            page.wait_for_timeout(6000)
            iframe = page.evaluate("""() => {
                const f = document.querySelector('.videobox iframe');
                const img = document.querySelector('.videobox img');
                return {hasIframe: !!f, src: f ? f.getAttribute('src') : null,
                        hasPoster: !!img,
                        w: f ? Math.round(f.getBoundingClientRect().width) : 0,
                        h: f ? Math.round(f.getBoundingClientRect().height) : 0};
            }""")
            page.screenshot(path=str(OUT / "hyehwa-guide-way-video-playing-headless.png"))  # headless may show a bot check; real playback is checked in Chrome

        rows.append({
            "lang": code, "title": title in box_text, "play": play in box_text,
            "external": external in box_text, "ytLink": bool(ext_href and VIDEO_ID in ext_href),
            "poster": poster, "png": str(png),
            "iframe": iframe if code == "ko" else None,
        })

    browser.close()

ok = True
for r in rows:
    bad = [k for k in ("title", "play", "external", "ytLink") if not r[k]]
    poster_ok = bool(r["poster"] and r["poster"]["complete"] and r["poster"]["w"] > 0)
    if not poster_ok:
        bad.append("poster")
    if r["iframe"] is not None:
        if not r["iframe"]["hasIframe"] or VIDEO_ID not in (r["iframe"]["src"] or ""):
            bad.append("iframe")
        if r["iframe"]["hasPoster"]:
            bad.append("posterLeft")
    ok = ok and not bad
    print("%-3s title/play/external/ytLink poster=%s %s -> %s" % (
        r["lang"], r["poster"], r["png"], "OK" if not bad else "FAIL:" + ",".join(bad)))
    if r["iframe"] is not None:
        print("    iframe:", r["iframe"])
print("console/page errors:", errors if errors else "none")
print("RESULT:", "ALL OK" if ok else "PROBLEMS")
sys.exit(0 if ok else 1)
