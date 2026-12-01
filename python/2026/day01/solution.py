from collections import Counter
from math import prod

from aoclib.parsing import lines


def part1(data: str):
    things = Counter(lines(data))

    return prod(int(r[0]) for r in things.most_common(3))


def part2(data: str):
    things = Counter(lines(data))

    return prod(int(r[0]) for r in things.most_common()[-3:])
