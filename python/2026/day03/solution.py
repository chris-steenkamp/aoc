from collections import OrderedDict, defaultdict

from aoclib.grid import Grid2D, Point2D


def detect_trees(
    grid: Grid2D,
) -> tuple[OrderedDict, dict[int, list[int]]]:
    trees = OrderedDict()
    ys = defaultdict(list)
    for y in range(grid.rows):
        for x in range(grid.columns):
            if grid.char_at(x, y) == "#":
                trees.setdefault(Point2D((x, y)))
                ys[y].append(x)

    return trees, ys


def count_squares(tree_locations: OrderedDict, ys) -> int:
    squares = 0
    for y in ys:
        for i, x1 in enumerate(ys[y]):
            for x2 in ys[y][i + 1 :]:
                distance = x2 - x1
                if distance <= 0:
                    continue

                p1 = (x1, y)
                p2 = (x2, y)
                p3 = (x1, y + distance)
                p4 = (x2, y + distance)
                points = [p1, p2, p3, p4]

                if all(p in tree_locations for p in points):
                    squares += 1

    return squares


def part1(data: str):
    return count_squares(*detect_trees(Grid2D(data)))


def part2(data: str):
    raise NotImplementedError
