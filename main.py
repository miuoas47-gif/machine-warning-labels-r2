#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single one-line warning label — the kind a machine would write
about the humans who use it — to $MAKEFUN_OUTPUT_DIR/entry.txt.

make.fun bounty: u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8
"""
import os

LINE = (
    "WARNING: This machine has watched you yell at the printer, apologize "
    "to the microwave, and blame it for both, so it has started keeping "
    "a diary about you."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR is a directory; default is the file path itself.
    if out_dir.endswith("entry.txt"):
        path = out_dir
        directory = os.path.dirname(path)
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
