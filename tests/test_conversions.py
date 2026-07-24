"""Cross-calendar conversion tests."""

import pytest

from calculations.coptic import Coptic
from calculations.ethiopian import Ethiopic
from calculations.gregorian import Gregorian
from calculations.hebrew import Hebrew
from calculations.iso import ISO
from calculations.julian import Julian
from calculations.julian_day import JulianDay
from tests.goldens import cross_calendar as X
from tests.goldens import epochs as EP
from tests.helpers import CALENDARS, same_moment


@pytest.mark.golden
@pytest.mark.parametrize("name,rd,gmd", EP.EPOCH_GREGORIAN)
def test_epoch_gregorian(name, rd, gmd):
    g = Gregorian().from_fixed(rd)
    assert (g.year, g.month, g.day) == gmd, name


@pytest.mark.golden
@pytest.mark.parametrize("jy,jm,jd,gy,gm,gd,fixed", X.JULIAN_GREGORIAN)
def test_julian_gregorian_bridge(jy, jm, jd, gy, gm, gd, fixed):
    j = Julian().from_date(jy, jm, jd)
    g = Gregorian().from_date(gy, gm, gd)
    assert j.fixed == fixed
    assert g.fixed == fixed
    same_moment(j, g, Julian().from_fixed(fixed), Gregorian().from_fixed(fixed))


@pytest.mark.golden
@pytest.mark.parametrize("name,cal,parts,rd", X.NOTABLE)
def test_notable_dates(name, cal, parts, rd):
    date = CALENDARS[cal]["from_date"](parts)
    assert date.fixed == rd, name


@pytest.mark.golden
@pytest.mark.parametrize("fixed", X.SAMPLE_FIXED)
@pytest.mark.parametrize("calendar", ["gregorian", "julian", "hebrew", "coptic", "ethiopic", "iso"])
def test_fixed_projects_through_all_calendars(fixed, calendar):
    """Every calendar can represent an RD and recovers the same fixed."""
    spec = CALENDARS[calendar]
    date = spec["from_fixed"](fixed)
    parts = spec["extract"](date)
    again = spec["from_date"](parts)
    assert again.fixed == date.fixed
    # Integer RDs should round-trip through from_fixed of the reconstructed date
    assert int(date.fixed) == int(fixed) or date.fixed == fixed


@pytest.mark.golden
def test_unix_epoch_views():
    fixed = 719163
    g = Gregorian().from_fixed(fixed)
    j = Julian().from_fixed(fixed)
    h = Hebrew().from_fixed(fixed)
    c = Coptic().from_fixed(fixed)
    e = Ethiopic().from_fixed(fixed)
    iso = ISO().from_fixed(fixed)
    jd = JulianDay().from_fixed(fixed)
    assert (g.year, g.month, g.day) == (1970, 1, 1)
    assert (j.year, j.month, j.day) == (1969, 12, 19)
    same_moment(g, j, h, c, e, iso)
    assert jd.fixed == fixed


@pytest.mark.golden
def test_all_calendars_agree_on_y2k_fixed():
    g = Gregorian().from_date(2000, 1, 1)
    dates = [
        Julian().from_fixed(g.fixed),
        Hebrew().from_fixed(g.fixed),
        Coptic().from_fixed(g.fixed),
        Ethiopic().from_fixed(g.fixed),
        ISO().from_fixed(g.fixed),
    ]
    same_moment(g, *dates)
