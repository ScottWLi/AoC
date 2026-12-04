from utils.utils import read_file
from collections import Counter
import logging

logger = logging.getLogger(__name__)

LOCATIONS = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

letters = ['r', 'v', 'b', 'g', 'y', 'o']

def main1_impl(tuple_):
    sequence = tuple_[0]

    distance = 0
    curr = 'r'
    for char in sequence:
        if char == curr:
            distance += 6
        else:
            distance += (LOCATIONS[char] - LOCATIONS[curr]) % 6
            curr = char

    return distance

def main2_impl(tuple_):
    counts = Counter(tuple_[0])

    logger.debug(counts)

    distance = 0
    current = 'r'

    for letter in letters:
        if letter not in counts:
            continue

        logger.debug(f"Current letter: {letter}")
        additional = (LOCATIONS[letter] - LOCATIONS[current]) % 6
        if additional == 0:
            additional = 6

        distance += additional
        distance += 6 * (counts[letter] - 1)
        current = letter

    return distance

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
