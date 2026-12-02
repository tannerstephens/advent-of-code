from collections import defaultdict
from functools import reduce
from heapq import nlargest, nsmallest
from operator import mul

from garland import BaseSolution, PuzzleInput
from garland.utils import *


def distance(point1: tuple[int, int, int], point2: tuple[int, int, int]):
    x1, y1, z1 = point1
    x2, y2, z2 = point2

    return pow(pow(x2 - x1, 2) + pow(y2 - y1, 2) + pow(z2 - z1, 2), 0.5)


class Solution(BaseSolution):
    def part1(self, puzzle_input: PuzzleInput):
        junctions = [(x, y, z) for x, y, z in puzzle_input.batched_integers(3)]

        distances: dict[tuple[tuple[int, int, int], tuple[int, int, int]], float] = defaultdict(
            float
        )

        networks = {}

        for i, point1 in enumerate(junctions):
            networks[point1] = {point1}
            for point2 in junctions[i + 1 :]:
                distances[point1, point2] = distance(point1, point2)

        sorted_top = nsmallest(1000, distances, key=lambda k: distances[k])

        for point1, point2 in sorted_top:
            networks[point1] |= networks[point2]

            for p in networks[point2].copy():
                networks[p] = networks[point1]

            networks[point2] = networks[point1]

        network_list = []

        for network in networks.values():
            if network not in network_list:
                network_list.append(network)

        return reduce(mul, map(len, nlargest(3, network_list, key=len)), 1)

    def part2(self, puzzle_input: PuzzleInput):
        junctions = [(x, y, z) for x, y, z in puzzle_input.batched_integers(3)]

        distances: dict[tuple[tuple[int, int, int], tuple[int, int, int]], float] = defaultdict(
            float
        )

        networks = {}

        for i, point1 in enumerate(junctions):
            networks[point1] = {point1}
            for point2 in junctions[i + 1 :]:
                distances[point1, point2] = distance(point1, point2)

        for point1, point2 in sorted(distances, key=lambda k: distances[k]):
            networks[point1] |= networks[point2]

            for p in networks[point2].copy():
                networks[p] = networks[point1]

            networks[point2] = networks[point1]

            if len(networks[point2]) == len(junctions):
                return point1[0] * point2[0]
