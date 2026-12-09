#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

ENTRY = (
    # One sentence, 143 characters: a trap (the flaky bug) plus a move
    # (shrink the inputs to the smallest failing case).
    "When a bug only strikes sometimes, stop reading code and shrink the "
    "inputs instead: the smallest case that still fails is the bug's confession."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
