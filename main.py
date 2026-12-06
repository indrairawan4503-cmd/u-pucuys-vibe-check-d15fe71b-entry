"""Vibe Check entry: the line is produced by the do_thing naming scheme."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from things import do_thing, do_thing2, do_thing_final


def main():
    line = do_thing()
    do_thing2(line)
    do_thing_final(line)


if __name__ == "__main__":
    main()
