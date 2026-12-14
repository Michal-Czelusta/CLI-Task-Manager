import argparse
from service import list_tasks, add_task

def main():
    parser = argparse.ArgumentParser(description="Task Manager")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="Show task list")

    add_parser = subparsers.add_parser("add", help ="Add task")
    add_parser.add_argument("title")
    add_parser.add_argument("--priority", choices=["low", "medium", "high"], default="medium")

    args = parser.parse_args()

    if args.command == "list":
        tmp_list = list_tasks()
        for task in tmp_list:
            print(task)
    elif args.command == "add":
        new_task = add_task(args.title,args.priority)
        print(f"Task: {new_task.title} (ID: {new_task.id}) was added")

if __name__ == "__main__":
    main()