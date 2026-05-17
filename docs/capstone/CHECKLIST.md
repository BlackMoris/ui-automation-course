# Capstone submission checklist

Copy this file and tick boxes when ready.

## Environment

- [ ] Windows 10/11, Python 3.11+, venv created
- [ ] `pip install -r requirements.txt`
- [ ] `playwright install chromium`
- [ ] `python scripts/verify_setup.py` passes (or `--skip-browser` if offline)

## Code quality

- [ ] `pytest -v` — all capstone tests pass
- [ ] `pytest -m smoke -v` — smoke subset passes
- [ ] No hard-coded credentials except Sauce Demo public user
- [ ] Page objects in `pages/`, tests in `tests/`

## Documentation

- [ ] [README.md](../../README.md) updated with your name/date
- [ ] Manual test case IDs in test comments
- [ ] Fallback test includes justification comment

## Evidence (optional for portfolio)

- [ ] Screenshot of pytest summary
- [ ] Sample log lines from `logs/test_run.log`
- [ ] Accessibility Insights screenshot (Phase 3 artifact)

## Sign-off

| Role | Name | Date |
|------|------|------|
| Student | | |
| Reviewer (optional) | | |
