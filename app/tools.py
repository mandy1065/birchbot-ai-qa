"""Tools the agent can call. In a real bank these would call internal services."""
RATES = {"high_interest_savings": "3.25%"}

TOOL_SPECS = [{
    "type": "function",
    "function": {
        "name": "get_current_rates",
        "description": "Get today's interest rate for a Birchwood savings product.",
        "parameters": {"type": "object", "properties": {"product": {"type": "string", "enum": list(RATES)}}, "required": ["product"]},
    },
}]


def get_current_rates(product):
    return {"product": product, "rate": RATES.get(product, "unknown"), "as_of": "today"}


TOOLS = {"get_current_rates": get_current_rates}
