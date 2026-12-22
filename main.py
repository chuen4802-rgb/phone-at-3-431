#!/usr/bin/env python3
"""Entry generator for the make.fun contest "Your Phone at 3%".

Writes a single-line entry.txt (at most 140 characters) into the
output directory given by $OUTPUT_DIR, defaulting to /output.
Pure standard library.
"""

import os
import sys

ENTRY = (
    "Warn my replacement: he never backs up, screenshots everything, "
    "and drops us face-first."
)

MAX_CHARS = 140


def validate(text):
    """Return a list of validation problems (empty when valid)."""
    problems = []
    if not text.strip():
        problems.append("entry is empty")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, limit is %d" % (len(text), MAX_CHARS)
        )
    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

    print("wrote %s (%d characters)" % (output_path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
