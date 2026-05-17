#!/usr/bin/env python
"""Phase 0 setup verification. Run from project root with venv active."""

from __future__ import annotations

import argparse
import sys


def check_import(module: str, label: str | None = None) -> bool:
    name = label or module
    try:
        __import__(module)
        print(f"[OK] import {name}")
        return True
    except ImportError as exc:
        print(f"[FAIL] import {name}: {exc}")
        return False


def check_playwright_browser(skip: bool) -> bool:
    if skip:
        print("[SKIP] Playwright browser launch")
        return True
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            browser.close()
        print("[OK] Playwright Chromium launch (headless)")
        return True
    except Exception as exc:
        print(f"[FAIL] Playwright browser: {exc}")
        print("       Run: playwright install chromium")
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify course lab setup")
    parser.add_argument(
        "--skip-browser",
        action="store_true",
        help="Skip Playwright Chromium launch check",
    )
    args = parser.parse_args()

    print(f"Python {sys.version.split()[0]}\n")

    ok = True
    for mod in ("pytest", "pywinauto", "pyautogui", "playwright", "PIL"):
        ok &= check_import(mod)

    ok &= check_playwright_browser(args.skip_browser)

    print()
    if ok:
        print("All automated checks passed. Complete manual checks in docs/setup/07-verify-and-troubleshoot.md")
        return 0
    print("Some checks failed. See docs/setup/07-verify-and-troubleshoot.md")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
