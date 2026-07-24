"""Hypothesis strategies that generate *valid* dates per calendar."""

from __future__ import annotations

from calendar import monthrange

from hypothesis import strategies as st

from calculations.base import gregorian_leap_year, iso_long_year
from calculations.hebrew import (
    hebrew_leap_year,
    last_day_of_hebrew_month,
    last_month_in_hebrew_year,
)
from calculations.julian import julian_leap_year
from tests.helpers import MAX_RD, MAX_YEAR, MIN_RD, MIN_YEAR


def fixed_dates(min_rd: int = MIN_RD, max_rd: int = MAX_RD) -> st.SearchStrategy[int]:
    return st.integers(min_value=min_rd, max_value=max_rd)


def _month_days_gregorian(year: int, month: int) -> int:
    if month == 2:
        return 29 if gregorian_leap_year(year) else 28
    return monthrange(year if year > 0 else 2000, month)[1] if year > 0 else (
        [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month - 1]
        + (1 if month == 2 and gregorian_leap_year(year) else 0)
    )


def _month_days_julian(year: int, month: int) -> int:
    lengths = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2 and julian_leap_year(year):
        return 29
    return lengths[month - 1]


@st.composite
def gregorian_dates(
    draw, min_year: int = MIN_YEAR, max_year: int = MAX_YEAR
) -> tuple[int, int, int]:
    year = draw(st.integers(min_year, max_year))
    month = draw(st.integers(1, 12))
    day = draw(st.integers(1, _month_days_gregorian(year, month)))
    return year, month, day


@st.composite
def julian_dates(
    draw, min_year: int = MIN_YEAR, max_year: int = MAX_YEAR
) -> tuple[int, int, int]:
    year = draw(st.integers(min_year, max_year).filter(lambda y: y != 0))
    month = draw(st.integers(1, 12))
    day = draw(st.integers(1, _month_days_julian(year, month)))
    return year, month, day


@st.composite
def hebrew_dates(
    draw, min_year: int = 1, max_year: int = MAX_YEAR
) -> tuple[int, int, int]:
    year = draw(st.integers(min_year, max_year).filter(lambda y: y != 0))
    last_month = last_month_in_hebrew_year(year)
    month = draw(st.integers(1, last_month))
    day = draw(st.integers(1, last_day_of_hebrew_month(year, month)))
    return year, month, day


def _coptic_ethiopic_days(year: int, month: int) -> int:
    if month < 13:
        return 30
    # Epagomenē: 5, or 6 in leap years (year % 4 == 3)
    return 6 if year % 4 == 3 else 5


@st.composite
def coptic_dates(
    draw, min_year: int = MIN_YEAR, max_year: int = MAX_YEAR
) -> tuple[int, int, int]:
    year = draw(st.integers(min_year, max_year))
    month = draw(st.integers(1, 13))
    day = draw(st.integers(1, _coptic_ethiopic_days(year, month)))
    return year, month, day


@st.composite
def ethiopic_dates(
    draw, min_year: int = MIN_YEAR, max_year: int = MAX_YEAR
) -> tuple[int, int, int]:
    year = draw(st.integers(min_year, max_year))
    month = draw(st.integers(1, 13))
    day = draw(st.integers(1, _coptic_ethiopic_days(year, month)))
    return year, month, day


@st.composite
def iso_dates(
    draw, min_year: int = 1, max_year: int = MAX_YEAR
) -> tuple[int, int, int]:
    year = draw(st.integers(min_year, max_year))
    max_week = 53 if iso_long_year(year) else 52
    week = draw(st.integers(1, max_week))
    day = draw(st.integers(1, 7))
    return year, week, day


STRATEGIES = {
    "gregorian": gregorian_dates,
    "julian": julian_dates,
    "hebrew": hebrew_dates,
    "coptic": coptic_dates,
    "ethiopic": ethiopic_dates,
    "iso": iso_dates,
}


def for_calendar(name: str):
    return STRATEGIES[name]()
