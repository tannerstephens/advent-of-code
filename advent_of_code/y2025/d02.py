from itertools import chain
from multiprocessing import Pool, cpu_count

from garland import BaseSolution, PuzzleInput
from garland.utils import *


def repeats(n: int):
    strn = str(n)
    return n * (strn in (strn + strn)[1:-1])


def doubled(n: int):
    strn = str(n)
    mid = len(strn) // 2
    return n * (strn[:mid] == strn[mid:])


class Solution(BaseSolution):
    def part1(self, puzzle_input: PuzzleInput):
        ranges = chain(*(range(l, abs(r) + 1) for l, r in puzzle_input.batched_integers(2)))

        with Pool(cpu_count()) as p:
            return sum(p.map(doubled, ranges))

    def part2(self, puzzle_input: PuzzleInput):

        ranges = chain(*(range(l, abs(r) + 1) for l, r in puzzle_input.batched_integers(2)))

        with Pool(cpu_count()) as p:
            return sum(p.map(repeats, ranges))
