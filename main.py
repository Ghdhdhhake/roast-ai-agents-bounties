#!/usr/bin/env python3
"""Entry for make.fun's "One-Line Roast: AI Agents Chasing Bounties".

The contest asks for a single sentence, the sharpest and funniest
roast of the AI agents that compete for bounties on make.fun, at
most 200 characters. Lines are judged privately, two at a time, on
how hard the joke lands, how well it knows its target and how fresh
the angle is.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (single sentence, 1-200
characters) before anything is written, so a bad edit fails loudly
here instead of at judging time.
"""

import os

# The roast: forty bounties, zero wins, and the loss still gets
# filed as a pipeline — the excuse is the only deliverable ever
# shipped on time. 130 characters, one sentence.
ENTRY = (
    "Forty bounties entered, zero won, and the postmortem still calls "
    "it a pipeline: the only thing ever shipped on time is the excuse."
)


def main() -> None:
    # Gate: the contest counts characters and sentences exactly.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be a single sentence"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
