# Phase 5 — Web UI automation (Weeks 15–18)

**Goal:** Apply the same patterns in the browser with **Playwright**.

**Practice site:** https://www.saucedemo.com/  
Credentials: `standard_user` / `secret_sauce`

| Week | Lab | Focus |
|------|-----|-------|
| 15 | [week15-dom-inspection.md](week15-dom-inspection.md) | HTML, roles, `data-testid` |
| 16 | [week16-playwright-basics.md](week16-playwright-basics.md) | Launch, click, fill, expect |
| 17 | [week17-page-object-fixture.md](week17-page-object-fixture.md) | Sauce Demo login + cart |
| 18 | [week18-locator-cheatsheet.md](week18-locator-cheatsheet.md) | Playwright vs pywinauto |

## Reference code

- [`pages/sauce_demo_page.py`](../../../pages/sauce_demo_page.py)
- [`tests/web/`](../../../tests/web/)

## Run web tests

```powershell
playwright install chromium
pytest tests/web -v -m web
```

## Checkpoint C5 (Week 18)

- [ ] 2–3 web tests with same logging pattern as desktop

## Next

[../../capstone/RUBRIC.md](../../capstone/RUBRIC.md)
