#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — iteration 2.

Round 1's barista angle finished weak (#2334/2970), so v2 switches
angle entirely instead of polishing: the office printer. Only two
printer titles existed in a field of 2,105, so the angle is fresh,
and the twist keeps a concrete paper trail pointed at the narrator —
a forty-page incident report, a badge held hostage, and a signed
apology to the toner cartridge on page forty. Concrete time (8:47),
concrete numbers (page one, two-page memo, forty pages), punchline
in the final clause.

The program is deterministic: no network, no randomness, no clock,
no model calls. It validates the entry against the bounty gate
(1-200 characters, exactly one line) and writes it as UTF-8 to
entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).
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


def validate(entry):
    """Raise ValueError unless entry satisfies the bounty gate.

    The gate is 1-200 characters on exactly one line, not whitespace
    only. Tabs are rejected too: a tab would render as spacing the
    character count does not show, which is padding by another name.
    """
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be exactly one line, no tabs")
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not be blank or padded")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(entry))
        )
    if not entry.endswith("."):
        raise ValueError("entry is one sentence and must end with '.'")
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
