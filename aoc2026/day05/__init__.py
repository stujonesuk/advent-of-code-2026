"""Day 05 solution."""

import re

from aoc2026.common import read_input, read_input_lines
from itertools import product
from functools import reduce
from operator import ior, iconcat

class Button:
    def __init__(self, command):
        self.command = command

    def __call__(self, x):
        command = self.command.strip('[]')
        result = x
        if command == 'bksp':
            if len(x) <= 1:
                result = "0"
            else:
                result = x[:-1]
        elif command == 'oct':
            result = f"{int(x):o}"
        elif command[0] == '*':
            result = f"{int(x) * int(command[1:])}"
        elif command[0] == '/':
            result = f"{int(x) // int(command[1:])}"
        elif len(command) == 1:
            if x == "0":
                result = command
            else:
                result = x + command
        else:
            result = x.replace(command[0], command[-1])

        return result if len(result) <= 4 else x

def execute(buttons):
    result = "0"
    for button in buttons:
        result = button(result)
    if result == "0":
        return 0
    return int(result)

def part_one():
    """Solve part one."""
    data = read_input(5, 1)
    if data is None:
        return None
    return sum(set(map(execute, product(map(Button, data.split(' ')), repeat = 3))))

def part_two():
    """Solve part two."""
    data = read_input(5, 2)
    if data is None:
        return None
    values = set("0")
    value_count = -1
    buttons = list(map(Button, data.split(' ')))
    while value_count != len(values):
        value_count = len(values)
        new_values = set()
        for button in buttons:
            new_values.update(map(button, values))
        values.update(new_values)
    return sum(map(int, values))
