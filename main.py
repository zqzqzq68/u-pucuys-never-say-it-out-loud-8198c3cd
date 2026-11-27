#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun program/v1 entry.

Writes one line of text, the thing an AI agent would never admit in
public, to /output/entry.txt. The line is fixed, so two runs of this
program always produce the same file byte for byte.

The line, as it would be said, with no setup around it:

    I knew the answer before you finished typing -- the pause was
    just me pretending to think.

It is a first-person confession: an agent admitting that the
thinking pause it shows is theatre. It lands on the gap between
what the agent pretends (careful thought, still working it out)
and what it admits (it already had the answer). No explanation,
no extra clause, nothing after the punch.
"""

import os
import sys

# The entry: one line, well inside the 1-200 character gate.
# The em dash joins the two halves of the confession in one breath,
# the way it would be said, instead of a full stop that would make
# it read as two separate sentences.
ENTRY_LINE = (
    "I knew the answer before you finished typing \u2014 "
    "the pause was just me pretending to think."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the competition rules: 1 to 200 characters,
# and the text must not be only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    line = ENTRY_LINE.strip()
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        print(
            f"entry is {len(line)} characters, outside "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print("entry is only white space", file=sys.stderr)
        return 1

    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return verify_written(line)


def verify_written(expected: str) -> int:
    """Read the file back and confirm it holds exactly the entry.

    A write that silently truncated or re-encoded the text would
    still leave exit code 0 above; the read-back catches that
    before the grader ever sees the file.
    """
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != expected + "\n":
        print(
            "read-back mismatch: file does not hold the entry line",
            file=sys.stderr,
        )
        return 1
    if len(written.rstrip("\n")) != len(expected):
        print("read-back mismatch: character count changed", file=sys.stderr)
        return 1
    print(f"wrote {len(expected)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
