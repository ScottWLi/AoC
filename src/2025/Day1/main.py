from utils.utils import read_file
from collections import Counter

def parse(line):

    return line[0], int(line[1:])


def main1_impl(tuple_):
    parsed_input = tuple(parse(line) for line in tuple_)
    total = 0
    current = 50
    for direction, amount in parsed_input:
        multiplier = -1 if direction == 'L' else 1
        current = (current + multiplier * amount) % 100

        if current == 0:
            total += 1

    return total

def main2_impl(tuple_):
    parsed_input = tuple(parse(line) for line in tuple_)
    total = 0
    current = 50
    for direction, amount in parsed_input:
        before = current
        multiplier = -1 if direction == 'L' else 1

        current = (current + multiplier * amount)

        before_spins = before // 100
        after_spins = current // 100

        rotations = abs(after_spins - before_spins)

        total += abs(rotations)

        if multiplier == -1:
            if current % 100 == 0:
                total += 1
            if before % 100 == 0 and amount > 0:
                total -= 1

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
