# Week 16 — Playwright basics

## Requirements

Create `exercises/phase5/playwright_intro.py` (script, not yet pytest):

1. Launch Chromium (headed)
2. Go to Sauce Demo
3. Fill username/password, click Login
4. Assert URL contains `inventory`
5. Close browser

Use sync API:

```python
from playwright.sync_api import sync_playwright
```

## Convert to pytest

Move logic into `tests/web/test_sauce_login.py` with assertion via `expect(page).to_have_url(...)`.

## Done when

- `pytest tests/web/test_sauce_login.py -v` passes

## Solution

`tests/web/test_sauce_login.py`
