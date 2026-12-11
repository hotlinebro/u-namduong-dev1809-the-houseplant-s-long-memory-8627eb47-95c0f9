"""The houseplant's long memory.

Polite on the surface, cutting underneath: folded and dropped
leaves as the concrete detail, and a memory long enough to retell
the watering days as history. Gate: one line, 200 characters.
"""

import os

ENTRY = (
    "No rush. I've folded three leaves, dropped a fourth, and "
    "begun telling the fern stories about when you used to "
    "water me."
)


def main() -> None:
    # Self-check: single line, plant detail present, gate met.
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY and "leaves" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
