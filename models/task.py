class Task:
    def __init__(self, name):
        self.name = name
        self.completed = False

    def mark_complete(self):
        self.completed = True

    def __str__(self):
        status = "(completed)" if self.completed else ""
        return f"{self.name} {status}".strip()