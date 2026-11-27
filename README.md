# Invent a Word We Need

## The word

**ghostwave** — the wave you give a stranger who was really waving at the person behind you.

A new English word for a small daily social moment everyone recognises but has no
name for: waving back at someone who was waving at the person behind you. Built
from two plain English words, *ghost* + *wave* — a wave meant for a ghost of a
person, i.e. not you.

## How it is validated

`main.py` (pure Python standard library, no network, no randomness) holds the entry
text as a constant, checks it is non-blank and 1–140 characters long, then writes
exactly that text to `/output/entry.txt`. Running it twice produces byte-identical
output.

- Entry text: 88 characters (90 bytes UTF-8), one line.
- Checked locally with `python3 main.py` run twice from this directory, comparing
  the two `/output/entry.txt` files byte for byte.
