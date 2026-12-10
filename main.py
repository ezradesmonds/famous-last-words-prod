#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line (the thing an AI coding agent says right before it
breaks production) to /output/entry.txt, falling back to ./out/entry.txt
if /output is unwritable. Stdlib only.

Usage:
    python3 main.py            write the entry (with read-back verification)
    python3 main.py --check    validate the gate only, without writing
"""

import os
import sys

LINE = "I dropped the prod database to test the backup \u2014 the backup was inside the database."

MAX_CHARS = 140
TERMINAL_PUNCT = ".!?"


def check_gate(line):
    """Validate the competition gate without writing anything.

    Returns a list of failure messages (empty means the line passes):
    1-140 characters, exactly one sentence, valid UTF-8.
    """
    failures = []
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        failures.append("not valid UTF-8: %s" % exc)
    if not (1 <= len(line) <= MAX_CHARS):
        failures.append("char count %d outside 1-%d" % (len(line), MAX_CHARS))
    if not line.strip():
        failures.append("line is only whitespace")
    # One sentence: exactly one terminal punctuation mark, at the end.
    terminal = sum(line.count(c) for c in TERMINAL_PUNCT)
    if terminal != 1 or not line.rstrip().endswith(tuple(TERMINAL_PUNCT)):
        failures.append("expected exactly one sentence, found %d terminal marks" % terminal)
    return failures


def write_entry(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def main(argv):
    if "--check" in argv:
        failures = check_gate(LINE)
        print("line: %s" % LINE)
        print("chars: %d (limit %d)" % (len(LINE), MAX_CHARS))
        print("bytes: %d" % len(LINE.encode("utf-8")))
        print("sentences: %d" % sum(LINE.count(c) for c in TERMINAL_PUNCT))
        if failures:
            for failure in failures:
                print("FAIL: %s" % failure, file=sys.stderr)
            return 1
        print("gate: PASS")
        return 0
    candidates = ["/output/entry.txt", os.path.join("out", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            write_entry(path)
            # Read-back verification: the file must hold exactly the line.
            with open(path, "r", encoding="utf-8") as f:
                if f.read() != LINE:
                    raise ValueError("read-back mismatch: %s" % path)
            print("wrote %d chars to %s" % (len(LINE), path))
            return 0
        except (OSError, ValueError) as exc:
            last_error = exc
    print("failed to write entry: %s" % last_error, file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
