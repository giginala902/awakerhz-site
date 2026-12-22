#!/usr/bin/env python3
"""Browser verification for AwakerHz pages."""
import json
import os
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8123"
OUT = "/opt/cursor/artifacts"
os.makedirs(OUT, exist_ok=True)

PAGES = [
    "index.html",
    "health.html",
    "frequencies.html",
    "sleep-focus.html",
    "hidden-knowledge.html",
    "books.html",
    "store.html",
]
VIEWPORTS = {
    "desktop": {"width": 1280, "height": 800},
    "mobile": {"width": 390, "height": 844},
}

EXPECTED_CARDS = {
    "health.html": 22,
    "frequencies.html": 10,
    "sleep-focus.html": 10,
    "hidden-knowledge.html": 8,
    "books.html": 0,
}


def collect(page):
    cons = []
    failed = []
    page.on("console", lambda m: cons.append(f"{m.type}: {m.text}") if m.type in ("error", "warning") else None)
    page.on("pageerror", lambda e: cons.append(f"pageerror: {e}"))
    page.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status >= 400 else None)
    return cons, failed


def overflow(page):
    return page.evaluate(
        """() => {
          const doc = document.documentElement;
          return {
            scrollWidth: doc.scrollWidth,
            clientWidth: doc.clientWidth,
            overflow: doc.scrollWidth > doc.clientWidth + 1
          };
        }"""
    )


def main():
    report = {"pages": [], "issues": []}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for vp_name, vp in VIEWPORTS.items():
            context = browser.new_context(viewport=vp, locale="en-US")
            page = context.new_page()
            cons, failed = collect(page)
            for path in PAGES:
                cons.clear(); failed.clear()
                page.goto(f"{BASE}/{path}", wait_until="networkidle")
                page.wait_for_timeout(600)
                # dismiss cookie if present
                btn = page.locator("#awk-cookie-ok")
                if btn.count():
                    btn.click()
                    page.wait_for_timeout(150)
                ov = overflow(page)
                cards = page.locator(".kc-card").count()
                lang_visible = page.locator(".lang-bar .lang-btn").count()
                entry = {
                    "page": path,
                    "viewport": vp_name,
                    "cards": cards,
                    "lang_buttons": lang_visible,
                    "overflow": ov,
                    "console": list(cons),
                    "failed": list(failed),
                }
                if path in EXPECTED_CARDS and cards != EXPECTED_CARDS[path]:
                    report["issues"].append(f"{path} {vp_name}: expected {EXPECTED_CARDS[path]} cards, got {cards}")
                if ov["overflow"]:
                    report["issues"].append(f"{path} {vp_name}: horizontal overflow {ov}")
                if cons:
                    report["issues"].append(f"{path} {vp_name}: console {cons}")
                if failed:
                    report["issues"].append(f"{path} {vp_name}: failed {failed}")
                if lang_visible < 3:
                    report["issues"].append(f"{path} {vp_name}: language buttons not visible")
                report["pages"].append(entry)

                shot_name = None
                if path == "index.html":
                    shot_name = f"home_{vp_name}.png"
                elif path == "health.html":
                    shot_name = f"health_{vp_name}.png"
                elif path == "frequencies.html":
                    shot_name = f"frequencies_{vp_name}.png"
                elif path == "books.html" and vp_name == "desktop":
                    shot_name = "books_desktop.png"
                elif path == "hidden-knowledge.html" and vp_name == "mobile":
                    shot_name = "hidden_mobile.png"
                elif path == "sleep-focus.html" and vp_name == "desktop":
                    shot_name = "sleep_focus_desktop.png"
                elif path == "store.html" and vp_name == "desktop":
                    shot_name = "store_desktop.png"
                if shot_name:
                    page.screenshot(path=os.path.join(OUT, shot_name), full_page=False)
                if path == "books.html":
                    guides = page.locator(".guide-block").count()
                    nav = page.locator('.nav-links a[data-page-link="books"]').inner_text()
                    if guides != 6:
                        report["issues"].append(f"{path} {vp_name}: expected 6 guide themes, got {guides}")
                    if nav.strip().lower() != "guides":
                        report["issues"].append(f"{path} {vp_name}: nav label is {nav!r}")
                if path in EXPECTED_CARDS and EXPECTED_CARDS[path]:
                    page.locator(".kc-card").first.scroll_into_view_if_needed()
                    page.wait_for_timeout(200)
                    page.screenshot(path=os.path.join(OUT, f"{path.replace('.html','')}_cards_{vp_name}.png"), full_page=False)

            # language switch on health
            page.goto(f"{BASE}/health.html", wait_until="networkidle")
            page.wait_for_timeout(400)
            page.locator('.lang-btn[data-lang="it"]').click()
            page.wait_for_timeout(500)
            title_it = page.locator(".kc-title").first.inner_text()
            page.locator(".kc-card").first.scroll_into_view_if_needed()
            page.screenshot(path=os.path.join(OUT, f"health_it_{vp_name}.png"), full_page=False)
            page.locator('.lang-btn[data-lang="es"]').click()
            page.wait_for_timeout(500)
            title_es = page.locator(".kc-title").first.inner_text()
            page.locator('.lang-btn[data-lang="en"]').click()
            page.wait_for_timeout(500)
            title_en = page.locator(".kc-title").first.inner_text()
            report[f"lang_{vp_name}"] = {"it": title_it, "es": title_es, "en": title_en}
            if "Aglio" not in title_it:
                report["issues"].append(f"{vp_name} IT switch failed: {title_it}")
            if "Ajo" not in title_es:
                report["issues"].append(f"{vp_name} ES switch failed: {title_es}")
            if "garlic" not in title_en.lower():
                report["issues"].append(f"{vp_name} EN switch failed: {title_en}")

            # homepage buttons
            page.goto(f"{BASE}/index.html", wait_until="networkidle")
            page.wait_for_timeout(400)
            hrefs = page.locator(".hero-actions a").evaluate_all("els => els.map(e => e.getAttribute('href'))")
            texts = page.locator(".hero-actions a").all_inner_texts()
            old = page.locator(".hero-social").count()
            report[f"home_buttons_{vp_name}"] = {"hrefs": hrefs, "texts": texts, "old_socials": old}
            if old:
                report["issues"].append(f"{vp_name}: old social buttons still present")
            if hrefs != ["https://x.com/thereal_Awaker", "store.html"]:
                report["issues"].append(f"{vp_name}: unexpected home hrefs {hrefs}")

            context.close()
        browser.close()

    with open(os.path.join(OUT, "verify_report.json"), "w") as f:
        json.dump(report, f, indent=2)
    print(json.dumps({"issues": report["issues"], "lang_desktop": report.get("lang_desktop"), "home": report.get("home_buttons_desktop")}, indent=2))
    if report["issues"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
