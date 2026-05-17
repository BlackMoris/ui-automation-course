#!/usr/bin/env python
"""Print current mouse position every second. Press Ctrl+C to stop."""

import time

import pyautogui

pyautogui.FAILSAFE = True

print("Move mouse to target. FAILSAFE: move to upper-left to abort.")
print("Ctrl+C to exit.\n")

try:
    while True:
        x, y = pyautogui.position()
        print(f"\rPosition: ({x}, {y})    ", end="", flush=True)
        time.sleep(0.2)
except KeyboardInterrupt:
    print("\nDone.")
