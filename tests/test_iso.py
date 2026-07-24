"""ISO week-date calendar unit and golden tests."""

import pytest

from calculations.base import iso_long_year
from calculations.gregorian import Gregorian
from calculations.iso import ISO
from tests.goldens import iso as I
from tests.helpers import assert_invalid, roundtrip_date


@pytest.mark.golden
@pytest.mark.parametrize("year", I.LONG_YEARS)
def test_long_years(year):
    assert iso_long_year(year) is True


@pytest.mark.golden
@pytest.mark.parametrize("year", I.NON_LONG_YEARS)
def test_non_long_years(year):
    assert iso_long_year(year) is False


@pytest.mark.golden
@pytest.mark.parametrize("y,w,d", I.VALID_DATES)
def test_valid_dates(y, w, d):
    iso = ISO().from_date(y, w, d)
    assert iso.epoch == 1
    assert (iso.year, iso.week, iso.day) == (y, w, d)


@pytest.mark.golden
@pytest.mark.parametrize("parts", I.INVALID_DATES)
def test_invalid_dates(parts):
    assert_invalid(lambda: ISO().from_date(*parts))


@pytest.mark.golden
@pytest.mark.parametrize("greg,iso_parts", I.FROM_GREGORIAN)
def test_from_gregorian(greg, iso_parts):
    g = Gregorian().from_date(*greg)
    iso = ISO().from_fixed(g.fixed)
    assert (iso.year, iso.week, iso.day) == iso_parts
    # from_date must agree
    iso2 = ISO().from_date(*iso_parts)
    assert iso2.fixed == g.fixed


@pytest.mark.golden
@pytest.mark.parametrize("y,w,d", I.VALID_DATES)
def test_roundtrip_goldens(y, w, d):
    roundtrip_date("iso", (y, w, d))


@pytest.mark.golden
def test_days_in_week_are_distinct():
    fixeds = [ISO().from_date(2000, 51, d).fixed for d in range(1, 8)]
    assert len(set(fixeds)) == 7
    assert fixeds == list(range(fixeds[0], fixeds[0] + 7))


@pytest.mark.golden
def test_arithmetic():
    assert ISO().from_fixed(30) - ISO().from_fixed(10) == 20
    assert ISO().from_fixed(30) + 10 == ISO().from_fixed(40)
    assert ISO().from_fixed(30) - 10 == ISO().from_fixed(20)
