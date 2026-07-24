"""Golden vectors for Julian Day / Modified Julian Day."""

# (gregorian y,m,d, jd, mjd)
GREGORIAN_JD_MJD = [
    (2023, 6, 22, 2460117.5, 60117),
    (-2, 9, 12, 1720583.5, -679417),
    (1858, 11, 17, 2400000.5, 0),  # MJD epoch
    (1970, 1, 1, 2440587.5, 40587),  # Unix epoch
]

# JD 0 is noon on the proleptic Gregorian day whose RD is -1721424.5
JD_ZERO_FIXED = -1721424.5
MJD_ZERO_FIXED = 678576
