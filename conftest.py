"""Shared pytest fixtures for the UI automation course."""

from __future__ import annotations

from pathlib import Path

import pytest
from playwright.sync_api import Page, sync_playwright

from pages.sauce_demo_page import SauceDemoPage
from utils.logger import setup_logger

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"


@pytest.fixture(scope="session", autouse=True)
def ensure_output_dirs() -> None:
    """Create logs and screenshots folders before any test runs."""
    (PROJECT_ROOT / "logs").mkdir(exist_ok=True)
    SCREENSHOTS_DIR.mkdir(exist_ok=True)


@pytest.fixture
def logger():
    """Per-test logger writing to logs/test_run.log."""
    return setup_logger(name="pytest")


@pytest.fixture
def test_data_dir() -> Path:
    return DATA_DIR


@pytest.fixture
def screenshots_dir() -> Path:
    return SCREENSHOTS_DIR


@pytest.fixture
def playwright_page() -> Page:
    """Chromium page for web labs (not logged in)."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        yield page
        browser.close()


@pytest.fixture
def sauce_logged_in(playwright_page: Page) -> SauceDemoPage:
    """Sauce Demo page after successful login."""
    demo = SauceDemoPage(playwright_page)
    demo.open()
    demo.login()
    return demo
