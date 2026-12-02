import pytest
from aoclib.io import load_solution, read_example, year_day_from_file

YEAR, DAY = year_day_from_file(__file__)
solution = load_solution(__file__)

# Fill in the answers from the puzzle text; None skips the check.
EXPECTED_PART1 = 16
EXPECTED_PART2 = 25


@pytest.mark.skipif(EXPECTED_PART1 is None, reason="no expected answer yet")
def test_part1():
    assert solution.part1(read_example(YEAR, DAY)) == EXPECTED_PART1


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="no expected answer yet")
def test_part2():
    assert solution.part2(read_example(YEAR, DAY)) == EXPECTED_PART2


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="no expected answer yet")
def test_part22():
    assert solution.part2(read_example(YEAR, DAY, 2)) == 32


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="no expected answer yet")
def test_part23():
    assert solution.part2(read_example(YEAR, DAY, 3)) == 33


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="no expected answer yet")
def test_part24():
    assert solution.part2(read_example(YEAR, DAY, 4)) == 55


@pytest.mark.skipif(EXPECTED_PART2 is None, reason="no expected answer yet")
def test_part25():
    assert solution.part2(read_example(YEAR, DAY, 5)) == 103
