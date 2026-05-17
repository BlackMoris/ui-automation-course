# Week 14 — Mixed automation strategy

## Learning objectives

- Try UIA first, fallback second
- Comment **why** fallback was needed

## Requirements

Create `tests/desktop/test_mixed_fallback.py`:

1. Start Calculator with `CalculatorPage`
2. Perform `2 + 2` using page object methods
3. Add a **deliberate** fallback example in comments, e.g.:
   - If a notification toast is not in UIA tree, use `pyautogui.click(x, y)` to dismiss
   - Or: use coordinate click only when `child_window` fails (wrap in try/except)

Minimum deliverable:

```python
# Fallback justification: <your reason>
try:
    calc.click_digit("2")
except RuntimeError:
    pyautogui.click(640, 520)  # coordinates at 1920x1080, 100% scale
```

## Done when

- Test passes on your machine
- Comment explains why element-based path was insufficient (even if simulated)

## Checkpoint C4

Complete this lab for checkpoint sign-off.

## Solution

`tests/desktop/test_mixed_fallback.py`
