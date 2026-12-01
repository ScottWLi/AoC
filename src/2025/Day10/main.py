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
    parts = row.split()
    state_part = parts[0]
    buttons_part = parts[1:-1]
    last_bit = parts[-1]

    state = list(state_part[1:-1])

    buttons = tuple(tuple(map(int, button[1:-1].split(','))) for button in buttons_part)

    last = tuple(map(int, last_bit[1:-1].split(',')))

    return state, buttons, last


def press_button(state, indices):
    for index in indices:
        if state[index] == '#':
            state[index] = '.'
        else:
            state[index] = '#'

def press_buttons(state, buttons):
    for button in buttons:
        press_button(state, button)

def play_game(final_state, buttons):
    blank_state = ['.',] * len(final_state)

    for idx in range(len(buttons)):
        for combo in combinations(buttons, idx+1):
            state = blank_state.copy()
            press_buttons(state, combo)
            if state == final_state:
                return idx + 1

def main1_impl(tuple_):
    games = [parse_row(row) for row in tuple_]

    score = 0
    for (state, buttons, last) in games:
        score += play_game(state, buttons)

    return score

def solve_game_part_2(buttons, voltages):
    n_buttons = len(buttons)
    n_voltages = len(voltages)

    # A has n voltages rows, and n_buttons columns. x is number of each buttons to press
    # if button j affects voltage i, then A[i][j] = 1
    A = np.zeros((n_voltages, n_buttons))

    for button_idx, button in enumerate(buttons):
        for voltage_loc in button:
            A[voltage_loc][button_idx] = 1

    b = np.array(voltages)

    c = np.ones(n_buttons)  # minimize sum of x
    constraints = LinearConstraint(A, b, b)  # Ax = b
    bounds = Bounds(lb=0, ub=np.inf)
    integrality = np.ones(n_buttons)

    result = milp(c, constraints=constraints, bounds=bounds, integrality=integrality)

    return int(round(result.fun))


def main2_impl(tuple_):
    games = [parse_row(row) for row in tuple_]

    score = 0
    for (state, buttons, last) in games :
        score += solve_game_part_2(buttons, last)

    return score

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
