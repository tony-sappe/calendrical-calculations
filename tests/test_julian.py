"""Julian calendar unit and golden tests."""

import pytest

from calculations.julian import Julian, julian_leap_year
from tests.goldens import julian as J
from tests.helpers import assert_invalid


@pytest.mark.golden
@pytest.mark.parametrize("year", J.LEAP_YEARS)
def test_leap_years(year):
    assert julian_leap_year(year) is True


@pytest.mark.golden
@pytest.mark.parametrize("year", J.NON_LEAP_YEARS)
def test_non_leap_years(year):
    assert julian_leap_year(year) is False


@pytest.mark.golden
@pytest.mark.parametrize("y,m,d", J.LEAP_YEAR_DATES)
def test_leap_year_dates(y, m, d):
    j = Julian().from_date(y, m, d)
    assert j.epoch == -1
    assert (j.year, j.month, j.day) == (y, m, d)
    assert j.is_leapyear is True


@pytest.mark.golden
@pytest.mark.parametrize("parts", J.INVALID_DATES)
def test_invalid_dates(parts):
    assert_invalid(lambda: Julian().from_date(*parts))


@pytest.mark.golden
@pytest.mark.parametrize("fixed,y,m,d", J.FROM_FIXED)
def test_from_fixed(fixed, y, m, d):
    j = Julian().from_fixed(fixed)
    assert (j.year, j.month, j.day) == (y, m, d)


@pytest.mark.golden
def test_year_zero_rejected():
    assert_invalid(lambda: Julian().from_date(0, 1, 1))


@pytest.mark.golden
def test_arithmetic():
    assert Julian().from_fixed(30) - Julian().from_fixed(10) == 20
    assert Julian().from_fixed(30) + 10 == Julian().from_fixed(40)
    assert Julian().from_fixed(30) - 10 == Julian().from_fixed(20)
