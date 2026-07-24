"""Regression tests for known implementation bugs."""

import pytest

from calculations.base import Date
from calculations.constants import Epoch
from calculations.coptic import Coptic
from calculations.ethiopian import Ethiopic
from calculations.gregorian import Gregorian
from calculations.hebrew import Hebrew, last_day_of_hebrew_month
from calculations.julian import Julian


class TestMonthLengthReset:
    def test_gregorian_reuse_rejects_non_leap_feb29(self):
        g = Gregorian()
        g.from_date(2000, 2, 1)  # leap: February becomes 29
        with pytest.raises(Exception):
            g.from_date(2001, 2, 29)

    def test_coptic_reuse_rejects_non_leap_epagomene_6(self):
        c = Coptic()
        c.from_date(2003, 13, 6)  # leap
        with pytest.raises(Exception):
            c.from_date(2004, 13, 6)

    def test_ethiopic_reuse_rejects_non_leap_epagomene_6(self):
        e = Ethiopic()
        e.from_date(2003, 13, 6)
        with pytest.raises(Exception):
            e.from_date(2004, 13, 6)

    def test_julian_reuse_rejects_non_leap_feb29(self):
        j = Julian()
        j.from_date(2000, 2, 1)
        with pytest.raises(Exception):
            j.from_date(2001, 2, 29)


class TestMonthDurationAfterFromFixed:
    def test_gregorian_feb_leap_from_fixed(self):
        g = Gregorian().from_fixed(Gregorian().from_date(2000, 2, 1).fixed)
        assert g.month == 2
        assert g.month_duration == 29

    def test_gregorian_feb_non_leap_from_fixed(self):
        g = Gregorian().from_fixed(Gregorian().from_date(1900, 2, 1).fixed)
        assert g.month_duration == 28

    def test_coptic_epagomene_leap_from_fixed(self):
        c = Coptic().from_fixed(Coptic().from_date(2003, 13, 6).fixed)
        assert c.month == 13
        assert c.month_duration == 6

    def test_ethiopic_epagomene_leap_from_fixed(self):
        e = Ethiopic().from_fixed(Ethiopic().from_date(2003, 13, 6).fixed)
        assert e.month == 13
        assert e.month_duration == 6


class TestHebrewMonthDurationAndNames:
    def test_month_duration_matches_last_day(self):
        for y, m in [(5784, 8), (5784, 9), (5787, 8), (5787, 9), (5784, 12), (5784, 13), (5783, 12)]:
            h = Hebrew().from_date(y, m, 1)
            assert h.month_duration == last_day_of_hebrew_month(y, m)

    def test_month_name_does_not_mutate_class(self):
        leap = Hebrew().from_date(5784, 12, 1)
        assert leap.month_name == "Adar I"
        common = Hebrew().from_date(5783, 12, 1)
        assert common.month_name == "Adar"
        assert Hebrew.month_names[11] == "Adar"

    def test_adar_ii_name(self):
        h = Hebrew().from_date(5784, 13, 1)
        assert h.month_name == "Adar II"


class TestFromFixedFloors:
    @pytest.mark.parametrize(
        "cls",
        [Gregorian, Julian, Hebrew, Coptic, Ethiopic],
    )
    def test_fractional_rd_yields_int_day(self, cls):
        d = cls().from_fixed(719163.7)
        assert d.fixed == 719163
        assert isinstance(d.day, int)
        assert d.day == int(d.day)


class TestEqualityWithNonDate:
    def test_eq_ne_with_int(self):
        g = Gregorian().from_date(2000, 1, 1)
        assert (g == 5) is False
        assert (g != 5) is True
        assert not (g == Gregorian().from_date(1900, 1, 1))
        assert g != Gregorian().from_date(1900, 1, 1)


class TestEpochSpelling:
    def test_egyptian_and_alias(self):
        assert Epoch.Egyptian == -272787
        assert Epoch.Egyption == Epoch.Egyptian
