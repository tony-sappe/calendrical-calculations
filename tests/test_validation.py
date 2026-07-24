"""Shared validation / edge-case construction tests."""

import pytest

from calculations.coptic import Coptic
from calculations.ethiopian import Ethiopic
from calculations.gregorian import Gregorian
from calculations.hebrew import Hebrew
from calculations.iso import ISO
from calculations.julian import Julian
from tests.helpers import assert_invalid


YMD_CALENDARS = [
    ("gregorian", Gregorian),
    ("julian", Julian),
    ("hebrew", Hebrew),
    ("coptic", Coptic),
    ("ethiopic", Ethiopic),
]


@pytest.mark.parametrize("name,cls", YMD_CALENDARS)
def test_day_zero_rejected(name, cls):
    # Hebrew/Julian need a valid year; use year 2000 for most, 5760 for hebrew-friendly
    year = 5760 if name == "hebrew" else 2000
    assert_invalid(lambda: cls().from_date(year, 1, 0))


@pytest.mark.parametrize("name,cls", YMD_CALENDARS)
def test_month_zero_rejected(name, cls):
    year = 5760 if name == "hebrew" else 2000
    assert_invalid(lambda: cls().from_date(year, 0, 1))


@pytest.mark.parametrize("name,cls", YMD_CALENDARS)
def test_negative_month_rejected(name, cls):
    year = 5760 if name == "hebrew" else 2000
    assert_invalid(lambda: cls().from_date(year, -1, 1))


def test_iso_day_zero_rejected():
    assert_invalid(lambda: ISO().from_date(2015, 1, 0))


def test_iso_day_eight_rejected():
    assert_invalid(lambda: ISO().from_date(2015, 1, 8))


def test_iso_week_zero_rejected():
    assert_invalid(lambda: ISO().from_date(2015, 0, 1))
