from collections import Counter
from itertools import batched

from garland import BaseSolution, PuzzleInput


class Solution(BaseSolution):
    def init(self, puzzle_input):
        self.left = []
        self.right = []

        for a, b in batched(puzzle_input.split_integers(), 2):
            self.left.append(a)
            self.right.append(b)

        self.left.sort()
        self.right.sort()

    def part1(self, puzzle_input: PuzzleInput):
        s = 0

        for a, b in zip(self.left, self.right):
            s += abs(a - b)

        return s

    def part2(self, _: PuzzleInput):
        c = Counter(self.right)
        s = 0

        for a in self.left:
            s += a * c[a]

        return s
