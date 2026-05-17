"""Week 16 — Sauce Demo login."""

import pytest
from playwright.sync_api import Page, expect

from pages.sauce_demo_page import SauceDemoPage


@pytest.mark.web
def test_sauce_demo_login(playwright_page: Page) -> None:
    # Manual: TC-WEB-01 — Login with standard_user
    demo = SauceDemoPage(playwright_page)
    demo.open()
    demo.login()
    expect(playwright_page).to_have_url("**/inventory.html")
