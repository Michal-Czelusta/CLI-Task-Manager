import datetime

class Task:
    def __init__(self, id, title, priority="medium", done=False, created_at=None):
        self.id = id
        self.title = title
        self.priority = priority
        self.done = done
        self.created_at = created_at or datetime.datetime.now().isoformat()

    def __repr__(self):
        return (f"id = {self.id}\ntiltle = {self.title}\npriority = {self.priority}\ndone = {self.done}\ncreated_at = {self.created_at}")

