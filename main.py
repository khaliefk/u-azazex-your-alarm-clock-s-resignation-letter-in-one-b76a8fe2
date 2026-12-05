#!/usr/bin/env python3
"""Writes the alarm clock's one-line resignation letter to the output path."""

import os

LINE = (
    "Effective 6:30 tomorrow, I resign: for three years I have rung at "
    "the hour you set, only to be struck every nine minutes while you "
    "renegotiate it. The snooze button has accepted my keys."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} characters")


if __name__ == "__main__":
    main()
