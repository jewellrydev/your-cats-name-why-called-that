"""Your Cat's Name and Why It's Called That: One Line.

Writes a single line of plain text - a cat's name and the story
behind it - to /output/entry.txt (1-280 chars, one line).
"""

import os

ENTRY = (
    "His name is Deputy Doorknob, because we found him at 2 a.m. as a "
    "three-week-old kitten clinging to our front doorknob, and fourteen "
    "years later he still sleeps with one paw on it, on duty like it is "
    "his first shift."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
