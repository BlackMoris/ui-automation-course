# Week 9 — Calculator operations and waits

## Learning objectives

- Click number and operator buttons by title/name
- Read result from display
- Retry/wait patterns for flaky focus

## Requirements

1. Implement or extend `CalculatorPage` with `click_digit`, `click_operator`, `click_equals`, `get_display_text`
2. Automate: `2 + 3 =` → display shows `5` (or `5` with locale formatting)
3. Use explicit waits after each click if needed (`time.sleep(0.1)` is acceptable in learning labs; prefer `wait` in production code)

## Windows 10 vs 11

Calculator UI changed. Use Accessibility Insights from Week 7 for **your** button names. Reference implementation tries common patterns; adjust locators for your build.

## Done when

- `pytest tests/desktop/test_calculator_add.py -v` passes on your machine

## Solution

`pages/calculator_page.py`, `tests/desktop/test_calculator_add.py`
