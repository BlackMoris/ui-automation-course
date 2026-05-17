# Week 13 — Screenshots on failure

## Learning objectives

- `pyautogui.screenshot()` or Pillow
- Save under `screenshots/` with timestamp
- Log file path in ERROR log

## Requirements

1. Add helper `utils/screenshot.py` with `capture_failure(name: str) -> Path`
2. In a desktop test, wrap assertion:

```python
try:
    assert actual == expected
except AssertionError:
    path = capture_failure("calc_mismatch")
    logger.error("Screenshot saved: %s", path)
    raise
```

3. Run a failing test once; confirm PNG exists and log references it

## Done when

- PNG in `screenshots/` after failure
- Log line contains full path

## Solution

`utils/screenshot.py` and updated `tests/desktop/test_calculator_suite.py` pattern in docs
