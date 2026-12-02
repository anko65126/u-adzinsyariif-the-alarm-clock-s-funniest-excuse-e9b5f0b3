#!/usr/bin/env python3
"""Write one alarm clock excuse, one line, to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is inside the contest's 1-100
character gate. It is the excuse the clock gives after ringing on time:
concrete detail, a dry complaint, and the last clause turns the blame
back on the owner who kept hitting snooze.
"""

import os

# Rang on time, snoozed fourteen times, and still the one blamed.
# The line uses 94 of the 100 characters, most of the cap, none wasted.
ENTRY = (
    "I rang at 6:30 sharp. You hit snooze 14 times, then blamed me "
    "for the 9:04 meeting you missed."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 100


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-100")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
