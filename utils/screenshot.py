"""Screenshot helpers for failure evidence."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import pyautogui

SCREENSHOTS_DIR = Path(__file__).resolve().parent.parent / "screenshots"


def capture_failure(name: str) -> Path:
    """Save full-screen screenshot; return path."""
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = SCREENSHOTS_DIR / f"{name}_{stamp}.png"
    image = pyautogui.screenshot()
    image.save(path)
    return path
