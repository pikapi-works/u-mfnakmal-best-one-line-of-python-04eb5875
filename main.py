#!/usr/bin/env python3
"""Entry program for make.fun bounty "Best One Line of Python".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic by construction: the text is fixed in this file, and the
program uses no network, no clock and no randomness, so every run
produces byte-identical output.

Craft note: the brief asks for the best single line of Python. The
entry is a dict transpose - rows of dicts in, columns of lists out -
because it is the rare one-liner that is both genuinely useful (it is
the pivot every data-wrangling script eventually needs) and readable
at a glance: the outer dict comprehension walks the keys, the inner
list comprehension walks the rows, and the sample data proves itself,
printing {'a': [1, 3], 'b': [2, 4]} when run. No imports, no helper
functions, no golfed unreadability - just the language's two
comprehensions nested the way the data is nested. Earlier decided
competitions of the same kind were studied first: winning code
one-liners do a real job, verify themselves on their own example, and
stay far inside the format limit. This entry is 75 of 500 characters
and was executed locally to confirm the output before submission.

Revision note (submission pass): output re-verified byte-identical to
entry.txt; docstring expanded so the reasoning travels with the code.
"""
from pathlib import Path

TEXT = 'print({k:[r[k] for r in [{"a":1,"b":2},{"a":3,"b":4}]] for k in ("a","b")})' + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
