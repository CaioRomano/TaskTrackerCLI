from pathlib import Path
from enum import StrEnum


JSON_FILENAME = 'tasks.json'
JSON_FILE_PATH = Path(__file__).parent / JSON_FILENAME

class TaskStatus(StrEnum):
    TODO = 'todo'
    IN_PROGRESS = 'in-progress'
    DONE = 'done'
