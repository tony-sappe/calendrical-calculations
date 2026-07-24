"""Golden vectors for the Hebrew calendar."""

LEAP_YEARS = [1900, 2001, 2003, 5784]
NON_LEAP_YEARS = [1899, 1980, 1999, 2000, 2002, 2004, 2005, 5783]

# year → expected elapsed days (from prior tests)
ELAPSED_DAYS = [
    (4682, 1709704),
    (4683, 1710087),
    (4684, 1710443),
]

# year, month, day that should construct
VALID_DATES = [
    (4000, 12, 10),
    (5784, 7, 1),  # Tishri 1
    (5784, 13, 1),  # Adar II in leap year
    (5784, 13, 29),
    (1, 7, 1),  # epoch-ish
]

INVALID_DATES = [
    ("a", 4, 1),
    (1999, 2, 30),
    (2020, 9, 31),
    (2015, 12, -1),
    (2016, -3, 11),
    (2012, 0, 12),
    (2008, 0, 9),
    (2000, 1, 0),
    (0, 7, 1),  # no year 0
    (5783, 13, 1),  # Adar II in non-leap year
]

# Legal Hebrew year lengths
YEAR_LENGTHS = {353, 354, 355, 383, 384, 385}

# Cross-check with Gregorian (from conversions.py)
HEBREW_GREGORIAN = [
    # (h_y, h_m, h_d, g_y, g_m, g_d)
    (4000, 12, 10, 240, 2, 21),
]
