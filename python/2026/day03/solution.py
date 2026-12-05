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


def count_rotated_squares(tree_locations: OrderedDict, _) -> int:
    squares = 0

    trees = list(tree_locations.keys())
    for i, p1 in enumerate(trees):
        for p2 in trees[i + 1 :]:
            dx = p2.x - p1.x
            dy = p2.y - p1.y

            p3: Point2D = (p1.x - dy, p1.y + dx)
            p4: Point2D = (p2.x - dy, p2.y + dx)

            # points = [p1, p2, p3, p4] # p1 and p2 are already in the set
            points = [p3, p4]

            if all(p in tree_locations for p in points):
                squares += 1

    return squares // 2


def part1(data: str):
    return count_squares(*detect_trees(Grid2D(data)))


def part2(data: str):
    return count_rotated_squares(*detect_trees(Grid2D(data)))
