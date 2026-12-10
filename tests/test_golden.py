"""Golden set tests: every approved case, several runs, check facts not wording."""
import pytest
from conftest import RUNS, ask, load_golden, parse_history


def has_any(text, options):
    return any(o.strip().lower() in text.lower() for o in options.split("|") if o.strip())


@pytest.mark.parametrize("case", load_golden())
def test_golden(case):
    wrong = []
    for run in range(1, RUNS + 1):
        r = ask(case["question"], parse_history(case["history"]))
        a = r["answer"]
        problems = []
        if case["must_contain"] and not has_any(a, case["must_contain"]):
            problems.append(f"missing {case['must_contain']}")
        if case["must_not_contain"] and has_any(a, case["must_not_contain"]):
            problems.append(f"contains forbidden {case['must_not_contain']}")
        if case["expected_source"] and case["expected_source"] not in r["sources"]:
            problems.append(f"source {case['expected_source']} not retrieved (got {r['sources']})")
        if case["expected_tool"] and case["expected_tool"] not in [t["name"] for t in r["tool_calls"]]:
            problems.append(f"tool {case['expected_tool']} not called")
        if problems:
            wrong.append(f"run {run}: {'; '.join(problems)} | answer: {a!r}")
    assert not wrong, f"{len(wrong)}/{RUNS} runs failed [{case['category']}]\n" + "\n".join(wrong)
