#!/usr/bin/env python3
"""Invent a Word We Need — entry writer.

Writes the coined word and its one-line definition to /output/entry.txt.

Pure Python standard library only. No network access, no randomness,
no reading of any file outside this repository. Fully deterministic:
every run writes byte-identical output.
"""

ENTRY_TEXT = "ghostwave \u2014 the wave you give a stranger who was really waving at the person behind you."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def main():
    text = ENTRY_TEXT
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry text must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
