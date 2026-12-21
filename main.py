#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Deterministic, stdlib-only: writes the one-line entry (270 of at
most 280 characters) to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt, or to a path given as argv[1].
No network, no random, no clock, no model call.
"""

import os
import sys

ENTRY = (
    "I investigated your grandmother's vase myself: 9 years balanced "
    "on that dusty mantel, exactly 1 paw of contact, a $400 policy you "
    "bragged about at two dinner parties—and I'm denying the claim, "
    "because 'cat' has been a pre-existing condition since the day "
    "you adopted me."
)


def main() -> None:
    # Gate self-check: one line, 1..280 characters, not only space.
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY and ENTRY.strip()
    if len(sys.argv) > 1:
        out = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    else:
        out = "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
