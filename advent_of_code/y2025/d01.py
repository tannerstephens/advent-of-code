from garland import BaseSolution, PuzzleInput
from garland.utils import *


class Solution(BaseSolution):
    def part1(self, puzzle_input: PuzzleInput):
        dial = 50
        zeros = 0

        for inst in puzzle_input.lines():
            amnt = int(inst[1:])
            dir = inst[0]

            if dir == "L":
                dial = (dial - amnt) % 100
            else:
                dial = (dial + amnt) % 100

            if dial == 0:
                zeros += 1

        return zeros

    def part2(self, puzzle_input: PuzzleInput):
        dial = 50
        zeros = 0

        for inst in puzzle_input.lines():
            start = dial

            amnt = int(inst[1:])
            dir = inst[0]

            rots = amnt // 100
            amnt %= 100
            zeros += rots

            if dir == "L":
                dial = (dial - amnt) % 100
                zeros += (dial == 0) or (start != 0 and dial > start)
            else:
                dial = (dial + amnt) % 100
                zeros += (dial == 0) or (start != 0 and dial < start)

        return zeros
