"""Shared helpers and calendar registry for the test suite.

To add a new calendar:
  1. Implement it under ``src/calculations/``.
  2. Register it in ``CALENDARS`` below.
  3. Add a valid-date strategy in ``strategies.py``.
  4. Add golden vectors under ``tests/goldens/``.
  5. Add ``tests/test_<name>.py`` (mirror an existing calendar test module).
  6. Registry-driven round-trips and conversion tests pick it up automatically.
"""

from __future__ import annotations

from typing import Any, Callable, Sequence, Tuple

import pytest

from calculations.base import Date, DateFormatException
from calculations.coptic import Coptic
from calculations.ethiopian import Ethiopic
from calculations.gregorian import Gregorian
from calculations.hebrew import Hebrew
from calculations.iso import ISO
from calculations.julian import Julian
from calculations.julian_day import JulianDay

# Strategy / golden search bounds (expand here if needed)
MIN_YEAR = -500
MAX_YEAR = 3000
MIN_RD = -500_000
MAX_RD = 1_500_000

YMD = Tuple[int, int, int]
YWD = Tuple[int, int, int]  # ISO year, week, day


def _ymd_extract(d: Date) -> YMD:
    return (d.year, d.month, d.day)


def _ywd_extract(d: ISO) -> YWD:
    return (d.year, d.week, d.day)


def _from_ymd(cls: type, parts: Sequence[int]) -> Date:
    return cls().from_date(parts[0], parts[1], parts[2])


def _from_fixed(cls: type, fixed: float) -> Date:
    return cls().from_fixed(fixed)


CALENDARS: dict[str, dict[str, Any]] = {
    "gregorian": {
        "cls": Gregorian,
        "kind": "ymd",
        "from_date": lambda parts: _from_ymd(Gregorian, parts),
        "from_fixed": lambda fixed: _from_fixed(Gregorian, fixed),
        "extract": _ymd_extract,
    },
    "julian": {
        "cls": Julian,
        "kind": "ymd",
        "from_date": lambda parts: _from_ymd(Julian, parts),
        "from_fixed": lambda fixed: _from_fixed(Julian, fixed),
        "extract": _ymd_extract,
    },
    "hebrew": {
        "cls": Hebrew,
        "kind": "ymd",
        "from_date": lambda parts: _from_ymd(Hebrew, parts),
        "from_fixed": lambda fixed: _from_fixed(Hebrew, fixed),
        "extract": _ymd_extract,
    },
    "coptic": {
        "cls": Coptic,
        "kind": "ymd",
        "from_date": lambda parts: _from_ymd(Coptic, parts),
        "from_fixed": lambda fixed: _from_fixed(Coptic, fixed),
        "extract": _ymd_extract,
    },
    "ethiopic": {
        "cls": Ethiopic,
        "kind": "ymd",
        "from_date": lambda parts: _from_ymd(Ethiopic, parts),
        "from_fixed": lambda fixed: _from_fixed(Ethiopic, fixed),
        "extract": _ymd_extract,
    },
    "iso": {
        "cls": ISO,
        "kind": "ywd",
        "from_date": lambda parts: _from_ymd(ISO, parts),
        "from_fixed": lambda fixed: _from_fixed(ISO, fixed),
        "extract": _ywd_extract,
    },
}

# Calendars that participate in generic ymd/ywd round-trips
ROUNDTRIP_CALENDARS = tuple(CALENDARS.keys())


def roundtrip_date(calendar: str, parts: Sequence[int]) -> None:
    """Assert date → fixed → date recovers the same components."""
    spec = CALENDARS[calendar]
    original = spec["from_date"](parts)
    recovered = spec["from_fixed"](original.fixed)
    assert spec["extract"](recovered) == tuple(parts)


def roundtrip_fixed(calendar: str, fixed: int) -> None:
    """Assert fixed → date → fixed recovers the same integer RD."""
    spec = CALENDARS[calendar]
    date = spec["from_fixed"](fixed)
    assert int(date.fixed) == int(fixed) or date.fixed == fixed
    # Reconstruct from components and compare fixed
    parts = spec["extract"](date)
    again = spec["from_date"](parts)
    assert again.fixed == date.fixed


def same_moment(*dates: Any) -> None:
    """All arguments represent the same Rata Die moment (compare .fixed)."""
    assert dates, "same_moment requires at least one date"
    anchor = dates[0].fixed
    for d in dates[1:]:
        assert d.fixed == anchor, f"{d} fixed {d.fixed} != {anchor}"


def assert_invalid(fn: Callable[[], Any]) -> None:
    with pytest.raises((DateFormatException, ValueError, TypeError)):
        fn()
