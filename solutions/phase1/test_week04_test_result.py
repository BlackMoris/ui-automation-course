"""Week 4 solution — pytest tests for TestResult."""

from solutions.phase1.week04_test_result import TestResult


def test_passing_result() -> None:
    result = TestResult("TC001", 5, 5)
    assert result.is_pass()
    assert "PASS" in result.summary()


def test_failing_result() -> None:
    result = TestResult("TC002", 5, 4)
    assert not result.is_pass()
    assert "FAIL" in result.summary()
