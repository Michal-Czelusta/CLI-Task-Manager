import datetime

class Task:
    def __init__(self, id, title, priority="medium", done=False, created_at=None):
        self.id = id
        self.title = title
        self.priority = priority
        self.done = done
        self.created_at = created_at or datetime.datetime.now().isoformat()

    def __repr__(self):
        return f"id = {self.id}\ntitle = {self.title}\npriority = {self.priority}\ndone = {self.done}\ncreated_at = {self.created_at}"

    def __str__(self):
        return (f"ID : {self.id}\n"
                f"Title : {self.title}\n"
                f"Priority : {self.priority}\n"
                f"Done: {self.done}\n"
                f"Created at: {self.created_at}\n")

    @classmethod
    def from_dict(cls, data):
        return cls(data["id"],data["title"],data["priority"],data["done"], data["created_at"])

    def to_dict(self):
        return {"id":self.id, "title":self.title, "priority":self.priority, "done":self.done, "created_at":self.created_at}