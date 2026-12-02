from typing import Callable
from tasktrackercli.repository.TaskRepository import TaskRepository


commands: dict[str, Callable] = {}


def register_command(key: str) -> Callable[[Callable], Callable]:
    def decorator(func: Callable) -> Callable:
        commands[key] = func
        return func
    return decorator


def dispatch_command(task_repository: TaskRepository, command_type: str, **kwargs) -> None:
    command = commands.get(command_type)
    if command is None:
        raise KeyError('Command not found')
    command(task_repository, **kwargs)
