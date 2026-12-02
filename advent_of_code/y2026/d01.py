from collections import Counter
from operator import itemgetter as _itemgetter

from garland import BaseSolution, PuzzleInput
from garland.utils import *


class BetterCounter(Counter):
    def least_common(self, n: int | None = None):
        if n is None:
            return sorted(self.items(), key=_itemgetter(1), reverse=True)

        # Lazy import to speedup Python startup time
        import heapq

        return heapq.nsmallest(n, self.items(), key=_itemgetter(1))


class Solution(BaseSolution):
    def init(self, puzzle_input):
        self.c = BetterCounter(puzzle_input.integers())

    def part1(self, puzzle_input: PuzzleInput):
        (a, _), (b, _), (c, _) = self.c.most_common(3)

        return a * b * c

    def part2(self, puzzle_input: PuzzleInput):
        (a, _), (b, _), (c, _) = self.c.least_common(3)

        return a * b * c
