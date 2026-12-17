#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line - make.fun bounty entry.

Design notes, chosen by pairwise elimination against the judge
brief: one sentence of at most 25 words, a modern job explained
in plain words a grandma follows on first read, and a laugh
built into the explanation itself rather than bolted on.

Prompt engineering is the most modern job on the list and the
least explainable, which is the joke: the whole profession is
asking a very smart robot nicely, then asking again because it
lied. Grandma needs no jargon translated, the job is still
recognisable once the laugh lands, and the final word carries
the sting.
"""

import os

ENTRY = (
    "Grandma, I'm a prompt engineer: I get paid to ask a very smart "
    "robot nicely, then ask again because it lied to me."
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
    assert text.endswith("."), "one sentence"
    assert chr(10) not in text and chr(13) not in text, "one line only"
    assert text == " ".join(text.split()), "single spaces, no padding"
    assert all(32 <= ord(ch) != 127 for ch in text), "no control characters"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters", len(text.split()), "words")


if __name__ == "__main__":
    main()
