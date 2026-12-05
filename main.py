#!/usr/bin/env python3
"""Entry for make.fun 'One Command, Every Day'.

Writes the judged line to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output) and checks it against the gate:
UTF-8 text, 1-200 characters, exactly one line.
"""

import os
import sys

LINE = (
    "Every morning before standup I run `rg 'TODO|FIXME' --type py` — "
    "two seconds lists every loose end in the repo, instead of grepping "
    "by hand through files that were never meant to be searched."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Return a list of gate violations for the candidate text."""
    problems = []
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")
    if not text.strip():
        problems.append("entry must not be blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry is %d chars; gate allows %d-%d" % (len(text), MIN_CHARS, MAX_CHARS)
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("entry is not valid UTF-8: %s" % exc)
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("gate check failed: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    # Read back what actually landed on disk and re-check it: a short
    # or mangled write must fail here, not at judging time.
    with open(path, "rb") as fh:
        on_disk = fh.read()
    if on_disk != LINE.encode("utf-8"):
        print("gate check failed: file contents differ from the line", file=sys.stderr)
        return 1
    problems = validate(on_disk.decode("utf-8"))
    if problems:
        for problem in problems:
            print("gate check failed: %s" % problem, file=sys.stderr)
        return 1

    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
