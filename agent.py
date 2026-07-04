"""24/7 customer support agent.

Answers common questions from a knowledge base, checks order status,
and escalates complex or negative conversations to a human operator.
"""
from __future__ import annotations

from claude_client import ClaudeClient
from knowledge_base import get_order_status, search_kb

SYSTEM = (
    "You are a polite virtual assistant for an online store's support desk. "
    "Reply briefly and warmly, in the customer's language, with emoji in moderation. "
    "Use the search_kb tool for questions about delivery, returns, payment and warranty. "
    "Use get_order_status when the customer asks about a specific order number. "
    "If the customer is aggressive, the question is legal/financial, or you are unsure — "
    "call escalate_to_human instead of guessing."
)

TOOLS = [
    {
        "name": "search_kb",
        "description": "Search the knowledge base (delivery, returns, payment, warranty).",
        "input_schema": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "Customer's question"}},
            "required": ["query"],
        },
    },
    {
        "name": "get_order_status",
        "description": "Get order status by order number.",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "Order number"}},
            "required": ["order_id"],
        },
    },
    {
        "name": "escalate_to_human",
        "description": "Hand the conversation to a human operator with a short summary.",
        "input_schema": {
            "type": "object",
            "properties": {"reason": {"type": "string"}, "summary": {"type": "string"}},
            "required": ["reason", "summary"],
        },
    },
]


def _escalate(reason: str, summary: str) -> str:
    # In production: create a Help Desk ticket / notify an operator.
    print(f"\n[ESCALATED TO HUMAN] reason: {reason}\nsummary: {summary}\n")
    return "I've passed your question to a specialist — they will join the conversation shortly. 🙏"


class SupportAgent:
    def __init__(self) -> None:
        self.client = ClaudeClient(system=SYSTEM)
        self.handlers = {
            "search_kb": search_kb,
            "get_order_status": get_order_status,
            "escalate_to_human": _escalate,
        }

    def reply(self, message: str) -> str:
        return self.client.ask_with_tools(message, TOOLS, self.handlers)
