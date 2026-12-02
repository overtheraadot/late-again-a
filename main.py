#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry (account A / overtheraa).

Writes one funny excuse for being late to work to ``entry.txt``
inside MAKEFUN_OUTPUT_DIR (default /output).

The line: the office lift recognised the speaker, opened, then closed
again, as if still deciding whether they work there. Straight-faced,
a premise the field is unlikely to use — no alarm, no traffic, no dog —
and the joke lands in the words themselves.
"""

import os

# The entry: exactly one line, 110 characters (gate: 1-159).
LINE = (
    "Sorry I'm late \u2014 the lift recognised me, opened, then closed "
    "again, like it was still deciding if I work here."
)

MAX_CHARS = 159


def main() -> None:
    line = LINE.strip()

    # Verify the gate before writing anything.
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"Wrote {path}: {len(line)} characters")


if __name__ == "__main__":
    main()
