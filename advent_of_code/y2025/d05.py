from typing import Optional

from garland import BaseSolution, PuzzleInput
from garland.utils import *


class InclusiveRange:
    def __init__(self, left: int, right: int):
        self.left = left
        self.right = right

    def __contains__(self, value):
        return self.left <= value <= self.right

    def __len__(self):
        return self.right - self.left + 1

    def __repr__(self):
        return f"[{self.left}, {self.right}]"

    def __add__(range1, range2: "InclusiveRange"):
        return InclusiveRange(min(range1.left, range2.left), max(range1.right, range2.right))

    def overlaps(self, range2: "InclusiveRange"):
        return self.left in range2 or self.right in range2


def is_fresh(produce_id: int, ranges: list[InclusiveRange]):
    for range in ranges:
        if produce_id in range:
            return True

    return False


class Solution(BaseSolution):
    PART2_DEPENDS_ON_PART1 = True

    def part1(self, puzzle_input: PuzzleInput):
        range_lines, id_lines = puzzle_input.split("\n\n")

        ranges = [
            InclusiveRange(left, right) for left, right in range_lines.batched_integers(2, True)
        ]

        sorted_ranges = sorted(ranges, key=lambda range: range.left)

        self.real_ranges = [sorted_ranges[0]]

        for range in sorted_ranges[1:]:
            if range.left in self.real_ranges[-1]:
                self.real_ranges[-1].right = max(range.right, self.real_ranges[-1].right)
            else:
                self.real_ranges.append(range)

        return sum(map(lambda pid: is_fresh(pid, self.real_ranges), id_lines.integers()))

    def part2(self, puzzle_input: PuzzleInput):
        return sum(map(len, self.real_ranges))
