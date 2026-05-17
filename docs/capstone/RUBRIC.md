# Capstone rubric (Weeks 19–20+)

## Goal

Deliver a **maintainable** UI automation project another QA can clone and run on Windows with one command.

## Required structure

```
ui-automation-course/
  tests/
    desktop/          # 3+ tests
    web/              # 2+ tests
  pages/              # Page objects only — no raw locators in tests
  utils/
    logger.py
    drivers.py
    screenshot.py     # if using failure screenshots
  conftest.py
  pytest.ini
  requirements.txt
  README.md           # setup for a new teammate
```

## Acceptance criteria

| # | Criterion | How to verify |
|---|-----------|---------------|
| 1 | Single command runs suite | `pytest -v` from project root with venv active |
| 2 | Desktop coverage | ≥ 3 tests marked `@pytest.mark.desktop` |
| 3 | Web coverage | ≥ 2 tests marked `@pytest.mark.web` |
| 4 | Logging | Each test logs start; failures log expected vs actual to `logs/test_run.log` |
| 5 | Fallback documented | ≥ 1 test uses coordinate/image fallback with **comment explaining why** |
| 6 | Page objects | Tests call page methods; no `child_window` / raw CSS in test files |
| 7 | Traceability | Each test has `# Manual: TC-...` comment |
| 8 | README | New teammate can complete setup from README alone |
| 9 | Markers | `pytest -m smoke` runs a small subset |
| 10 | Report (optional) | `pytest --html=reports/report.html` generates HTML report |

## Scoring guide (self-assessment)

| Level | Description |
|-------|-------------|
| **Pass** | All criteria 1–8 met |
| **Pass with distinction** | Criteria 1–10; clean page objects; no skipped desktop tests |
| **Not yet** | Missing README, fewer tests than required, or coordinates used without justification |

## Suggested capstone scenarios

### Desktop (pick 3+)

- Calculator arithmetic flow with assertions
- Notepad type/save/cancel dialog handling
- Mixed fallback test (Phase 4 pattern)

### Web (pick 2+)

- Sauce Demo login + inventory visible
- Add to cart + badge count
- Logout

## Week 19 refactor tasks

- [ ] Move shared fixtures to `conftest.py` (browser, calculator, logger)
- [ ] Add `smoke` marker to fastest test per platform
- [ ] `.gitignore` excludes `logs/`, `screenshots/`, `venv/`

## Submission checklist

- [ ] `pytest -v` output saved or screenshot (all required tests pass)
- [ ] `logs/test_run.log` snippet showing INFO/ERROR format
- [ ] README reviewed by someone else (or self after 24h fresh read)

## Phase 6 commands reference

```powershell
pytest -v
pytest -m smoke -v
pytest tests/desktop -v -m desktop
pytest tests/web -v -m web
pytest --html=reports/report.html --self-contained-html
```
