#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun program/v1 entry.

Writes one invented memecoin name plus a one-sentence pitch for it,
delivered with a completely straight face, to /output/entry.txt.

The program is deterministic: every run writes byte-identical output.
Python 3.13, standard library only, no network. Gate: UTF-8 text of
1–160 characters, not only whitespace; this entry is 118 characters.
"""

import os

ENTRY = (
    "AUTOCORRECT is the coin that changes what you meant to buy "
    "into something you never wanted, then insists you meant it."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()