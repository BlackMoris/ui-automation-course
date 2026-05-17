# Week 12 — PyAutoGUI coordinates

## Learning objectives

- `pyautogui.moveTo`, `click`, `hotkey`
- `pyautogui.FAILSAFE` and `PAUSE`
- Record coordinates for **your** screen only

## Safety

```python
import pyautogui
pyautogui.FAILSAFE = True   # move mouse to top-left corner to abort
pyautogui.PAUSE = 0.25      # short pause between actions
```

## Exercise — record coordinates

1. Set display scale to **100%**
2. Open Calculator in a **fixed position** (snap to left side of screen)
3. Run helper script:

```powershell
python scripts/show_mouse_position.py
```

4. Hover over the **5** button; note `(x, y)`
5. Create `data/coordinates_calculator.json` with your values:

```json
{
  "resolution": "1920x1080",
  "scale_percent": 100,
  "button_5": [640, 520]
}
```

6. Write `tests/desktop/test_calculator_coordinate_click.py` that clicks those coordinates and verifies display (compare with page object result)

## Done when

- Click at recorded position activates the expected digit
- Test file header comment states resolution and scale

## Solution

`tests/desktop/test_calculator_coordinate_click.py` (template — **you must update coordinates**)
