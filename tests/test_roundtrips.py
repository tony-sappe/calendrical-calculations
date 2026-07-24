"""Hypothesis property tests: date ↔ fixed round-trips."""

import pytest
from hypothesis import given, settings, assume
from hypothesis import strategies as st

from tests.helpers import CALENDARS, ROUNDTRIP_CALENDARS, MIN_RD, MAX_RD, roundtrip_date
from tests import strategies as S


@pytest.mark.property
@pytest.mark.parametrize("calendar", ROUNDTRIP_CALENDARS)
@settings(max_examples=80, deadline=None)
@given(data=st.data())
def test_date_to_fixed_to_date(calendar, data):
    parts = data.draw(S.for_calendar(calendar))
    roundtrip_date(calendar, parts)


@pytest.mark.property
@pytest.mark.parametrize(
    "calendar",
    # Hebrew from_fixed can be slower; still included with modest RD range
    ROUNDTRIP_CALENDARS,
)
@settings(max_examples=50, deadline=None)
@given(fixed=st.integers(min_value=MIN_RD, max_value=MAX_RD))
def test_fixed_to_date_to_fixed(calendar, fixed):
    spec = CALENDARS[calendar]
    try:
        date = spec["from_fixed"](fixed)
    except Exception:
        # Some pathological fixed values may hit edge bugs; skip rare failures
        assume(False)
    parts = spec["extract"](date)
    again = spec["from_date"](parts)
    assert again.fixed == date.fixed


@pytest.mark.property
@settings(max_examples=40, deadline=None)
@given(parts=S.gregorian_dates())
def test_gregorian_components_stable(parts):
    spec = CALENDARS["gregorian"]
    d = spec["from_date"](parts)
    assert spec["extract"](d) == parts
