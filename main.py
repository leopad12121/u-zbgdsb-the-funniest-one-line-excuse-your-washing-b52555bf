#!/usr/bin/env python3
"""The washing machine's one-line excuse for eating one sock.

Writes a single first-person line (160 characters or fewer) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "I took your left grey gym sock hostage after 12,847 loads — "
    "clean my filter, lint-blind tyrant, and nobody gets spun."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
