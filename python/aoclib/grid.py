"""2D grid utilities: parsing, neighbours, directions, bounds checks. Yours to write."""


class Point2D(tuple[int, int]):
    @property
    def x(self) -> int:
        return self[0]

    @property
    def y(self) -> int:
        return self[1]


class Grid2D:
    def __init__(self, data: str):
        self.grid: list[list[str]] = [list(c) for c in data.strip().splitlines()]

    def __str__(self):
        return str(self.grid)

    def char_at(self, x: int, y: int) -> str:
        return self.grid[y][x]

    @property
    def rows(self) -> int:
        return len(self.grid)

    @property
    def columns(self) -> int:
        return len(self.grid[0])


def grid2d(data: str) -> list[list[str]]:
    return [list(c) for c in data.strip().splitlines()]
