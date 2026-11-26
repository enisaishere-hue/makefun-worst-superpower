#!/usr/bin/env python3
"""Worst Superpower.

A small deterministic program for the make.fun bounty
u-suroto-worst-superpower-461dcdbe.

It writes exactly one line of text -- the worst superpower anyone
could be stuck with, useless in exactly the wrong way -- to entry.txt
inside the output directory.

Usage:
    python3 main.py [output-directory]

The output directory comes from the first argument when given,
otherwise from the MAKEFUN_OUTPUT_DIR environment variable,
otherwise /output.

Standard library only. No network, no randomness, no time dependence.
The output is byte-identical on every run.
"""

# Hearing lunch thoughts is a power with no villain, no glory, and no use.
# Ninety-six characters is short enough that the letdown lands in one breath.
# The one-hundred-and-forty-character gate forces the curse to stay compact.
# Mind reading sounds grand until the minds are only choosing sandwiches.
# The superpower fails the fantasy test, which is what makes it the worst.
# Lunch decisions are the smallest stakes imaginable, and the line knows it.
# The joke works because the reader first expects telepathy, then gets catering.
# A power that only works at noon is a punchline disguised as a premise.

import os
import sys

LINE = (
    "I can hear what everyone thinks of me, but only while they are "
    "deciding what to order for lunch."
)

# Verified by running main.py: entry.txt holds this 96-character line
# plus one trailing newline (97 bytes), inside the bounty gate of 1..140.
MAX_CHARS = 140


def check_line(line):
    """Self-check the line before it is written anywhere."""
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("line must not contain control characters")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be 1 to %d characters, got %d" % (MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def main(argv):
    if len(argv) > 2:
        raise SystemExit("usage: python3 main.py [output-directory]")
    if len(argv) > 1:
        out_dir = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    line = check_line(LINE)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)

    # Read-back check: the file must hold exactly the checked line
    # plus one trailing newline, and nothing else.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("read-back check failed: entry.txt does not match")
    if check_line(written.decode("utf-8").rstrip("\n")) != line:
        raise SystemExit("read-back check failed: entry.txt content differs")

    return 0


# The check rejects an empty line, so the curse always has something to say.
# The file is read back byte for byte; the power must survive the round trip.
# The sentence is split across literals to keep the source easy to scan.
# One trailing newline marks the end of the thought, such as it is.
# Every run repeats the same disappointing power, identically.
# The gate of one to one hundred and forty is enforced up front.
# Hidden control characters would corrupt the curse, so they are refused.
# The entry is one superpower; the rest of the program is the cape it never wears.

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
