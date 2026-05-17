# Week 2 — Read test data from CSV

## Learning objectives

- Lists and dictionaries
- `for` loops
- Reading files with `open()` and the `csv` module

## Scenario

Data-driven testing uses a file of cases. The course repo includes [`data/test_cases.csv`](../../data/test_cases.csv).

## Requirements

1. Create `exercises/phase1/week02_csv_reader.py`
2. Function `load_test_cases(path: str) -> list[dict]` — each row becomes a dict with keys from the header row
3. Function `compute(operation: str, a: int, b: int) -> int` supports `add`, `subtract`, `multiply`
4. In `main`, load `data/test_cases.csv` (path relative to project root — use `Path(__file__).resolve().parents[2] / "data" / "test_cases.csv"`)
5. For each row, compute the result and print:

   ```
   TC001: PASS (expected 5, got 5)
   ```

   or `FAIL` with expected/got values

## Done when

- All four rows from the CSV print PASS

## Hints

- `import csv` and `csv.DictReader`
- Convert numeric columns with `int(row["input_a"])`

## Solution

See `solutions/phase1/week02_csv_reader.py`
