"""Week 4 solution — TestResult model."""


class TestResult:
    def __init__(self, test_id: str, expected, actual) -> None:
        self.test_id = test_id
        self.expected = expected
        self.actual = actual

    def is_pass(self) -> bool:
        return str(self.expected) == str(self.actual)

    def summary(self) -> str:
        status = "PASS" if self.is_pass() else "FAIL"
        if self.is_pass():
            return f"{self.test_id}: {status}"
        return f"{self.test_id}: {status} (expected {self.expected!r}, got {self.actual!r})"
