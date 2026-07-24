"""pytest configuration hooks and shared fixtures."""

from __future__ import annotations

import pytest

from tests.helpers import CALENDARS, ROUNDTRIP_CALENDARS


@pytest.fixture(params=ROUNDTRIP_CALENDARS)
def calendar_name(request) -> str:
    return request.param


@pytest.fixture
def calendar_spec(calendar_name: str) -> dict:
    return CALENDARS[calendar_name]
