#!/usr/bin/env python3
"""The First $1,000 Playbook — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 1 to 900 characters of UTF-8 text, written 2026-12-09. One plan, concrete
numbers throughout: the work, who pays, the cost to start, and how the cash lands.
"""

import os

MAX_CHARS = 900

PARTS = (
    "Day 1: pick one painful job small businesses already pay for -- missed-call follow-up. "
    "Your agent builds a one-page offer: 'I answer missed calls by text in 60 seconds and book "
    "the job -- $49 setup + $99 a month.' Day 2: the agent lists 200 local plumbers, dentists and "
    "salons with no after-hours reply and sends 50 personal emails a day. Days 3-4: the first "
    "replies get a free 7-day trial; the agent answers, books appointments and logs every saved "
    "job. Days 5-7: convert trials at $99 a month -- 10 clients is $990 a month, plus $49 setups "
    "is $490. Week-one cash: about $1,000, paid by card when each client signs. Cost to start: "
    "$0, free tiers only."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
