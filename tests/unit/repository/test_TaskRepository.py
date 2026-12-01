import unittest
import os
from tasktrackercli.repository.task_repository import TaskRepository
from tests.constants import JSON_FILE_PATH


class Test_TaskRepository(unittest.TestCase):
    def setUp(self):
        self.task_repository = TaskRepository()
        self.JSON_FILE_PATH = JSON_FILE_PATH
        self.task_repository.JSON_FILE_PATH = self.JSON_FILE_PATH
        self.task_repository._create_json_file()


    def tearDown(self):
        del self.task_repository
        os.remove(self.JSON_FILE_PATH)
        del self.JSON_FILE_PATH

    def test_create_json_file(self) -> None:
        self.assertEqual(self.JSON_FILE_PATH.exists(), True)
        self.assertEqual(self.JSON_FILE_PATH.read_text(encoding='utf-8'), '[]')

    def test_get_by_status(self) -> None:
        self.assertEqual(self.task_repository.get_by_status('todo'), list[dict])

if __name__ == '__main__':
    t = TaskRepository()
    print(t.JSON_FILE_PATH)