#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — entry program.

Writes one line of advice for someone starting over to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Standard library only. No network, no third-party packages, no input
files: the line is a constant in the program, so every run produces
byte-identical output.
"""

import os

LINE = "Put your shoes by the door tonight, so tomorrow morning you leave before doubt wakes up."

# The gate: entry.txt must be UTF-8, 1-120 characters, not only whitespace.
MIN_LEN = 1
MAX_LEN = 120


def input_dir() -> str | None:
    """Directory the kit driver hands input data over through.

    This entry needs no input files, but the driver may still set
    MAKEFUN_INPUT_DIR; accept it and check it exists when set, so a
    misconfigured run fails loudly instead of silently ignoring it.
    """
    d = os.environ.get("MAKEFUN_INPUT_DIR")
    if d and not os.path.isdir(d):
        raise SystemExit(f"MAKEFUN_INPUT_DIR is set but not a directory: {d}")
    return d


def output_dir() -> str:
    """Directory the entry text goes to.

    The kit driver hands the directory over through MAKEFUN_OUTPUT_DIR;
    fall back to the absolute /output path the bounty names.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    input_dir()  # accepted and validated; this entry reads no input files.
    text = LINE
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise SystemExit(f"line is {len(text)} characters, must be 1-120")
    if not text.strip():
        raise SystemExit("line must not be only whitespace")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read it back: the graded file must be exactly the line, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("round-trip check failed: entry.txt differs")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
