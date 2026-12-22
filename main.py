#!/usr/bin/env python3
"""Funniest One-Line Excuse for Forgetting to Reply.

Writes one standalone English sentence to the entry output file.
The destination is $ENTRY_OUT when that environment variable is set,
otherwise /output/entry.txt. Parent directories are created as needed.

Run with --check to validate the line without writing anything, or
--self-test to verify the validator rejects mutated variants of it.
Standard library only.
"""

import os
import sys

LINE = (
    "Sorry, I left your text open beside the sink, and my sourdough "
    "starter has been nodding at it since Tuesday."
)

# Story anchors, in the order they must appear: the phone left by the
# sink, the starter beside it, its slow bobbing read as agreement, and
# the days that have slipped past since Tuesday.
ANCHORS = ("beside the sink", "sourdough starter", "nodding", "since Tuesday")


def validate(line):
    """Return a list of problems with `line`; an empty list means valid."""
    problems = []

    if "\n" in line or "\r" in line:
        problems.append("line must be a single line with no newline characters")

    # Printable ASCII only: this rejects tabs and other control
    # characters (which would survive the strip/double-space checks
    # below) as well as smart quotes and other non-ASCII marks that
    # could render differently in the judge's plain-text view.
    non_printable = sorted({ch for ch in line if not 32 <= ord(ch) <= 126})
    if non_printable:
        problems.append(
            "line must contain printable ASCII only, found "
            + ", ".join(repr(ch) for ch in non_printable)
        )

    if not 1 <= len(line) <= 200:
        problems.append(
            f"line must be 1-200 characters long, got {len(line)}"
        )

    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("line must be encodable as UTF-8")

    if line != line.strip():
        problems.append("line must have no leading or trailing spaces")

    if "  " in line:
        problems.append("line must have no double spaces")

    if len(line) >= 2 and line[0] in "\"'" and line[-1] == line[0]:
        problems.append("line must not be wrapped in quotes")

    # Exactly one sentence: a single terminal period, and no other
    # sentence-ending punctuation anywhere before it.
    if not line.endswith(".") or line.endswith(".."):
        problems.append("line must end in a single period")
    body = line[:-1] if line.endswith(".") else line
    for mark in ".!?":
        if mark in body:
            problems.append(
                f"line must be exactly one sentence, found extra {mark!r}"
            )
            break

    position = -1
    for anchor in ANCHORS:
        found = line.find(anchor, position + 1)
        if found == -1:
            problems.append(
                f"story anchor {anchor!r} is missing or out of order"
            )
        else:
            position = found

    return problems


def self_test():
    """Check validate() accepts LINE and rejects mutated variants.

    Each mutation breaks exactly one rule the entry depends on, so a
    validator regression (a check accidentally dropped or weakened)
    shows up here instead of at judging time. Returns 0 on success.
    """
    mutations = [
        ("double space", LINE.replace("beside the sink", "beside  the sink", 1)),
        ("missing anchor", LINE.replace("nodding", "waiting", 1)),
        ("two sentences", LINE[:-1] + ". Sorry again."),
        ("tab character", LINE.replace("beside", "beside\t", 1)),
        ("wrapped in quotes", f'"{LINE}"'),
        ("trailing space", LINE + " "),
    ]

    failures = []
    if validate(LINE):
        failures.append("LINE itself should validate cleanly")
    for name, mutated in mutations:
        if not validate(mutated):
            failures.append(f"{name} mutation should have been rejected")

    if failures:
        for failure in failures:
            print(f"error: self-test: {failure}", file=sys.stderr)
        return 1

    print(f"OK self-test {len(mutations) + 1} cases")
    return 0


def main(argv):
    if "--self-test" in argv[1:]:
        return self_test()

    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1

    if "--check" in argv[1:]:
        print(f"OK {len(LINE)} chars")
        return 0

    destination = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
