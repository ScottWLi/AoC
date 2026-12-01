from utils.utils import read_file
from collections import Counter

import logging

logger = logging.getLogger(__name__)


def main1_impl(tuple_, reverse=True):
    ctr = Counter(tuple_)
    ordered_ctr = sorted(ctr.items(), key=lambda x: x[1], reverse = reverse)

    product = 1

    for k, v in ordered_ctr[:3]:
        product *= k

    return product

def main2_impl(tuple_):
    return main1_impl(tuple_, reverse=False)

def main1(file):
    file_tuple = read_file(file, int)

    return main1_impl(file_tuple)

def main2(file):
    file_tuple = read_file(file, int)

    return main2_impl(file_tuple)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    pass

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
