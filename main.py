#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (and prints it).
"""

import os

LINE = (
    "By the end of 2027, AI agents will likely move more Bitcoin between "
    "wallets than individual humans do, and the first major exchange outage "
    "will probably be blamed on an agent's trading loop."
)
# Revision note: 190 chars, one sentence. Hedged twice ("will likely",
# "will probably") so it reads as a genuine forecast, not hype; the claim
# is checkable by end of 2027 (agent-vs-human BTC transfer volume, plus a
# named event type: an exchange outage blamed on an agent trading loop).


def main() -> None:
    # Gate: exactly one sentence, 1-200 characters, not only whitespace.
    assert LINE.strip(), "line must not be only whitespace"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "line must be exactly one sentence ending with a single period"
    )

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
