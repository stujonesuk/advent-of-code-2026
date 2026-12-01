"""Day 01 solution."""

from aoc2026.common import read_input_lines, mul

def part_one():
    """Solve part one."""
    data = read_input_lines(1, 1, int)
    if data is None:
        return None
    counts = { i: 0 for i in set(data) }
    for i in data:
        counts[i] += 1
    ordered = sorted(counts, key=lambda x: counts[x], reverse=True)
    return mul(ordered[0:3])

def part_two():
    """Solve part two."""
    data = read_input_lines(1, 2, int)
    if data is None:
        return None
    counts = { i: 0 for i in set(data) }
    for i in data:
        counts[i] += 1
    ordered = sorted(counts, key=lambda x: counts[x])
    return mul(ordered[0:3])
