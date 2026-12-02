from collections import Counter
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


def get_next_best(current: str, counts: Counter) -> tuple[str, int] | None:
    max_distance = 0
    max_waypoint = None

    for next_best in (c for c in counts if counts[c] > 0):
        distance = get_distance(current, next_best)
        if distance > max_distance:
            max_distance = distance
            max_waypoint = next_best

    return (max_waypoint, max_distance) if max_waypoint is not None else None


def part2(data: str):
    # data = "vrvbvg"
    counts = Counter(data.strip())
    current_waypoint = "r"
    distance = 0
    while (next_best := get_next_best(current_waypoint, counts)) is not None:
        next_waypoint, next_distance = next_best
        distance += next_distance + 6 * (counts[next_waypoint] - 1)
        counts.subtract(next_waypoint * counts[next_waypoint])
        current_waypoint = next_waypoint

    return distance
