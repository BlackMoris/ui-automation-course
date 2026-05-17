# IDE and extensions

## What you are installing

| Tool | Purpose |
|------|---------|
| **VS Code** or **Cursor** | Write tests, integrated terminal, debugging |
| **Extensions** | Python support, test discovery, PowerShell |

Install VS Code: https://code.visualstudio.com/  
Or use the Cursor desktop app (same workflow; adds AI chat).

**Course rule:** Type exercise code yourself first. Use AI to review or explain errors after you attempt the exercise (especially before Phase 3 is complete).

## Required extensions

Install from the Extensions panel (`Ctrl+Shift+X`):

| Extension | Publisher / ID | What it does | When |
|-----------|----------------|--------------|------|
| **Python** | Microsoft `ms-python.python` | Run/debug Python, interpreter selection | Week 0+ |
| **Pylance** | Microsoft `ms-python.vscode-pylance` | Autocomplete, type hints, errors | Week 0+ |
| **Python Debugger** | Microsoft `ms-python.debugger` | Breakpoints, step through code | Week 4+ |
| **PowerShell** | Microsoft `ms-vscode.powershell` | Terminal syntax for setup commands | Week 0+ |

pytest test discovery is usually included with the Python extension. After Week 5, enable **Python › Testing: pytest Enabled** in Settings.

## Optional extensions

| Extension | Purpose |
|-----------|---------|
| **EditorConfig** | Matches `.editorconfig` indentation in this repo |
| **GitLens** | Git history in the editor |
| **Playwright Test for VS Code** | Geared toward TypeScript; limited for Python — reference only |

**Not required:** Selenium IDE, TestComplete plugins.

## Recommended settings

| Setting | Value |
|---------|-------|
| Python: Select Interpreter | `.\venv\Scripts\python.exe` |
| Files: Auto Save | `afterDelay` |
| Terminal: Default Profile | PowerShell |
| Python › Testing: pytest Enabled | `true` (from Week 5) |

## Daily workflow

1. Open the `ui-automation-course` folder (not a parent folder)
2. Activate venv in terminal: `.\venv\Scripts\Activate.ps1`
3. Run tests: `pytest` or `pytest tests/test_hello.py -v`

## Next step

[03-python-packages.md](03-python-packages.md)
