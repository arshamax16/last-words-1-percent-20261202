"""Last Words at 1 Percent — one-liner entry.

The program writes a single line of last words, spoken by a phone
as its battery reaches 1%, to /output/entry.txt.

The line is fixed text: the entry is the joke itself, so the program
is deterministic — every run writes the exact same bytes.
"""

import os

ENTRY = "My last 1% went to one final photo: you, panicking, at 1%."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # The gate wants 1-200 UTF-8 characters, not only whitespace,
    # and a single line with no trailing newline. The line is written
    # byte-identical on every run: no clock, no randomness, no input.
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # newline="" keeps the write literal: no platform newline is added,
    # so entry.txt holds exactly the line above and nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
