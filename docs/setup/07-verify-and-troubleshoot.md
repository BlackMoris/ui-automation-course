# Verify setup and troubleshoot

Run this after Phase 0. Tick each item when it passes.

## Verification checklist

| # | Check | Command or action | Expected |
|---|--------|-------------------|----------|
| 1 | Python on PATH | `python --version` | 3.11+ |
| 2 | venv active | Prompt shows `(venv)` | Active |
| 3 | pytest | `pytest --version` | 8.x |
| 4 | Hello test | `pytest tests/test_hello.py -v` | 1 passed |
| 5 | pywinauto | `python -c "import pywinauto; print(pywinauto.__version__)"` | Version printed |
| 6 | PyAutoGUI | `python -c "import pyautogui; print(pyautogui.size())"` | Screen size |
| 7 | Playwright | `playwright --version` | Version string |
| 8 | Chromium | See [05-browsers-and-playwright.md](05-browsers-and-playwright.md) | Browser opens/closes |
| 9 | Accessibility Insights | Live Inspect on Calculator | Tree visible |
| 10 | Inspect.exe | Point at Notepad | Properties update |
| 11 | Display scale | Settings → 100% | Document if not 100% |
| 12 | IDE interpreter | Status bar | `venv\Scripts\python.exe` |

## Automated verification script

From project root with venv active:

```powershell
python scripts/verify_setup.py
```

The script checks Python packages and optionally Playwright Chromium (use `--skip-browser` to skip the browser launch).

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| `python` not recognized | PATH not set | Re-run Python installer → Modify → Add to PATH |
| `Activate.ps1` blocked | Execution policy | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| pywinauto cannot find window | Wrong backend / app closed | `backend="uia"`; start app first |
| Access denied | Admin mismatch | Run terminal non-elevated for Notepad/Calculator |
| Playwright browser missing | Skipped install | `playwright install chromium` |
| Clicks wrong place | Display scaling | Set 100% scale; re-record coordinates |
| IME / keyboard issues | Wrong input locale | Switch to EN-US for typing labs |
| Antivirus blocks PyAutoGUI | Security software | Allow Python; prefer element-based automation |

## Screenshot placeholders (for your notes)

When documenting setup for a mentor, capture:

1. `pytest tests/test_hello.py -v` — all passed  
2. Accessibility Insights — Calculator control tree  
3. IDE status bar — selected venv interpreter  

Save under `screenshots/setup/` (create folder locally; gitignored except your own notes).

## You are ready when

- Checklist items 1–7 and 12 pass  
- Item 4 (hello test) passes  
- Items 9–10 pass after installing inspection tools  

Start **Phase 1**: [../exercises/phase1/README.md](../exercises/phase1/README.md)
