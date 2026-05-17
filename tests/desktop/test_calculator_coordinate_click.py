"""Week 12 — Coordinate click template. UPDATE data/coordinates_calculator.json first."""

from __future__ import annotations

import json
from pathlib import Path

import pyautogui
import pytest

from pages.calculator_page import CalculatorPage

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.25

COORDS_FILE = Path(__file__).resolve().parents[2] / "data" / "coordinates_calculator.json"


@pytest.mark.desktop
@pytest.mark.slow
@pytest.mark.skip(reason="Enable after recording coordinates in data/coordinates_calculator.json")
def test_click_digit_five_by_coordinate() -> None:
    # Environment: document resolution and scale in coordinates_calculator.json
    data = json.loads(COORDS_FILE.read_text(encoding="utf-8"))
    x, y = data["button_5"]
    if x == 0 and y == 0:
        pytest.skip("Coordinates not recorded yet")

    calc = CalculatorPage()
    calc.start()
    try:
        pyautogui.click(x, y)
        calc.click_digit("0")  # tap 0 to form "50" if 5 was clicked — adjust per your lab
        text = calc.get_display_text()
        assert "5" in text
    finally:
        calc.dialog.close()
