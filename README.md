# Python UI Test Automation — Learning Course

Hands-on course for QA engineers learning **Python** test automation on **Windows**: desktop apps (pywinauto), fallback coordinates (PyAutoGUI), and web apps (Playwright).

**Pace:** 3–5 hours per week · **Duration:** ~20 weeks core

## Start here

1. **Lab setup (Phase 0)** — [docs/setup/00-prerequisites.md](docs/setup/00-prerequisites.md)
2. **Verify installation** — [docs/setup/07-verify-and-troubleshoot.md](docs/setup/07-verify-and-troubleshoot.md)
3. **Phase 1 exercises** — [docs/exercises/phase1/README.md](docs/exercises/phase1/README.md)

## Quick setup

```powershell
cd ui-automation-course
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
pytest tests/test_hello.py -v
python scripts/verify_setup.py
```

## Course map

| Phase | Weeks | Guide |
|-------|-------|-------|
| 0 Setup | 0 | [docs/setup/](docs/setup/) |
| 1 Python basics | 1–4 | [docs/exercises/phase1/](docs/exercises/phase1/) |
| 2 pytest & logging | 5–6 | [docs/exercises/phase2/](docs/exercises/phase2/) |
| 3 Desktop UI | 7–11 | [docs/labs/phase3/](docs/labs/phase3/) |
| 4 Coordinates | 12–14 | [docs/labs/phase4/](docs/labs/phase4/) |
| 5 Web UI | 15–18 | [docs/labs/phase5/](docs/labs/phase5/) |
| 6 Capstone | 19–20+ | [docs/capstone/RUBRIC.md](docs/capstone/RUBRIC.md) |

## Running tests

```powershell
# All default tests (excludes slow desktop/web unless you opt in)
pytest -v

# Logic tests only (no UI)
pytest tests/test_calculator_logic.py -v

# Desktop (launches Calculator/Notepad)
pytest tests/desktop -v -m desktop

# Web (requires network + Chromium)
pytest tests/web -v -m web

# Smoke
pytest -m smoke -v
```

## Project layout

```
ui-automation-course/
  docs/           # Setup guides, labs, capstone rubric
  exercises/      # Your work-in-progress scripts
  solutions/      # Reference solutions (study after attempting labs)
  pages/          # Page objects
  tests/          # pytest tests
  utils/          # logger, drivers, screenshots
  data/           # CSV and coordinate JSON
  scripts/        # verify_setup.py, show_mouse_position.py
```

## Practice applications

| App | Type |
|-----|------|
| Calculator, Notepad | Windows desktop |
| [Sauce Demo](https://www.saucedemo.com/) | Web |

## AI usage (course policy)

Type exercises yourself first. Use AI to explain failures or review code **after** you attempt the lab — especially before Phase 3 is complete.

## Assessment checkpoints

| ID | Week | Evidence |
|----|------|----------|
| C1 | 4 | pytest unit tests without UI |
| C2 | 6 | Failure logs with expected/actual |
| C3 | 11 | Desktop element-based suite |
| C4 | 14 | Mixed fallback test |
| C5 | 18 | Web demo suite |
| C6 | 20+ | Capstone per [RUBRIC](docs/capstone/RUBRIC.md) |

## Troubleshooting

See [docs/setup/07-verify-and-troubleshoot.md](docs/setup/07-verify-and-troubleshoot.md).

## License

Course material for personal learning. Sauce Demo is a public demo site; respect its terms of use.
