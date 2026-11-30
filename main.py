#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun bounty entry.

Writes one line, the funniest excuse a human gives for missing a
deadline, to /output/entry.txt (the path the bounty requires).

Also writes the same line to ./output/entry.txt next to this script,
so the result can be checked locally without root access to /output.

The entry text is a fixed, hand-written line: deterministic output,
no randomness, no network, no input files.
"""

import os
import sys

ENTRY = (
    "My dog didn't eat my homework \u2014 he ate the Wi-Fi router, "
    "and honestly I respect the commitment."
)


def write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def main() -> int:
    # Primary destination required by the bounty.
    write_entry("/output/entry.txt")

    # Local mirror next to this script, for easy verification.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    write_entry(os.path.join(script_dir, "output", "entry.txt"))

    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
