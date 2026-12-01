from utils.utils import read_file, Grid, Coordinate, DIRECTIONS
from collections import Counter
from utils.logging import logger
from bisect import bisect_left
from functools import cache
from math import prod
from itertools import combinations
from typing import NamedTuple

class Coordinate3(NamedTuple):
    x: int
    y: int
    z: int

    def distance(self, other):
        return (self.x - other.x)**2 + (self.y - other.y)**2 + (self.z - other.z)**2

def main1_impl(tuple_):
    coordinates = []

    for row in tuple_:
        x, y, z = row.split(',')
        coordinates.append(Coordinate3(int(x), int(y), int(z)))

    coordinate_distances = {}
    for coord1, coord2 in combinations(coordinates, 2):
        coordinate_distances[(coord1, coord2)] = coord1.distance(coord2)

    points_to_circuits = dict()

    connections = 0
    for (coord1, coord2), _ in sorted(coordinate_distances.items(), key=lambda x: x[1]):
        if connections == 1000:
            break
        if coord1 not in points_to_circuits and coord2 not in points_to_circuits:
            new_circuit = {coord1, coord2}
            points_to_circuits[coord1] = new_circuit
            points_to_circuits[coord2] = new_circuit
        elif coord1 in points_to_circuits and coord2 in points_to_circuits:
            if points_to_circuits[coord1] is not points_to_circuits[coord2]:
                points_to_circuits[coord1].update(points_to_circuits[coord2])
                for key in points_to_circuits[coord2]:
                    points_to_circuits[key] = points_to_circuits[coord1]
        else:
            if coord1 in points_to_circuits:
                points_to_circuits[coord1].add(coord2)
                points_to_circuits[coord2] = points_to_circuits[coord1]
            else:
                points_to_circuits[coord2].add(coord1)
                points_to_circuits[coord1] = points_to_circuits[coord2]
        connections += 1

    unique_circuits = {frozenset(circuit) for circuit in points_to_circuits.values()}

    largest = list(reversed(sorted(len(unique_circuit) for unique_circuit in unique_circuits)))
    logger.debug(largest)

    return prod(largest[:3])

def main2_impl(tuple_):

    coordinates = []

    for row in tuple_:
        x, y, z = row.split(',')
        coordinates.append(Coordinate3(int(x), int(y), int(z)))

    coordinate_distances = {}
    for coord1, coord2 in combinations(coordinates, 2):
        coordinate_distances[(coord1, coord2)] = coord1.distance(coord2)

    points_to_circuits = dict()

    for (coord1, coord2), _ in sorted(coordinate_distances.items(), key=lambda x: x[1]):
        if coord1 not in points_to_circuits and coord2 not in points_to_circuits:
            new_circuit = {coord1, coord2}
            points_to_circuits[coord1] = new_circuit
            points_to_circuits[coord2] = new_circuit
        elif coord1 in points_to_circuits and coord2 in points_to_circuits:
            if points_to_circuits[coord1] is not points_to_circuits[coord2]:
                points_to_circuits[coord1].update(points_to_circuits[coord2])
                for key in points_to_circuits[coord2]:
                    points_to_circuits[key] = points_to_circuits[coord1]
        else:
            if coord1 in points_to_circuits:
                points_to_circuits[coord1].add(coord2)
                points_to_circuits[coord2] = points_to_circuits[coord1]
            else:
                points_to_circuits[coord2].add(coord1)
                points_to_circuits[coord1] = points_to_circuits[coord2]

        if len(points_to_circuits[coord1]) == len(coordinates):
            return coord1.x * coord2.x

    raise ValueError('Did not expect to get here')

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
