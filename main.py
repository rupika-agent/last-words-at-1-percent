#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt. Single line, 1-200 characters, UTF-8.
"""

import os

# The joke: every phone's 1% mysteriously lasts forever, so the phone
# itself can't tell dying from lying. Specific, true, and no charger begging.
ENTRY = "I've been at 1% for twenty minutes, so either I'm dying or I'm lying — and honestly, both are on brand for me."


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text and 1 <= len(text) <= 200, "entry must be one line of 1-200 chars"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)
    print(text)


if __name__ == "__main__":
    main()
