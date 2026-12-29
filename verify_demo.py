"""Verify synthetic-only offline demo; no account, model, network or external input."""
from pathlib import Path
import base64
import hashlib
import os
import re
import sys
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
BASELINE_V19 = (
    "058c9f10d38c4ab58bf647b4e84a015c465eb1f383d8325cf550e655e9f62e6d",
    "9916f8be79008ecf6a1650480593a5b91773bbb29da594799c130412c44234d7",
    "cdaa6139e2262a3cab0b7054690dd801fedc0ddfd4006b5c84900b7d9cffd687",
    "99b9e29ab18b91bae0c3fcf3d02fc9da96f6add414f1a819bc5a72755cfd6108",
)
EXPECTED = (
    "c344197e09fab733ad52c97fd3cdc53ab175bc9250c3b7c847d8311718e5a5d5",
    "a1d05208495757f36bf91e24fbb48424c95e9f01c0004059aebaad91ba649857",
    "edfff0420e04ca058efc771a76358f6faa37662db878b8a7c40f1dec600145f9",
    "74a40b58f3013c03e3b1612dbadde7e02c44e02cff64099a3a0589209d14c3da",
)
CASES = (("block", "W1"), ("conflict", "W4"), ("gap", "I2"), ("activity", "I4"))

def validate_csp():
    html = (ROOT / "demo.html").read_text(encoding="utf-8")
    csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html).group(1)
    directives = dict(item.strip().split(" ", 1) for item in csp.split(";"))
    expected = {"default-src": "'none'", "img-src": "'none'", "font-src": "'none'",
                "media-src": "'none'", "connect-src": "'none'", "form-action": "'none'",
                "base-uri": "'none'", "frame-src": "'none'", "object-src": "'none'",
                "worker-src": "'none'", "require-trusted-types-for": "'script'", "trusted-types": "'none'"}
    for tag in ("script", "style"):
        block = re.findall(f"<{tag}>(.*?)</{tag}>", html, re.S)
        assert len(block) == 1
        hashed = base64.b64encode(hashlib.sha256(block[0].encode()).digest()).decode()
        assert directives.pop(tag + "-src") == "'sha256-" + hashed + "'"
    assert directives == expected, directives

def run():
    validate_csp()
    with sync_playwright() as pw:
        opts = {"headless": True}
        # Windows local developer can use installed Edge; CI Linux uses pinned Chromium.
        if os.name == "nt":
            opts["channel"] = "msedge"
        browser = pw.chromium.launch(**opts)
        context = browser.new_context(offline=True, accept_downloads=True, reduced_motion="reduce",
                                      viewport={"width": 1440, "height": 900})
        page = context.new_page()
        page.set_default_timeout(5000)
        errors = []
        external = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.on("request", lambda req: external.append(req.url) if req.url.startswith(("http:", "https:")) else None)
        page.goto((ROOT / "demo.html").as_uri())
        page.locator(".desk").wait_for()
        for width in (320, 390, 768, 1440):
            page.set_viewport_size({"width": width, "height": 900})
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
        page.locator("#row-W1").click()
        assert "W1" in page.locator("#progress-ref").inner_text()
        page.locator("#review-jump").click()
        assert page.evaluate("document.activeElement.id === 'analyst-review-heading'")
        assert page.locator("#submit").is_disabled()
        page.locator("#choice-block").click()
        assert page.locator("#submit").is_enabled()
        page.locator("#language").click()
        assert page.locator("html").get_attribute("lang") == "zh-HK"
        assert page.locator("#ref").input_value() == "1" and "W1" in page.locator("#progress-ref").inner_text()
        page.locator("#step1").click()
        assert page.locator("#ref").input_value() == "0" and page.locator("#submit").is_disabled()
        page.locator("#language").click()
        count = 0
        exports = 0
        for lang in ("en", "zh-HK"):
            if page.locator("html").get_attribute("lang") != lang: page.locator("#language").click()
            for case in range(2):
                for snap in range(2):
                    for profile in range(5):
                        for mode in ("manual", "guide", "replay"):
                            page.locator("#case").select_option(str(case))
                            page.locator("#profile").select_option(str(profile))
                            page.locator(f"#step{snap}").click()
                            page.locator("#" + mode).click()
                            assert page.locator(".receipt").count() == 3 + snap
                            assert page.locator("#submit").is_disabled()
                            finding, ref = CASES[case * 2 + snap]
                            page.locator("#choice-" + finding).click()
                            page.locator("#row-" + ref).click()
                            page.locator("#submit").click()
                            assert page.locator("#feedback").inner_text() == (
                                "Finding and citation match" if lang == "en" else "判斷同引證一致")
                            if profile == 0 and mode == "replay":
                                with page.expect_download() as download:
                                    page.locator("#export").click()
                                data = download.value.path().read_bytes()
                                assert hashlib.sha256(data).hexdigest() == EXPECTED[case * 2 + snap]
                                # Two version labels (one per language) are the only permitted byte difference.
                                assert data.count(b"SignalGuard AI v1.10") == 2
                                historical = data.replace(b"SignalGuard AI v1.10", b"SignalGuard AI v1.9")
                                assert hashlib.sha256(historical).hexdigest() == BASELINE_V19[case * 2 + snap]
                                exports += 1
                            count += 1
        assert count == 120 and exports == 8 and not errors and not external, (count, exports, errors, external)
        context.close()
        browser.close()
        print("CSP exact; 120 offline synthetic combinations; four frozen bilingual handovers in both UI language settings (8 exports); keyboard focus and four widths PASS")

if __name__ == "__main__":
    run()
