from utils.utils import read_file
import logging
from functools import cache
import numpy as np

logger = logging.getLogger(__name__)

def main1_impl(tuple_):
    seed = tuple_[0][6:]
    start = int(tuple_[1][16:])
    length = int(tuple_[2][17:])

    string = seed

    N = 1
    while len(string) < (start + length):
        additional = string[N - 1 : 2 * N - 1]
        string += additional[::-1]
        N += 1

    return string[start - 1 : start - 1 + length]

def triangle_number(n):
    return n * (n + 1) // 2


def get_triangular_step(index, seed_length):
    number = index - seed_length

    if number == 1:
        return (1, 0)

    n = np.ceil(-1/2 + np.sqrt(1/4 + 2 * number)) - 1

    if not (number > triangle_number(n)) or not (number <= triangle_number(n + 1)):
        raise ValueError(f'Expected {number} to be bounded by {n} and {n+1} triangle numbers with value {triangle_number(n)} and {triangle_number(n + 1)}')

    return n + 1, number - triangle_number(n) - 1

def get_N_indices(N):
    """Inclusive"""
    return (N, 2 * N - 1)

def get_letter(index, seed):
    if index <= len(seed):
        return seed[int(index) - 1]

    n, offset = get_triangular_step(index, len(seed))

    start, end = get_N_indices(n)

    new_index = end - (offset)

    return get_letter(new_index, seed)


def main2_impl(tuple_):
    seed = tuple_[0][6:]
    start = int(tuple_[1][16:]) + 100000000000000
    length = int(tuple_[2][17:])

    string = ""

    for index in range(start, start + length):
    # for index in range(1, 100):
        string += get_letter(index, seed)

    return string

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

# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeaccedceacbedeaccbedceacbedeaaacbedceacbedecca
# 000001223334444555556666677777
#
# Letter = 50
#
# start = 5
#
# 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + ..
# 1, 3, 6, 10, 15, 21, 28, 36, 45, 55, ...
#
# 6 is from step 1
# 7, 8 from step 2
#
#
# 18
# number is 13
# 4th triangle number is 10
# 3rd last (13 - 10) into N = 5 (from 9 -> 5)
#
# index 7
# if index is less than or equal to len(seed)
# return index - 1
#
# 17
# number is 12
# 4th triangle number is 10
# 2nd last (12 - 10) into N = 5 (from 9 -> 5)
# index 6
#
# 1 -> (1, 0)
# 2 -> (2, 0)
# 3 -> (2, 1)
# 4 -> (3, 0)
# 5 -> (3, 1)
# 6 -> (3, 2)
# 7
# 8
#
# 1
# 3
# 6
# part 1, part2
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeaccedceacbedeaccbedceacbedeaaacbedceacbedeccaacbedceacbededccaacbedceacbecbedccaacbedceacbedcbedccaacbedceaccaedcbedccaacbedceadccaedcbedccaacbedcebedccaedcbedccaacbedcebbedccaedcbed
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc