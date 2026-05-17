"""Phase 2 deliverable — data-driven calculator logic tests (no UI)."""

from __future__ import annotations

import csv
from pathlib import Path

import pytest

from solutions.phase2.calculator_logic import compute
from utils.logger import setup_logger

logger = setup_logger()
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "test_cases.csv"


def _load_cases() -> list[dict]:
    with DATA_FILE.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope="module")
def csv_rows() -> list[dict]:
    return _load_cases()


@pytest.mark.parametrize("row", _load_cases(), ids=lambda r: r["test_id"])
@pytest.mark.smoke
def test_csv_case(row: dict) -> None:
    test_id = row["test_id"]
    logger.info("Starting %s", test_id)
    expected = int(row["expected"])
    actual = compute(row["operation"], int(row["input_a"]), int(row["input_b"]))
    try:
        assert actual == expected
    except AssertionError:
        logger.error(
            "%s FAILED | expected=%s actual=%s",
            test_id,
            expected,
            actual,
        )
        raise
    logger.info("%s PASSED", test_id)
