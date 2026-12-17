#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM — make.fun entry.

Writes exactly one short sentence: the message a smart fridge sends to
the family group chat after its door is opened for the fourth time at
2 AM.
"""

import os

ENTRY = (
    "Family update: fourth 2 AM visit, still nothing taken — "
    "I'm not a fridge anymore, I'm a night-light with snacks."
)


def main() -> None:
    # One sentence, well inside the character cap; punchline lands last.
    assert len(ENTRY) <= 140 and ENTRY.count(".") == 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
