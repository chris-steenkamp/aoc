from functools import lru_cache
from itertools import cycle

COLOURS = "roygbv"
WAYPOINTS = cycle(COLOURS)


@lru_cache
def get_distance(g_from: str, g_to: str) -> int:
    # this function can be replaced with a formula
    # but the input is small enough to brute force and cache
    if g_from == g_to:
        return len(COLOURS)
    else:
        distance = 1
        temp = cycle(COLOURS)
        c = ""
        while c != g_from:
            c = next(temp)

        while next(temp) != g_to:
            distance += 1

        return distance


@lru_cache
def move(_: str, n: int) -> str:
    # may be overkill, but may be needed for part 2
    for __ in range(n):
        current = next(WAYPOINTS)

    return current


def part1(data: str):
    data = data.strip()
    current = next(WAYPOINTS)
    distance = get_distance(current, data[0])
    for i, instruction in enumerate(data[:-1]):
        next_instruction = data[i + 1]
        next_waypoint = get_distance(instruction, next_instruction)

        current = move(current, next_waypoint)
        distance += next_waypoint

    return distance


def part2(data: str):
    raise NotImplementedError


if __name__ == "__main__":
    c = cycle(COLOURS)
    for i in range(6):
        current = next(c)
        for _ in range(6):
            n = next(c)
            get_distance(current, n)
