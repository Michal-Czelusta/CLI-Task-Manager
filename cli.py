import argparse
from service import list_tasks, add_task, delete_task, mark_done

DONE_MAP = {"true": True, "false": False}

def main():
    parser = argparse.ArgumentParser(description="Task Manager")

    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser("list", help="Show task list")
    list_parser.add_argument("--done", choices=["true", "false"])
    list_parser.add_argument("--priority", choices=["low", "medium", "high"])

    add_task_parser = subparsers.add_parser("add", help="Add task")
    add_task_parser.add_argument("title")
    add_task_parser.add_argument("--priority", choices=["low", "medium", "high"], default="medium")

    delete_task_parser = subparsers.add_parser("delete", help="Delete task")
    delete_task_parser.add_argument("id", type=int)

    done_task_parser = subparsers.add_parser("done", help="Mark task as done")
    done_task_parser.add_argument("id", type=int)

    args = parser.parse_args()
    try:
        if args.command == "list":
            done_filter = DONE_MAP.get(args.done)
            tmp_list = list_tasks(done_filter, args.priority)
            if tmp_list:
                for task in tmp_list:
                    print(task)
            else:
                print("No tasks found")
        elif args.command == "add":
            new_task = add_task(args.title, args.priority)
            print(f"Task: {new_task.title} (ID: {new_task.id}) was added")
        elif args.command == "delete":
            deleted_task = delete_task(args.id)
            print(f"Task {deleted_task.id} was deleted")
        elif args.command == "done":
            done_task = mark_done(args.id)
            print(f"Task {done_task.id} was marked as done")
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()