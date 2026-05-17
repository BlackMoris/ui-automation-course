# Week 3 — Graceful file errors

## Learning objectives

- `try` / `except`
- Raising clear messages
- Importing from your own modules (preview of test project layout)

## Scenario

Week 2 fails badly if the CSV path is wrong. QA automation should log a useful message, not a stack trace only.

## Requirements

1. Create `exercises/phase1/week03_safe_file_read.py`
2. Function `safe_load_csv(path: Path) -> list[dict] | None`
   - If file exists, return list of dicts (reuse logic from Week 2)
   - If `FileNotFoundError`, print `ERROR: File not found: <path>` and return `None`
   - If any other exception, print `ERROR: Could not read <path>: <message>` and return `None`
3. `main` tries:
   - Valid path: `data/test_cases.csv`
   - Invalid path: `data/missing.csv`
   - Print how many cases loaded for the valid path; print failure message for invalid

## Done when

- Valid file loads 4 cases
- Missing file prints friendly ERROR without crashing the script

## Solution

See `solutions/phase1/week03_safe_file_read.py`
