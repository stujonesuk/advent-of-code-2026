"""Day 02 solution."""

from aoc2026.common import read_input, frequency
from itertools import pairwise, permutations

pattern = 'roygbv'

score_cache = {}

def calculate_score(pair):
    if pair in score_cache:
        return score_cache[pair]
    ci = pattern.index(pair[0])
    ni = pattern.index(pair[1])
    score = ni - ci if ni > ci else ni - ci + len(pattern)
    score_cache[pair] = score
    return score

def calculate_total_score(sequence):
    return sum(map(calculate_score, sequence))

def part_one():
    """Solve part one."""
    data = read_input(2, 1)
    if data is None:
        return None
    return calculate_total_score(pairwise('r' + data))
 
def part_two():
    """Solve part two."""
    data = read_input(2, 2)
    if data is None:
        return None
    frequencies = frequency(list(data))
    best_order_score = max((calculate_total_score(pairwise(('r', *p))) for p in permutations(frequencies)))
    return sum(map(lambda x: (x - 1) * 6, frequencies.values())) + best_order_score
