from utils.utils import read_file
import logging
import re

logger = logging.getLogger(__name__)

def parse_button_into_function(button_str):
    if button_str[1] == '*':
        multiplier = int(button_str[2:-1])

        def multiply_function(a):
            return str(int(a) * multiplier)

        return multiply_function
    elif button_str[1] == '/':
        divisor = int(button_str[2:-1])

        def division_function(a):
            return str(int(a) // divisor)

        return division_function
    elif match := re.search(r"\[(\d+)->(\d+)\]", button_str):
        A = match.group(1)
        B = match.group(2)

        return lambda x: x.replace(A, B)
    elif button_str == r"[oct]":
        return lambda x: format(int(x), "o")
    elif button_str == r"[bksp]":
        def backspace_function(str_):
            if len(str_) == 1:
                return '0'
            else:
                return str_[:-1]

        return backspace_function
    else:
        append_value = button_str[1:-1]
        def append_function(str_):
            if str_ == '0':
                return append_value
            else:
                return str_ + append_value

        return append_function


def main1_impl(tuple_):
    buttons = tuple_[0].split(' ')

    button_functions = [parse_button_into_function(button) for button in buttons]

    queue = ['0']
    seen = set(('0'))

    for i in range(3):
        new_queue = []

        for item in queue:
            for function in button_functions:
                ret = function(item)

                if ret not in seen:
                    seen.add(ret)
                    new_queue.append(ret)

        queue = new_queue

    total = 0

    for item in seen:
        total += int(item)

    return total


def main2_impl(tuple_):
    buttons = tuple_[0].split(' ')

    button_functions = [parse_button_into_function(button) for button in buttons]

    queue = ['0']
    seen = set(('0'))

    while queue:
        new_queue = []

        for item in queue:
            for function in button_functions:
                ret = function(item)

                if len(ret) > 4:
                    logger.debug(f"Ignoring {ret}")
                    continue

                if ret not in seen:
                    logger.debug(f"Adding {ret}")
                    seen.add(ret)
                    new_queue.append(ret)

        queue = new_queue

    total = 0

    for item in seen:
        total += int(item)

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
