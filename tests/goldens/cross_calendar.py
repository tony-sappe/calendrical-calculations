"""Cross-calendar golden vectors: same Rata Die, multiple calendar views."""

# name, constructor calendar, (y,m,d) or for ISO (y,w,d), expected RD if known
NOTABLE = [
    ("Y2K", "gregorian", (2000, 1, 1), 730120),
    ("Unix epoch", "gregorian", (1970, 1, 1), 719163),
    ("MJD epoch", "gregorian", (1858, 11, 17), 678576),
    ("Gregorian epoch", "gregorian", (1, 1, 1), 1),
    ("Hebrew epoch Tishri 1", "hebrew", (1, 7, 1), -1373427),
    ("Coptic epoch", "coptic", (1, 1, 1), 103605),
    ("Ethiopic epoch", "ethiopic", (1, 1, 1), 2796),
]

# Julian ↔ Gregorian same fixed (from conversions.py)
JULIAN_GREGORIAN = [
    # (j_y, j_m, j_d, g_y, g_m, g_d, fixed)
    (-3761, 10, 7, -3760, 9, 7, -1373427),
]

# RD values to project through every ymd calendar
SAMPLE_FIXED = [
    1,
    2796,
    103605,
    678576,
    719163,
    730120,
    -1373427,
]
