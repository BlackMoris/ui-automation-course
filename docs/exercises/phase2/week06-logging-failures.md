# Week 6 — Log failures with expected vs actual

## Learning objectives

- `logging` levels (INFO, ERROR)
- Reuse `utils/logger.py`
- pytest hook or test-level logging on failure

## Requirements

1. Update `tests/test_calculator_logic.py` (or create `tests/test_calculator_logic_logged.py`):
   - Use `setup_logger()` from `utils.logger`
   - Log INFO at start of each test: `Starting {test_id}`
   - On assertion failure, log ERROR with expected and actual before re-raising (use `try/except AssertionError` or a helper)
2. Run tests and confirm `logs/test_run.log` contains entries

## Negative test exercise

Add one parametrized row in a local copy `data/test_cases_fail.csv` with wrong expected OR add a single test `test_demo_failure_logs` that intentionally fails once to see ERROR in the log.

## Done when

- Log file shows timestamped ERROR with expected/actual on failure
- Passing tests still log INFO lines

## Solution

See `solutions/phase2/test_calculator_logic_logged.py` and reference implementation in `tests/test_calculator_logic.py`
