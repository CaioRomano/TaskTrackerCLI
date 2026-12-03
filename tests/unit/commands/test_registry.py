import unittest
from unittest.mock import patch, MagicMock
from tasktrackercli.commands.registry import commands, register_command
from tasktrackercli.commands import dispatch_command
from tasktrackercli.repository.TaskRepository import TaskRepository


class TestRegistry(unittest.TestCase):
    def setUp(self) -> None:
        self.mock_repo = MagicMock(spec=TaskRepository)

    def tearDown(self) -> None:
        del self.mock_repo

    def test_register_command_and_returns_correct_value(self) -> None:
        with patch.dict(commands, {}, clear=True):
            @register_command('test-function')
            def test(repo) -> str:
                return 'ok'

            self.assertIn('test-function', commands)
            self.assertIs(commands['test-function'], test)
            self.assertEqual(test(self.mock_repo), 'ok')
            self.assertIsInstance(test(self.mock_repo), str)

        self.assertNotIn('test-function', commands)

    def test_dispatch_command_executes_registered_handler_with_kwargs(self) -> None:
        mock_handler = MagicMock()

        with patch.dict(commands, {'fake-function': mock_handler}, clear=True):
            dispatch_command(
                task_repository=self.mock_repo,
                command_type='fake-function',
                id_task=99,
                description='test-description'
            )

        mock_handler.assert_called_once_with(
            self.mock_repo,
            id_task=99,
            description='test-description'
        )

    def test_dispatch_unknown_command_raises_key_error(self) -> None:
        with patch.dict(commands, {}, clear=True):
            with self.assertRaisesRegex(KeyError, 'Command not found'):
                dispatch_command(
                    self.mock_repo,
                    command_type='not-registered-function',
                    id_task=99,
                    description='test-description'
                )

    def test_commands_are_loaded__on_import_successful(self) -> None:
        expected_commands = {
            'add',
            'update',
            'delete',
            'mark-in-progress',
            'mark-done',
            'list'
        }

        self.assertEqual(set(commands.keys()), expected_commands)
