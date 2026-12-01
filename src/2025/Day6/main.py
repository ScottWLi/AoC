from utils.utils import read_file, Grid, Coordinate, DIRECTIONS
from collections import Counter
from utils.logging import logger
from bisect import bisect_left
from math import prod
from itertools import pairwise

def main1_impl(tuple_):
    operators = tuple_[-1].split()
    rows = tuple(row.split() for row in tuple_[:-1])
    numbers = tuple(tuple(map(int, row)) for row in rows)

    total = 0
    for idx, operator in enumerate(operators):
        number_col = tuple(row[idx] for row in numbers)

        if operator == '+':
            total += sum(number_col)
        elif operator == '*':
            total += prod(number_col)
        else:
            raise ValueError(f"Unrecognised operator {operator}")

    return total

def get_numbers_for_block(numbers):
    new_numbers = []
    for idx in reversed(range(len(numbers[0]))):
        new_str = ""

        for row in numbers:
            new_str += row[idx]

        new_numbers.append(int(new_str))

    return new_numbers

def main2_impl(tuple_):
    operators = tuple_[-1]
    rows = tuple_[:-1]
    indices = [i for i, ch in enumerate(operators) if not ch.isspace()]
    indices.append(len(operators) + 1)

    total = 0
    for start_index, end_index in pairwise(indices):
        row_section = tuple(row[start_index:end_index-1] for row in rows)
        column_numbers = get_numbers_for_block(row_section)
        operator = operators[start_index]

        logger.debug(column_numbers)
        logger.debug(operator)

        if operator == '+':
            total += sum(column_numbers)
        elif operator == '*':
            total += prod(column_numbers)
        else:
            raise ValueError(f"Unrecognised operator {operator}")

    return total

def main1(file):
    file_tuple = read_file(file)

    return main1_impl(file_tuple)

def main2(file):
    file_tuple = read_file(file)

    return main2_impl(file_tuple)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    pass

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
