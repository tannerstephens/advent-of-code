from garland import BaseSolution, PuzzleInput
from garland.utils import *


class Solution(BaseSolution):
    def part1(self, puzzle_input: PuzzleInput):
        grid = puzzle_input.as_grid()

        c = 0

        for cell in grid:
            if cell == "@":
                c += sum(n == "@" for n in cell.all_neighbors) < 4

        return c

    def part2(self, puzzle_input: PuzzleInput):
        grid = puzzle_input.as_grid()

        c = 0
        last = -1

        counts: dict[tuple[int, int], int] = {}
        check = set()

        for cell in grid:
            if cell == "@":
                counts[cell.coords] = sum(n == "@" for n in cell.all_neighbors)
                check.add(cell.coords)

        while c != last:
            last = c
            next_check = set()

            accessable: set[tuple[int, int]] = set()

            for coord in check:
                if counts[coord] < 4:
                    c += 1
                    accessable.add(coord)

            for coord in accessable:
                del counts[coord]
                for cell in grid.get(*coord).all_neighbors:
                    if cell.coords in counts and cell.coords not in accessable:
                        next_check.add(cell.coords)
                        counts[cell.coords] -= 1

            check = next_check

        return c
