"""Week 1 solution — parse test case string."""


def parse_test_case(line: str) -> dict:
    parts = [p.strip() for p in line.split("|")]
    test_id = parts[0]
    title = parts[1]
    expected_raw = parts[2]
    if expected_raw.lower().startswith("expected:"):
        expected = expected_raw.split(":", 1)[1].strip()
    else:
        expected = expected_raw
    return {"id": test_id, "title": title, "expected": expected}


def evaluate_result(actual: str, expected: str) -> str:
    if expected.lower() in actual.lower():
        return "PASS"
    return "FAIL"


def main() -> None:
    line = "TC-101 | Login with valid user | Expected: Dashboard displayed"
    case = parse_test_case(line)
    actual = "User landed on Dashboard displayed successfully"
    result = evaluate_result(actual, case["expected"])
    print(f"{case['id']} | {case['title']} | {result}")


if __name__ == "__main__":
    main()
