"""Day 03 solution."""

from aoc2026.common import read_input_lines

from itertools import combinations
from typing import Iterable

def get_tree_x_positions(line: str) -> Iterable[int]:
    for i, ltr in enumerate(line):
        if ltr == '#':
            yield i

def part_one():
    """Solve part one."""
    lines = read_input_lines(3, 1)
    if lines is None:
        return None
    rows = []
    for line in lines:
        positions = map(lambda x: x[1] << 8 | x[0], combinations(get_tree_x_positions(line), 2))
        rows.append(set(positions))
    count = 0
    for i, top in enumerate(rows):
        for pos in top:
            diff = (pos >> 8) - (pos & 255)
            if i + diff < len(rows) and pos in rows[i + diff]:
                count += 1
    return count

def part_two():
    """Solve part two."""
    data = read_input_lines(3, 2)
    if data is None:
        return None
    coordinates = set()
    for y, row in enumerate(data):
        coordinates.update(map(lambda x: (y << 8) | x, get_tree_x_positions(row)))

    count = 0
    max_y = len(data)
    for left, right in combinations(coordinates, 2):
        rx, ry = right & 255, right >> 8
        lx, ly = left & 255, left >> 8
        x, y = rx - lx, ry - ly
        if x <= 0 and y <= 0:
            x, y = -x, -y
        if x > 0 and y >= 0 and rx - y >= 0 and ry + x <= max_y and lx - y >= 0 and ly + x <= max_y:    
            if (rx - y) | ((ry + x) << 8) in coordinates and (lx - y) | ((ly + x) << 8) in coordinates: 
                count += 1
    return count
