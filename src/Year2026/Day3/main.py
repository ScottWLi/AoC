from utils.utils import read_file, Grid, Coordinate
import logging

logger = logging.getLogger(__name__)

def main1_impl(tuple_):
    grid = Grid(tuple_)

    n_rows, n_cols = grid.dims()
    if n_rows != n_cols:
        raise ValueError(f"Did not expect {n_rows=} to be different from {n_cols=}")

    count = 0
    n = n_rows
    for row_idx in range(n - 1):
        for col_idx in range(n - 1):
            coordinate = Coordinate(row_idx, col_idx)
            if grid[coordinate] != '#':
                continue

            max_size = n - max(row_idx, col_idx)

            for size in range(1, max_size):
                if all((grid[coordinate + Coordinate(size, 0)] == '#',
                        grid[coordinate + Coordinate(0, size)] == '#',
                        grid[coordinate + Coordinate(size, size)] == '#')):
                    count += 1

    return count

def main2_impl(tuple_):
    grid = Grid(tuple_)

    n_rows, n_cols = grid.dims()
    if n_rows != n_cols:
        raise ValueError(f"Did not expect {n_rows=} to be different from {n_cols=}")

    count = 0
    n = n_rows
    for row_idx in range(n - 1):
        for col_idx in range(n - 1):
            coordinate = Coordinate(row_idx, col_idx)
            max_size = n - max(row_idx, col_idx)

            for size in range(1, max_size):
                for rotation_offset in range(0, size):
                    if all((grid[coordinate + Coordinate(0, rotation_offset)] == '#',
                            grid[coordinate + Coordinate(size - rotation_offset, 0)] == '#',
                            grid[coordinate + Coordinate(rotation_offset, size)] == '#',
                            grid[coordinate + Coordinate(size, size - rotation_offset)] == '#')):
                        count += 1

    return count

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
