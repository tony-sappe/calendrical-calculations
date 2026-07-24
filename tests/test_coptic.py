"""Coptic calendar unit and golden tests."""

import pytest

from calculations.coptic import Coptic, coptic_leap_year
from tests.goldens import coptic as C
from tests.helpers import assert_invalid, roundtrip_date


@pytest.mark.golden
@pytest.mark.parametrize("year", C.LEAP_YEARS)
def test_leap_years(year):
    assert coptic_leap_year(year) is True


@pytest.mark.golden
@pytest.mark.parametrize("year", C.NON_LEAP_YEARS)
def test_non_leap_years(year):
    assert coptic_leap_year(year) is False


@pytest.mark.golden
@pytest.mark.parametrize("y,m,d", C.LEAP_YEAR_DATES)
def test_leap_year_dates(y, m, d):
    c = Coptic().from_date(y, m, d)
    assert c.epoch == 103605
    assert (c.year, c.month, c.day) == (y, m, d)
    assert c.is_leapyear is True


@pytest.mark.golden
@pytest.mark.parametrize("parts", C.INVALID_DATES)
def test_invalid_dates(parts):
    assert_invalid(lambda: Coptic().from_date(*parts))


@pytest.mark.golden
@pytest.mark.parametrize("fixed,y,m,d", C.FROM_FIXED)
def test_from_fixed(fixed, y, m, d):
    c = Coptic().from_fixed(fixed)
    assert (c.year, c.month, c.day) == (y, m, d)


@pytest.mark.golden
@pytest.mark.parametrize("y,m,d", C.VALID_DATES)
def test_roundtrip_goldens(y, m, d):
    roundtrip_date("coptic", (y, m, d))


@pytest.mark.golden
def test_epagomene_leap_day():
    c = Coptic().from_date(2003, 13, 6)
    assert c.is_leapyear
    roundtrip_date("coptic", (2003, 13, 6))
