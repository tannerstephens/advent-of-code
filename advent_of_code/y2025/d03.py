from garland import BaseSolution, PuzzleInput
from garland.utils import *


def joltage(bats: list[int], n=2) -> int:
    offset = 0
    power = 0

    for i in range(n - 1, -1, -1):
        v = v_index = 0

        for j in range(offset, len(bats) - i):
            if bats[j] > v:
                v = bats[j]
                v_index = j

        offset = v_index + 1
        power = power * 10 + v

    return power


class Solution(BaseSolution):
    def part1(self, puzzle_input: PuzzleInput):
        power = 0

        for line in puzzle_input.map(int):
            bats = list(line)
            power += joltage(bats)

        return power

    def part2(self, puzzle_input: PuzzleInput):
        power = 0

        for line in puzzle_input.map(int):
            bats = list(line)
            power += joltage(bats, 12)

        return power
