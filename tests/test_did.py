from datetime import date

from did.cli import convert_to_range, get_last_period, get_this_period


def test_get_this_period():
    assert get_this_period(date(2021, 12, 10), "week") == (
        "week 49 of 2021",
        date(2021, 12, 6),
        date(2021, 12, 10),
    )
    assert get_this_period(date(2021, 12, 10), "month") == (
        "December 2021",
        date(2021, 12, 1),
        date(2021, 12, 10),
    )
    assert get_this_period(date(2021, 12, 10), "quarter") == (
        "Q4 2021",
        date(2021, 10, 1),
        date(2021, 12, 10),
    )
    assert get_this_period(date(2021, 12, 10), "year") == (
        "2021",
        date(2021, 1, 1),
        date(2021, 12, 10),
    )


def test_get_last_period():
    assert get_last_period(date(2021, 12, 10), "week") == (
        "week 48 of 2021",
        date(2021, 11, 29),
        date(2021, 12, 5),
    )
    assert get_last_period(date(2021, 12, 10), "month") == (
        "November 2021",
        date(2021, 11, 1),
        date(2021, 11, 30),
    )
    assert get_last_period(date(2021, 12, 10), "quarter") == (
        "Q3 2021",
        date(2021, 7, 1),
        date(2021, 9, 30),
    )
    assert get_last_period(date(2021, 12, 10), "year") == (
        "2020",
        date(2020, 1, 1),
        date(2020, 12, 31),
    )


def test_convert_to_range():
    assert convert_to_range("jan-2020") == (date(2020, 1, 1), date(2020, 1, 31))
    assert convert_to_range("feb-2020") == (date(2020, 2, 1), date(2020, 2, 29))
    assert convert_to_range("feb-2021") == (date(2021, 2, 1), date(2021, 2, 28))
    assert convert_to_range("nov-2020") == (date(2020, 11, 1), date(2020, 11, 30))
