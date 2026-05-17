# Python packages

All packages are listed in [`requirements.txt`](../../requirements.txt) at the project root.

Install (with venv active):

```powershell
pip install -r requirements.txt
```

## Package reference

| Package | What it is | Used in course |
|---------|------------|---------------|
| **pytest** | Test runner, assertions, fixtures | Week 5+ |
| **pytest-html** | HTML report after test runs | Phase 6 capstone |
| **pywinauto** | Control Windows apps via UI Automation | Phase 3 desktop |
| **pywin32** | Windows API (dependency) | Background |
| **comtypes** | COM support (dependency) | Background |
| **PyAutoGUI** | Mouse/keyboard at screen coordinates | Phase 4 fallback |
| **Pillow** | Image read/write for screenshots | Phase 4 |
| **playwright** | Browser automation API | Phase 5 web |
| **python-dotenv** | Load `.env` files | Optional secrets |

## Optional (Phase 4 stretch)

Uncomment in `requirements.txt` and reinstall:

```
opencv-python>=4.8
```

Used only for advanced image-matching labs.

## Playwright browsers

After pip install (Phase 5 or Week 0 if you want full verification):

```powershell
playwright install chromium
```

See [05-browsers-and-playwright.md](05-browsers-and-playwright.md).

## Verify imports

```powershell
python -c "import pytest, pywinauto, pyautogui, playwright; print('OK')"
```

## Phase-to-install mapping

| Phase | Install |
|-------|---------|
| 0 | Full `requirements.txt`, Accessibility Insights, Inspect (see 04) |
| 4 | Pillow (already in requirements); opencv optional |
| 5 | `playwright install chromium` |
| 6 | Use `pytest-html` for reports |

## Next step

[04-windows-inspection-tools.md](04-windows-inspection-tools.md)
