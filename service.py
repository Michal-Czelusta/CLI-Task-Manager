from models import Task
from storage import load_tasks,save_tasks

def add_task(title,priority="medium"):
    tasks_list = load_tasks()
    new_id = max([item.id for item in tasks_list], default=0) + 1
    new_task = Task(new_id,title,priority)
    tasks_list.append(new_task)
    save_tasks(tasks_list)
    return new_task

def list_tasks(done=None, priority=None):
    tasks_list = load_tasks()
    if done is not None:
        tasks_list = [item for item in tasks_list if item.done == done]
    if priority is not None:
        tasks_list = [item for item in tasks_list if item.priority == priority]
    return tasks_list

def mark_done(task_id):
    tasks_list = load_tasks()
    for item in tasks_list:
        if item.id == task_id:
            item.done = True
            save_tasks(tasks_list)
            return item
    raise ValueError(f"Task with ID {task_id} not found")

def delete_task(task_id):
    tasks_list = load_tasks()
    for item in tasks_list:
        if item.id == task_id:
            tasks_list.remove(item)
            save_tasks(tasks_list)
            return item
    raise ValueError(f"Task with ID {task_id} not found")
