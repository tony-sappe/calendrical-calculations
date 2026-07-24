"""Gregorian calendar unit and golden tests."""

import pytest

from calculations.base import gregorian_leap_year
from calculations.gregorian import Gregorian
from tests.goldens import gregorian as G
from tests.helpers import assert_invalid, roundtrip_date


@pytest.mark.golden
@pytest.mark.parametrize("year", G.LEAP_YEARS)
def test_leap_years(year):
    assert gregorian_leap_year(year) is True


@pytest.mark.golden
@pytest.mark.parametrize("year", G.NON_LEAP_YEARS)
def test_non_leap_years(year):
    assert gregorian_leap_year(year) is False


@pytest.mark.golden
@pytest.mark.parametrize("y,m,d", G.LEAP_YEAR_DATES)
def test_leap_year_dates(y, m, d):
    g = Gregorian().from_date(y, m, d)
    assert g.epoch == 1
    assert (g.year, g.month, g.day) == (y, m, d)
    assert g.is_leapyear is True


@pytest.mark.golden
@pytest.mark.parametrize("parts", G.INVALID_DATES)
def test_invalid_dates(parts):
    assert_invalid(lambda: Gregorian().from_date(*parts))


@pytest.mark.golden
@pytest.mark.parametrize("fixed,y,m,d", G.FROM_FIXED)
def test_from_fixed(fixed, y, m, d):
    g = Gregorian().from_fixed(fixed)
    assert (g.year, g.month, g.day) == (y, m, d)


@pytest.mark.golden
@pytest.mark.parametrize("y,m,d,ny,nm,nd", G.CENTURY_EDGES)
def test_century_day_after(y, m, d, ny, nm, nd):
    g = Gregorian().from_date(y, m, d)
    nxt = Gregorian().from_fixed(g.fixed + 1)
    assert (nxt.year, nxt.month, nxt.day) == (ny, nm, nd)


@pytest.mark.golden
def test_feb29_2000_roundtrip():
    roundtrip_date("gregorian", (2000, 2, 29))


@pytest.mark.golden
def test_epoch():
    assert Gregorian().from_date(1, 1, 1).fixed == 1
