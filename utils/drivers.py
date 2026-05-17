"""Helpers to connect to desktop apps and launch browsers."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from playwright.sync_api import Browser, Playwright
    from pywinauto import Application


def connect_calculator(backend: str = "uia") -> Application:
    """Start Windows Calculator and return a pywinauto Application."""
    from pywinauto import Application

    return Application(backend=backend).start("calc.exe")


def connect_notepad(backend: str = "uia") -> Application:
    """Start Notepad and return a pywinauto Application."""
    from pywinauto import Application

    return Application(backend=backend).start("notepad.exe")


def launch_chromium(headless: bool = False) -> tuple[Playwright, Browser]:
    """Start Playwright and launch Chromium. Caller must call browser.close() and p.stop()."""
    from playwright.sync_api import sync_playwright

    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=headless)
    return playwright, browser
