# Week 5 — pytest parametrize from CSV

## Learning objectives

- `assert` in pytest
- `@pytest.fixture`
- `@pytest.mark.parametrize`

## Requirements

1. Copy logic from Week 2 into `exercises/phase2/calculator_logic.py` (`compute` function)
2. Create `tests/test_calculator_logic.py`:
   - Fixture `csv_rows` loads `data/test_cases.csv`
   - Parametrized test `test_csv_case(row)` that asserts `compute(...) == int(row["expected"])`
3. Each test name should include the test id (use `ids=` in parametrize or `pytest.param(..., id=row["test_id"])`)

Run: `pytest tests/test_calculator_logic.py -v`

## Done when

- 4 tests pass, names show TC001–TC004

## Optional

- Mark tests with `@pytest.mark.smoke`

## Solution

`solutions/phase2/calculator_logic.py` and `solutions/phase2/test_calculator_logic.py` — copy into `tests/` when reviewing.
