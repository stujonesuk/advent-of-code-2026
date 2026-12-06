"""Day 04 solution."""

from aoc2026.common import read_input_lines
from itertools import islice
from functools import reduce
from operator import ior, iconcat

char_mapping = {
    'r': 1,
    'o': 2,
    'y': 4,
    'g': 8,
    'b': 16,
    'v': 32,
    '?': 63
}

def get_mapping_values(line):
    return [char_mapping[char] for char in line]

def get_wildcard_positions(line):
    return [i for i, value in enumerate(line) if value & 63 == 63]

def get_lsb(value):
    return (1 + (value ^ (value-1))) >> 1

def fast_iand(values):
    # Perform a fast bitwise AND on all values, short-circuiting if any value is 0
    result = 63
    for value in values:
        result &= value
        if value == 0:
            return 0
    return result

def get_wildcard_sets(line, wildcards, end):
    return {
        w: get_lsb(fast_iand(islice(line, w, None, end))) for w in wildcards
    }

def evaluate_candidate(line, candidate):
    for i, value in enumerate(line):
        if i < len(candidate):
            continue
        elif candidate[i % len(candidate)] & value == 0:
            return False
    return True

def solve_for_line(line):
    for end in range(1, len(line) + 1):
        candidate = line[:end]
        if evaluate_candidate(line, candidate):
            wildcards = get_wildcard_positions(candidate)
            if wildcards:
                wildcard_sets = get_wildcard_sets(line, wildcards, end)
                if reduce(ior, wildcard_sets.values(), 63) == 0:
                    # One or more wildcards can't be resolved with this end position
                    continue
                for w, lsb in wildcard_sets.items():
                    candidate[w] = lsb
                if not evaluate_candidate(line, candidate):
                    continue
            return end
    return 0

def part_one():
    """Solve part one."""
    lines = read_input_lines(4, 1, get_mapping_values)
    if lines is None:
        return None
    answer = 0
    for line in lines:
        answer += solve_for_line(line)
           
    return answer              

def part_two():
    """Solve part two."""
    lines = read_input_lines(4, 2, get_mapping_values)
    if lines is None:
        return None
    line = reduce(iconcat, lines, [])
    return solve_for_line(line)
