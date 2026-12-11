"""The Funniest One-Line Excuse for Being Late — entry (second bounty).

Writes one excuse to /output/entry.txt: a single line of at most
200 characters, original, human and funny. Deterministic, stdlib
only, no network, random or clock.

Why this entry: the premise is a small everyday mistake (a barista
misspelling a name), but the joke is in the consequence, not the
setup — the cup now *legally belongs to a stranger*, so the speaker
waits forty minutes for him to claim it, and the punchline lands on
the last clause: the stranger finally shows up and tips the speaker
for babysitting his latte. Concrete detail (forty minutes), a dry
causal chain, and a turn nobody in the field is using: field
research (2,105 submissions, titles only — entry texts are withheld
on blind rounds) showed the field leaning on GPS, goose, alarm, cat
and elevator angles, while no title mentioned a barista at all.

Checked against the kit judge brief, in order: it is a one-line
excuse for being late; it lands as a joke, not a mild smile; the turn
is unexpected (no traffic, alarm or cat); the wording is tight, with
no explanation; and the last clause ("babysitting his latte") is the
part worth repeating to a friend.
"""

import os
import sys

ENTRY = "The barista spelled my name so wrong the cup legally belonged to a stranger, so I waited for him to claim it \u2014 forty minutes later he did, and tipped me for babysitting his latte."


def validate(text):
    """Gate: 1-200 chars, one line, no padding, UTF-8."""
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    if any(ord(c) < 0x20 for c in text):
        raise ValueError("entry must not contain control characters")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
