from utils.utils import read_file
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

def min_repeats(line):

    length = len(line)
    for loop_size in range(1, length):
        n_loops = length // loop_size
        if length % loop_size != 0:
            n_loops += 1
        taken = {}
        check_works = True
        for loop_idx in range(n_loops):
            if check_works:
                for char_idx in range(loop_size):
                    idx = loop_idx * loop_size + char_idx
                    if idx == length:
                        return loop_size

                    current_char = line[idx]
                    if current_char == "?":
                        continue

                    if char_idx in taken:
                        if taken[char_idx] != line[idx]:
                            check_works = False
                            break
                    else:
                        taken[char_idx] = line[idx]
        if check_works:
            return loop_size

    return length

def main1_impl(tuple_):
    total = 0
    for line in tuple_:
        ret = min_repeats(line)
        total += ret
        print(ret)
    return total

def main2_impl(tuple_):
    line = ''.join(tuple_)

    return min_repeats(line)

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
