# CLI Task Manager
 
A simple command-line task manager written in Python. Tasks are stored in a local JSON file, so they persist between runs.
 
## Features
 
- Add tasks with a priority (`low`, `medium`, `high`)
- List all tasks, or filter by status and priority
- Mark tasks as done
- Delete tasks
- Persistent storage in a JSON file (`tasks.json`)
- Installable as a `todo` console command
- Unit tests with `pytest`
 
## Requirements
 
- Python 3.10 or newer (developed and tested on Python 3.13)
- `pytest` (only needed to run the tests)
 
## Installation
 
```bash
git clone https://github.com/Michal-Czelusta/CLI-Task-Manager.git
cd CLI-Task-Manager
 
python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# Linux / macOS
source .venv/bin/activate
 
# install the project (gives you the `todo` command) and the test dependency
pip install -e .
pip install pytest
```
 
## Usage
 
After installation you can use the `todo` command (with the virtual environment activated):
 
```bash
todo --help
```
 
Without installing, the same commands work through the script itself: `python cli.py --help`.
 
### Commands
 
| Command | Description |
|---|---|
| `todo add "title" [--priority low\|medium\|high]` | Add a new task (default priority: `medium`) |
| `todo list [--done true\|false] [--priority low\|medium\|high]` | Show tasks, optionally filtered |
| `todo done <id>` | Mark a task as done |
| `todo delete <id>` | Delete a task |
 
Titles containing spaces must be wrapped in quotes.
 
### Examples
 
```bash
# Add tasks
todo add "Buy milk"
todo add "Finish project" --priority high
 
# List tasks
todo list
todo list --done false
todo list --priority high
todo list --done false --priority high
 
# Mark a task as done / delete a task
todo done 1
todo delete 2
```
 
Example output:
 
```
$ todo add "Finish project" --priority high
Task: Finish project (ID: 1) was added
 
$ todo list
ID : 1
Title : Finish project
Priority : high
Done: False
Created at: 2026-12-14T16:20:00.123456
 
$ todo done 99
Error: Task with ID 99 not found
```
 
## Project structure
 
```
.
├── cli.py            # Command-line interface (argparse), no business logic
├── service.py        # Business logic: add, list, mark done, delete
├── storage.py        # Reading and writing tasks.json
├── models.py         # Task class (to_dict / from_dict)
├── pyproject.toml    # Packaging; defines the `todo` command
└── tests/
    └── test_service.py
```
 
The code is split into layers, and each layer only knows about the one below it:
 
```
cli.py  ->  service.py  ->  storage.py  ->  models.py
```
 
This means the storage format (JSON) or the interface (CLI) can be replaced without touching the rest of the code.
 
## How it works
 
- Each command loads all tasks from `tasks.json`, changes the list in memory and writes the whole list back.
- New task IDs are assigned as `max(existing IDs) + 1`, starting from 1.
- `tasks.json` is created in the directory the command is run from.
- Invalid input (unknown priority, non-numeric ID) is rejected by `argparse`; a missing task ID produces a readable error message.
 
## Running the tests
 
```bash
python -m pytest
```
 
Tests use a temporary file (via `tmp_path` and `monkeypatch`), so they never touch your real `tasks.json`.
 
## Known limitations
 
- `tasks.json` lives in the current working directory, so running `todo` from a different folder uses a separate task list.
- A corrupted or empty `tasks.json` is treated as an empty task list, so the next write overwrites it.
- IDs of deleted tasks can be reused if the deleted task had the highest ID.
- Test coverage is still limited (work in progress).
 
## Possible next steps
 
- Store `tasks.json` in a fixed location (e.g. the user's home directory)
- Proper handling of a corrupted data file
- More tests for `list_tasks`, `mark_done` and `delete_task`
- Migrating storage from JSON to SQLite
 