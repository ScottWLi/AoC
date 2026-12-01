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

def get_total_paths(source, connections):
    if 'out' in connections[source]:
        return 1
    else:
        return sum(get_total_paths(output, connections) for output in connections[source])

def main1_impl(tuple_):
    connections = {}
    for row in tuple_:
        origin, outputs = row.split(': ')
        connections[origin] = set(outputs.split())

    return get_total_paths('you', connections)


class Graph:
    def __init__(self, connections):
        self.connections = connections

    @cache
    def get_visited_nodes(self, source, sink):
        outputs = self.connections[source]

        if "out" in outputs and sink != "out":
            return 0
        if sink in outputs:
            return 1

        return sum(self.get_visited_nodes(out, sink) for out in outputs)


def main2_impl(tuple_):
    connections = {}
    for row in tuple_ :
        origin, outputs = row.split(': ')
        connections[origin] = set(outputs.split())

    graph = Graph(connections)

    total_valid = 0
    return  graph.get_visited_nodes('svr', 'fft') * graph.get_visited_nodes('fft', 'dac') *  graph.get_visited_nodes('dac', 'out')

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
