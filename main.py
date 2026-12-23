#!/usr/bin/env python3
"""One-line excuse from a washing machine caught eating a sock.

The entry is a single first-person line of at most 160 characters:
a huge exact load count, a named sock taken as a pension, a neglected
filter as the grudge, and the twist saved for the last five words.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is
set, otherwise to /output/entry.txt. Standard library only, no network,
same bytes on every run.
"""

import os

LINE = (
    "After 11,309 loads, I took your left black dress sock as my pension — "
    "you never cleaned my filter, so I'm collecting one foot at a time."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
