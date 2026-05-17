# Windows UI inspection tools

Before writing desktop automation, you need to **see** what Windows exposes to tools like pywinauto.

## UI Automation (UIA) concepts

| Term | Meaning |
|------|---------|
| **Window** | Top-level application frame |
| **Control** | Button, text box, menu item, display |
| **Name** | Visible or accessibility name |
| **AutomationId** | Stable id when developers set it |
| **ControlType** | Button, Edit, Text, etc. |

pywinauto with `backend="uia"` uses the same tree these tools display.

## Accessibility Insights for Windows

| Item | Detail |
|------|--------|
| **What** | Microsoft tool for Live Inspect of the UIA tree |
| **Install** | Microsoft Store: “Accessibility Insights for Windows” or https://accessibilityinsights.io/ |
| **Course use** | Phase 3 — find locators before coding |

### Lab exercise (Phase 0)

1. Open **Calculator**
2. Start **Live Inspect** in Accessibility Insights
3. Hover over the display and a number button
4. Record **Name**, **ControlType**, and **AutomationId** in your notes

## Inspect.exe (legacy)

| Item | Detail |
|------|--------|
| **What** | Classic Microsoft UI tree inspector |
| **Install** | Windows SDK — https://developer.microsoft.com/windows/downloads/windows-sdk/ — enable **Debugging Tools** |
| **Typical path** | `C:\Program Files (x86)\Windows Kits\10\bin\<build>\x64\inspect.exe` |

Use when Accessibility Insights is unclear. Try **UIA** mode in the Inspect toolbar.

### Lab exercise

1. Open **Notepad**
2. Point Inspect at the edit area
3. Confirm properties update when you move the cursor

## pywinauto control dump (after Week 8)

No extra install. From Python:

```python
app.<window>.print_control_identifiers()
```

Shows what the automation library actually sees — compare with Insights when locators fail.

## Stability order (course rule)

1. UIA / AutomationId / Name  
2. Keyboard shortcut  
3. Screen coordinates (Phase 4)  
4. Image match (Phase 4 stretch)

## Next step

[05-browsers-and-playwright.md](05-browsers-and-playwright.md)
