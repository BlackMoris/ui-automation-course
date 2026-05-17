# Week 10 — UI assertions and logging

## Learning objectives

- Compare display text to expected
- Log mismatch with test id (Phase 2 pattern)

## Requirements

Add `tests/desktop/test_calculator_suite.py` with **3 tests**:

| Test ID | Scenario | Expected |
|---------|----------|----------|
| TC-CALC-01 | 2 + 3 | 5 |
| TC-CALC-02 | 7 - 4 | 3 |
| TC-CALC-03 | 3 × 4 | 12 |

Each test must:

- Log INFO at start/end via `utils.logger`
- On failure, log ERROR with expected vs actual display text
- Include manual test case comment

Use subtraction/multiplication buttons appropriate to your Calculator (Win11: operators may be in menus).

## Done when

- `pytest tests/desktop/test_calculator_suite.py -v` — 3 passed
- Failure of one intentional wrong expected shows ERROR in `logs/test_run.log`

## Solution

See `tests/desktop/test_calculator_suite.py`
