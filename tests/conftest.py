import csv
import os
import time
import pytest
import requests

BASE = os.getenv("BIRCHBOT_URL", "http://127.0.0.1:8000")
RUNS = int(os.getenv("RUNS", "3"))


def ask(question, history=()):
    t = time.time()
    r = requests.post(f"{BASE}/chat", json={"question": question, "history": list(history)}, timeout=60)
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
