#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — v2, printer angle.

Why a new angle: v1's barista entry landed at #2334 of 2,970 in
Round 1, deep in the lower field. Polishing a weak angle rarely
moves the rank, so v2 changes subject instead. Field research
found only two printer titles among 2,105 submissions, which makes
the office printer both fresh and instantly relatable.

Why this entry: concrete time (8:47), concrete numbers (page one
of a two-page memo, a forty-page incident report), and the twist
in the final clause — the printer keeps the narrator's badge until
he signs an apology to the toner cartridge on page forty. The
paper trail stays pointed at the narrator; nobody is let off.

Behaviour: fully deterministic — stdlib only, no network, no
randomness, no wall clock, no model calls. The entry is checked
against the bounty gate (1-200 characters, one line, not blank)
and written as UTF-8 to entry.txt under $MAKEFUN_OUTPUT_DIR,
defaulting to /output.
"""

import os
import sys

ENTRY = (
    "The office printer jammed at 8:47 on page one of my two-page "
    "memo, printed a forty-page incident report, and kept my badge "
    "until I signed an apology to the toner cartridge on page forty."
)

MIN_CHARS = 1
MAX_CHARS = 200


def _gate_failures(entry):
    """Return the list of gate rules this entry breaks, in order.

    The gate is 1-200 characters on exactly one line, not whitespace
    only. Tabs are rejected too: a tab would render as spacing the
    character count does not show, which is padding by another name.
    """
    failures = []
    if "\n" in entry or "\r" in entry or "\t" in entry:
        failures.append("entry must be exactly one line, no tabs")
    if entry != entry.strip() or not entry.strip():
        failures.append("entry must not be blank or padded")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        failures.append(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(entry))
        )
    if not entry.endswith("."):
        failures.append("entry is one sentence and must end with '.'")
    return failures


def validate(entry):
    """Raise ValueError unless entry satisfies the bounty gate."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    failures = _gate_failures(entry)
    if failures:
        raise ValueError(failures[0])
    return entry


def output_path():
    """Return the entry.txt path inside the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    entry = validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    print(entry)
    print("%d characters, written to %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
