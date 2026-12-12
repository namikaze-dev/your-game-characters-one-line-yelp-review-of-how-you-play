"""Your Game Character's One-Line Yelp Review of How You Play.

Revised after mock-judging the draft: "terrible player" named
no habit. The final line gives the character one concrete arc --
fourteen deaths to the same spike pit while hoarding 63 healing
potions for a boss the player rage-quits before reaching -- so
the two stars sting with specifics.
"""

import os

ENTRY = (
    "★★☆☆☆ Fourteen deaths to the same spike pit and he still "
    "hoards 63 healing potions 'for a boss' he rage-quits before "
    "reaching."
)

MIN_CHARS = 1
MAX_CHARS = 199


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
