from tasktrackercli.repository.TaskRepository import TaskRepository
from tasktrackercli.repository.utils import create_formatted_tasks
from tasktrackercli.commands.registry import register_command
from tasktrackercli.constants import TaskStatus


@register_command('add')
def handle_add_task(task_repository: TaskRepository, description: str) -> None:
    task_repository.add(description=description)


@register_command('update')
def handle_update_task(task_repository: TaskRepository, id_task: int, description: str) -> None:
    task_repository.update(id_task=id_task, description=description)


@register_command('delete')
def handle_delete_task(task_repository: TaskRepository, id_task: int) -> None:
    task_repository.delete(id_task=id_task)


@register_command('mark-in-progress')
def handle_mark_in_progress_task(task_repository: TaskRepository, id_task: int) -> None:
    task_repository.update(id_task=id_task, status=TaskStatus.IN_PROGRESS)


@register_command('mark-done')
def handle_mark_done_task(task_repository: TaskRepository, id_task: int) -> None:
    task_repository.update(id_task=id_task, status=TaskStatus.DONE)


@register_command('list')
def handle_list_all_tasks(task_repository: TaskRepository, status: str) -> None:
    if status != 'all' and status in TaskStatus:
        tasks = task_repository.get_by_status(status=status)
    else:
        tasks = task_repository.get_all()

    formatted_tasks = create_formatted_tasks(tasks)
    print(formatted_tasks)
