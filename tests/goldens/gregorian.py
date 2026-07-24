"""Golden vectors for the Gregorian calendar (migrated from src/tests/gregorian.py)."""

# fixed, year, month, day
FROM_FIXED = [
    (-113502, -310, 3, 29),
    (103605, 284, 8, 29),
    (-272787, -746, 2, 18),
    (2796, 8, 8, 27),
    (1, 1, 1, 1),
    (-1373427, -3760, 9, 7),
    (-1, 0, 12, 30),
    (-1137142, -3113, 8, 11),
    (678576, 1858, 11, 17),
    (719163, 1970, 1, 1),
]

LEAP_YEARS = [1980, 2000, 2004, -400, 4]
NON_LEAP_YEARS = [1900, 1999, 2001, 2002, 2003, 2005]

# Dates that fall in leap years (construction should succeed and is_leapyear True)
LEAP_YEAR_DATES = [
    (2000, 4, 1),
    (536, 3, 30),
    (2504, 9, 12),
    (4, 4, 4),
    (-400, 1, 1),
]

INVALID_DATES = [
    ("a", 4, 1),
    (1999, 2, 29),
    (2020, 9, 31),
    (2015, 12, -1),
    (2016, -3, 11),
    (2012, 0, 12),
    (2008, 0, 9),
    (2000, 1, 0),
    (1900, 2, 29),
]

# Edge: century non-leap vs 400-year leap
CENTURY_EDGES = [
    # (year, month, day, next_year, next_month, next_day)
    (1900, 2, 28, 1900, 3, 1),
    (2000, 2, 28, 2000, 2, 29),
    (2000, 2, 29, 2000, 3, 1),
]
