"""
Handlers for the TaskTrackerCLI commands.

Each handler is registered in the command registry under the name of the
command it handles.
"""

from tasktrackercli.repository.TaskRepository import TaskRepository
from tasktrackercli.repository.utils import create_formatted_tasks
from tasktrackercli.commands.registry import register_command
from tasktrackercli.constants import TaskStatus


@register_command('add')
def handle_add_task(task_repository: TaskRepository, description: str) -> None:
    """
    Add a new task.

    :param task_repository: The repository where tasks are stored.
    :param description: The description of the new task.
    """
    task_repository.add(description=description)


@register_command('update')
def handle_update_task(task_repository: TaskRepository, id_task: int, description: str) -> None:
    """
    Update the description of an existing task.

    :param task_repository: The repository where tasks are stored.
    :param id_task: The ID of the task to update.
    :param description: The new description of the task.
    """
    task_repository.update(id_task=id_task, description=description)


@register_command('delete')
def handle_delete_task(task_repository: TaskRepository, id_task: int) -> None:
    """
    Delete a task.

    :param task_repository: The repository where tasks are stored.
    :param id_task: The ID of the task to delete.
    """
    task_repository.delete(id_task=id_task)


@register_command('mark-in-progress')
def handle_mark_in_progress_task(task_repository: TaskRepository, id_task: int) -> None:
    """
    Mark a task as in progress.

    :param task_repository: The repository where tasks are stored.
    :param id_task: The ID of the task to mark.
    """
    task_repository.update(id_task=id_task, status=TaskStatus.IN_PROGRESS)


@register_command('mark-done')
def handle_mark_done_task(task_repository: TaskRepository, id_task: int) -> None:
    """
    Mark a task as done.

    :param task_repository: The repository where tasks are stored.
    :param id_task: The ID of the task to mark.
    """
    task_repository.update(id_task=id_task, status=TaskStatus.DONE)


@register_command('list')
def handle_list_all_tasks(task_repository: TaskRepository, status: str) -> None:
    """
    Print the tasks, optionally filtered by status.

    If the status is 'all', every task is printed.

    :param task_repository: The repository where tasks are stored.
    :param status: The status used to filter the tasks, or 'all'.
    """
    if status != 'all' and status in TaskStatus:
        tasks = task_repository.get_by_status(status=status)
    else:
        tasks = task_repository.get_all()

    formatted_tasks = create_formatted_tasks(tasks)
    print(formatted_tasks)
