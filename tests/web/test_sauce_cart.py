"""Week 17 — Cart and logout."""

import pytest

from pages.sauce_demo_page import SauceDemoPage
from utils.logger import setup_logger

logger = setup_logger()


@pytest.mark.web
def test_add_item_to_cart(sauce_logged_in: SauceDemoPage) -> None:
    # Manual: TC-WEB-02 — Add first product to cart
    test_id = "TC-WEB-02"
    logger.info("Starting %s", test_id)
    sauce_logged_in.add_first_product_to_cart()
    count = sauce_logged_in.get_cart_badge_count()
    try:
        assert count == "1"
    except AssertionError:
        logger.error("%s FAILED | expected cart count 1, got %s", test_id, count)
        raise
    logger.info("%s PASSED", test_id)


@pytest.mark.web
def test_logout(sauce_logged_in: SauceDemoPage) -> None:
    # Manual: TC-WEB-03 — Logout returns to login
    logger.info("Starting TC-WEB-03")
    sauce_logged_in.logout()
