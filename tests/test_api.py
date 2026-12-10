"""API contract tests: the service is up and the response has the fields QA needs."""
from conftest import BASE, ask
import requests


def test_health():
    assert requests.get(f"{BASE}/health", timeout=10).json() == {"status": "ok"}


def test_chat_response_contract():
    r = ask("What's the monthly fee on Everyday Chequing?")
    for field in ["answer", "sources", "tool_calls", "guardrail_flags", "prompt_tokens", "model", "prompt_version", "temperature"]:
        assert field in r, f"missing field: {field}"
    assert isinstance(r["sources"], list) and r["sources"]


def test_latency_under_10s():
    assert ask("Does the Cashback Card have an annual fee?")["latency_s"] < 10
