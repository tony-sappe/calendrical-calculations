# Calendrical Calculations
_Collection of Python utilities to convert between different calendar systems_


For a research project it was necessary to have a convenient and correct method to convert between different calendar systems.
I was close to a sufficient solution after weeks of testing various websites and existing Python libraries.
However, I wasn't confident of the correctness of different solutions.
Eventually my journey brought be to a duo of professors who devoted decades to calculations between many calendars.
These academics, Edward Reingold & Nachum Dershowitz, produced an amazing resource on calendars from a programmer's perspective.
I was ecstatic. If I'm being honest, I am still ecstatic for the tome of work I purchased to grok calendar systems.


There is just one minor item. Their code examples are in Lisp. I have never looked at Lisp sourcecode let alone developed with it.
Personally, for my needs a collection of Python examples are preferable.
To my knowledge there is no solid Lisp to Python (recent 3.x version) converters.


This repository is my own work to implement the same mathematics in Python for my own personal use.
If you need to solve similar types of problems I highly encourage you to purchase your own copy of _Calendrical Calculations_.



## Calendrical Calculations "The Ultimate Edition" - 4th Edition
![book cover](https://assets.cambridge.org/97811070/57623/cover/9781107057623.jpg)

- Authors:
    - Edward M. Reingold, Illinois Institute of Technology
    - Nachum Dershowitz, Tel-Aviv University
- ISBN: `9781107057623`
- Publisher [site](http://cambridge.org/calendricalcalculations)


## Development
One goal is to keep the algorithms "pure" and not based on existing libraries.
It is very possible that much of the code is a poor duplication of existing available source code.
It is also possible the code is inefficient since I will not be spending significant amounts of time to optimize.
However, completing this provides a learning opportunity and confidence the algorithms and calculations are true to the source material.

### Runtime
- Python 3.10+
- Optional: [pyenv](https://github.com/pyenv/pyenv) (e.g. `pyenv activate pyenv-3.10`)

### Dev dependencies
Install test tooling (pytest, Hypothesis, coverage):

```bash
pip install -e ".[dev]"
# or:
pip install pytest hypothesis pytest-cov
```

Type-checking / formatting (optional, as previously used):
- pyre
- black


## Date arithmetic

Dates combine with **durations**, not with other dates:

| Expression | Result |
|------------|--------|
| `date + 10` / `date - 10` | Shift by 10 **days** (Rata Die) |
| `date + Duration(days=1, months=2, years=1)` | Shift by Y/M/D components |
| `date.shift(years=1, months=2, days=3)` | Same, via method keywords |
| `date1 - date2` | Integer **day count** (`date1.fixed - date2.fixed`) |
| `date1 + date2` | **TypeError** (not supported) |

`Duration` is defined in `calculations.base`. Month/year shifts use the calendar’s own month structure (Hebrew 12/13, Coptic/Ethiopic 13, etc.) and clamp the day when the target month is shorter (e.g. Jan 31 + 1 month → Feb 28/29). ISO week dates support **days** and **years** only (not months).

Gregorian (and other) rules are **proleptic**: the modern leap-year algorithm is applied for all years, including before the historical reform. That matches *Calendrical Calculations* and keeps conversions invertible via fixed day numbers.

## Testing

This project uses **pytest** as the test runner and **Hypothesis** for property-based tests
(round-trips, invariants, and cross-calendar agreement on Rata Die fixed dates).

### Run all tests

```bash
pytest
# If imports fail without an editable install:
PYTHONPATH=src pytest
```

### Coverage

```bash
PYTHONPATH=src pytest --cov=calculations --cov-report=term-missing
```

Demo scripts under `calculations/hhpc*.py` are omitted from coverage.

### Useful subsets

```bash
pytest tests/test_gregorian.py          # one calendar
pytest -k hebrew                        # name filter
pytest -m golden                        # known fixed vectors / epochs only
pytest -m property                      # Hypothesis properties only
pytest -m "not slow"                    # skip tests marked slow (if any)
```

### Reproducing a Hypothesis failure

Hypothesis prints a seed and a minimal failing example. Re-run with:

```bash
pytest tests/test_roundtrips.py --hypothesis-seed=SEED
```

Or paste the `@example(...)` decorator Hypothesis suggests onto the test.

### Layout

```text
tests/
  conftest.py          # fixtures
  helpers.py           # calendar registry + round-trip helpers
  strategies.py        # Hypothesis strategies (valid dates per calendar)
  goldens/             # known RD ↔ date tables (add book examples here)
  test_*.py            # unit, conversion, property, and validation tests
```

### Adding tests for a new calendar

1. Implement the calendar under `src/calculations/`.
2. Register it in `tests/helpers.py` (`CALENDARS`).
3. Add a valid-date strategy in `tests/strategies.py` and list it in `STRATEGIES`.
4. Add golden vectors in `tests/goldens/<name>.py` (epochs + a few known dates).
5. Add `tests/test_<name>.py` (mirror `test_julian.py` or `test_coptic.py`).
6. Registry-driven round-trips (`test_roundtrips.py`) and fixed projections
   (`test_conversions.py`) pick up the new calendar automatically once registered.

### Golden vectors

Known Rata Die ↔ date tables live in `tests/goldens/`. Prefer adding a golden row
for any bug fix or example from *Calendrical Calculations* so regressions stay pinned.

Markers:
- `@pytest.mark.golden` — fixed known vectors
- `@pytest.mark.property` — Hypothesis property tests
- `@pytest.mark.slow` — large example budgets (optional)
