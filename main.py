#!/usr/bin/env python3
"""One-sentence entry for make.fun: a sentence that makes a stranger smile.

Writes the single entry sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: identical bytes on every run. No trailing newline, so the
file content is exactly the sentence (171 chars, under the 200 cap).
"""

import os
import sys

SENTENCE = (
    "You shoveled Mrs Doyle's driveway before dawn, left no note, "
    "and she baked you still-warm banana bread with a card that just says 'I know' "
    "— kindness has a return address."
)

MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if len(SENTENCE) > MAX_CHARS:
        print(
            f"entry is {len(SENTENCE)} chars, over the {MAX_CHARS} cap",
            file=sys.stderr,
        )
        return 1
    if SENTENCE.count(".") != 1:
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
