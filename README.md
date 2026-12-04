# TaskTrackerCLI

[Leia em português](README.pt-BR.md)

A command-line application for managing tasks. Tasks are stored in a JSON file and can be added, updated, deleted, marked as in progress or done, and listed by status.

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)

## Installation

1. Install uv:

   | OS | Command |
   | --- | --- |
   | Linux / macOS | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
   | Windows (PowerShell) | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` |

2. Clone the repository and install the project:

   ```sh
   git clone https://github.com/CaioRomano/TaskTrackerCLI.git
   cd TaskTrackerCLI
   uv sync
   ```

   `uv sync` creates the virtual environment in `.venv`, installs the project in it and, if needed, downloads Python 3.13.

## Usage

Every command starts with `task-cli`:

```sh
uv run tasktrackercli task-cli <command> [arguments]
```

| Command | What it does | Example |
| --- | --- | --- |
| `add <description>` | Adds a task with the status `todo` | `task-cli add "Buy milk"` |
| `update <id> <description>` | Changes the description of a task | `task-cli update 1 "Buy bread"` |
| `delete <id>` | Deletes a task | `task-cli delete 1` |
| `mark-in-progress <id>` | Marks a task as `in-progress` | `task-cli mark-in-progress 1` |
| `mark-done <id>` | Marks a task as `done` | `task-cli mark-done 1` |
| `list` | Lists all tasks | `task-cli list` |
| `list <status>` | Lists only the tasks with the given status: `todo`, `in-progress` or `done` | `task-cli list done` |

### Task structure

The tasks are kept in `src/tasktrackercli/tasks.json`, which is created on the first run and ignored by Git. Each task has these fields:

| Field | Type | Description |
| --- | --- | --- |
| `id` | `int` | Unique identifier, assigned automatically |
| `description` | `str` | What the task is about |
| `status` | `str` | `todo`, `in-progress` or `done` |
| `createdAt` | `str` | Date and time the task was created |
| `modifiedAt` | `str` | Date and time of the last change |

Example of a task:

```json
{
    "id": 1,
    "description": "Buy milk",
    "status": "todo",
    "createdAt": "2026-12-04 14:32:10.123456",
    "modifiedAt": "2026-12-04 14:32:10.123456"
}
```

## Ways to run

The application can be started in three ways. All of them run the same `main()` function.

| Way | Command | How it works |
| --- | --- | --- |
| Script | `uv run tasktrackercli task-cli list` | Uses the `tasktrackercli` script defined in `pyproject.toml`. |
| Module | `uv run python -m tasktrackercli task-cli list` | Runs the package through `__main__.py`. No file path is needed. |
| File | `uv run python src/tasktrackercli/main.py task-cli list` | Runs `main.py` directly. |

`__main__.py` is what makes the package runnable with `python -m`: Python runs it when the package is called as a module, and it calls `main()`.

```python
from tasktrackercli.main import main


if __name__ == '__main__':
    main()
```

### Running without `uv run`

The commands are the same on Windows and Linux when you use `uv run`. To call the application directly, activate the virtual environment first:

| OS | Activate the environment |
| --- | --- |
| Linux / macOS | `source .venv/bin/activate` |
| Windows (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Windows (cmd) | `.venv\Scripts\activate.bat` |

Then run, for example:

```sh
tasktrackercli task-cli list
python -m tasktrackercli task-cli list
```

## Tests

The tests use [`unittest`](https://docs.python.org/3/library/unittest.html), from the Python standard library, so no extra dependency is needed.

Run all tests from the project root:

```sh
uv run python -m unittest
```

`unittest` finds every `test_*.py` file inside `tests/`. Other useful options:

```sh
# Show the name of each test
uv run python -m unittest -v

# Run a single test module
uv run python -m unittest tests.unit.cli.test_cli
```

The repository tests use their own `tests/tasks.json` file, created before each test and deleted after it, so your real tasks are never changed.

| Folder | What it tests |
| --- | --- |
| `tests/unit/cli` | Argument parsing, including invalid commands and arguments |
| `tests/unit/commands` | Command handlers and the command registry |
| `tests/unit/repository` | Reading and writing tasks in the JSON file, and task formatting |

### Continuous integration

On every push and pull request, GitHub Actions runs the tests on Windows and Ubuntu with Python 3.13 (`.github/workflows/ci.yml`).

## Project structure

```
src/tasktrackercli/
├── __main__.py       # Allows running with python -m tasktrackercli
├── main.py           # Entry point: sets up the repository and runs the command
├── constants.py      # JSON file path and task statuses
├── cli/              # Argument parser
├── commands/         # Command handlers and command registry
└── repository/       # Task storage in the JSON file
tests/
└── unit/             # Unit tests, one folder per package
```