from utils.utils import read_file, Grid, Coordinate, DIRECTIONS, GridPointer
from collections import Counter
from utils.logging import logger
from bisect import bisect_left
from functools import cache
from math import prod
from itertools import combinations, pairwise
from scipy.optimize import milp, LinearConstraint, Bounds
from typing import NamedTuple
import numpy as np

def parse_row(row):
    game, numbers = row.split(': ')

    game_tuple = tuple(map(int, game.split('x')))
    numbers_tuple = tuple(map(int, numbers.split()))

    return game_tuple, numbers_tuple

def main1_impl(tuple_):
    grids = []
    for i in range(6):
        grids.append(Grid(tuple_[i*5 + 1 : i*5 + 4]))

    sizes = [len(grid.find_all('#')) for grid in grids]
    logger.debug(sizes)

    configurations = tuple_[30:]

    total = 0
    for configuration in configurations:
        game_tuple, numbers_tuple = parse_row(configuration)

        blocks = game_tuple[0] * game_tuple[1]

        required_blocks = sum(size * block for size, block in zip(sizes, numbers_tuple))
        logger.debug("required blocks %s", required_blocks)
        logger.debug("total blocks %s", blocks)

        if required_blocks > blocks:
            continue
        elif (game_tuple[0] // 3) * (game_tuple[1] // 3) >= sum(numbers_tuple):
            total += 1
        else:
            raise ValueError(f"unexpected handling {configuration}")

    return total


def main2_impl(tuple_):
    connections = {}
    for row in tuple_ :
        origin, outputs = row.split(': ')
        connections[origin] = set(outputs.split())

    graph = Graph(connections)

    total_valid = 0
    return  graph.get_visited_nodes('svr', 'fft') * graph.get_visited_nodes('fft', 'dac') *  graph.get_visited_nodes('dac', 'out')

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
