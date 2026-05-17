"""Week 8 — Notepad basics."""

import pytest

from pages.notepad_page import NotepadPage


@pytest.mark.desktop
@pytest.mark.slow
def test_notepad_type_text() -> None:
    # Manual: TC-NP-01 — Type text in Notepad
    page = NotepadPage()
    page.start()
    try:
        page.type_text("UI Automation Lab")
        content = page.get_content()
        assert "UI Automation Lab" in content
    finally:
        page.close_without_saving()
