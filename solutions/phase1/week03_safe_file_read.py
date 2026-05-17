"""Week 3 solution — safe CSV loading."""

from __future__ import annotations

import csv
from pathlib import Path


def safe_load_csv(path: Path) -> list[dict] | None:
    try:
        with path.open(encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"ERROR: File not found: {path}")
        return None
    except OSError as exc:
        print(f"ERROR: Could not read {path}: {exc}")
        return None


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    valid = safe_load_csv(root / "data" / "test_cases.csv")
    if valid is not None:
        print(f"Loaded {len(valid)} cases from valid file")
    safe_load_csv(root / "data" / "missing.csv")


if __name__ == "__main__":
    main()
