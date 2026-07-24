"""Hebrew calendar unit and golden tests."""

import pytest

from calculations.hebrew import (
    days_in_hebrew_year,
    hebrew_cal_elapsed_days,
    hebrew_leap_year,
    last_day_of_hebrew_month,
    last_month_in_hebrew_year,
    Hebrew,
)
from calculations.gregorian import Gregorian
from tests.goldens import hebrew as H
from tests.helpers import assert_invalid, roundtrip_date, same_moment


@pytest.mark.golden
@pytest.mark.parametrize("year", H.LEAP_YEARS)
def test_leap_years(year):
    assert hebrew_leap_year(year) is True
    assert last_month_in_hebrew_year(year) == 13


@pytest.mark.golden
@pytest.mark.parametrize("year", H.NON_LEAP_YEARS)
def test_non_leap_years(year):
    assert hebrew_leap_year(year) is False
    assert last_month_in_hebrew_year(year) == 12


@pytest.mark.golden
@pytest.mark.parametrize("year,expected", H.ELAPSED_DAYS)
def test_elapsed_days(year, expected):
    assert hebrew_cal_elapsed_days(year) == expected


@pytest.mark.golden
@pytest.mark.parametrize("y,m,d", H.VALID_DATES)
def test_valid_dates(y, m, d):
    h = Hebrew().from_date(y, m, d)
    assert (h.year, h.month, h.day) == (y, m, d)


@pytest.mark.golden
@pytest.mark.parametrize("parts", H.INVALID_DATES)
def test_invalid_dates(parts):
    assert_invalid(lambda: Hebrew().from_date(*parts))


@pytest.mark.golden
@pytest.mark.parametrize("y,m,d", H.VALID_DATES)
def test_roundtrip_goldens(y, m, d):
    roundtrip_date("hebrew", (y, m, d))


@pytest.mark.golden
@pytest.mark.parametrize("hy,hm,hd,gy,gm,gd", H.HEBREW_GREGORIAN)
def test_hebrew_gregorian_conversion(hy, hm, hd, gy, gm, gd):
    h = Hebrew().from_date(hy, hm, hd)
    g = Gregorian().from_date(gy, gm, gd)
    same_moment(h, g)
    h2 = Hebrew().from_fixed(g.fixed)
    assert (h2.year, h2.month, h2.day) == (hy, hm, hd)


@pytest.mark.golden
@pytest.mark.parametrize("year", range(5780, 5790))
def test_year_length_is_legal(year):
    assert days_in_hebrew_year(year) in H.YEAR_LENGTHS


@pytest.mark.golden
def test_marheshvan_kislev_lengths_sample():
    # 5784 is short (383 days): short Kislev, short Marḥeshvan
    assert days_in_hebrew_year(5784) == 383
    assert last_day_of_hebrew_month(5784, 8) == 29  # Marḥeshvan
    assert last_day_of_hebrew_month(5784, 9) == 29  # Kislev
    # 5787 is complete leap (385): long Marḥeshvan, long Kislev
    assert days_in_hebrew_year(5787) == 385
    assert last_day_of_hebrew_month(5787, 8) == 30
    assert last_day_of_hebrew_month(5787, 9) == 30


@pytest.mark.golden
def test_arithmetic():
    assert Hebrew().from_fixed(30) - Hebrew().from_fixed(10) == 20
    assert Hebrew().from_fixed(30) + 10 == Hebrew().from_fixed(40)
    assert Hebrew().from_fixed(30) - 10 == Hebrew().from_fixed(20)
