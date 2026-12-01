#!/usr/bin/env python3
"""Last Words at 1 Percent — entry program (revision 3, final).

Writes one line of last words from a phone at 1% battery to
/output/entry.txt. No input files, no network, no secrets.
"""

import os

LINE = "Battery at 1%. I've actually been at 1% for twenty minutes \u2014 I just wanted to watch you panic."

OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    chars = len(text)
    assert 1 <= chars <= 200, f"entry must be 1-200 chars, got {chars}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(OUT_DIR, exist_ok=True)
    fd = os.open(OUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
