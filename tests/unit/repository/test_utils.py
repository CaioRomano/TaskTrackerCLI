import unittest
import json
from tasktrackercli.repository.utils import create_formatted_tasks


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

        expected_output_case = json.dumps(cases, indent=4, ensure_ascii=False)

        self.assertEqual(create_formatted_tasks(cases), expected_output_case)
