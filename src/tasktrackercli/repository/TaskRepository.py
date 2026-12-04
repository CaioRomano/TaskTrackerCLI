"""
JSON file implementation of the task repository.
"""

from tasktrackercli.repository.Repository import Repository
from tasktrackercli.constants import JSON_FILE_PATH, TaskStatus
from pathlib import Path
import json
from datetime import datetime
from operator import itemgetter


class TaskRepository(Repository):
    """
    Store and manage tasks in a JSON file.
    """
    # Path to the JSON file where tasks are stored.
    JSON_FILE_PATH: Path = JSON_FILE_PATH

    def setup(self) -> None:
        """
        Set up the repository by creating the JSON file where tasks are stored.
        """
        self._create_json_file()

    def _create_json_file(self) -> None:
        """
        Create the JSON file with an empty task list.

        Does nothing if the file already exists. Prints an error message
        if the file cannot be created.
        """
        if self.JSON_FILE_PATH.exists():
            return
        else:
            try:
                with open(self.JSON_FILE_PATH, 'w', encoding='utf-8') as f:
                    f.write(json.dumps([]))
            except IOError as err:
                print(f'{err} - Error in creating json file!')

    def get_by_status(self, status: str) -> list[dict] | list:
        """
        Get the tasks with the given status.

        :param status: The status to filter by, one of the values
            of ``TaskStatus``.
        :return: The tasks with the given status, or an empty list if none is
            found. Returns ``[{}]`` if a task has no ``'status'`` key.
        """
        list_tasks = []
        json_data = self.get_all()

        try:
            for data in json_data:
                if data['status'] == status and status in TaskStatus:
                    list_tasks.append(data)
        except KeyError as err:
            print(f'{err} - Error: "status" key not found. The JSON file may be empty!')
            return [{}]
        else:
            return list_tasks

    def _get_task_index_by_id(self, id_task: int) -> int | None:
        """
        Get the position of a task in the stored task list.

        :param id_task: The ID of the task.
        :return: The index of the task, or ``None`` if it is not found.
        """
        json_data = self.get_all()

        try:
            if json_data:
                for idx in range(len(json_data)):
                    if json_data[idx]['id'] == id_task:
                        return idx
        except IndexError as err:
            print(f"{err} - Error: The JSON file may be empty!")
            return None
        except KeyError as err:
            print(f'{err} - Error: "id" key not found. The JSON file may be empty!')
            return None



    def get_all(self) -> list[dict]:
        """
        Get all stored tasks.

        Creates the JSON file if it does not exist.

        :return: All stored tasks, or an empty list if the file did not exist.
        """
        try:
            with open(self.JSON_FILE_PATH, 'r', encoding='utf-8') as json_file:
                json_data = json.load(json_file)

        except FileNotFoundError as err:
            print(f'{err} - File does not exist')
            self._create_json_file()
            return []
        else:
            return json_data

    def add(self, description: str) -> None:
        """
        Add a new task and print its ID.

        :param description: The description of the new task.
        """
        id_task = self._get_next_id_task()

        json_data = self.get_all()

        with open(self.JSON_FILE_PATH, 'w', encoding='utf-8') as json_file:
            timestamp = str(datetime.now())
            new_task = [
                {
                    'id': id_task,
                    'description': description,
                    'status': 'todo',
                    'createdAt': timestamp,
                    'modifiedAt': timestamp
                }
            ]

            json_data.extend(new_task)
            json.dump(json_data, json_file, indent=4, ensure_ascii=False)

            print(f'Task added successfully (ID: {id_task})')

    def update(self, id_task: int, description: str | None = None, status: str | None = None) -> None:
        """
        Update the description or the status of an existing task.

        Also updates the modification timestamp. If both are given, only the
        description is updated. Does nothing if the task does not exist.

        :param id_task: The ID of the task to update.
        :param description: The new description of the task, if any.
        :param status: The new status of the task, if any.
        :raises KeyError: If the index of the task cannot be found.
        """
        if self._verify_id_task_exists(id_task=id_task):
            json_data = self.get_all()
            idx = self._get_task_index_by_id(id_task)

            if idx is None:
                raise KeyError(f'ID Task {id_task} not found!')
            try:
                with open(self.JSON_FILE_PATH, 'w', encoding='utf-8') as json_file:
                    if description is not None:
                        json_data[idx]['description'] = description
                    elif status is not None:
                        if status in TaskStatus:
                            json_data[idx]['status'] = status
                        else:
                            print(f'Status {status} not recognized! Update aborted!')
                    timestamp = str(datetime.now())
                    json_data[idx]['modifiedAt'] = timestamp
                    json.dump(json_data, json_file, indent=4, ensure_ascii=False)
            except KeyError as err:
                print(f'{err} - Error: "id" key not found. The JSON file may be empty.')
            except ValueError:
                with open(self.JSON_FILE_PATH, 'w', encoding='utf-8') as json_file:
                    json.dump(json_data, json_file, indent=4, ensure_ascii=False)
        return None

    def delete(self, id_task) -> None:
        """
        Delete a task.

        Does nothing if the task does not exist.

        :param id_task: The ID of the task to delete.
        """
        if self._verify_id_task_exists(id_task=id_task):
            idx = self._get_task_index_by_id(id_task)

            if idx is None:
                return None

            json_data = self.get_all()

            with open(self.JSON_FILE_PATH, 'w', encoding='utf-8') as json_file:
                json_data.pop(idx)
                json.dump(json_data, json_file, indent=4, ensure_ascii=False)

        return None

    def _get_next_id_task(self) -> int:
        """
        Get the ID for the next task.

        :return: The highest stored ID plus one, or ``1`` if there are no tasks.
        """
        json_data = self.get_all()
        max_id_task = 1
        try:
            if json_data:
                max_id_task = max(json_data, key=itemgetter('id'))['id'] + 1
        except ValueError as err:
            print(f'{err} - Error in retrieving next id task!')
        finally:
            return max_id_task

    def _verify_id_task_exists(self, id_task: int) -> bool:
        """
        Check whether a task with the given ID exists.

        :param id_task: The ID of the task.
        :return: ``True`` if the task exists, ``False`` otherwise.
        """
        json_data = self.get_all()
        try:
            if len(json_data) != 0:
                for data in json_data:
                    if data['id'] == id_task:
                        return True

        except KeyError as err:
            print(f'{err} - Error: "id" key not found. The JSON file may be empty.')
            return False
        else:
            return False
