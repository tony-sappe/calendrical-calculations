"""Tests for Duration and calendar date shifting."""

import pytest

from calculations.base import Duration
from calculations.coptic import Coptic
from calculations.gregorian import Gregorian
from calculations.hebrew import Hebrew
from calculations.iso import ISO


class TestDurationCoerce:
    def test_int_is_days(self):
        assert Duration.coerce(5) == Duration(days=5)
        assert Duration.coerce(-3) == Duration(days=-3)

    def test_duration_passthrough(self):
        d = Duration(years=1, months=2, days=3)
        assert Duration.coerce(d) is d

    def test_bool_rejected(self):
        with pytest.raises(TypeError):
            Duration.coerce(True)


class TestDayShifts:
    def test_gregorian_plus_days(self):
        g = Gregorian().from_date(2000, 1, 1)
        assert g + 31 == Gregorian().from_date(2000, 2, 1)
        assert g.shift(days=31) == Gregorian().from_date(2000, 2, 1)

    def test_duration_days(self):
        g = Gregorian().from_date(2000, 1, 1)
        assert g + Duration(days=10) == Gregorian().from_date(2000, 1, 11)
        assert g - Duration(days=1) == Gregorian().from_date(1999, 12, 31)


class TestMonthYearShifts:
    def test_gregorian_plus_months(self):
        g = Gregorian().from_date(2000, 1, 15)
        assert g + Duration(months=1) == Gregorian().from_date(2000, 2, 15)
        assert g + Duration(months=12) == Gregorian().from_date(2001, 1, 15)

    def test_gregorian_plus_years(self):
        g = Gregorian().from_date(2000, 2, 29)
        # 2001 is not leap → clamp to Feb 28
        assert g + Duration(years=1) == Gregorian().from_date(2001, 2, 28)

    def test_gregorian_month_end_clamp(self):
        g = Gregorian().from_date(2000, 1, 31)
        assert g + Duration(months=1) == Gregorian().from_date(2000, 2, 29)

    def test_shift_kwargs(self):
        g = Gregorian().from_date(2000, 1, 1)
        assert g.shift(years=1, months=1, days=1) == Gregorian().from_date(2001, 2, 2)

    def test_coptic_months(self):
        c = Coptic().from_date(1720, 12, 30)
        # 12→13 stays in year; day clamps to Epagomenē length (5 in non-leap)
        c2 = c + Duration(months=1)
        assert (c2.year, c2.month, c2.day) == (1720, 13, 5)

    def test_hebrew_months_across_year(self):
        # Nisan (1) is after Tishri in the civil year numbering used by the calendar
        h = Hebrew().from_date(5784, 7, 1)  # Tishri
        h2 = h + Duration(months=1)
        assert h2.month == 8  # Marḥeshvan


class TestISODuration:
    def test_iso_days_and_years(self):
        iso = ISO().from_date(2004, 53, 1)  # long year
        assert iso + 7 == ISO().from_fixed(iso.fixed + 7)
        # 2005 is not long → week 53 clamps to 52
        shifted = iso + Duration(years=1)
        assert shifted.year == 2005
        assert shifted.week == 52

    def test_iso_months_rejected(self):
        iso = ISO().from_date(2000, 1, 1)
        with pytest.raises(TypeError, match="month"):
            _ = iso + Duration(months=1)


class TestDateDifference:
    def test_minus_returns_int(self):
        a = Gregorian().from_date(2000, 1, 10)
        b = Gregorian().from_date(2000, 1, 1)
        assert a - b == 9
        assert b - a == -9
