from utils.utils import read_file, Grid, Coordinate, DIRECTIONS, GridPointer
from collections import Counter
from utils.logging import logger
from bisect import bisect_left
from functools import cache
from math import prod
from itertools import combinations, pairwise
from typing import NamedTuple

def main1_impl(tuple_):
    coordinates = []

    for row in tuple_:
        col, row = row.split(',')
        coordinates.append(Coordinate(int(row), int(col)))

    max_area = 0
    for coord_1, coord_2 in combinations(coordinates, 2):
        diff = coord_2 - coord_1
        area = (abs(diff.row) + 1) * (abs(diff.column) + 1)

        max_area = max(area, max_area)

    return max_area

def get_direction(coord_before, coord_after):
    diff = coord_after - coord_before

    if diff.row != 0 and diff.column != 0:
        raise ValueError('Not in line')
    if diff.row == 0 and diff.column == 0:
        raise ValueError('Same points unsupported')

    if diff.row == 0:
        if diff.column > 0:
            return DIRECTIONS.RIGHT
        else:
            return DIRECTIONS.LEFT
    else:
        if diff.row > 0:
            return DIRECTIONS.DOWN
        else:
            return DIRECTIONS.UP

    raise ValueError('Should never get here')

def is_horizontal(start_1, start_2):
    if start_1.row == start_2.row:
        return True

    return False

def rectangle_is_intersected_by(box_1, box_2, line_1, line_2):


    line_is_horizontal = is_horizontal(line_1, line_2)

    min_col, max_col = sorted((box_1.column, box_2.column))
    min_row, max_row = sorted((box_1.row, box_2.row))

    if line_is_horizontal:
        line_start_col, line_end_col = sorted((line_1.column, line_2.column))
        return (line_1.row > min_row) and (line_1.row < max_row) and (line_start_col < max_col) and (line_end_col > min_col)
    else:
        line_start_row, line_end_row = sorted((line_1.row, line_2.row))
        return (line_1.column > min_col) and (line_1.column < max_col) and (line_start_row < max_row) and (
                    line_end_row > min_row)

def turn_value(direction_before, direction_after):
    if direction_before not in DIRECTIONS.simple_directions() or direction_after not in DIRECTIONS.simple_directions():
        raise ValueError('Not supported')

    if direction_before == DIRECTIONS.UP:
        if direction_after == DIRECTIONS.RIGHT:
            return 1
        elif direction_after == DIRECTIONS.LEFT:
            return -1
    elif direction_before == DIRECTIONS.RIGHT:
        if direction_after == DIRECTIONS.DOWN :
            return 1
        elif direction_after == DIRECTIONS.UP :
            return -1
    elif direction_before == DIRECTIONS.DOWN:
        if direction_after == DIRECTIONS.LEFT :
            return 1
        elif direction_after == DIRECTIONS.RIGHT :
            return -1
    elif direction_before == DIRECTIONS.LEFT:
        if direction_after == DIRECTIONS.UP :
            return 1
        elif direction_after == DIRECTIONS.DOWN :
            return -1

    raise ValueError(f'Unexpected combination {direction_before}, {direction_after}')

def invert_bool(original_bool, inversion_flag):
    original_bool = not original_bool if inversion_flag else original_bool

    return original_bool

def is_potential_rectangle_clockwise(coord, before_direction, direction, potential_coordinate):
    """Assume we are clockwise parity, so RHS is inside the square"""
    if before_direction == DIRECTIONS.UP:
        if direction == DIRECTIONS.RIGHT:
            return ((potential_coordinate.row >= coord.row) and (potential_coordinate.column >= coord.column))
        elif direction == DIRECTIONS.LEFT:
            return not ((potential_coordinate.row > coord.row) and (potential_coordinate.column < coord.column))
    if before_direction == DIRECTIONS.RIGHT:
        if direction == DIRECTIONS.DOWN:
            return ((potential_coordinate.row >= coord.row) and (potential_coordinate.column <= coord.column))
        elif direction == DIRECTIONS.UP:
            return not ((potential_coordinate.row < coord.row) and (potential_coordinate.column < coord.column))
    if before_direction == DIRECTIONS.DOWN:
        if direction == DIRECTIONS.LEFT:
            return ((potential_coordinate.row <= coord.row) and (potential_coordinate.column <= coord.column))
        elif direction == DIRECTIONS.RIGHT:
            return not ((potential_coordinate.row > coord.row) and (potential_coordinate.column < coord.column))
    if before_direction == DIRECTIONS.LEFT:
        if direction == DIRECTIONS.UP:
            return ((potential_coordinate.row >= coord.row) and (potential_coordinate.column <= coord.column))
        elif direction == DIRECTIONS.DOWN:
            return not ((potential_coordinate.row > coord.row) and (potential_coordinate.column > coord.column))

    raise ValueError('Unexpected Combination')


def is_potential_rectangle(coord, before_direction, direction, potential_coordinate, clockwise=True):
    return invert_bool(is_potential_rectangle_clockwise(coord,before_direction,direction,potential_coordinate), not clockwise)


def main2_impl(tuple_):
    coordinates = []

    for row in tuple_ :
        col, row = row.split(',')
        coordinates.append(Coordinate(int(row), int(col)))

    grid_pointing_to = {}

    coordinates_temp = coordinates.copy()
    coordinates_temp.append(coordinates[0])
    for coord_before, coord_after in pairwise(coordinates_temp):
        direction = get_direction(coord_before, coord_after)
        grid_pointing_to[coord_before] = direction

    grid_pointers_coming_from = {}
    for idx, coordinate in enumerate(coordinates):
        if idx == 0:
            direction_from = grid_pointing_to[coordinates[-1]]
        else:
            direction_from = grid_pointing_to[coordinates[idx - 1]]
        grid_pointers_coming_from[coordinate] = direction_from

    total_rotation = 0
    for coordinate in coordinates:
        total_rotation += turn_value(grid_pointers_coming_from[coordinate], grid_pointing_to[coordinate])

    if total_rotation not in {-4, 4}:
        raise ValueError(f"Unexpected total rotation value {total_rotation}")
    clockwise = total_rotation == 4

    max_area = 0

    for coord_1, coord_2 in combinations(coordinates, 2):
        if not is_potential_rectangle_clockwise(coord_1,
                                            grid_pointers_coming_from[coord_1],
                                            grid_pointing_to[coord_1],
                                            coord_2):
            continue
        intersected = False
        for coord_before, coord_after in pairwise(coordinates_temp) :
            if rectangle_is_intersected_by(coord_1, coord_2, coord_before, coord_after):
                intersected = True
                break
        if not intersected:
            diff = coord_2 - coord_1
            area = (abs(diff.row) + 1) * (abs(diff.column) + 1)
            max_area = max(area, max_area)

    return max_area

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
