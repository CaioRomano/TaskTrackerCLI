import io
import unittest
from unittest.mock import patch
from tasktrackercli.cli.cli import create_parser, parse_cli_args
from tests.constants import TaskStatus


class TestCLI(unittest.TestCase):
    def setUp(self) -> None:
        self.parser = create_parser()

    def tearDown(self) -> None:
        del self.parser

    def test_add_command(self) -> None:
        with patch('sys.argv', ['prog', 'task-cli', 'add', 'abc']):
            args = parse_cli_args(self.parser)

        self.assertIsInstance(args, dict)
        self.assertDictEqual(args, {'command_type': 'add', 'description': 'abc'})
        self.assertNotIn('task-cli', args)

    def test_update_command(self) -> None:
        with patch('sys.argv', ['prog', 'task-cli', 'update', '1', 'abc']):
            args = parse_cli_args(self.parser)

        self.assertIsInstance(args, dict)
        self.assertDictEqual(args, {'command_type': 'update', 'id_task': 1, 'description': 'abc'})
        self.assertIsInstance(args['id_task'], int)
        self.assertNotIn('task-cli', args)

    def test_delete_command(self) -> None:
        with patch('sys.argv', ['prog', 'task-cli', 'delete', '1']):
            args = parse_cli_args(self.parser)

        self.assertIsInstance(args, dict)
        self.assertDictEqual(args, {'command_type': 'delete', 'id_task': 1})
        self.assertIsInstance(args['id_task'], int)
        self.assertNotIn('task-cli', args)

    def test_mark_done_command(self) -> None:
        with patch('sys.argv', ['prog', 'task-cli', 'mark-done', '1']):
            args = parse_cli_args(self.parser)

        self.assertIsInstance(args, dict)
        self.assertDictEqual(args, {'command_type': 'mark-done', 'id_task': 1})
        self.assertIsInstance(args['id_task'], int)
        self.assertNotIn('task-cli', args)

    def test_mark_in_progress_command(self) -> None:
        with patch('sys.argv', ['prog', 'task-cli', 'mark-in-progress', '1']):
            args = parse_cli_args(self.parser)

        self.assertIsInstance(args, dict)
        self.assertDictEqual(args, {'command_type': 'mark-in-progress', 'id_task': 1})
        self.assertIsInstance(args['id_task'], int)
        self.assertNotIn('task-cli', args)

    def test_list_command_with_default_status_value(self) -> None:
        with patch('sys.argv', ['prog', 'task-cli', 'list']):
            args = parse_cli_args(self.parser)

        self.assertIsInstance(args, dict)
        self.assertDictEqual(args, {'command_type': 'list', 'status': 'all'})
        self.assertIsInstance(args['status'], str)
        self.assertNotIn('task-cli', args)

    def test_list_tasks_with_valid_status_value(self) -> None:
        for status in TaskStatus:
            with self.subTest(status=status):
                with patch('sys.argv', ['prog', 'task-cli', 'list', status]):
                    args = parse_cli_args(self.parser)

                self.assertIsInstance(args, dict)
                self.assertEqual(args['status'], status)
                self.assertDictEqual(args, {'command_type': 'list', 'status': status})
                self.assertIsInstance(args['status'], str)
                self.assertNotIn('task-cli', args)

    def test_missing_task_cli_prefix_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'add']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_task_cli_prefix_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'taskcli', 'add']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_description_on_add_task_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'add']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_add_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'ad']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_id_task_update_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'update', 'abc']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_description_update_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'update', '1']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_id_task_description_values_update_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'update']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_update_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'upate', '1', 'abc']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_id_task_value_value_update_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'update', 'abc', 'cdb']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_delete_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'delte', '1']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_id_task_value_delete_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'delete']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_id_task_value_value_delete_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'delete', 'abc']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_mark_done_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'markdone', '1']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_id_task_value_mark_done_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'mark-done', 'abc']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_id_task_value_mark_done_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'mark-done']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_mark_in_progress_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'mark-in-progres', '1']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_id_task_value_mark_in_progress_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'mark-in-progress', 'abc']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_missing_id_task_value_mark_in_progress_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'mark-in-progress']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_list_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            with patch('sys.argv', ['prog', 'task-cli', 'ls']):
                with self.assertRaises(SystemExit) as ctx:
                    parse_cli_args(self.parser)

        self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_list_plus_status_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            for status in TaskStatus:
                with self.subTest(status=status):
                    with patch('sys.argv', ['prog', 'task-cli', 'ls', status]):
                        with self.assertRaises(SystemExit) as ctx:
                            parse_cli_args(self.parser)

                self.assertEqual(ctx.exception.code, 2)

    def test_incorrect_list_status_values_command_raises_system_exit(self) -> None:
        with patch('sys.stderr', new_callable=io.StringIO):
            list_incorrect_status = ['don', 'to-do', 'inprogress']
            for incorrect_status in list_incorrect_status:
                with self.subTest(incorrect_status=incorrect_status):
                    with patch('sys.argv', ['prog', 'task-cli', 'ls', incorrect_status]):
                        with self.assertRaises(SystemExit) as ctx:
                            parse_cli_args(self.parser)

                self.assertEqual(ctx.exception.code, 2)
