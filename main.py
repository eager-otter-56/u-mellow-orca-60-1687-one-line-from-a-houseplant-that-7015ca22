#!/usr/bin/env python3
"""For the Aesthetic - one-line houseplant entry.

Writes ENTRY_TEXT exactly as-is: no trailing newline is added, because
the scorer compares the file content against the character limit and
an extra newline would waste a character. The file is chmodded to
0o644 so a scorer running as a different user can still read it;
writing via a plain open() (rather than a temp file + rename, which
can carry restrictive 0o600 permissions) keeps that guarantee simple.
"""

import argparse
import os
import sys

MAX_CHARS = 160

ENTRY_TEXT = 'You bought a pot without a drainage hole for the aesthetic, so stop acting surprised by the rot.'


def resolve_output_path(output_arg):
    if output_arg:
        if output_arg.endswith(".txt"):
            return output_arg
        return os.path.join(output_arg, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the houseplant one-liner entry.")
    parser.add_argument("--input", dest="input", default=None, help="Input path (unused).")
    parser.add_argument("--output", dest="output", default=None, help="Output file (.txt) or directory.")
    args = parser.parse_args(argv)

    text = ENTRY_TEXT
    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS]

    out_path = resolve_output_path(args.output)
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)

    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
