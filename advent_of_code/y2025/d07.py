from collections import defaultdict
from re import compile

from garland import BaseSolution, PuzzleInput
from garland.utils import *


class Solution(BaseSolution):
    def part1(self, puzzle_input: PuzzleInput):
        lines = puzzle_input.lines()

        splitter_re = compile(r"\^")

        beams = {next(lines).index("S")}

        splits = 0

        for line in lines:
            if "^" in line:
                new_beams = set()

                for splitter in splitter_re.finditer(line.data):
                    loc, _ = splitter.span()

                    if loc in beams:
                        new_beams |= {loc - 1, loc + 1}
                        beams.remove(loc)
                        splits += 1

                beams |= new_beams

        return splits

    def part2(self, puzzle_input: PuzzleInput):
        lines = puzzle_input.lines()

        splitter_re = compile(r"\^")

        beams = defaultdict(int)
        beams[next(lines).index("S")] = 1

        for line in lines:
            if "^" in line:
                new_beams = defaultdict(int)

                for splitter in splitter_re.finditer(line.data):
                    loc, _ = splitter.span()

                    if loc in beams:
                        new_beams[loc - 1] += beams[loc]
                        new_beams[loc + 1] += beams[loc]
                        del beams[loc]

                for key, value in new_beams.items():
                    beams[key] += value

        return sum(beams.values())
