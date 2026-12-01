from pathlib import Path
from typing import Final
from enum import StrEnum

JSON_FILENAME: Final = 'tasks.json'
JSON_FILE_PATH: Final = Path(__file__).parent / JSON_FILENAME


class TaskStatus(StrEnum):
    TODO = 'todo'
    IN_PROGRESS = 'in-progress'
    DONE = 'done'
