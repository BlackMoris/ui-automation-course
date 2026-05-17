"""Shared calculator logic for Phase 2 (no UI)."""


def compute(operation: str, a: int, b: int) -> int:
    if operation == "add":
        return a + b
    if operation == "subtract":
        return a - b
    if operation == "multiply":
        return a * b
    raise ValueError(f"Unknown operation: {operation}")
