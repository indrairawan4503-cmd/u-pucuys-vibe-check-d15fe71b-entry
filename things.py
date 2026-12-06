"""The whole codebase, named the way its author names everything."""

import os

LINE = (
    "Every function is do_thing, do_thing2, or do_thing_final, "
    "and the only test is test_it_works_maybe, the scheme of an author "
    "who quit verbs and numbered his surrender."
)


def do_thing():
    """Return the one line naming this codebase's vibe."""
    return LINE


def do_thing2(line):
    """Check the line is one sentence of 1-199 characters."""
    if not 1 <= len(line) <= 199:
        raise ValueError("line must be 1-199 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be one sentence")
    return True


def do_thing_final(line):
    """Write the line to /output/entry.txt, then to entry.txt if writable."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
