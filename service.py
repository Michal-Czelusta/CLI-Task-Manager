from models import Task
from storage import load_tasks,save_tasks

def add_task(title,priority):
    try:
        tasks_list = load_tasks()
        id_list = [item.id for item in tasks_list]
        tasks_list.append(Task(max(id_list)+1,title,priority))
    except ValueError:
        tasks_list.append(Task(1, title, priority))
    save_tasks(tasks_list)
