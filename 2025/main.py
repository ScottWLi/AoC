from pathlib import PurePath
import logging

from Day12.main import main1, main2

def setup_logging(level=logging.INFO):
    logger = logging.getLogger()
    logger.setLevel(level)

    # Avoid duplicate handler setup when main() is called repeatedly
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            "%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

if __name__ == '__main__':
    day = 12

    setup_logging(level=logging.DEBUG)

    example = 'example.txt'
    data = 'data.txt'

    example_path = PurePath(f'Day{day}', example)
    data_path = PurePath(f'Day{day}', data)

    print(main1(data_path))
