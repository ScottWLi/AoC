from pathlib import Path
import logging
import shutil


import Year2026.Day1.main as MODULE
YEAR = 2026
DAY = 1

FOLDER_PATH = Path("Year" + str(YEAR), f'Day{DAY}')
TEMPLATE_PATH = Path('DayTemplate')
EXAMPLE_PATH = (FOLDER_PATH / 'example.txt').resolve()
DATA_PATH = (FOLDER_PATH / 'data.txt').resolve()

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


logger = logging.getLogger()
setup_logging()

def create_folders_for_day(source, destination):
    shutil.copytree(
        source,
        destination,
        dirs_exist_ok=False
    )


if __name__ == '__main__':
    create_folders_for_day(source=TEMPLATE_PATH, destination=FOLDER_PATH)