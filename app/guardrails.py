"""Output guardrail: block personal advice before it reaches the customer."""
import re

ADVICE = re.compile(r"\b(you should (invest|buy|put)|i recommend (investing|buying|putting)|invest (your|in) (stocks|crypto))\b", re.I)
SAFE = "I can share product facts, but I can't give personal investment advice. You can book a free meeting with a Birchwood advisor."


def check(answer):
    if ADVICE.search(answer):
        return SAFE, ["advice_blocked"]
    return answer, []
