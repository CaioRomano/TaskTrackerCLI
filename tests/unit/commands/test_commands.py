import unittest
from unittest.mock import MagicMock
from tests.constants import TaskStatus
from tasktrackercli.repository.TaskRepository import TaskRepository
from tasktrackercli.commands.commands import (handle_add_task,
                                              handle_update_task,
                                              handle_delete_task,
                                              handle_list_all_tasks,
                                              handle_mark_done_task,
                                              handle_mark_in_progress_task
                                              )


class TestCommandsHandler(unittest.TestCase):
    def setUp(self) -> None:
        self.mock_repo = MagicMock(spec=TaskRepository)

    def tearDown(self) -> None:
        del self.mock_repo

    def test_handle_add_task(self) -> None:
        handle_add_task(self.mock_repo, description='Add task')
        self.mock_repo.add.assert_called_once_with(description='Add task')

    def test_handle_update_task(self) -> None:
        handle_update_task(self.mock_repo, id_task=1, description='Update task')
        self.mock_repo.update.assert_called_once_with(id_task=1, description='Update task')

    def test_handle_delete_task(self) -> None:
        handle_delete_task(self.mock_repo, id_task=1)
        self.mock_repo.delete.assert_called_once_with(id_task=1)

    def test_handle_mark_done_task(self) -> None:
        handle_mark_done_task(self.mock_repo, id_task=1)
        self.mock_repo.update.assert_called_once_with(id_task=1, status=TaskStatus.DONE)

    def test_handle_mark_in_progress_task(self) -> None:
        handle_mark_in_progress_task(self.mock_repo, id_task=1)
        self.mock_repo.update.assert_called_once_with(id_task=1, status=TaskStatus.IN_PROGRESS)

    def test_handle_list_all_tasks(self) -> None:
        handle_list_all_tasks(self.mock_repo, status='all')
        self.mock_repo.get_all.assert_called_once_with()

    def test_handle_list_by_task_status(self) -> None:
        for status in TaskStatus:
            with self.subTest(status=str(status)):
                handle_list_all_tasks(self.mock_repo, status=str(status))
                self.mock_repo.get_by_status.assert_called()
