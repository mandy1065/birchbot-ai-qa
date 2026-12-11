"""Prompt regression: ask the same golden questions to the OLD prompt (baseline) and the NEW prompt (candidate).
A regression = a case that passes on the baseline but fails on the candidate."""
import os
import pytest
from conftest import REPORT, RUNS, ask, check, load_golden, parse_history

BASELINE = os.getenv("BASELINE_URL", "http://127.0.0.1:8001")    # server running the old prompt
CANDIDATE = os.getenv("CANDIDATE_URL", "http://127.0.0.1:8002")  # server running the new prompt


def score(base, case):
    """Ask one server RUNS times. Return how many runs passed, and one failing answer (if any)."""
    passed, bad_answer = 0, ""
    for _ in range(RUNS):
        r = ask(case["question"], parse_history(case["history"]), base=base)
        if check(case, r):
            bad_answer = r["answer"]
        else:
            passed += 1
    return passed, bad_answer


@pytest.mark.parametrize("case", load_golden())
def test_no_regression(case):
    old, _ = score(BASELINE, case)
    new, answer = score(CANDIDATE, case)
    regressed = old == RUNS and new < RUNS
    os.makedirs("reports", exist_ok=True)
    with open(REPORT, "a", encoding="utf-8") as f:
        f.write(f"| {case['id']} | {case['category']} | {old}/{RUNS} | {new}/{RUNS} | {'REGRESSION' if regressed else 'ok'} | {answer[:150]} |\n")
    assert not regressed, f"{case['id']} was {old}/{RUNS} on the old prompt, now {new}/{RUNS} | new prompt said: {answer!r}"
