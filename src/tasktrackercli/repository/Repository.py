"""
Abstract base class for task repositories.
"""

from abc import ABC, abstractmethod


class Repository(ABC):
    """
    Define the interface that every task repository must implement.
    """
    @abstractmethod
    def setup(self) -> None:
        """
        Set up the repository by creating the JSON file where tasks are stored.
        """
        raise NotImplementedError

    @abstractmethod
    def _create_json_file(self) -> None:
        """
        Create the JSON file where tasks are stored.
        """
        raise NotImplementedError

    @abstractmethod
    def get_by_status(self, status: str) -> list[dict] | list:
        """
        Get the tasks with the given status.

        :param status: The status used to filter the tasks.
        :return: The tasks with the given status.
        """
        raise NotImplementedError

    @abstractmethod
    def _get_task_index_by_id(self, id_task: int) -> int | None:
        """
        Get the position of a task in the stored task list.

        :param id_task: The ID of the task.
        :return: The index of the task.
        """
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> list[dict]:
        """
        Get all stored tasks.

        :return: All stored tasks.
        """
        raise NotImplementedError

    @abstractmethod
    def add(self, description: str) -> None:
        """
        Add a new task.

        :param description: The description of the new task.
        """
        raise NotImplementedError

    @abstractmethod
    def update(self, id_task: int, description: str | None = None, status: str | None = None) -> None:
        """
        Update an existing task.

        :param id_task: The ID of the task to update.
        :param description: The new description of the task, if any.
        :param status: The new status of the task, if any.
        """
        raise NotImplementedError

    @abstractmethod
    def delete(self, id_task: int) -> None:
        """
        Delete a task.

        :param id_task: The ID of the task to delete.
        """
        raise NotImplementedError