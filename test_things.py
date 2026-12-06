"""The only test."""

from things import do_thing, do_thing2


def test_it_works_maybe():
    line = do_thing()
    assert do_thing2(line)
    assert 1 <= len(line) <= 199
    assert "\n" not in line
    assert line.count(".") == 1
