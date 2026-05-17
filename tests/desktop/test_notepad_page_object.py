"""Week 11 — Notepad page object."""

from datetime import datetime

import pytest

from pages.notepad_page import NotepadPage


@pytest.mark.desktop
@pytest.mark.slow
def test_notepad_page_object_roundtrip() -> None:
    # Manual: TC-NP-PO-01 — Type unique text and verify
    unique = f"Course lab {datetime.now().isoformat(timespec='seconds')}"
    page = NotepadPage()
    page.start()
    try:
        page.type_text(unique)
        assert unique in page.get_content()
    finally:
        page.close_without_saving()
