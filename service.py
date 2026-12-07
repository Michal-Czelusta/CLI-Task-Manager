from models import Task
from storage import load_tasks,save_tasks

def add_task(title,priority):
    tasks_list = load_tasks()
    id_list = [item.id for item in tasks_list]
    usage_id = max(id_list, default=0) + 1
    tasks_list.append(Task(usage_id,title,priority))
    save_tasks(tasks_list)


