from utils.utils import read_file, Coordinate
import logging
import re
import numpy as np

logger = logging.getLogger(__name__)

def parse_line(line):

    return line.split(' is ')

def parse_coordinates(first, second):
    if first[0] == '-':
        rows = -int(first[1:])
    else:
        rows = int(first)

    if second[0] == '-':
        columns = -int(second[1:])
    else:
        columns = int(second)

    return Coordinate(rows, columns)


def main1_impl(tuple_):

    instructions_dict = dict(parse_line(line) for line in tuple_)

    start = 'SHOVEL'

    queue = [start]
    locations_dict = {}

    while queue:
        item = queue.pop()
        instruction = instructions_dict[item]

        if 'at' in instruction:
            match = re.search(r"at (\d+),(\d+)", instruction)

            first, second = match.groups()
            first_int, second_int = int(first), int(second)

            locations_dict[item] = Coordinate(first_int, second_int)
        elif 'between' in instruction:
            match = re.search(r"between ([A-Z]+) and ([A-Z]+)", instruction)

            first, second = match.groups()

            if first not in locations_dict or second not in locations_dict:
                queue.append(item)
                if first not in locations_dict:
                    queue.append(first)
                if second not in locations_dict:
                    queue.append(second)
            else:
                locations_dict[item] = (locations_dict[first] + locations_dict[second]) / 2
        elif 'from' in instruction:
            match = re.search(r"([+-]\d+),([+-]\d+) from ([A-Z]+)", instruction)

            first, second, location = match.groups()

            if location not in locations_dict:
                queue.append(item)
                queue.append(location)
            else:
                coordinate = parse_coordinates(first, second)
                locations_dict[item] = locations_dict[location] + coordinate
        else:
            raise ValueError(f'Unexpected instruction: {instruction}')

    logger.debug(f'locations_dict: {locations_dict}')

    return locations_dict['SHOVEL']

def main2_impl(tuple_):
    unique_locations = set()
    for line in tuple_:
        key, instruction = parse_line(line)
        unique_locations.add(key)
        if 'between' in instruction:
            match = re.search(r"between ([A-Z]+) and ([A-Z]+)", instruction)

            first, second = match.groups()

            unique_locations.update((first, second))
        elif 'from' in instruction:
            match = re.search(r"([+-]\d+),([+-]\d+) from ([A-Z]+)", instruction)

            first, second, location = match.groups()

            unique_locations.add(location)
        elif 'at' in instruction:
            pass
        else:
            raise ValueError(f'Unexpected instruction: {instruction}')

    unique_locations_indices = {key: index for index, key in enumerate(unique_locations)}

    base_vector = [0 for i in range(len(unique_locations_indices))]

    matrix = []
    x_values = []
    y_values = []

    for line in tuple_:
        key, instruction = parse_line(line)

        matrix_row = base_vector.copy()

        if 'at' in instruction:
            match = re.search(r"at (\d+),(\d+)", instruction)

            first, second = match.groups()
            first_int, second_int = int(first), int(second)

            matrix_row[unique_locations_indices[key]] = 1
            x_values.append(first_int)
            y_values.append(second_int)
        elif 'between' in instruction:
            match = re.search(r"between ([A-Z]+) and ([A-Z]+)", instruction)

            first, second = match.groups()

            matrix_row[unique_locations_indices[key]] = -2
            matrix_row[unique_locations_indices[first]] = 1
            matrix_row[unique_locations_indices[second]] = 1

            x_values.append(0)
            y_values.append(0)

        elif 'from' in instruction:
            match = re.search(r"([+-]\d+),([+-]\d+) from ([A-Z]+)", instruction)

            first, second, location = match.groups()

            coordinate = parse_coordinates(first, second)

            x_values.append(coordinate.row)
            y_values.append(coordinate.column)

            matrix_row[unique_locations_indices[key]] = 1
            matrix_row[unique_locations_indices[location]] = -1
        else:
            raise ValueError(f'Unexpected instruction: {instruction}')

        matrix.append(matrix_row)

    np_matrix = np.array(matrix)

    solved_x_values = np.linalg.lstsq(np_matrix, x_values)
    solved_y_values = np.linalg.lstsq(np_matrix, y_values)

    CONCERN = 'X'
    index = unique_locations_indices[CONCERN]

    return Coordinate(solved_x_values[0][index], solved_y_values[0][index])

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
