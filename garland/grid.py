from typing import TYPE_CHECKING, Generator

if TYPE_CHECKING:
    from .puzzle_input import PuzzleInput


class GridCell:
    def __init__(self, value: str, x: int, y: int, grid: "Grid"):
        self.value = value

        self.x = x
        self.y = y

        self.grid = grid

    # @property
    # def orthogonal_neighbors(self):

    @property
    def all_neighbors(self) -> Generator["GridCell", None, None]:
        for x in range(self.x - 1, self.x + 2):
            for y in range(self.y - 1, self.y + 2):
                if x == self.x and y == self.y:
                    continue

                if (g := self.grid.get(x, y)) is None:
                    continue

                yield g

    @property
    def coords(self) -> tuple[int, int]:
        return (self.x, self.y)

    def __eq__(self, value):
        if isinstance(value, str):
            return self.value == value

        return super().__eq__(value)

    def __repr__(self):
        return f"({self.x}, {self.y}): {self.value}"


class Grid:
    def __init__(self):
        self.data: list[list[str]] = []

    @property
    def width(self):
        if self.height:
            return len(self.data[0])
        return 0

    @property
    def height(self):
        return len(self.data)

    @classmethod
    def from_puzzle_input(cls, puzzle_input: "PuzzleInput"):
        g = cls()

        for line in puzzle_input.lines():
            g.data.append(list(line))

        return g

    def __iter__(self):
        if self.height == 0:
            return

        for y, row in enumerate(self.data):
            for x, c in enumerate(row):
                yield GridCell(c, x, y, self)

    def get(self, x: int, y: int):
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return None

        return GridCell(self.data[y][x], x, y, self)

    def set(self, x: int, y: int, value: str):
        self.data[y][x] = value
