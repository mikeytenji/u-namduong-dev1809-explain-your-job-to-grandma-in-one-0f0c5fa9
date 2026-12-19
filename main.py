#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line - make.fun bounty entry.

Design notes, chosen by pairwise elimination against the judge
brief: one sentence of at most 25 words, a modern job explained
in plain words a grandma follows on first read, and a laugh
built into the explanation itself rather than bolted on.

Revision, 19 Dec 2026: the first entry (prompt engineer asking
a smart robot nicely) landed rank 505 of 4845 in blind round 2,
outside the 500 final-heat seats, in a field where prompt /
robot / engineer angles are saturated. Ten fresh jobs were
drafted and six finalists played a both-orders round robin
under the sealed judge brief; the sleep coach won 9 of 10
games and then beat the live line in both orders (margins 2
and 3).

The joke is grandma herself: grown adults now pay for what she
did free with one look. No jargon needs translating, the
kitchen-table image is her own authority, the laugh lands on
one read, and the job is named plainly at the end once the
explanation has already clicked.
"""

import os

# Structure of the winning line, in four beats a grandma follows
# on first read: (1) address her directly, (2) the absurd paid
# fact -- grown adults pay to be told to go to bed, (3) her own
# free authority as the punchline -- she did it with one look,
# (4) the colon reveal naming the job plainly, sleep coach.
# No term needs translating before the laugh lands, which is
# why it beat jargon-first lines in the pairwise round robin.
ENTRY = (
    "Grandma, grown adults pay me to tell them to go to bed, "
    "which you did free with one look: I'm a sleep coach."
)


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, len(text)
    assert len(text.split()) <= 25, len(text.split())
    # Exactly one sentence: a single full stop, at the very end,
    # and no other sentence terminator anywhere in the line.
    assert text.endswith("."), "one sentence, ending in a full stop"
    assert text.count(".") == 1, "exactly one full stop"
    assert "!" not in text and "?" not in text, "no extra terminators"
    assert chr(10) not in text and chr(13) not in text, "one line only"
    assert chr(9) not in text, "no tabs"
    assert "  " not in text, "no double spaces"
    assert text == " ".join(text.split()), "single spaces, no padding"
    assert text == ENTRY, "no leading or trailing padding to strip"
    assert all(32 <= ord(ch) != 127 for ch in text), "no control characters"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters", len(text.split()), "words")


if __name__ == "__main__":
    main()
