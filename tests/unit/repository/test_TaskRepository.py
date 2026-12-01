import json
import unittest
import os
from tasktrackercli.repository.task_repository import TaskRepository
from tests.constants import JSON_FILE_PATH


class BaseTaskRepository(unittest.TestCase):
    def setUp(self) -> None:
        self.task_repository = TaskRepository()
        self.JSON_FILE_PATH = JSON_FILE_PATH
        self.task_repository.JSON_FILE_PATH = self.JSON_FILE_PATH
        self.task_repository.create_json_file()

    def tearDown(self) -> None:
        del self.task_repository
        os.remove(self.JSON_FILE_PATH)
        del self.JSON_FILE_PATH

    def _verify_integrity_task_items(self, expected_len: int, expected_idx: int, expected_description: str) -> None:
        self.assertEqual(len(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))), expected_len)
        self.assertIsInstance(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))[expected_idx], dict)
        self.assertIsInstance(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))[expected_idx]['id'], int)
        self.assertIsInstance(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))[expected_idx]['description'], str)
        self.assertEqual(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))[expected_idx]['description'], expected_description)
        self.assertIsInstance(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))[expected_idx]['status'], str)
        self.assertIsInstance(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))[expected_idx]['createdAt'], str)
        self.assertIsInstance(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))[expected_idx]['modifiedAt'], str)


class TestCreateJSONFile(BaseTaskRepository):
    def test_create_json_file(self) -> None:
        self.assertEqual(self.JSON_FILE_PATH.exists(), True)
        self.assertEqual(self.JSON_FILE_PATH.read_text(encoding='utf-8'), '[]')

    def test_json_file_is_empty_list(self) -> None:
        self.assertIsInstance(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8')), list)
        self.assertEqual(len(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))), 0)


class TestAddTask(BaseTaskRepository):
    def test_add_task(self) -> None:
        cases = [
            (1, 0, 'abc'),
            (2, 1, 'def'),
            (3, 2, 'ghi')
        ]

        for expected_len, expected_idx, expected_description in cases:
            self.assertEqual(self.task_repository.add(expected_description), None)

            with self.subTest(expected_description, expected_idx=expected_idx):
                self._verify_integrity_task_items(expected_len, expected_idx, expected_description)

    def test_get_next_id_task(self) -> None:
        self.assertIsInstance(self.task_repository._get_next_id_task(), int)
        self.assertEqual(self.task_repository._get_next_id_task(), 1)

        self.task_repository.add('abc')

        self.assertEqual(self.task_repository._get_next_id_task(), 2)


class TestUpdateTask(BaseTaskRepository):
    def test_get_by_id(self) -> None:
        self.assertEqual(self.task_repository._get_task_index_by_id(id_task=1), None)

        self.task_repository.add('abc')

        self.assertEqual(self.task_repository._get_task_index_by_id(id_task=999), None)
        self.assertEqual(self.task_repository._get_task_index_by_id(id_task=1), 0)

    def test_udpate_task_one_on_json_file(self) -> None:
        self.task_repository.add(description='abc')
        self._verify_integrity_task_items(expected_len=1, expected_idx=0, expected_description='abc')

        self.assertEqual(self.task_repository._verify_id_task_exists(id_task=1), True)

        self.task_repository.update(id_task=1, description='zxy')
        self._verify_integrity_task_items(expected_len=1, expected_idx=0, expected_description='zxy')

    def test_update_task_non_existent(self) -> None:
        self.task_repository.add(description='abc')

        self.assertEqual(self.task_repository._verify_id_task_exists(id_task=999), False)
        self.assertEqual(self.task_repository.update(id_task=999, description='zxy'), None)
        self.assertEqual(len(self.task_repository.get_all()), 1)

        self._verify_integrity_task_items(expected_len=1, expected_idx=0, expected_description='abc')


class TestDeleteTask(BaseTaskRepository):
    def test_delete_task_on_json_file(self) -> None:
        self.task_repository.add(description='jkl')

        self.assertEqual(len(self.task_repository.get_all()), 1)
        self.assertEqual(self.task_repository.delete(id_task=1), None)
        self.assertEqual(len(self.task_repository.get_all()), 0)

    def test_delete_task_non_existent(self) -> None:
        self.task_repository.add(description='abc')

        self.assertEqual(self.task_repository.delete(id_task=999), None)
        self.assertEqual(len(self.task_repository.get_all()), 1)


class TestGetTasks(BaseTaskRepository):
    def test_get_tasks_by_status_todo_on_json_file(self) -> None:
        self.task_repository.add(description='jkl')
        self.task_repository.add(description='zxy')
        self.task_repository.add(description='abc')

        self.assertEqual(len(self.task_repository.get_by_status(status='todo')), 3)
        self.assertEqual(len(self.task_repository.get_all()), 3)
        self.assertIsInstance(self.task_repository.get_by_status(status='todo'), list),
        self.assertEqual(len(self.task_repository.get_by_status(status='todo')), 3)

    def test_get_tasks_by_status_in_progress_on_json_file(self) -> None:
        self.task_repository.add(description='jkl')
        self.task_repository.add(description='zxy')
        self.task_repository.add(description='abc')

        self.assertEqual(len(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))), 3)

        self.task_repository.update(id_task=1, status='in-progress')
        self.task_repository.update(id_task=2, status='in-progress')

        self.assertIsInstance(self.task_repository.get_by_status(status='in-progress'), list),
        self.assertEqual(len(self.task_repository.get_by_status(status='in-progress')), 2)

    def test_get_tasks_by_status_done_on_json_file(self) -> None:
        self.task_repository.add(description='jkl')
        self.task_repository.add(description='zxy')
        self.task_repository.add(description='abc')

        self.assertEqual(len(json.loads(self.JSON_FILE_PATH.read_text(encoding='utf-8'))), 3)

        self.task_repository.update(id_task=1, status='done')
        self.task_repository.update(id_task=2, status='done')

        self.assertIsInstance(self.task_repository.get_by_status(status='done'), list),
        self.assertEqual(len(self.task_repository.get_by_status(status='done')), 2)

    def test_get_zero_tasks_on_json_file(self) -> None:
        self.assertEqual(len(self.task_repository.get_all()), 0)

    def test_get_all_tasks_on_json_file(self) -> None:
        self.task_repository.add('abc')
        self.task_repository.add('def')
        self.task_repository.add('ghi')

        self.task_repository.update(id_task=1, status='in-progress')
        self.task_repository.update(id_task=2, description='xxy')
        self.task_repository.update(id_task=3, status='done')

        self.assertEqual(len(self.task_repository.get_all()), 3)
