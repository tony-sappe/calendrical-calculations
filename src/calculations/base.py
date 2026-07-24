from abc import ABC
from dataclasses import dataclass
from math import floor
from typing import Union

from .constants import SUNDAY, Epoch, JANUARY, DECEMBER, THURSDAY


class DateFormatException(Exception):
    pass


@dataclass(frozen=True)
class Duration:
    """Calendar offset for date arithmetic.

    A plain ``int`` used with ``Date`` is treated as a number of **days**.
    Use ``Duration`` when shifting by months and/or years as well.

    Examples:
        date + 10
        date + Duration(days=10)
        date + Duration(years=1, months=2, days=3)
        date - Duration(months=1)
    """

    days: int = 0
    months: int = 0
    years: int = 0

    def __post_init__(self) -> None:
        object.__setattr__(self, "days", int(self.days))
        object.__setattr__(self, "months", int(self.months))
        object.__setattr__(self, "years", int(self.years))

    def negated(self) -> "Duration":
        return Duration(days=-self.days, months=-self.months, years=-self.years)

    @staticmethod
    def coerce(value: Union["Duration", int, float]) -> "Duration":
        if isinstance(value, Duration):
            return value
        # bool is a subclass of int; reject it as a duration
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(
                f"Duration must be an int (days) or Duration, not {type(value).__name__}"
            )
        return Duration(days=int(value))


class Date(ABC):
    _year: int
    _month: int
    _day: int
    rata_die: int

    def __init__(self, year: int, month: int, day: int):
        raise NotImplementedError()

    def __getitem__(self, key: int) -> int:
        if key not in range(-3, 3):
            raise IndexError("Date only has three items: year, month, & day")
        return [self.year, self.month, self.day][key]

    def __lt__(self, other: "Date") -> bool:
        return self.fixed < other.fixed

    def __le__(self, other: "Date") -> bool:
        return self.fixed <= other.fixed

    def __eq__(self, other: "Date") -> bool:
        if not isinstance(other, Date):
            return NotImplemented
        return self.fixed == other.fixed

    def __ne__(self, other: "Date") -> bool:
        if not isinstance(other, Date):
            return NotImplemented
        return self.fixed != other.fixed

    def __gt__(self, other: "Date") -> bool:
        return self.fixed > other.fixed

    def __ge__(self, other: "Date") -> bool:
        return self.fixed >= other.fixed

    def __int__(self):
        return self.rata_die

    def __add__(self, other: Union["Duration", int, float]) -> "Date":
        if isinstance(other, Date):
            raise TypeError(
                "Cannot add two Date instances; add an int day count or a Duration"
            )
        if not isinstance(other, Duration) and (
            isinstance(other, bool) or not isinstance(other, (int, float))
        ):
            return NotImplemented
        return self.shift(Duration.coerce(other))

    def __radd__(self, other: Union["Duration", int, float]) -> "Date":
        return self.__add__(other)

    def __sub__(self, other: Union["Date", "Duration", int, float]):
        if isinstance(other, Date):
            return int(self.fixed) - int(other.fixed)
        if not isinstance(other, Duration) and (
            isinstance(other, bool) or not isinstance(other, (int, float))
        ):
            return NotImplemented
        return self.shift(Duration.coerce(other).negated())

    def __rsub__(self, other: Union["Date", "Duration", int, float]):
        # ``date - date`` is handled by __sub__; bare int - date is not supported
        if isinstance(other, Date):
            return int(other.fixed) - int(self.fixed)
        return NotImplemented

    def shift(
        self,
        duration: Union[Duration, int, float, None] = None,
        *,
        days: int = 0,
        months: int = 0,
        years: int = 0,
    ) -> "Date":
        """Return a new date offset by the given duration.

        ``duration`` may be a ``Duration`` or an int (days). Keyword
        ``days`` / ``months`` / ``years`` are an alternative to building a
        ``Duration`` explicitly. If both are given, they are added.
        """
        if duration is None:
            dur = Duration(days=days, months=months, years=years)
        else:
            dur = Duration.coerce(duration)
            if days or months or years:
                dur = Duration(
                    days=dur.days + days,
                    months=dur.months + months,
                    years=dur.years + years,
                )
        return _apply_duration(self, dur)

    def is_leapyear(self) -> bool:
        raise NotImplementedError()

    @property
    def year(self) -> int:
        return self._year

    @year.setter
    def year(self, y: int):
        self._year = y

    @property
    def month(self) -> int:
        return self._month + 1

    @month.setter
    def month(self, m: int) -> None:
        self._month = m - 1

    @property
    def day(self) -> int:
        return self._day

    @day.setter
    def day(self, d: int):
        self._day = d

    @property
    def fixed(self):
        raise NotImplementedError()


def _months_per_year_for(date: "Date", year: int) -> int:
    """How many months the calendar uses in ``year`` (12, 13, or Hebrew 12/13)."""
    name = type(date).__name__
    if name in ("Coptic", "Ethiopic"):
        return 13
    if name == "Hebrew":
        # Local import avoids circular dependency at module load
        from .hebrew import last_month_in_hebrew_year

        return last_month_in_hebrew_year(year)
    # Gregorian, Julian, and other 12-month civil-style calendars
    return 12


def _from_ymd_clamped(date: "Date", year: int, month: int, day: int) -> "Date":
    """Construct the same calendar type, reducing day until the date is valid."""
    cls = type(date)
    last_error: Exception | None = None
    for d in range(day, 0, -1):
        try:
            return cls().from_date(year, month, d)
        except (DateFormatException, ValueError) as exc:
            last_error = exc
            continue
    raise DateFormatException(
        f"Cannot form a valid {cls.__name__} date near {year}-{month}-{day}"
    ) from last_error


