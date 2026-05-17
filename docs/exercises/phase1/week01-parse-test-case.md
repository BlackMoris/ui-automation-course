# Week 1 — Parse a test case string

## Learning objectives

- Variables and strings
- `if` / `else`
- Functions with parameters and return values

## Scenario

Manual test cases are often one line:

```
TC-101 | Login with valid user | Expected: Dashboard displayed
```

Write a script that parses a similar string and prints **PASS** or **FAIL** based on an expected substring in the result.

## Requirements

1. Create `exercises/phase1/week01_parse_test_case.py`
2. Function `parse_test_case(line: str) -> dict` returns keys: `id`, `title`, `expected`
   - Split on `|` and strip whitespace from each part
   - Expected part may start with `Expected:` — remove that prefix
3. Function `evaluate_result(actual: str, expected: str) -> str` returns `"PASS"` if `expected` is contained in `actual` (case-insensitive), else `"FAIL"`
4. In `if __name__ == "__main__":` block, use this sample line:

   ```
   TC-101 | Login with valid user | Expected: Dashboard displayed
   ```

   - Set `actual = "User landed on Dashboard displayed successfully"`
   - Print test id, title, and PASS/FAIL

## Done when

- Script runs: `python exercises/phase1/week01_parse_test_case.py`
- Output shows TC-101 and PASS

## Hints

- `line.split("|")` returns a list
- `"Expected:" in part` and `part.replace("Expected:", "").strip()`

## Solution

See `solutions/phase1/week01_parse_test_case.py`
