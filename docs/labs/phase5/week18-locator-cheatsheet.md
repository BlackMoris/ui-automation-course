# Week 18 — Locator cheat sheet

## Deliverable

Create **your own** one-page reference:

`docs/notes/locator-cheatsheet.md` (student-authored)

Include at least:

| Desktop (pywinauto UIA) | Web (Playwright) |
|-------------------------|------------------|
| `child_window(title="Save")` | `get_by_role("button", name="Save")` |
| `control_type="Edit"` | `get_by_label("Username")` |
| `auto_id="..."` | `get_by_test_id("...")` |
| `print_control_identifiers()` | DevTools → Copy selector (compare, don't blindly use) |

## Comparison questions (answer in your cheat sheet)

1. When is `get_by_role` preferred on web?
2. What is the desktop equivalent of waiting for navigation?
3. Why are coordinates discouraged on both platforms?

## Done when

- Cheat sheet committed to your fork or local notes
- You can explain one mapping aloud without reading

No solution file — personal reference.
