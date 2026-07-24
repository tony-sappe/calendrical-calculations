from ..calculations.julian_day import *

# === Check Fixed Date constructor ===

check_values = [  # fixed-date, year, month, day)
    (-113502, -311, 4, 3),
    (103605, 284, 8, 29),
    (-272787, -747, 2, 26),
    (2796, 8, 8, 29),
    (1, 1, 1, 3),
    (-1373427, -3761, 10, 7),
    (-1, 1, 1, 1),
    (-1721424.5, -4713, 1, 1),
    (-1137142, -3114, 9, 6),
    (678576, 1858, 11, 5),
    (719163, 1969, 12, 19),
]

# for d in check_values:
#     G = JulianDay().from_fixed(d[0])
#     assert G.year == d[1], f"❌ {d} returned year:{G.year}"
#     assert G.month == d[2], f"❌ {d} returned month:{G.month}"
#     assert G.day == d[3], f"❌ {d} returned day:{G.day}"


# assert JulianDay().from_fixed(30) - JulianDay().from_fixed(10) == JulianDay().from_fixed(20), "❌"
# assert JulianDay().from_fixed(30) + JulianDay().from_fixed(10) == JulianDay().from_fixed(40), "❌"
# assert JulianDay().from_fixed(103605) - JulianDay().from_date(284, 8, 29) == JulianDay().from_fixed(0), "❌"

# JulianDay()
