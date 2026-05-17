"""Week 14 — pywinauto first, coordinate fallback with justification."""

import pyautogui
import pytest

from pages.calculator_page import CalculatorPage

pyautogui.FAILSAFE = True


@pytest.mark.desktop
@pytest.mark.slow
def test_calculate_with_optional_fallback() -> None:
    # Manual: TC-CALC-MIX — 2 + 2 using element-based; fallback documented below
    calc = CalculatorPage()
    calc.start()
    try:
        for digit in "2":
            _click_digit_safe(calc, digit)
        calc.click_operator("+")
        for digit in "2":
            _click_digit_safe(calc, digit)
        calc.click_equals()
        assert calc.get_display_text() == "4"
    finally:
        calc.dialog.close()


def _click_digit_safe(calc: CalculatorPage, digit: str) -> None:
    try:
        calc.click_digit(digit)
    except RuntimeError:
        # Fallback justification: if Calculator button is not exposed in UIA on a specific
        # Windows build, coordinate map from data/coordinates_calculator.json is the last resort.
        # Prefer fixing locators in calculator_page.py before relying on this branch.
        data_path = calc.__class__.__module__  # placeholder — student wires real coords
        raise RuntimeError(
            "Element click failed; update calculator_page locators or enable coordinate map"
        ) from None
