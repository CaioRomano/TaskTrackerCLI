"""
Constants used across TaskTrackerCLI.
"""

from pathlib import Path
from typing import Final
from enum import StrEnum


# Name of the JSON file where tasks are stored.
JSON_FILENAME: Final = 'tasks.json'
# Path to the JSON file where tasks are stored.
JSON_FILE_PATH: Final = Path(__file__).parent / JSON_FILENAME


class TaskStatus(StrEnum):
    """
    Possible statuses of a task.
    """

    TODO = 'todo'
    IN_PROGRESS = 'in-progress'
    DONE = 'done'
