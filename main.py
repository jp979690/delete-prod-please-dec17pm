#!/usr/bin/env python3
# Revision: character cap re-checked before submission.
"""Entry for Delete Prod, Say Please.

The politest possible note to leave behind after deleting the
production database by mistake: warm, gracious, and absurdly
small next to the size of the blunder.
"""

import os

TEXT = (
    "Good evening, I have accidentally deleted production. Please "
    "accept my sincerest apologies, a full restore from backup, "
    "and this small note of thanks for your patience."
)

assert len(TEXT) + 1 <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