def _apply_duration(date: "Date", duration: Duration) -> "Date":
    """Apply years/months in calendar components, then days on the fixed timeline."""
    cls = type(date)

    # ISO week dates: years adjust the ISO year; months are not defined.
    if type(date).__name__ == "ISO":
        if duration.months != 0:
            raise TypeError(
                "ISO week dates do not support month offsets; use days and/or years"
            )
        year = date.year + duration.years
        week = date.week
        day = date.day
        # Clamp week 53 if the target year is not long (iso_long_year defined below)
        max_week = 53 if iso_long_year(year) else 52
        if week > max_week:
            week = max_week
        result = cls().from_date(year, week, day)
        if duration.days:
            result = cls().from_fixed(int(result.fixed) + duration.days)
        return result

    if duration.years == 0 and duration.months == 0:
        return cls().from_fixed(int(date.fixed) + duration.days)

    year = date.year + duration.years
    month = date.month
    day = date.day

    # Walk month-by-month so Hebrew 12/13-month years stay consistent
    step = 1 if duration.months >= 0 else -1
    for _ in range(abs(duration.months)):
        month += step
        months_in_year = _months_per_year_for(date, year)
        if month > months_in_year:
            month = 1
            year += 1
        elif month < 1:
            year -= 1
            month = _months_per_year_for(date, year)

    result = _from_ymd_clamped(date, year, month, day)
    if duration.days:
        result = cls().from_fixed(int(result.fixed) + duration.days)
    return result


def rd(tee: int) -> int:
    """Modify the RD date, epoch, if timekeeping offset is necessary"""
    epoch = 0
    return tee - epoch


def gregorian_leap_year(year: int) -> bool:
    return year % 4 == 0 and not year % 400 in (100, 200, 300)


def fixed_from_gregorian(y: int, m: int, d: int) -> int:
    prior_y = y - 1

    if m <= 2:
        february_correction = 0
    elif gregorian_leap_year(y):
        february_correction = -1
    else:
        february_correction = -2

    sum_of_days_in_previous_months = floor((367 * m - 362) / 12) + february_correction
    total_leap_days = floor((prior_y) / 4) - floor((prior_y) / 100) + floor((prior_y) / 400)
    sum_of_days_in_previous_years = 365 * prior_y + total_leap_days

    return (
        (rd(Epoch.Gregorian) - 1)
        + sum_of_days_in_previous_years
        + sum_of_days_in_previous_months
        + d  # day of current month
    )


def gregorian_year_from_fixed(fixed_date: Union[int, float]) -> int:
    """Gregorian Year from a Rata Die fixed-date"""

    d0 = fixed_date - rd(Epoch.Gregorian)  # Prior Days
    n400 = floor(d0 / 146097)  # Completed 400-year cycles
    d1 = d0 % 146097  # Prior days not in n400
    n100 = floor(d1 / 36524)  # 100-year cycles not in n400
    d2 = d1 % 36524  # Prior days not in n400 or n100
    n4 = floor(d2 / 1461)  # 4-year cycels not in n400 or n100
    d3 = d2 % 1461  # Prior days not in n400, n100, or n4
    n1 = floor(d3 / 365)  # years not in n400, n100, or n4

    year = 400 * n400 + 100 * n100 + 4 * n4 + n1

    if n100 != 4 and n1 != 4:  # If date falls in a leap year
        year += 1

    return year


def gregorian_new_year(year: int) -> int:
    return fixed_from_gregorian(year, JANUARY, 1)


def gregorian_year_end(year: int) -> int:
    return fixed_from_gregorian(year, DECEMBER, 31)


def iso_long_year(year: int) -> bool:
    """ """
    jan_1 = day_of_week_from_fixed(gregorian_new_year(year))
    dec_31 = day_of_week_from_fixed(gregorian_year_end(year))

    return jan_1 == THURSDAY or dec_31 == THURSDAY


def day_of_week_from_fixed(fixed_date: Union[int, float]) -> int:
    return floor(fixed_date - rd(0) - SUNDAY) % 7


def kday_on_or_before(k: int, fixed_date: Union[int, float]) -> int:
    return round(fixed_date - day_of_week_from_fixed(fixed_date - k))


def kday_on_or_after(k: int, fixed_date: Union[int, float]) -> int:
    return kday_on_or_before(k, fixed_date + 6)


def kday_nearest(k: int, fixed_date: Union[int, float]) -> int:
    return kday_on_or_before(k, fixed_date + 3)


def kday_before(k: int, fixed_date: Union[int, float]) -> int:
    return kday_on_or_before(k, fixed_date - 1)


def kday_after(k: int, fixed_date: Union[int, float]) -> int:
    return kday_on_or_before(k, fixed_date + 7)


def nth_kday(n: int, k: int, y: int, m: int, d: int) -> int:
    """
    :param n: int - Nth occurrence of a given day of the week (n != 0)
    :param k: int - k-day is day-of-the-week
    :param y: int - Gregorian year
    :param m: int - Gregorian month
    :param d: int - Gregorian day
    """
    if n == 0:
        raise RuntimeError(f"`n` cannot be 0")
    elif n > 0:
        return 7 * n + kday_before(k, fixed_from_gregorian(y, m, d))
    else:
        return 7 * n + kday_after(k, fixed_from_gregorian(y, m, d))


def first_kday(k: int, y: int, m: int, d: int) -> int:
    return nth_kday(1, k, y, m, d)


def last_kday(k: int, y: int, m: int, d: int) -> int:
    return nth_kday(-1, k, y, m, d)


# === Time and Astronomy ===


def hr(x: float) -> float:
    return x / 24
