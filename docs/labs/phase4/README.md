# Phase 4 — Coordinates and fallback automation (Weeks 12–14)

**Goal:** Use **PyAutoGUI** when UIA is insufficient — with clear understanding of fragility.

**Prerequisites:** 100% display scaling ([setup guide](../../setup/00-prerequisites.md))

| Week | Lab | Focus |
|------|-----|-------|
| 12 | [week12-pyautogui-coordinates.md](week12-pyautogui-coordinates.md) | Mouse, keyboard, FAILSAFE |
| 13 | [week13-screenshots-on-failure.md](week13-screenshots-on-failure.md) | Capture evidence |
| 14 | [week14-mixed-strategy.md](week14-mixed-strategy.md) | pywinauto first, fallback second |

## Rules

1. **Never** use coordinates if UIA can see the control
2. Document display resolution and scale in every coordinate-based test
3. Keep `pyautogui.FAILSAFE = True` — moving mouse to upper-left aborts

## Checkpoint C4 (Week 14)

- [ ] One test with commented fallback justification
- [ ] Screenshot path logged on failure

## Next phase

[../phase5/README.md](../phase5/README.md)
