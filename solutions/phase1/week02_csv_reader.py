"""Week 2 solution — data-driven cases from CSV."""

from __future__ import annotations

import csv
from pathlib import Path


def load_test_cases(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def compute(operation: str, a: int, b: int) -> int:
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    raise ValueError(f"Unknown operation: {operation}")


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    path = root / "data" / "test_cases.csv"
    for row in load_test_cases(path):
        expected = int(row["expected"])
        got = compute(row["operation"], int(row["input_a"]), int(row["input_b"]))
        status = "PASS" if got == expected else "FAIL"
        print(f"{row['test_id']}: {status} (expected {expected}, got {got})")


if __name__ == "__main__":
    main()
