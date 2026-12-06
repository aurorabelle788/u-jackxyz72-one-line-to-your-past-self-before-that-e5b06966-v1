#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes a single line addressed to the entrant's past self, moments before
a specific trade: a 20x Bitcoin long about to be liquidated by an
eleven-minute wick. Stdlib only, no network, deterministic output.
"""

import os

LINE = "Don't long it \u2014 you're 20x in, your liquidation is $91,400, and in eleven minutes Bitcoin wicks to $91,200."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space. Check our own line before writing so a
# bad line can never be submitted silently.
assert 1 <= len(LINE) <= 280, "line outside the 1-280 character gate"
assert LINE.strip(), "line must not be only white space"
assert "\n" not in LINE, "entry must be exactly one line"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
