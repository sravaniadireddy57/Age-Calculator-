from datetime import date
from age_calculator import calculate_age


# Test 1
assert calculate_age(
    date(2000, 1, 1),
    date(2020, 1, 1)
) == (20, 0, 0)


# Test 2
assert calculate_age(
    date(2005, 5, 10),
    date(2025, 8, 15)
) == (20, 3, 5)


# Test 3
assert calculate_age(
    date(2010, 6, 15),
    date(2020, 7, 20)
) == (10, 1, 5)


# Test 4 - Birthday
assert calculate_age(
    date(2005, 8, 9),
    date(2026, 8, 9)
) == (21, 0, 0)


# Test 5 - Future date
try:
    calculate_age(date(2030, 1, 1), date(2026, 8, 9))
    assert False
except ValueError:
    pass


print("All test cases passed successfully!")