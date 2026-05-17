"""Page object for Windows Notepad (UIA). Locators may need adjustment on Win11."""

from __future__ import annotations

import time

from pywinauto import Application
from pywinauto.application import WindowSpecification


class NotepadPage:
    def __init__(self, backend: str = "uia") -> None:
        self._backend = backend
        self._app: Application | None = None
        self._dlg: WindowSpecification | None = None

    def start(self) -> None:
        self._app = Application(backend=self._backend).start("notepad.exe")
        self._dlg = self._app.window(title_re=".*Notepad.*")
        self._dlg.wait("visible", timeout=15)

    @property
    def dialog(self) -> WindowSpecification:
        if self._dlg is None:
            raise RuntimeError("Notepad not started — call start() first")
        return self._dlg

    def _editor(self) -> WindowSpecification:
        dlg = self.dialog
        try:
            return dlg.child_window(control_type="Document")
        except Exception:
            return dlg.child_window(control_type="Edit")

    def type_text(self, text: str) -> None:
        editor = self._editor()
        editor.set_focus()
        editor.type_keys(text, with_spaces=True, set_foreground=True)

    def get_content(self) -> str:
        editor = self._editor()
        try:
            return editor.window_text()
        except Exception:
            return self.dialog.window_text()

    def close_without_saving(self) -> None:
        dlg = self.dialog
        dlg.set_focus()
        dlg.type_keys("%{F4}", set_foreground=True)
        time.sleep(0.5)
        # If save dialog appears, choose "Don't save" (wording varies by OS/language)
        for title_pattern in (".*Notepad.*", ".*Save.*", ".*Сохранить.*"):
            try:
                prompt = self._app.window(title_re=title_pattern, visible_only=True)
                if prompt.exists(timeout=1):
                    prompt.child_window(title_re="Don't save|Не сохранять", control_type="Button").click_input()
                    break
            except Exception:
                continue
        time.sleep(0.3)
