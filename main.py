#!/usr/bin/env python3
"""Name a Tiny Holiday for Today - one-line entry (v2).

Writes the entry plus a trailing newline to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output), falling back to this script's
directory when that location is not writable. Also prints the entry.
"""

import os
import stat
import sys

ENTRY = (
    "Fridge-Light Festival: at 10:10 tonight, eat one grape in the "
    "fridge light; shut it before the beep, then bow once to the leftovers."
)
GATE = 140
MARGIN = 5


def check_gate(text):
    chars = len(text)
    nbytes = len(text.encode("utf-8"))
    assert chars <= GATE - MARGIN, f"entry too long: {chars} chars"
    assert nbytes <= GATE - MARGIN, f"entry too long: {nbytes} bytes"
    assert "\n" not in text, "entry must be a single line"
    return chars, nbytes


def output_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(wanted, exist_ok=True)
        probe = os.path.join(wanted, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return wanted
    except OSError:
        return os.path.dirname(os.path.abspath(__file__))


def main():
    check_gate(ENTRY)
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
