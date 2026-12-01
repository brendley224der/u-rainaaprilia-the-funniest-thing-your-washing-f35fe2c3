#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes exactly one first-person line, in the washing machine's voice,
to /output/entry.txt. Pure standard library; deterministic output.
"""

import os

LINE = "I saw what you wore last night and I am rinsing the evidence as we speak \u2014 the lint trap knows things the police never will."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
