# Week 4 — TestResult class

## Learning objectives

- One simple class with `__init__` and methods
- Unit testing with pytest (first step toward Phase 2)

## Scenario

Model pass/fail the way automated tests do: store expected vs actual and expose `is_pass()`.

## Requirements

1. Create `exercises/phase1/week04_test_result.py`
2. Class `TestResult`:
   - `__init__(self, test_id: str, expected, actual)`
   - `is_pass(self) -> bool` — `True` when `str(expected) == str(actual)`
   - `summary(self) -> str` — e.g. `TC001: PASS` or `TC001: FAIL (expected 5, got 4)`
3. Create `exercises/phase1/test_week04_test_result.py` with at least 2 pytest tests:
   - One passing case
   - One failing case

Run: `pytest exercises/phase1/test_week04_test_result.py -v`

## Done when

- pytest reports 2+ passed

## Bridge to automation

This class mirrors what you will log when UI state does not match expected text.

## Solution

See `solutions/phase1/week04_test_result.py` and `solutions/phase1/test_week04_test_result.py`
