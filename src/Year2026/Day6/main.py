from utils.utils import read_file, Coordinate, GridPointer, DIRECTIONS
import logging
from collections import defaultdict, UserDict
from itertools import combinations

logger = logging.getLogger(__name__)


def parse_line(line_str):
    start, connections = line_str.split('-')
    connection_set = set(int(number) for number in connections.split(','))

    return int(start), connection_set


def find_distance_to_point(connection_map, size, node, main_point):
    seen = {node: 0}

    queue = list(connection_map[node])

    for i in range(1, size * 2):
        new_queue = []
        for connection in queue:
            if connection in seen:
                continue

            seen[connection] = i
            new_queue.extend(connection_map[connection])

            if connection == main_point:
                return {main_point : i}

        queue = new_queue

    raise ValueError('Should not have got here - find distance to point')


def decompose_distances(distance_1,
                        distance_2,
                        size,
                        corner_orientation_vector,
                        into_region_vector):
    into_valid_region = (distance_1 + distance_2 - size) // 2
    along_corners = distance_1 - into_valid_region

    return along_corners * corner_orientation_vector.value, into_valid_region * into_region_vector.value


def main1_impl(tuple_):
    connection_map = defaultdict(set)

    for line in tuple_:
        start, connections = parse_line(line)

        connection_map[start] = connection_map[start].union(connections)

        for connection in connections:
            connection_map[connection].add(start)

    sorted_keys = sorted(connection_map.keys())

    size = 0
    for i in range(len(sorted_keys)):
        if i * i == len(sorted_keys):
            size = i
            break

    logger.info(f'Finished creating connections: {len(sorted_keys)} with size {size}')

    corners = []
    for key, item in connection_map.items():
        if len(item) == 2:
            corners.append(key)

    candidates = set()
    for node in corners:
        seen = {node: 0}
        queue = list(connection_map[node])

        distance = 1
        while distance < ((size - 1)):
            new_queue = []
            for connection in queue:
                if connection in seen:
                    continue

                seen[connection] = distance
                new_queue.extend(connection_map[connection])

            queue = new_queue
            distance += 1

        if not candidates:
            candidates = set(queue)
        else:
            candidates = candidates.intersection(queue)

    if len(candidates) == 1:
        return list(candidates)[0]

    raise ValueError(f'Found strange candidates: {candidates=}')

def main2_impl(tuple_):
    connection_map = defaultdict(set)

    for line in tuple_:
        start, connections = parse_line(line)

        connection_map[start] = connection_map[start].union(connections)

        for connection in connections:
            connection_map[connection].add(start)

    sorted_keys = sorted(connection_map.keys())

    size = 0
    for i in range(len(sorted_keys)):
        if i * i == len(sorted_keys):
            size = i
            break

    logger.info(f'Finished creating connections: {len(sorted_keys)} with size {size}')

    corners = []
    for key, item in connection_map.items():
        if len(item) == 2:
            corners.append(key)

    if find_distance_to_point(connection_map, size, corners[0], corners[1])[corners[1]] == size:
        second_corner = corners[1]
    else:
        second_corner = corners[2]

    corners_to_use = [corners[0], second_corner]

    main_points = 2026
    key_points = [1, 2, 3, main_points]
    distance_dict = {}

    for corner in corners_to_use:
        distance_dict_for_node = {}
        for node in key_points:
            distance_dict_for_node.update(find_distance_to_point(connection_map, size, corner, node))
        distance_dict[corner] = distance_dict_for_node

    ORIENTATIONS = [
        (DIRECTIONS.UP, DIRECTIONS.RIGHT),
        (DIRECTIONS.UP, DIRECTIONS.LEFT),
        (DIRECTIONS.DOWN, DIRECTIONS.RIGHT),
        (DIRECTIONS.DOWN, DIRECTIONS.LEFT),
        (DIRECTIONS.RIGHT, DIRECTIONS.UP),
        (DIRECTIONS.RIGHT, DIRECTIONS.DOWN),
        (DIRECTIONS.LEFT, DIRECTIONS.UP),
        (DIRECTIONS.LEFT, DIRECTIONS.DOWN),
    ]

    logger.debug(distance_dict)

    # 29, 43
    LOCATIONS = {
        1: Coordinate(47,30),
        2: Coordinate(29,59),
        3: Coordinate(56,35)
    }
    # LOCATIONS = {
    #     1: Coordinate(11,20),
    #     2: Coordinate(10,22),
    #     3: Coordinate(12,20)
    # }

    for corner_orientation, valid_region in ORIENTATIONS:
        along_corners_vector, valid_region_vector = decompose_distances(
            distance_dict[corners_to_use[0]][1],
            distance_dict[corners_to_use[1]][1],
            size,
            corner_orientation,
            valid_region
        )

        corner_1_coordinate = LOCATIONS[1] - valid_region_vector - along_corners_vector

        along_corners_vector_2, valid_region_vector_2 = decompose_distances(
            distance_dict[corners_to_use[0]][2],
            distance_dict[corners_to_use[1]][2],
            size,
            corner_orientation,
            valid_region
        )

        if corner_1_coordinate + along_corners_vector_2 + valid_region_vector_2 != LOCATIONS[2]:
            continue

        along_corners_vector_3, valid_region_vector_3 = decompose_distances(
            distance_dict[corners_to_use[0]][3],
            distance_dict[corners_to_use[1]][3],
            size,
            corner_orientation,
            valid_region
        )

        if corner_1_coordinate + along_corners_vector_3 + valid_region_vector_3 != LOCATIONS[3]:
            continue

        along_corners_vector_m, valid_region_vector_m = decompose_distances(
            distance_dict[corners_to_use[0]][main_points],
            distance_dict[corners_to_use[1]][main_points],
            size,
            corner_orientation,
            valid_region
        )

        return corner_1_coordinate + along_corners_vector_m + valid_region_vector_m

    raise ValueError("Shouldn't have got here...")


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


#
#
#
#
#
#
#
