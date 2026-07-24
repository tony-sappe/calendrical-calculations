"""Cross-cutting calendar invariants (Hypothesis + goldens)."""

import pytest
from hypothesis import given, settings, assume
from hypothesis import strategies as st

from calculations.base import gregorian_leap_year, iso_long_year
from calculations.gregorian import Gregorian
from calculations.hebrew import days_in_hebrew_year, hebrew_leap_year
from calculations.iso import ISO
from tests.goldens.hebrew import YEAR_LENGTHS
from tests.helpers import CALENDARS, same_moment
from tests import strategies as S


@pytest.mark.property
@settings(max_examples=60, deadline=None)
@given(a=S.gregorian_dates(), b=S.gregorian_dates())
def test_gregorian_order_matches_fixed(a, b):
    ga = Gregorian().from_date(*a)
    gb = Gregorian().from_date(*b)
    if a == b:
        assert ga.fixed == gb.fixed
        assert ga == gb
    elif ga.fixed < gb.fixed:
        assert ga < gb
    else:
        assert ga >= gb


@pytest.mark.property
@settings(max_examples=40, deadline=None)
@given(y=st.integers(1, 3000), m=st.integers(1, 12), d=st.integers(1, 31))
def test_gregorian_feb29_only_in_leap(y, m, d):
    if m == 2 and d == 29:
        if gregorian_leap_year(y):
            g = Gregorian().from_date(y, m, d)
            assert g.is_leapyear
        else:
            with pytest.raises(Exception):
                Gregorian().from_date(y, m, d)


@pytest.mark.property
@settings(max_examples=40, deadline=None)
@given(year=st.integers(1, 3000))
def test_hebrew_year_length_set(year):
    assume(year != 0)
    assert days_in_hebrew_year(year) in YEAR_LENGTHS
    if hebrew_leap_year(year):
        assert days_in_hebrew_year(year) >= 383
    else:
        assert days_in_hebrew_year(year) <= 355


@pytest.mark.property
@settings(max_examples=40, deadline=None)
@given(parts=S.iso_dates())
def test_iso_week_bounds(parts):
    y, w, d = parts
    assert 1 <= d <= 7
    max_week = 53 if iso_long_year(y) else 52
    assert 1 <= w <= max_week
    iso = ISO().from_date(y, w, d)
    assert iso.week == w and iso.day == d


@pytest.mark.property
@settings(max_examples=30, deadline=None)
@given(parts=S.gregorian_dates(min_year=1, max_year=2500))
def test_cross_calendar_rd_stability(parts):
    g = Gregorian().from_date(*parts)
    for name in ("julian", "hebrew", "coptic", "ethiopic", "iso"):
        other = CALENDARS[name]["from_fixed"](g.fixed)
        assert other.fixed == g.fixed
    same_moment(g, *[CALENDARS[n]["from_fixed"](g.fixed) for n in ("julian", "iso")])
