"""Run the support agent in a terminal:  python cli.py"""
from __future__ import annotations

from agent import SupportAgent


def main() -> None:
    agent = SupportAgent()
    print("24/7 support agent. Type your question ('exit' to quit).\n")
    print("Bot: Hi! 👋 I'm your virtual assistant. How can I help?")
    while True:
        try:
            msg = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if msg.lower() in {"exit", "quit"}:
            break
        if not msg:
            continue
        print(f"Bot: {agent.reply(msg)}\n")


if __name__ == "__main__":
    main()
