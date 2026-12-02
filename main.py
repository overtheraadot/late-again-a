"""Late Again: Funniest One-Line Excuse (make.fun entry, account A).

Competition: u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c
("Late Again: Funniest One-Line Excuse", closes 2026-12-03T16:30Z).

The entry is a single line, an excuse for being late to work, written to
sound like something a person would actually say to a boss while stretching
the truth as far as it will go: getting stuck behind a funeral procession
and following the hearse all the way to the cemetery because overtaking it
felt rude. The laugh is in the politeness trap -- no alarm, no traffic,
no dog, and nothing after the line to explain it.

Running this script writes the line to /output/entry.txt.
"""

LINE = "I couldn't overtake a funeral procession, so I followed the hearse all the way to the cemetery."


def check() -> None:
    """Assert the entry is a single non-blank line of 1-140 characters."""
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"


def main() -> None:
    check()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
