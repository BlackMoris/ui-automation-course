# Week 7 — Explore UIA with Accessibility Insights

## Learning objectives

- Window, control, Name, AutomationId, ControlType
- Difference between what you see vs what automation sees

## Tools

- [Accessibility Insights for Windows](https://accessibilityinsights.io/)
- Optional: Inspect.exe ([setup guide](../../setup/04-windows-inspection-tools.md))

## Exercise A — Calculator

1. Open Calculator
2. Start **Live Inspect**
3. Fill this table (your values may differ on Win10 vs Win11):

| Control | Name | ControlType | AutomationId |
|---------|------|-------------|--------------|
| Display | | | |
| Button "2" | | | |
| Button "+" | | | |
| Button "=" | | | |

4. Screenshot → save as `screenshots/week07_calculator_insights.png` (local; gitignored)

## Exercise B — Notepad

1. Open Notepad, type `Hello UIA`
2. Inspect the document/edit area
3. Note the control that accepts keyboard input

## Exercise C — pywinauto preview

Run in Python REPL (venv active):

```python
from pywinauto import Application
app = Application(backend="uia").start("notepad.exe")
dlg = app.window(title_re=".*Notepad.*")
dlg.print_control_identifiers()
```

Compare output to Accessibility Insights.

## Done when

- Completed table for Calculator
- Identified Notepad edit control type/name
- Saved screenshot of Insights on Calculator

## No solution file

This week is exploration; answers depend on your Windows version.
