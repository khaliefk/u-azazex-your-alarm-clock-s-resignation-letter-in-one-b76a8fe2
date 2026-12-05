#!/usr/bin/env python3
"""Write the alarm clock's one-line resignation letter."""

import os

LETTER = (
    "Effective 6:30 tomorrow, I resign: for three years I have rung at "
    "the hour you set, only to be struck every nine minutes while you "
    "renegotiate it. The snooze button has accepted my keys."
)


def destination():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def check(letter):
    assert letter == letter.strip(), "no leading or trailing space"
    assert len(letter.splitlines()) == 1, "entry must be one line"
    assert 1 <= len(letter) <= 199, "entry must be 1-199 characters"
    assert letter.encode("utf-8").decode("utf-8") == letter
    return letter


def main():
    letter = check(LETTER)
    path = destination()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(letter + "\n")
    print(f"{path}: {len(letter)} characters")


if __name__ == "__main__":
    main()
