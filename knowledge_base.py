"""Demo knowledge base and "orders" for the support agent.

In production this is replaced by your DB / CRM / Notion / Confluence connector.
"""
from __future__ import annotations

KNOWLEDGE_BASE: list[dict[str, str]] = [
    {
        "q": "delivery times shipping",
        "a": "Local delivery takes 1-2 days, nationwide 3-7 days. The courier arrives in your chosen time slot.",
    },
    {
        "q": "return refund policy",
        "a": "Items can be returned within 14 days of delivery as long as they are unused.",
    },
    {
        "q": "payment methods",
        "a": "We accept Visa/MasterCard, instant bank transfers and cash on delivery.",
    },
    {
        "q": "warranty guarantee",
        "a": "All electronics come with a 12-month manufacturer warranty.",
    },
]

# Demo "orders database" (normally a CRM/DB query).
_ORDERS = {
    "4821": {"status": "in transit", "eta": "today by 6 pm", "track": "TR481200735"},
    "4822": {"status": "being packed", "eta": "tomorrow", "track": None},
}


def search_kb(query: str) -> str:
    """Keyword search over the knowledge base (demo: simple containment)."""
    query_l = query.lower()
    hits = [item for item in KNOWLEDGE_BASE if any(w in query_l for w in item["q"].lower().split())]
    if not hits:
        return "The knowledge base has no exact answer to this question."
    return "\n".join(f"- {h['q']}: {h['a']}" for h in hits)


def get_order_status(order_id: str) -> str:
    """Order status by number (demo)."""
    order = _ORDERS.get(str(order_id).strip())
    if not order:
        return f"Order #{order_id} not found. Please double-check the number."
    track = f", tracking: {order['track']}" if order["track"] else ""
    return f"Order #{order_id}: {order['status']}, expected delivery — {order['eta']}{track}."
