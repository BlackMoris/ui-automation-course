# Phase 3 — Desktop UI automation (Weeks 7–11)

**Goal:** Control Windows apps with **pywinauto** (UIA backend) and assert on UI state.

**Prerequisites:** Phase 0 setup, [04-windows-inspection-tools.md](../../setup/04-windows-inspection-tools.md)

| Week | Lab | Focus |
|------|-----|-------|
| 7 | [week07-uia-exploration.md](week07-uia-exploration.md) | Accessibility Insights on Calculator/Notepad |
| 8 | [week08-notepad-basics.md](week08-notepad-basics.md) | Connect, type, basic waits |
| 9 | [week09-calculator-operations.md](week09-calculator-operations.md) | Clicks, read display |
| 10 | [week10-ui-assertions.md](week10-ui-assertions.md) | Expected vs actual + logs |
| 11 | [week11-page-object.md](week11-page-object.md) | `NotepadPage` / `CalculatorPage` |

## Reference code in this repo

- [`pages/calculator_page.py`](../../../pages/calculator_page.py)
- [`pages/notepad_page.py`](../../../pages/notepad_page.py)
- [`tests/desktop/`](../../../tests/desktop/)

## Manual QA bridge

Add a comment to each automated test:

```python
# Manual: TC-MAN-001 — Calculator adds 2 and 3
```

## Checkpoint C3 (Week 11)

- [ ] 3+ desktop tests with file logging on failure
- [ ] Tests use element-based locators (not coordinates)

## Run desktop tests

```powershell
pytest tests/desktop -v -m desktop
```

> Tests launch real apps — close Calculator/Notepad if a run hangs.

## Next phase

[../phase4/README.md](../phase4/README.md)
