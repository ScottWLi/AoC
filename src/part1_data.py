from setup_day import MODULE, DATA_PATH, setup_logging
import logging

if __name__ == '__main__':
    setup_logging(level=logging.DEBUG)
    print(MODULE.main1(DATA_PATH))
