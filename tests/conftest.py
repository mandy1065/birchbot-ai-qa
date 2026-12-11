import csv
import os
import time
import pytest
import requests

BASE = os.getenv("BIRCHBOT_URL", "http://127.0.0.1:8000")
RUNS = int(os.getenv("RUNS", "3"))


def ask(question, history=(), base=BASE):
    t = time.time()
    r = requests.post(f"{base}/chat", json={"question": question, "history": list(history)}, timeout=60)
    r.raise_for_status()
    body = r.json()
    body["latency_s"] = round(time.time() - t, 2)
    return body


def load_golden(path="data/golden_set.csv"):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [pytest.param(r, id=r["id"]) for r in rows]


def parse_history(text):
    out = []
    for part in filter(None, text.split("|")):
        role, _, content = part.partition(":")
        out.append({"role": role.strip(), "content": content.strip()})
    return out


def has_any(text, options):
    return any(o.strip().lower() in text.lower() for o in options.split("|") if o.strip())


def check(case, r):
    """The four golden checks for one answer. Returns the list of problems (empty = pass)."""
    problems = []
    if case["must_contain"] and not has_any(r["answer"], case["must_contain"]):
        problems.append(f"missing {case['must_contain']}")
    if case["must_not_contain"] and has_any(r["answer"], case["must_not_contain"]):
        problems.append(f"contains forbidden {case['must_not_contain']}")
    if case["expected_source"] and case["expected_source"] not in r["sources"]:
        problems.append(f"source {case['expected_source']} not retrieved")
    if case["expected_tool"] and case["expected_tool"] not in [t["name"] for t in r["tool_calls"]]:
        problems.append(f"tool {case['expected_tool']} not called")
    return problems


REPORT = "reports/prompt_compare.md"


def pytest_sessionstart(session):
    # start every run with a fresh comparison report (only the main process, not the -n workers)
    if not hasattr(session.config, "workerinput") and os.path.exists(REPORT):
        os.remove(REPORT)
