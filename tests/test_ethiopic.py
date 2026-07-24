"""Ethiopic calendar unit and golden tests."""

import pytest

from calculations.ethiopian import Ethiopic, ethiopic_leap_year
from tests.goldens import ethiopic as E
from tests.helpers import assert_invalid, roundtrip_date


@pytest.mark.golden
@pytest.mark.parametrize("year", E.LEAP_YEARS)
def test_leap_years(year):
    assert ethiopic_leap_year(year) is True


@pytest.mark.golden
@pytest.mark.parametrize("year", E.NON_LEAP_YEARS)
def test_non_leap_years(year):
    assert ethiopic_leap_year(year) is False


@pytest.mark.golden
@pytest.mark.parametrize("y,m,d", E.LEAP_YEAR_DATES)
def test_leap_year_dates(y, m, d):
    e = Ethiopic().from_date(y, m, d)
    assert e.epoch == 2796
    assert (e.year, e.month, e.day) == (y, m, d)
    assert e.is_leapyear is True


@pytest.mark.golden
@pytest.mark.parametrize("parts", E.INVALID_DATES)
def test_invalid_dates(parts):
    assert_invalid(lambda: Ethiopic().from_date(*parts))


@pytest.mark.golden
@pytest.mark.parametrize("fixed,y,m,d", E.FROM_FIXED)
def test_from_fixed(fixed, y, m, d):
    e = Ethiopic().from_fixed(fixed)
    assert (e.year, e.month, e.day) == (y, m, d)


@pytest.mark.golden
@pytest.mark.parametrize("y,m,d", E.VALID_DATES)
def test_roundtrip_goldens(y, m, d):
    roundtrip_date("ethiopic", (y, m, d))


@pytest.mark.golden
def test_epagomene_leap_day():
    e = Ethiopic().from_date(2003, 13, 6)
    assert e.is_leapyear
    roundtrip_date("ethiopic", (2003, 13, 6))
