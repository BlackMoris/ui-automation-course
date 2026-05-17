# Week 15 — DOM inspection

## Learning objectives

- HTML elements, attributes, text content
- `data-testid`, role, accessible name
- DevTools (F12) in Edge/Chrome

## Exercise

On https://www.saucedemo.com/ (no login yet):

1. Open DevTools → Elements
2. Select username field; record:
   - tag name
   - `id`, `name`, `data-test` attributes
   - suggested Playwright locator: `page.get_by_test_id(...)` or `get_by_role`

Fill table:

| Element | Best locator strategy | Locator string |
|---------|----------------------|----------------|
| Username | | |
| Password | | |
| Login button | | |
| First product title | (after login) | |

## Done when

- Table complete
- You can explain why `data-testid` is more stable than CSS class alone

## Reference answers (Sauce Demo)

Sauce Demo uses `data-test` attributes — in Playwright: `get_by_test_id("username")` maps to `data-testid` or `data-test` depending on version; verify in DevTools.
