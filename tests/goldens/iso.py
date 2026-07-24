"""Golden vectors for the ISO week calendar."""

LONG_YEARS = [1801, 1981, 2004, 2015]
NON_LONG_YEARS = [1900, 1999, 2000, 2001, 2002, 2003, 2005]

# Gregorian Y/M/D → ISO year, week, day
FROM_GREGORIAN = [
    ((2000, 12, 19), (2000, 51, 2)),
    ((2014, 12, 29), (2015, 1, 1)),
    ((2015, 1, 1), (2015, 1, 4)),
    ((2015, 12, 31), (2015, 53, 4)),
    ((2016, 1, 1), (2015, 53, 5)),
    ((2004, 12, 31), (2004, 53, 5)),
    ((2020, 12, 31), (2020, 53, 4)),
]

VALID_DATES = [
    # year, week, day (ISO day 1=Monday … 7=Sunday)
    (1801, 4, 1),   # long year
    (1981, 3, 7),   # long year
    (2004, 9, 4),   # long year
    (1908, 4, 4),   # long year
    (2015, 1, 1),   # long year, week 1 Monday
    (2000, 51, 2),
    (2004, 53, 7),  # week 53 only in long years
    (2015, 53, 4),
    (2000, 1, 1),
    (2020, 53, 4),
]

INVALID_DATES = [
    ("a", 4, 1),
    (2016, -3, 11),
    (2012, 0, 12),
    (2008, 0, 9),
    (2015, 54, 1),  # week 54 never valid
    (2000, 53, 1),  # 2000 is not a long year
    (2015, 12, -1),
    (2015, 1, 0),
    (2015, 1, 8),
]
