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


def validate_entry(text: str) -> None:
    """Enforce the bounty's gate locally: 1-120 chars, not only whitespace."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry is {len(text)} characters, must be 1-120")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm the file holds exactly the entry text.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise IOError(f"verification failed for {path}")


def main() -> int:
    # Fail loudly before writing anything if the entry breaks the gate.
    validate_entry(ENTRY)

    # Primary destination required by the bounty.
    write_entry("/output/entry.txt")

    # Local mirror next to this script, for easy verification.
    # Best-effort only: in the grader sandbox the program directory
    # (/bot) is read-only, so a mirror write there must not fail the run.
    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        write_entry(os.path.join(script_dir, "output", "entry.txt"))
    except OSError:
        pass

    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
