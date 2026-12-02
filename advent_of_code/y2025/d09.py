from collections import defaultdict

from garland import BaseSolution, PuzzleInput
from garland.utils import *

from typing import Optional


def area(p1: tuple[int, int], p2: tuple[int, int]):
    x1, y1 = p1
    x2, y2 = p2

    return (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)

def edge_case_check(sx: int, sy: int, ey: int, y: int, horizontal_lines:dict[int, list[tuple[tuple[int, int], tuple[int, int]]]]):
    if y == sy or y == ey:
        for (x1, _), (x2, _) in horizontal_lines[y]:
            if x1 == sx and x2 < x1:


def point_inside_shape(
    x: int, y: int, sorted_vertical_lines: list[tuple[tuple[int, int], tuple[int, int]]], horizontal_lines:dict[int, list[tuple[tuple[int, int], tuple[int, int]]]]
) -> bool:
    inside = False

    for (sx, sy), (_, ey) in sorted_vertical_lines:
        if sx > x:
            return inside

        if sy <= y <= ey:
            if edge_case_check(sx, sy, ey, y, horizontal_lines):


            if not inside or (inside and x > sx):
                inside = not inside

    return inside


def valid_square(
    p1: tuple[int, int],
    p2: tuple[int, int],
    sorted_vertical_lines: list[tuple[tuple[int, int], tuple[int, int]]],
) -> bool:
    x1, y1 = p1
    x2, y2 = p2

    sx = min(x1, x2)
    ex = max(x1, x2)

    sy = min(y1, y2)
    ey = max(y1, y2)

    for x in range(sx, ex + 1):
        for y in range(sy, ey + 1):
            if not point_inside_shape(x, y, sorted_vertical_lines):
                return False
    return True

class Tile:
    def __init__(self, x: int, y: int, prev: Optional["Tile"] = None):
        self.x = x
        self.y = y

        self.next: Tile = None
        self.prev = prev


def starting_tile(tiles: list[Tile]):
    start = tiles[0]

    for tile in tiles:
        if tile.x > start.x:
            start = tile

    return start

def next_tile(tile: Tile):
    return tile.next

def prev_tile(tile: Tile):
    return tile.prev

class Solution(BaseSolution):
    def part1(self, puzzle_input: PuzzleInput):
        tiles = [point for point in puzzle_input.batched_integers(2)]

        max_area = 0

        for i, p1 in enumerate(tiles):
            for p2 in tiles[i + 1 :]:
                a = area(p1, p2)
                max_area = max(max_area, a)

        return max_area

    def part2(self, puzzle_input: PuzzleInput):
        tiles: list[Tile] = []

        prev = None

        for x, y in puzzle_input.batched_integers(2):
            nt = Tile(x, y, prev)

            if prev:
                prev.next = nt

            prev = nt

        tiles[0].prev = tiles[-1]
        tiles[-1].next = tiles[0]

        bounding_points: list[tuple[int, int]] = []

        start = starting_tile(tiles)

        if start.next.y != start.y:
            nav = next_tile
        else:
            nav = prev_tile



        cur = start
        nxt = nav(cur)

        if nxt.y > cur.y:
            d = 0
        else:
            d = 2

        while (n := nav(cur)) is not start:
            if n.y > cur.y:
                py = 0
            elif n.y < cur.y:
                py = 1
            elif n.x > cur.x:
                px
