# Practice applications

No extra installers — use built-in Windows apps and public websites.

## Desktop (primary practice)

| Application | Course weeks | Notes |
|-------------|--------------|-------|
| **Calculator** | 7–11 | UI differs on Windows 10 vs 11 — stick to your OS |
| **Notepad** | 8–11, capstone | Save dialog timing practice |
| **Paint** (optional) | Phase 4 stretch | Weak toolbar UIA; image/coordinate labs |

### AUT hygiene

- Close unrelated windows before test runs
- Do not move or resize the app window during a test
- Run tests at the same privilege level as the app (usually **non-admin**)
- Use EN-US keyboard layout during `type_keys` labs if possible

## Web (Phase 5)

| Application | URL |
|-------------|-----|
| Sauce Demo | https://www.saucedemo.com/ |
| The Internet (optional) | https://the-internet.herokuapp.com/ |

## Mapping to course phases

| Phase | Applications |
|-------|----------------|
| 3 | Calculator, Notepad |
| 4 | Calculator / Paint for coordinate fallback |
| 5 | Sauce Demo in Chromium |
| 6 Capstone | 3+ desktop tests, 2+ web tests |

## Next step

[07-verify-and-troubleshoot.md](07-verify-and-troubleshoot.md)
