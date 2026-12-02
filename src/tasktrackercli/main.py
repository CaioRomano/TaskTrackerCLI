from tasktrackercli.repository.TaskRepository import TaskRepository
from tasktrackercli.cli.cli import create_parser, parse_cli_args
from tasktrackercli.commands import dispatch_command


def main() -> None:
    task_repository = TaskRepository()
    task_repository.setup()

    parser = create_parser()

    args = parse_cli_args(parser)

    dispatch_command(
        task_repository=task_repository,
        **args
    )


if __name__ == '__main__':
    main()
