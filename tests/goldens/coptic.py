"""Golden vectors for the Coptic calendar."""

LEAP_YEARS = [1899, 1999, 2003]
NON_LEAP_YEARS = [1900, 1980, 2000, 2001, 2002, 2004, 2005]

LEAP_YEAR_DATES = [
    (1899, 4, 1),
    (2003, 3, 30),
    (123, 9, 12),
    (3, 4, 4),
    (-397, 1, 1),
]

# fixed, year, month, day
FROM_FIXED = [
    (103605, 1, 1, 1),  # Coptic epoch
]

VALID_DATES = [
    (1, 1, 1),
    (2003, 13, 5),
    (2003, 13, 6),  # leap Epagomenē
    (1720, 1, 1),
]

INVALID_DATES = [
    ("a", 4, 1),
    (100, 13, 6),  # non-leap Epagomenē day 6
    (2020, 9, 31),
    (2015, 12, -1),
    (2016, -3, 11),
    (2012, 0, 12),
    (2008, 0, 9),
    (2000, 1, 0),
]
