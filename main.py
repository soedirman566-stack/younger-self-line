#!/usr/bin/env python3
"""One Line to Your Younger Self — entrypoint.

Reads the line from line.txt, checks it against the competition gate
(UTF-8 text of 1 to 200 characters, not only white space), and writes it
to /output/entry.txt, where the harness picks it up. The output
directory is only ever created if missing and written into — it is
never deleted or cleared. The line is also printed to stdout.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LINE_PATH = os.path.join(HERE, "line.txt")
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def load_line() -> str:
    with open(LINE_PATH, encoding="utf-8") as fh:
        return fh.read().strip()


def check_gate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry is only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; the gate is {MIN_CHARS} to {MAX_CHARS}"
        )


def main() -> None:
    line = load_line()
    check_gate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    sys.exit(main())
