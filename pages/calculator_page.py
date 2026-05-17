"""Page object for Windows Calculator (UIA). Adjust button names for your OS build."""

from __future__ import annotations

import re
import time

from pywinauto import Application
from pywinauto.application import WindowSpecification


class CalculatorPage:
    """Standard calculator in 'Standard' mode. Verify button names with Accessibility Insights."""

    def __init__(self, backend: str = "uia") -> None:
        self._backend = backend
        self._app: Application | None = None
        self._dlg: WindowSpecification | None = None

    def start(self) -> None:
        self._app = Application(backend=self._backend).start("calc.exe")
        self._dlg = self._app.window(title_re=".*Calculator.*|.*Калькулятор.*")
        self._dlg.wait("visible", timeout=15)
        time.sleep(0.5)

    @property
    def dialog(self) -> WindowSpecification:
        if self._dlg is None:
            raise RuntimeError("Calculator not started — call start() first")
        return self._dlg

    def _click_button(self, *names: str) -> None:
        dlg = self.dialog
        last_error: Exception | None = None
        for name in names:
            try:
                dlg.child_window(title=name, control_type="Button").click_input()
                time.sleep(0.15)
                return
            except Exception as exc:
                last_error = exc
        raise RuntimeError(f"Could not click button (tried {names}): {last_error}")

    def click_digit(self, digit: str) -> None:
        word_map = {
            "0": "Zero",
            "1": "One",
            "2": "Two",
            "3": "Three",
            "4": "Four",
            "5": "Five",
            "6": "Six",
            "7": "Seven",
            "8": "Eight",
            "9": "Nine",
        }
        names = (digit, word_map.get(digit, digit))
        self._click_button(*names)

    def click_operator(self, op: str) -> None:
        op_map = {
            "+": ("Plus", "Add"),
            "-": ("Minus", "Subtract"),
            "*": ("Multiply by", "Multiply"),
            "×": ("Multiply by", "Multiply"),
            "/": ("Divide by", "Divide"),
        }
        names = op_map.get(op, (op,))
        self._click_button(*names)

    def click_equals(self) -> None:
        self._click_button("Equals", "=")

    def get_display_text(self) -> str:
        dlg = self.dialog
        # Win10/11: display is often AutomationId "CalculatorResults" or Name "Display"
        candidates = [
            {"auto_id": "CalculatorResults"},
            {"title_re": "Display", "control_type": "Text"},
            {"control_type": "Text", "found_index": 0},
        ]
        for kwargs in candidates:
            try:
                text = dlg.child_window(**kwargs).window_text()
                if text:
                    return self._normalize_display(text)
            except Exception:
                continue
        raise RuntimeError("Could not read calculator display — update locators in calculator_page.py")

    @staticmethod
    def _normalize_display(raw: str) -> str:
        cleaned = raw.replace("Display is", "").strip()
        numbers = re.findall(r"[\d.]+", cleaned)
        return numbers[-1] if numbers else cleaned

    def calculate(self, a: int, operator: str, b: int) -> str:
        for ch in str(a):
            self.click_digit(ch)
        self.click_operator(operator)
        for ch in str(b):
            self.click_digit(ch)
        self.click_equals()
        return self.get_display_text()
