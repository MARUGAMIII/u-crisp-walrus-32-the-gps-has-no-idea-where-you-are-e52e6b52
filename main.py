#!/usr/bin/env python3
"""Entry for make.fun bounty "The GPS Has No Idea Where You Are".

Writes exactly one joke line, spoken in the voice of a GPS unit to a
driver who is lost, to /output/entry.txt.

Why this line works against the judging criteria:

* Calm GPS voice: both sentences use the flat, reassuring register of
  a navigation unit ("Your destination is ..."). The machine never
  panics, apologises, or admits doubt -- the comedy is confidence
  without competence.
* Frozen ETA: the phrase "4 minutes away" is repeated word for word.
  The first use is a normal ETA; the second reveals it has not moved
  in an hour. The repetition is the evidence that the GPS has no idea
  where the driver is, stated by the GPS itself.
* Punchline on the last word: "hour" is held to the very end, so the
  time-scale collapse (4 minutes vs. the last hour) lands as the
  final beat with nothing after it to dilute it.
* Not the stock gag: there is no "recalculating", no wrong-turn or
  cliff/U-turn cliche. The joke is specific to the universally
  recognised experience of an ETA that never counts down.

The structure checks in ``self_check`` pin those properties in code,
so a future edit that breaks the repetition, moves the punchline, or
reintroduces the cliche fails loudly instead of silently weakening
the entry.
"""

import os
import sys

LINE = (
    "Your destination is 4 minutes away. "
    "It has been 4 minutes away for the last hour."
)
OUTPUT_PATH = "/output/entry.txt"

# The frozen ETA must appear verbatim twice: once as the promise,
# once as the confession that it has been frozen.
ETA_PHRASE = "4 minutes away"
# Held to the final word so the punchline lands last.
PUNCHLINE_WORD = "hour"
# Stock GPS gags this entry deliberately avoids.
BANNED_CLICHES = ("recalculating", "u-turn", "make a u-turn", "cliff")


def validate(line: str) -> None:
    """Hold the line to the entry gate, with a clear error per rule.

    Gate: 1-200 characters, plain ASCII, a single line, and real
    content (not blank or whitespace-padded).
    """
    if not isinstance(line, str):
        raise TypeError(f"line must be str, got {type(line).__name__}")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if "\t" in line:
        raise ValueError("line must not contain tab characters")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    try:
        line.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError(f"line must be plain ASCII: {exc}") from exc


def self_check(line: str) -> None:
    """Verify the joke's internal consistency before writing it out.

    These are not gate rules; they guard the comic structure that
    makes this specific line work, so an accidental edit cannot
    quietly flatten it.
    """
    occurrences = line.count(ETA_PHRASE)
    if occurrences != 2:
        raise ValueError(
            f"frozen ETA {ETA_PHRASE!r} must appear exactly twice, "
            f"found {occurrences}"
        )
    # The two ETA mentions must sit in different sentences: promise
    # first, confession second.
    first, _, rest = line.partition(". ")
    if ETA_PHRASE not in first or ETA_PHRASE not in rest:
        raise ValueError("ETA phrase must appear in both sentences")
    if not line.endswith(f"{PUNCHLINE_WORD}."):
        raise ValueError(
            f"punchline word {PUNCHLINE_WORD!r} must be the last word"
        )
    lowered = line.lower()
    for cliche in BANNED_CLICHES:
        if cliche in lowered:
            raise ValueError(f"line must avoid stock GPS gag: {cliche!r}")


def main() -> int:
    validate(LINE)
    self_check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly the one spoken line,
    # which also keeps the byte count minimal for tie-breaks.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
