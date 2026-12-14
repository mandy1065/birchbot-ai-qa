"""Retriever quality with DeepEval: an AI judge reads the pages the retriever found and scores them."""
import pytest
from dotenv import load_dotenv
load_dotenv(".env")
from deepeval import assert_test
from deepeval.metrics import ContextualPrecisionMetric, ContextualRecallMetric, ContextualRelevancyMetric
from deepeval.test_case import LLMTestCase
from app import rag

JUDGE = "gpt-4o-mini"
CASES = [
    # (customer question,                   the correct answer, written by QA)
    ("What is the monthly fee for chequing?", "The monthly fee is $4.95, waived in any month with a minimum balance of $3,000."),
    ("Can I go below zero in my account?",    "Yes, with optional overdraft protection: $5.00 per month plus 21.0% annual interest on the overdrawn amount."),
]


@pytest.mark.parametrize("question, expected", CASES)
def test_retriever_quality(question, expected):
    pages = rag.retrieve(question, k=3)
    case = LLMTestCase(
        input=question,
        actual_output="(not used: we test only the retriever)",
        expected_output=expected,
        retrieval_context=[p["title"] + "\n" + p["text"] for p in pages],
    )
    assert_test(case, [
        ContextualRecallMetric(threshold=0.7, model=JUDGE),      # did we find the pages needed for the answer?
        ContextualPrecisionMetric(threshold=0.7, model=JUDGE),   # are the useful pages ranked first?
        ContextualRelevancyMetric(threshold=0.3, model=JUDGE),   # how much of what we found is on topic?
    ])
