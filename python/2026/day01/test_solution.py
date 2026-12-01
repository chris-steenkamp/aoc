import pytest
from aoclib.io import load_solution, read_example, year_day_from_file

YEAR, DAY = year_day_from_file(__file__)
solution = load_solution(__file__)

# Fill in the answers from the puzzle text; None skips the check.
EXPECTED_PART1 = 186276
EXPECTED_PART2 = 193050


@pytest.mark.skipif(EXPECTED_PART1 is None, reason="no expected answer yet")
def test_part1():
    assert solution.part1(read_example(YEAR, DAY)) == EXPECTED_PART1


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="no expected answer yet")
def test_part2():
    assert solution.part2(read_example(YEAR, DAY)) == EXPECTED_PART2
