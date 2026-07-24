"""Tests for shared Date base behavior and k-day helpers."""

import pytest

from calculations.base import (
    Date,
    day_of_week_from_fixed,
    first_kday,
    kday_after,
    kday_before,
    kday_nearest,
    kday_on_or_after,
    kday_on_or_before,
    last_kday,
    nth_kday,
)
from calculations.constants import MONDAY, THURSDAY
from calculations.gregorian import Gregorian
from calculations.julian import Julian


class TestEquality:
    def test_equal_same_fixed(self):
        a = Gregorian().from_date(2000, 1, 1)
        b = Gregorian().from_fixed(a.fixed)
        assert a == b

    def test_unequal_different_fixed(self):
        a = Gregorian().from_date(2000, 1, 1)
        b = Gregorian().from_date(1900, 6, 15)
        assert a != b
        assert not (a == b)

    def test_cross_calendar_equal_when_same_moment(self):
        g = Gregorian().from_date(1970, 1, 1)
        j = Julian().from_fixed(g.fixed)
        assert g == j
        assert g.fixed == j.fixed

    def test_cross_calendar_unequal_when_different_moment(self):
        g = Gregorian().from_date(2000, 1, 1)
        j = Julian().from_date(2000, 1, 1)
        # Gregorian and Julian 2000-01-01 are different moments
        assert g.fixed != j.fixed
        assert g != j


class TestOrderingAndIndex:
    def test_comparisons(self):
        a = Gregorian().from_date(1980, 3, 7)
        b = Gregorian().from_date(1980, 3, 8)
        c = Gregorian().from_date(1990, 3, 7)
        assert a < b <= b < c
        assert c > b >= a
        assert a <= a

    def test_index_access(self):
        g = Gregorian().from_date(1982, 6, 7)
        assert g[0] == 1982
        assert g[1] == 6
        assert g[2] == 7
        assert g[-1] == 7
        assert g[-2] == 6
        assert g[-3] == 1982

    def test_index_out_of_range(self):
        g = Gregorian().from_date(1981, 3, 7)
        with pytest.raises(IndexError):
            _ = g[3]
        with pytest.raises(IndexError):
            _ = g[-4]


class TestArithmetic:
    def test_add_sub_day_counts(self):
        assert Gregorian().from_fixed(30) + 10 == Gregorian().from_fixed(40)
        assert Gregorian().from_fixed(30) - 10 == Gregorian().from_fixed(20)
        assert 10 + Gregorian().from_fixed(30) == Gregorian().from_fixed(40)

    def test_date_minus_date_is_day_count(self):
        assert Gregorian().from_fixed(30) - Gregorian().from_fixed(10) == 20
        assert (
            Gregorian().from_fixed(103605) - Gregorian().from_date(284, 8, 29) == 0
        )

    def test_cannot_add_two_dates(self):
        a = Gregorian().from_fixed(30)
        b = Gregorian().from_fixed(10)
        with pytest.raises(TypeError, match="Cannot add two Date"):
            _ = a + b


class TestKDayHelpers:
    def test_thanksgiving_2024(self):
        # 4th Thursday of November 2024
        rd = nth_kday(4, THURSDAY, 2024, 11, 1)
        g = Gregorian().from_fixed(rd)
        assert (g.year, g.month, g.day) == (2024, 11, 28)
        assert day_of_week_from_fixed(rd) == THURSDAY

    def test_first_monday_january_2024(self):
        rd = first_kday(MONDAY, 2024, 1, 1)
        g = Gregorian().from_fixed(rd)
        assert g.month == 1 and g.year == 2024
        assert day_of_week_from_fixed(rd) == MONDAY
        assert g.day <= 7

    def test_kday_family_smoke(self):
        fixed = Gregorian().from_date(2024, 6, 15).fixed  # Saturday
        assert kday_on_or_before(MONDAY, fixed) <= fixed
        assert kday_on_or_after(MONDAY, fixed) >= fixed
        assert kday_before(MONDAY, fixed) < fixed
        assert kday_after(MONDAY, fixed) > fixed
        nearest = kday_nearest(MONDAY, fixed)
        assert abs(nearest - fixed) <= 3

    def test_last_kday(self):
        rd = last_kday(MONDAY, 2024, 1, 31)
        g = Gregorian().from_fixed(rd)
        assert g.year == 2024 and g.month == 1
        assert day_of_week_from_fixed(rd) == MONDAY
