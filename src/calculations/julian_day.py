from typing import Union

from .constants import *
from .base import rd


class JulianDay():
    jd_epoch: float = rd(Epoch.JulianDay)
    mjd_epoch: float = rd(Epoch.MJDN)

    def __init__(self):
        self.jd = None
        self.mjd = None
        self.rata_die = None

    def from_fixed(self, fixed_date: Union[int, float]) -> "JulianDay":
        """Calculate the Julian Day and Modified Julian Day from Rata Die Fixed Date"""
        self.rata_die = fixed_date
        self.jd = self.rata_die - self.jd_epoch
        self.mjd = self.rata_die - self.mjd_epoch
        return self

    def from_jd(self, jd: Union[int, float]) -> "JulianDay":
        self.jd = jd
        self.mjd = self.jd - 2400000.5
        self.rata_die = self.jd_epoch + self.jd
        return self

    def from_mjd(self, mjd: Union[int, float]) -> "JulianDay":
        self.jd = mjd + 2400000.5
        self.mjd = mjd
        self.rata_die = self.mjd_epoch + self.mjd
        return self

    def __repr__(self) -> str:
        return f"JulianDay({self.jd}) MJD({self.mjd})"

    # def __add__(self, other: Union[Date, int, float]) -> Date:
    #     return JulianDay().from_fixed(self.fixed + other)

    # def __sub__(self, other: Union[Date, int, float]) -> Date:
    #     return JulianDay().from_fixed(self.fixed - other)

    # def __rsub__(self, other: Union[Date, int, float]) -> Date:
    #     return JulianDay().from_fixed(other - self.fixed)

    @property
    def fixed(self) -> Union[int, float]:
        return self.rata_die
