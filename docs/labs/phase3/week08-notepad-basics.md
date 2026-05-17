# Week 8 — Notepad with pywinauto

## Learning objectives

- `Application(backend="uia").start()`
- `child_window`, `type_keys`, `click_input`
- Basic waits

## Requirements

1. Study reference [`pages/notepad_page.py`](../../../pages/notepad_page.py) — do not copy blindly; type your own version in `exercises/phase3/notepad_page.py` first
2. Script or test that:
   - Starts Notepad
   - Types `UI Automation Lab`
   - Reads back text from the edit control (use `window_text()` or edit wrapper per your OS)
   - Closes Notepad without saving (Alt+F4, then "Don't save" if prompted — handle timing)

## Hints

- Title regex: `title_re=".*Notepad.*"`
- `dlg.wait("visible", timeout=10)`
- New Windows 11 Notepad may use different control tree — re-run `print_control_identifiers()`

## Done when

- Text appears in Notepad
- Script exits cleanly

## Solution

Reference: `pages/notepad_page.py` and `tests/desktop/test_notepad_basic.py`
