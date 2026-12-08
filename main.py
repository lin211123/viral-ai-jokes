#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, a single line, not only whitespace.
"""

import os

JOKE = (
    "My AI finally learned to tell jokes — now it just reads my old code "
    "out loud and waits for the applause."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
