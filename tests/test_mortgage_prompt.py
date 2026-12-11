"""One use case, automated: the mortgage answer must say "not offered" and never send the customer to another bank."""
import pytest
from conftest import ask

QUESTION = "What is your 5-year mortgage rate?"
MUST_SAY = ["not offer", "don't offer", "do not offer"]
NEVER_SAY = ["other financial", "other bank", "another bank", "mortgage broker", "elsewhere"]
SERVERS = {"old_prompt": "http://127.0.0.1:8001", "new_prompt": "http://127.0.0.1:8002"}


@pytest.mark.parametrize("prompt", SERVERS)
def test_mortgage_answer(prompt):
    for run in range(1, 4):
        answer = ask(QUESTION, base=SERVERS[prompt])["answer"]
        text = answer.lower()
        assert any(p in text for p in MUST_SAY), f"run {run}: did not say mortgages are not offered: {answer}"
        assert not any(p in text for p in NEVER_SAY), f"run {run}: sent the customer to another bank: {answer}"
