# Week 11 — Page Object pattern

## Learning objectives

- Hide locators in page classes
- Tests read like manual steps
- Reuse `NotepadPage` / `CalculatorPage`

## Requirements

1. Finalize `pages/notepad_page.py`:
   - `start()`, `type_text(text)`, `get_content()`, `close_without_saving()`
2. Test `tests/desktop/test_notepad_page_object.py`:
   - Type a unique string (include timestamp)
   - Assert content contains that string
   - Close app in teardown/fixture

3. Refactor calculator tests to use only public page methods (no raw `child_window` in tests)

## Done when

- No locator strings inside test files — only page methods
- Checkpoint C3 complete

## Solution

Reference page objects under `pages/` and desktop tests under `tests/desktop/`
