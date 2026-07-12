# Claude Support Agent

A 24/7 customer-support agent built on the **Claude API with tool use**. It answers common questions from a knowledge base, checks order status on demand, and knows when to stop guessing and hand the conversation to a human.

Part of my portfolio: **[all 49 projects](https://github.com/artesuavee/portfolio)** · [live showcase](https://artesuavee.github.io/portfolio/)

![Example session](demo.svg)

## The problem

Support teams burn most of their time on the same five questions — delivery, returns, payment, warranty, "where is my order". A plain FAQ chatbot can't handle follow-ups, and an unconstrained LLM happily invents refund policies. The agent needs grounding in real company data plus a safe exit to a human.

## The solution

Claude drives the conversation; every factual claim comes from a tool call, not from the model's imagination:

```
Customer message
      │
      ▼
┌─────────────┐   tool_use    ┌──────────────────────────┐
│   Claude    │──────────────▶│ search_kb (knowledge base)│
│ (tool loop) │               │ get_order_status (orders) │
│             │◀──────────────│ escalate_to_human         │
└─────────────┘  tool_result  └──────────────────────────┘
      │
      ▼
Grounded reply (or handoff to operator)
```

- **`search_kb`** — answers about delivery / returns / payment / warranty come only from the KB. Swap the demo list for your DB, CRM, Notion or Confluence.
- **`get_order_status`** — looks up a specific order by number (demo dict; in production a CRM/DB query).
- **`escalate_to_human`** — the system prompt instructs Claude to escalate on aggression, legal/financial topics, or low confidence, with a machine-readable reason and summary for the ticket.

The tool loop lives in [`claude_client.py`](claude_client.py) — a ~80-line reusable wrapper (history, system prompt, multi-step tool calling) with no framework dependencies.

## Quick start

```bash
pip install -r requirements.txt
cp .env.example .env        # add your ANTHROPIC_API_KEY
python cli.py
```

## Example session

```
Bot: Hi! 👋 I'm your virtual assistant. How can I help?
You: how long does delivery take?
Bot: Local delivery takes 1–2 days, nationwide 3–7 days 🚚 The courier
     arrives in the time slot you choose.
You: where is order 4821?
Bot: Order #4821 is in transit — expected today by 6 pm.
     Tracking: TR481200735 📦
You: I want to sue you, the parcel arrived broken
Bot: I've passed your question to a specialist — they will join shortly. 🙏
     [ESCALATED TO HUMAN] reason: legal claim, damaged goods
```

## Stack

Python 3.10+ · Anthropic SDK · tool use (function calling) · zero frameworks

## Adapting to production

| Demo piece | Production replacement |
|---|---|
| `KNOWLEDGE_BASE` list | RAG over your docs (embeddings / full-text search) |
| `_ORDERS` dict | CRM / database query |
| `_escalate` print | Help-desk ticket API + operator notification |
| `cli.py` | Telegram / WhatsApp / web-chat transport |

---
**Idris** · Telegram [@chief_irs](https://t.me/chief_irs) · [portfolio](https://artesuavee.github.io/portfolio/)
