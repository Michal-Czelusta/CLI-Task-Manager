# CLI Task Manager

A simple command-line task manager written in Python.

## Features

- Add tasks
- List all tasks
- Mark tasks as done
- Delete tasks
- Persistent storage in a file

## Usage

```bash
python cli.py --help
```

### Examples

```bash
python cli.py add "Buy milk"
python cli.py list
python cli.py done 1
```

## Project structure

- `cli.py` - command-line interface
- `models.py` - task data model
- `service.py` - application logic
- `storage.py` - saving and loading data

## Requirements

Python 3.10+