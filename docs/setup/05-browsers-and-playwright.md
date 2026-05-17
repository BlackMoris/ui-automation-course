# Browsers and Playwright

## What you are installing

| Component | Purpose |
|-----------|---------|
| **playwright** (pip) | Python API to control browsers |
| **Chromium binary** | Real browser Playwright launches for Phase 5 |

## Install browser binaries

With venv active:

```powershell
playwright install chromium
```

Optional (not required for this course):

```powershell
playwright install firefox webkit
```

Disk use: roughly 300–500 MB per browser.

## Verify

```powershell
playwright --version
```

Quick launch test:

```powershell
python -c "from playwright.sync_api import sync_playwright; p=sync_playwright().start(); b=p.chromium.launch(); b.close(); p.stop(); print('OK')"
```

A Chromium window should flash open and close.

## Browser DevTools (no install)

- Press **F12** in Microsoft Edge or Chrome
- **Elements** tab: HTML structure, attributes, `data-testid`
- Used in Phase 5 to pick locators before writing Playwright code

## Practice sites

| Site | URL | Use |
|------|-----|-----|
| Sauce Demo | https://www.saucedemo.com/ | Primary Phase 5 labs |
| The Internet | https://the-internet.herokuapp.com/ | Optional extra practice |

Credentials for Sauce Demo are on the login page (`standard_user` / `secret_sauce`).

## Why Chromium first

One browser keeps labs simple. Many corporate apps use Chromium-based Edge; patterns transfer.

## Next step

[06-practice-applications.md](06-practice-applications.md)
