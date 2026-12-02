#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message - entry program.

Writes one original one-line excuse to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).
The line is fixed and hand-written for this bounty.

The joke is a setup with a twist: the narrator read the whole message,
agreed with every word, and still answered "k" — because their brain
treated replying like a software update and hit "remind me later"
forever. The punchline lands on the last beat: "k" is the only part
of the reply that ever installed.

The program validates the line against the competition gate first:
UTF-8 text, 1-280 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "I read all three paragraphs and agreed with every word, then my "
    "brain hit 'remind me later' like a software update "
    "\u2014 k is the only part that ever installed."
)


def main():
    text = LINE
    # Gates run in order of cheapest, most basic failure first: blank,
    # then length (the 1-280 character gate), then single-line, then
    # control characters — so the first message names the root problem
    # instead of a later symptom of the same bad input.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 280:
        print(
            "gate failure: entry is %d characters, gate needs 1-280"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
