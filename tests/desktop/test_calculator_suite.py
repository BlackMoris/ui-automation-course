"""Week 10 — Calculator suite with logging."""

import pytest

from pages.calculator_page import CalculatorPage
from utils.logger import setup_logger

logger = setup_logger()


@pytest.fixture
def calculator():
    page = CalculatorPage()
    page.start()
    yield page
    try:
        page.dialog.close()
    except Exception:
        pass


def _assert_display(calc: CalculatorPage, test_id: str, expected: str) -> None:
    actual = calc.get_display_text()
    logger.info("Starting %s", test_id)
    try:
        assert actual == expected, f"expected {expected!r}, got {actual!r}"
    except AssertionError:
        logger.error("%s FAILED | expected=%s actual=%s", test_id, expected, actual)
        raise
    logger.info("%s PASSED", test_id)


@pytest.mark.desktop
@pytest.mark.slow
def test_calc_add(calculator: CalculatorPage) -> None:
    # Manual: TC-CALC-01 — 2 + 3
    calculator.calculate(2, "+", 3)
    _assert_display(calculator, "TC-CALC-01", "5")


@pytest.mark.desktop
@pytest.mark.slow
def test_calc_subtract(calculator: CalculatorPage) -> None:
    # Manual: TC-CALC-02 — 7 - 4
    calculator.calculate(7, "-", 4)
    _assert_display(calculator, "TC-CALC-02", "3")


@pytest.mark.desktop
@pytest.mark.slow
@pytest.mark.skip(reason="Enable when multiply button names are confirmed on your Calculator build")
def test_calc_multiply(calculator: CalculatorPage) -> None:
    # Manual: TC-CALC-03 — 3 × 4
    calculator.calculate(3, "*", 4)
    _assert_display(calculator, "TC-CALC-03", "12")
