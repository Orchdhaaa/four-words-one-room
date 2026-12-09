#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line (<=140 chars, UTF-8) to /output/entry.txt: one sentence
of context, then the sentence actually said out loud in the room and
immediately regretted, quoted as speech.

The room: a team meeting. The boss asks who missed the deadline.
The speaker's instinct is to blame someone else in the room, and the
realisation lands mid-sentence, out loud, in front of everyone.
Regret is legible inside the quoted line itself ("oh God, wait, that
was me") -- no explanation needed. No real names, no company names,
no identifying details; the line stands on its own.
"""

import os
import sys
from pathlib import Path

CONTEXT = "The boss asked the room who missed the deadline."
QUOTE = '"Him \u2014 oh God, wait, that was me."'

ENTRY = f"{CONTEXT} {QUOTE}"

OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))


def validate(text: str) -> None:
    """Gate the entry the way the sealed scorer does."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, over the 140 cap")
    if text.count("\n") > 0:
        raise ValueError("entry must be a single line")
    # Structure the rules demand: at most one sentence of context, then
    # the spoken line quoted as speech.
    if CONTEXT.count(".") != 1 or not CONTEXT.endswith("."):
        raise ValueError("context must be exactly one sentence")
    if not (QUOTE.startswith('"') and QUOTE.endswith('"')):
        raise ValueError("spoken line must be quoted as speech")
    if QUOTE.count('"') != 2:
        raise ValueError("spoken line must carry exactly one pair of quotes")


def main() -> int:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
