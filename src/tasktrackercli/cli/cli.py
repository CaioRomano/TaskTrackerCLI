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

    parser_add_task = subparsers.add_parser('add', help='add a new task')
    parser_add_task.add_argument('description', type=str, help='description of the new task')

    parser_update_task = subparsers.add_parser('update', help='update the description of a task')
    parser_update_task.add_argument('id_task', type=int, help='ID of the task to update')
    parser_update_task.add_argument('description', type=str, help='new description of the task')

    parser_delete_task = subparsers.add_parser('delete', help='delete a task')
    parser_delete_task.add_argument('id_task', type=int, help='ID of the task to delete')

    parser_mark_in_progress_tasks = subparsers.add_parser('mark-in-progress', help='mark a task as in progress')
    parser_mark_in_progress_tasks.add_argument('id_task', type=int, help='ID of the task to mark')

    parser_mark_done_tasks = subparsers.add_parser('mark-done', help='mark a task as done')
    parser_mark_done_tasks.add_argument('id_task', type=int, help='ID of the task to mark')

    parser_list_tasks = subparsers.add_parser('list', help='list tasks, optionally filtered by status')
    parser_list_tasks.add_argument('status', default='all', nargs='?', type=str, choices=['all'] + list(TaskStatus), help='status to filter by (default: %(default)s)')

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
