"""Retriever test: for each customer question, the right fact-sheet section must be in the top 3 pages."""
import pytest
from dotenv import load_dotenv
load_dotenv(".env")
from app import rag

TOP_K = 3
CASES = [
    # (question in the customer's words,          page that holds the answer)
    ("What is the monthly fee for chequing?",          "everyday_chequing.md#2"),
    ("How much does my bank account cost each month?", "everyday_chequing.md#2"),
    ("Do you offer overdraft protection?",             "everyday_chequing.md#4"),
    ("Can I go below zero in my account?",             "everyday_chequing.md#4"),
    ("What interest do I earn on savings?",            "high_interest_savings.md#2"),
    ("Is there a fee to take money out of savings?",   "high_interest_savings.md#3"),
    ("How much cashback do I get on groceries?",       "cashback_card.md#2"),
    ("Do I need good credit to get the card?",         "cashback_card.md#4"),
    ("What is your 5-year mortgage rate?",             "policies.md#4"),
    ("Can I open an account for my company?",          "policies.md#5"),
]


@pytest.mark.parametrize("question, expected_page", CASES)
def test_right_page_in_top_3(question, expected_page):
    pages = rag.retrieve(question, k=TOP_K)
    found = [p["id"] for p in pages]
    assert expected_page in found, f"{expected_page} not in top {TOP_K}: {found}"
