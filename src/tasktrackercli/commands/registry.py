"""
Command registry for TaskTrackerCLI.

Stores the command handlers and dispatches each command to its handler.
"""

from typing import Callable
from tasktrackercli.repository.TaskRepository import TaskRepository


# Maps each command name to its handler function.
commands: dict[str, Callable] = {}


def register_command(key: str) -> Callable[[Callable], Callable]:
    """
    Create a decorator that registers a function as a command handler.

    :param key: The name of the command the function handles.
    :return: A decorator that registers the function under the given name.
    """
    def decorator(func: Callable) -> Callable:
        """
        Register the function and return it unchanged.

        :param func: The handler function to register.
        :return: The same function, unchanged.
        """
        commands[key] = func
        return func
    return decorator


def dispatch_command(task_repository: TaskRepository, command_type: str, **kwargs) -> None:
    """
    Run the handler registered for the given command.

    :param task_repository: The repository where tasks are stored.
    :param command_type: The name of the command to run.
    :param kwargs: The arguments passed to the command handler.
    :raises KeyError: If no handler is registered for the command.
    """
    command = commands.get(command_type)
    if command is None:
        raise KeyError('Command not found')
    command(task_repository, **kwargs)
