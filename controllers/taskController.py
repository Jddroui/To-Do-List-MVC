# importing all models and views
from models.taskList import TaskList
from models.task import Task

from views.menu import display_menu
from views.addTask import get_new_task
from views.deleteTask import delete_task
from views.completeTask import mark_task_completed
from views.viewTasks import view_tasks


class TaskController:

    def __init__(self):
        self.taskList = TaskList()

    def run(self):
        while True:
            choice = display_menu()

            #add task
            if choice == "1":
                name = get_new_task()
                newTask = Task(name)
                self.taskList.add_task(newTask)
                #updated list
                view_tasks(self.taskList.get_all_tasks())
            #delete task

            elif choice == "2":
                name = delete_task()
                # find the task by name
                task = self._findTaskByName(name)
                if task:
                    self.taskList.delete_task(task)
                    #updated list
                    view_tasks(self.taskList.get_all_tasks())
            
            #complete task
            elif choice == "3":
                name = mark_task_completed()
                task = self._findTaskByName(name)
                if task:
                    self.taskList.complete_task(task)
                    #updated list
                    view_tasks(self.taskList.get_all_tasks())
                    
            #view tasks
            elif choice == "4":
                tasks = self.taskList.get_all_tasks()
                view_tasks(tasks)
#exit message
            elif choice == "5":
                print("Exiting...")
                break

    # controller only function
    def _findTaskByName(self, name):
        for t in self.taskList.tasks:
            if t.name == name:
                return t
        return None
