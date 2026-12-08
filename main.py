#!/usr/bin/env python3
"""Entry for make.fun bounty u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.

Writes exactly one sentence (<= 280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. The sentence is a small, specific,
true observation meant to make a stranger smile: it reframes the
reader's hardest days as a perfect record, then turns that record
into a reason today has no chance against them.

The file holds the sentence alone, with no trailing newline, so the
file content is exactly the entry as judged.
"""

import os
import sys

ENTRY = (
    "Congratulations \u2014 you've survived 100% of your worst days so far, "
    "which is a perfect record, and today doesn't stand a chance."
)

MAX_CHARS = 280


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            "entry is %d characters, over the %d limit" % (len(ENTRY), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if ENTRY.count(".") != 1 or "\n" in ENTRY:
        print("entry must be exactly one sentence on one line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("Wrote %d characters to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
