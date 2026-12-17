#!/usr/bin/env python3
"""A hiring clue, a named pain, and one word to reply with."""

from pathlib import Path

PARTS = (
    "Subject: {first_name}, quick question — body: saw {company} is hiring, which means {pain} is costing you; ",
    "reply 'send' and I will share the 2-line fix our last client used to book 14 meetings.",
)


def emit() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text("".join(PARTS), encoding="utf-8")


if __name__ == "__main__":
    emit()
