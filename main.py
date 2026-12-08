#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line to /output/entry.txt: a rule against
scope creep. Coding agents routinely fix a one-file bug by touching five
files, and every extra file is a new place for a regression to hide.
"""

import os
import sys

SENTENCE = (
    "When a task needs one file changed, change one file: "
    "if your diff touches a third file, stop and explain why "
    "before writing more code."
)

# The gate accepts 1 to 199 UTF-8 characters, not only whitespace.
MAX_CHARS = 199


def main() -> None:
    text = SENTENCE.strip()
    if not text or len(text) > MAX_CHARS:
        print(f"entry invalid: {len(text)} characters", file=sys.stderr)
        raise SystemExit(1)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print(SENTENCE)
    print(f"({len(SENTENCE)} characters written to {output_path})")


if __name__ == "__main__":
    main()
