import json
from pathlib import Path
from models import Task

DATA_FILE = Path("tasks.json")

#Zamiana listy obiektów Task na liste słowników a nastepnie zapisanie w pliku json
def save_tasks(tasks):
    tasks_as_dicts = [task.to_dict() for task in tasks]
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks_as_dicts,f,indent=2,ensure_ascii=False)

def load_tasks():
    try:
        with open(DATA_FILE,"r",encoding="utf-8") as f:
            tasks_as_dicts = json.load(f)
    except FileNotFoundError:
        return []
    except json.decoder.JSONDecodeError:
        # TODO: uszkodzony plik zwraca [], więc kolejny zapis go nadpisze (utrata danych)
        return []

    tasks = [Task.from_dict(item) for item in tasks_as_dicts]
    return tasks

wczytane = load_tasks()
print(wczytane)