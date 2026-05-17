"""Week 9 — Calculator 2 + 3."""

import pytest

from pages.calculator_page import CalculatorPage


@pytest.mark.desktop
@pytest.mark.slow
def test_calculator_add_two_plus_three() -> None:
    # Manual: TC-CALC-ADD — Verify 2 + 3 = 5
    calc = CalculatorPage()
    calc.start()
    try:
        result = calc.calculate(2, "+", 3)
        assert result == "5", f"Expected 5, got {result!r}"
    finally:
        calc.dialog.close()
