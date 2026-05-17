# Week 17 — Page object and browser fixture

## Requirements

1. Study `pages/sauce_demo_page.py`
2. Add `conftest.py` fixture `browser_page` (or use course `conftest` extension) that yields a logged-in products page
3. Tests:
   - `test_add_item_to_cart` — add first product, assert cart badge `1`
   - `test_logout` — return to login screen

Use logging from `utils.logger` on failure.

## Done when

- 2 tests pass in `tests/web/test_sauce_cart.py`

## Solution

Reference tests in `tests/web/`
