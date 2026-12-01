from tasktrackercli.repository.repository import Repository
from tasktrackercli.constants import JSON_FILE_PATH, TaskStatus
from pathlib import Path
import json
from datetime import datetime
from operator import itemgetter


def create_formatted_tasks(tasks: list[dict]) -> str | None:
    try:
        if len(tasks) != 0:
            formatted_list_task = json.dumps(tasks, indent=4, ensure_ascii=False)
            return formatted_list_task
    except Exception as err:
        print(f'{err} - Error in creating formatted tasks!')
        return None
    else:
        return None


class TaskRepository(Repository):
    JSON_FILE_PATH: Path = JSON_FILE_PATH

    def create_json_file(self) -> None:
        """
        Responsible for creating the JSON file that stores the tasks.
        """
        if self.JSON_FILE_PATH.exists():
            print('File already exists!')
        else:
            print('Creating file...')
            try:
                with open(self.JSON_FILE_PATH, 'w', encoding='utf-8') as f:
                    f.write(json.dumps([]))
            except IOError as err:
                print(f'{err} - Error in creating json file!')
            else:
                print('File created!')

    def get_by_status(self, status: str) -> list[dict] | list:
        """
        Retrieve all tasks matching a specific status.

        :param status: Status filter to search for. Accepted values are ``'todo'``, ``'in-progress'`` or ``'done'``.
        :return: A list of task dictionaries that match the given status. Returns an empty list if none are found.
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
        Get a task by ID and returns the index of the task

        :param id_task: ID task
        :return: int or None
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
        Responsible for retrieving all tasks

        :return: List of tasks
        """
        try:
            with open(self.JSON_FILE_PATH, 'r', encoding='utf-8') as json_file:
                json_data = json.load(json_file)

        except FileNotFoundError as err:
            print(f'{err} - File does not exist')
            self.create_json_file()
            return []
        else:
            return json_data

    def add(self, description: str) -> None:
        """
        Responsible for adding a task to the repository

        :param description: Description of the task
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
            print(f'ID Task {id_task} added!')

    def update(self, id_task: int, **kwargs) -> None:
        """
        Responsible for updating an existing task's attributes and refreshes its modification timestamp.

        :param id_task: Unique identifier of the task to be updated
        :param kwargs: Task fields to update. Supported keys:
            - **description** (*str*): New description text for the task.
            - **status** (*str*): New status value for the task.
        """
        if self._verify_id_task_exists(id_task=id_task):
            json_data = self.get_all()
            idx = self._get_task_index_by_id(id_task)

            if idx is None:
                raise KeyError(f'ID Task {id_task} not found!')

            try:
                with open(self.JSON_FILE_PATH, 'w', encoding='utf-8') as json_file:

                    if 'description' in kwargs:
                        json_data[idx]['description'] = kwargs['description']
                    elif 'status' in kwargs:
                        if kwargs['status'] in TaskStatus:
                            json_data[idx]['status'] = kwargs['status']
                            timestamp = str(datetime.now())
                            json_data[idx]['modifiedAt'] = timestamp
                        else:
                            print(f'Status {kwargs['status']} not recognized! Update aborted!')
                    json.dump(json_data, json_file, indent=4, ensure_ascii=False)
            except KeyError as err:
                print(f'{err} - Error: "id" key not found. The JSON file may be empty.')
            except ValueError:
                with open(self.JSON_FILE_PATH, 'w', encoding='utf-8') as json_file:
                    json.dump([], json_file, indent=4, ensure_ascii=False)
            else:
                print(f'ID Task {id_task} updated!')

    def delete(self, id_task) -> None:
        """
        Responsible for deleting a task.

        :param id_task: ID task
        """
        if self._verify_id_task_exists(id_task=id_task):
            json_data = self.get_all()
            idx = self._get_task_index_by_id(id_task)

            with open(self.JSON_FILE_PATH, 'w', encoding='utf-8') as json_file:
                if idx is None:
                    return None

                json_data.pop(idx)
                json.dump(json_data, json_file, indent=4, ensure_ascii=False)

                print(f'ID Task {id_task} deleted!')

        return None

    def _get_next_id_task(self) -> int:
        """
        Responsible for retrieving the next id task

        :return: Next ID task
        """
        json_data = self.get_all()
        set_id_task = 1
        try:
            if json_data:
                max_id_task = max(json_data, key=itemgetter('id'))['id']
                set_id_task = max_id_task + 1
        except ValueError as err:
            print(f'{err} - Error in retrieving next id task!')
        finally:
            return set_id_task

    def _verify_id_task_exists(self, id_task: int) -> bool:
        """
        Responsible for verifying the id task exists

        :param id_task: ID task
        :return: True or False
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
