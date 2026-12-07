from setup_day import MODULE, EXAMPLE_PATH, setup_logging
import logging

if __name__ == '__main__':
    setup_logging(level=logging.DEBUG)
    print(MODULE.main2(EXAMPLE_PATH))
