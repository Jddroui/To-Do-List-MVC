class TaskList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)
    
    def delete_task(self, task):
        self.tasks.remove(task)

    def complete_task(self, task):
        task.mark_complete()

    def get_all_tasks(self):
        return self.tasks