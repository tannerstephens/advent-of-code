from collections import defaultdict
from functools import reduce
from operator import add, mul, sub

from garland import BaseSolution, PuzzleInput
from garland.utils import *

ops = {"*": mul, "+": add, "-": sub}


class Solution(BaseSolution):
    def part1(self, puzzle_input: PuzzleInput):
        problems: dict[int, list[str]] = defaultdict(list)

        for line in puzzle_input.lines():
            for i, val in enumerate(line.split()):
                try:
                    problems[i].append(int(val))
                except:
                    problems[i].append(val)

        return sum(reduce(ops[problem[-1]], problem[:-1]) for problem in problems.values())

    def part2(self, puzzle_input: PuzzleInput):
        lines = puzzle_input.lines(True)

        rotated = [c for c in next(lines)]

        for line in lines:
            for i, c in enumerate(line):
                rotated[i] += c

        puzzles = [[]]

        for num in rotated:
            if num == "":
                op = puzzles[-1][0][-1]
                puzzles[-1][0] = puzzles[-1][0][:-1]

                puzzles[-1] = [int(val) for val in puzzles[-1]] + [op]

                puzzles.append([])
            else:
                puzzles[-1].append(num)

        return sum(reduce(ops[puzzle[-1]], puzzle[:-1]) for puzzle in puzzles[:-1])
