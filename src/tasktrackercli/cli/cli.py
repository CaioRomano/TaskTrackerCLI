"""
Command-line argument parsing for TaskTrackerCLI.

Builds the argument parser with the available subcommands and converts
the parsed arguments into a dictionary.
"""

from argparse import ArgumentParser
from tasktrackercli.constants import TaskStatus


def create_parser() -> ArgumentParser:
    """
    Create and configure the command-line argument parser.

    Defines the subcommands available in the application: add, update,
    delete, mark-in-progress, mark-done and list, along with their
    respective arguments.

    :return: The configured argument parser.
    """
    parser = ArgumentParser(prog='TaskTrackerCLI', description='Task Tracker')
    parser.add_argument(
        'task-cli',
        default='task-cli',
        choices=['task-cli'],
        help='type "task-cli" to start script'
    )

    subparsers = parser.add_subparsers(dest='command_type', required=True)

    parser_add_task = subparsers.add_parser('add', help='')
    parser_add_task.add_argument('description', type=str, help='')

    parser_update_task = subparsers.add_parser('update', help='')
    parser_update_task.add_argument('id_task', type=int, help='')
    parser_update_task.add_argument('description', type=str, help='')

    parser_delete_task = subparsers.add_parser('delete', help='')
    parser_delete_task.add_argument('id_task', type=int, help='')

    parser_mark_in_progress_tasks = subparsers.add_parser('mark-in-progress', help='')
    parser_mark_in_progress_tasks.add_argument('id_task', type=int, help='')

    parser_mark_done_tasks = subparsers.add_parser('mark-done', help='')
    parser_mark_done_tasks.add_argument('id_task', type=int, help='')

    parser_list_tasks = subparsers.add_parser('list', help='')
    parser_list_tasks.add_argument('status', default='all', nargs='?', type=str, choices=['all'] + list(TaskStatus), help='')

    return parser


def parse_cli_args(parser: ArgumentParser) -> dict:
    """
    Parse the command-line arguments into a dictionary.

    Removes the 'task-cli' entry, which is only needed to start the
    script and carries no information about the command.

    :param parser: The parser used to read the command-line arguments.
    :return: The chosen command ('command_type') and its arguments.
    """
    args = parser.parse_args().__dict__
    args.pop('task-cli')

    return args
