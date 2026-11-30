#!/usr/bin/env python3
"""make.fun One Funny Line entry (Account A).

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt and
self-checks the gate first: UTF-8 text, 1-200 characters, not only
whitespace, single line. Python 3.13, standard library only,
deterministic, no network, no model calls.
"""

import os
import sys

ENTRY = (
    "My AI agent's standup: 'Yesterday: your job. "
    "Today: your job. Blockers: you, asking for updates.'"
)


def main() -> int:
    line = ENTRY.strip()
    # Gate self-check.
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"error: entry is {len(line)} chars, over 200", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry is not a single line", file=sys.stderr)
        return 1
    line.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
