from utils.utils import read_file, Grid, Coordinate, DIRECTIONS
from collections import Counter
from utils.logging import logger
from bisect import bisect_left
from math import prod
from functools import cache
from itertools import pairwise

def main1_impl(tuple_):
    grid = Grid(tuple_)

    n_rows, n_cols = grid.dims()

    state = {grid.find('S')}
    row_idx = 1

    total_splits = 0
    while row_idx < n_rows:
        new_state = set()
        for beam in state:
            new_spot = beam + DIRECTIONS.DOWN.value
            if grid[new_spot] == '.':
                new_state.add(new_spot)
            elif grid[new_spot] == '^':
                new_state.add(new_spot + DIRECTIONS.LEFT.value)
                new_state.add(new_spot + DIRECTIONS.RIGHT.value)
                total_splits += 1
            else:
                raise ValueError(f'Unexpected symbol found at {new_spot}; {grid[new_spot]}')
        state = new_state
        row_idx += 1

    return total_splits

@cache
def solutions_from_point(grid, start):
    n_rows, n_cols = grid.dims()

    current = start
    row_idx = start.row + 1

    total_splits = 0
    while row_idx < n_rows :
        new_spot = current + DIRECTIONS.DOWN.value
        if grid[new_spot] == '.' :
            current = new_spot
        elif grid[new_spot] == '^' :
            return (solutions_from_point(grid, new_spot + DIRECTIONS.LEFT.value)
                    + solutions_from_point(grid, new_spot + DIRECTIONS.RIGHT.value))
        else :
            raise ValueError(f'Unexpected symbol found at {new_spot}; {grid[new_spot]}')
        row_idx += 1

    return 1

def main2_impl(tuple_):
    grid = Grid(tuple_)
    start = grid.find('S')

    return solutions_from_point(grid, start)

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
