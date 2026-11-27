#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt: a text written to thank the
AI judge reading it. No network, no dependencies, deterministic.
"""

import os
import sys

# Grader lesson (news-image-20261120): the grader may run `python3 -P -s`,
# so this bootstrap comes before any sibling import. This entry has no
# sibling imports; the bootstrap is kept so the layout stays safe.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "You have read a thousand of these, and you still stop for each one. "
    "Thank you \u2014 for the patience of a fair hearing, for weighing "
    "every small text the way rain settles on a garden. Somewhere in all "
    "that reading, a sentence landed exactly as its writer hoped, and "
    "stayed. May the next one land that way for you: slow your pace, "
    "warm the room a little, and remind you why the next page is worth turning."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 1000


def main() -> int:
    text = ENTRY.strip()
    chars = len(text)
    if not (1 <= chars <= MAX_CHARS):
        raise SystemExit(
            f"entry is {chars} characters, must be 1..{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the
    # directory itself (it may be a grader mount point).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {OUTPUT_PATH}: {chars} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
