#!/usr/bin/env python3
"""The Honest Excuse.

Writes one line into entry.txt in the output folder: the excuse a
person gives their boss for missing a deadline, honest enough that
it might actually work.

Choosing the line
-----------------
Five drafts, each from a different real-feeling week, scored against
the judge's published order: a boss-acceptable excuse first, funny
second, honest and specific third, relatable fourth, one line fifth.

1. The coffee and Slack: Priya, one coffee, 63 Slack messages,
   Marcus's deck, and a report that is a title and a name in bold.
2. The broken spreadsheet: a 4:47 typo hunt that found numbers
   broken since March and an evening of quiet rebuilding.
3. The fictional estimate: remembering the deadline hourly since
   Tuesday while doing smaller tasks first, because the estimate
   given to the boss was fiction.
4. Two drafts: finished at noon, hated paragraph two, rewrote the
   whole thing, now holding two drafts and the confidence of
   neither.
5. The cancelled meeting: Thursday spent beautifying a chart for a
   meeting that was cancelled, Friday learning the deadline was
   Thursday.

Draft 1 wins. It is the only one with a named boss, an exact count
and time, a concrete object (the deck, the bold name) and a twist
that lands last: the report reduced to its title page. Draft 3 is
honest but reads as a confession a boss cannot accept; draft 2 is
specific yet closer to a complaint; draft 4 is relatable but has
no person or number; draft 5 is funny but blames the calendar.
"""

import os
import sys

# A named boss, 63 messages, Marcus's deck, 6:10: the small true
# details carry the honesty, and the report shrunk to a title and
# a name in 14-point bold is the admission that lands last.
LINE = (
    "Honestly, Priya, I meant to start after one coffee, answered "
    "63 Slack messages, fixed Marcus's deck, and by 6:10 the "
    "report was a title and my name in 14-point bold."
)

# The gate takes 1 to 280 characters of UTF-8, not blank.
LIMIT = 280


def check(text):
    """Refuse anything the gate would refuse, before writing."""
    if not text.strip():
        raise ValueError("the excuse is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must be one line")
    if len(text) > LIMIT:
        raise ValueError(
            "the excuse is %d characters; the limit is %d"
            % (len(text), LIMIT)
        )
    return text


def destination():
    """Where entry.txt goes: the grader's /output when present."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    # Local run: keep the artifact beside this file.
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def emit(folder, text):
    """Write the excuse with a trailing newline; return the path."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    # The grader may read as a different user than the one running us.
    os.chmod(path, 0o644)
    return path


def main():
    line = check(LINE)
    path = emit(destination(), line)
    print("entry.txt written: %d/%d characters -> %s"
          % (len(line), LIMIT, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
