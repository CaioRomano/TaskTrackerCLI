import unittest
from tasktrackercli.repository.task_repository import create_formatted_tasks


class TestCreateFormattedTasks(unittest.TestCase):
    def test_create_formatted_tasks_output(self) -> None:
        cases = [
            {
                'id': 1,
                'description': 'abc',
                'status': 'todo',
                'createdAt': 'date',
                'modifiedAt': 'date'
            }
        ]

        self.assertIsInstance(cases, list)
        self.assertIsInstance(create_formatted_tasks(cases), str)

        cases = []

        self.assertEqual(create_formatted_tasks(cases), None)
