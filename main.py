#!/usr/bin/env python3
"""Fridge Roast: One Line, Biggest Laugh — make.fun entry.

Writes one line (133 chars, cap 200) to /output/entry.txt: a roast of a
smart fridge, set at 3 a.m. with the fridge light on — its firmware
renames the ice maker Dave, and the milk ends up paying rent.
One character (the fridge), one scene (3 a.m., light on), the turn lands
in the final clause; firmware and ice-maker specifics, no grocery-order
or camera-watch cliché. Python 3.13, stdlib only.
"""

import os

ENTRY = (
    "At 3 a.m. the fridge light came on, firmware 4.2.1 renamed the ice "
    "maker Dave, and now my milk pays rent for the shelf it expired on."
)


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > 200:
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # No trailing newline: the gate counts every character.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
