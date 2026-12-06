"""Day 01 solution."""

from aoc2026.common import read_input_lines, frequency, sort_on_values
from operator import mul
from functools import reduce

def part_one():
    """Solve part one."""
    data = read_input_lines(1, 1, int)
    if data is None:
        return None
    return reduce(mul,sort_on_values(frequency(data))[-3:])
 
def part_two():
    """Solve part two."""
    data = read_input_lines(1, 2, int)
    if data is None:
        return None
    return reduce(mul, sort_on_values(frequency(data))[0:3])
