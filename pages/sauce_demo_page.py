"""Page object for https://www.saucedemo.com/"""

from __future__ import annotations

from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"


class SauceDemoPage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self) -> None:
        self.page.goto(BASE_URL)

    def login(self, username: str = "standard_user", password: str = "secret_sauce") -> None:
        # Sauce Demo uses data-test= (not data-testid)
        self.page.locator('[data-test="username"]').fill(username)
        self.page.locator('[data-test="password"]').fill(password)
        self.page.locator('[data-test="login-button"]').click()
        expect(self.page).to_have_url("**/inventory.html")

    def add_first_product_to_cart(self) -> None:
        self.page.locator(".inventory_item").first.get_by_role("button", name="Add to cart").click()

    def get_cart_badge_count(self) -> str:
        return self.page.locator(".shopping_cart_badge").inner_text()

    def logout(self) -> None:
        self.page.get_by_role("button", name="Open menu").click()
        self.page.get_by_role("link", name="Logout").click()
        expect(self.page.locator('[data-test="login-button"]')).to_be_visible()
