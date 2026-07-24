"""Julian Day and Modified Julian Day tests."""

import pytest

from calculations.gregorian import Gregorian
from calculations.julian_day import JulianDay
from tests.goldens import julian_day as JD


@pytest.mark.golden
@pytest.mark.parametrize("gy,gm,gd,jd,mjd", JD.GREGORIAN_JD_MJD)
def test_gregorian_jd_mjd(gy, gm, gd, jd, mjd):
    g = Gregorian().from_date(gy, gm, gd)
    from_jd = JulianDay().from_jd(jd)
    from_mjd = JulianDay().from_mjd(mjd)
    assert from_jd.fixed == from_mjd.fixed
    assert g.fixed == from_jd.fixed
    assert from_jd.mjd == mjd
    assert from_jd.jd == jd


@pytest.mark.golden
def test_jd_zero_fixed():
    j = JulianDay().from_jd(0)
    assert j.fixed == JD.JD_ZERO_FIXED
    assert j.mjd == -2400000.5


@pytest.mark.golden
def test_mjd_zero():
    j = JulianDay().from_mjd(0)
    assert j.fixed == JD.MJD_ZERO_FIXED
    g = Gregorian().from_fixed(j.fixed)
    assert (g.year, g.month, g.day) == (1858, 11, 17)


@pytest.mark.golden
def test_from_fixed_consistency():
    g = Gregorian().from_date(1970, 1, 1)
    j = JulianDay().from_fixed(g.fixed)
    assert JulianDay().from_jd(j.jd).fixed == g.fixed
    assert JulianDay().from_mjd(j.mjd).fixed == g.fixed


@pytest.mark.property
def test_jd_mjd_bridge_samples():
    for jd in (0, 2400000.5, 2440587.5, 2460117.5):
        j = JulianDay().from_jd(jd)
        assert j.mjd == jd - 2400000.5
        assert JulianDay().from_mjd(j.mjd).jd == jd
