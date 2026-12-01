from pathlib import Path
import logging

from Year2026.Day1.main import main1, main2

logger = logging.getLogger()

def setup_logging(level=logging.INFO):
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
    year = 2026
    day = 1

    setup_logging(level=logging.DEBUG)

    example = 'example.txt'
    data = 'data.txt'

    example_path = Path("Year" + str(year), f'Day{day}', example).resolve()
    data_path = Path("Year" + str(year), f'Day{day}', data).resolve()

    print(main2(data_path))
