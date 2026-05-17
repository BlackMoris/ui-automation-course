# Python and virtual environment

## What you are installing

| Component | Purpose |
|-----------|---------|
| **Python 3.11+** | Runs all test scripts and libraries |
| **venv** | Isolated package folder for this course only |
| **pip** | Installs Python packages from `requirements.txt` |

## Install Python

1. Download from https://www.python.org/downloads/ (3.11 or 3.12, 64-bit)
2. Run the installer
3. **Check “Add python.exe to PATH”** on the first screen
4. Choose “Install Now”

Verify in PowerShell:

```powershell
python --version
pip --version
```

Expected: `Python 3.11.x` or `3.12.x` and pip version output.

> **Tip:** Avoid Anaconda for this course unless you already use it daily. Plain python.org keeps the learning path simpler.

## Optional: Git

- Download: https://git-scm.com/download/win
- Verify: `git --version`
- Use for backing up exercises and the capstone project

## Create the course project venv

From the repository root (`ui-automation-course`):

```powershell
cd C:\Users\<you>\Learning\ui-automation-course
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If activation fails:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

You should see `(venv)` in your prompt.

## Select interpreter in VS Code / Cursor

1. **Ctrl+Shift+P** → “Python: Select Interpreter”
2. Choose `.\venv\Scripts\python.exe` inside this project

## Next step

- Package details: [03-python-packages.md](03-python-packages.md)
- IDE setup: [02-ide-and-extensions.md](02-ide-and-extensions.md)
