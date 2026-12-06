"""Vibe Check entry: the line is produced by the do_thing naming scheme."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from things import LINE, do_thing, do_thing2, do_thing_final


def verify(line):
    """Gate self-check: the line must pass every do_thing2 rule and match
    the canonical LINE byte for byte before anything is written out."""
    assert do_thing2(line)
    assert line == LINE
    assert len(line) == 166
    assert line.startswith("Every function is do_thing")
    assert line.endswith("numbered his surrender.")
    return True


def main():
    line = do_thing()
    verify(line)
    do_thing2(line)
    do_thing_final(line)


if __name__ == "__main__":
    main()
