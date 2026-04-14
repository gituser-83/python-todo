class Task:
    def __init__(self, id, name, status):
        self.id = id
        self.name = name
        self.status = status

    def __str__(self):
        return f"[{self.id}]: {self.name} - {self.status}"


class TodoList:
    def __init__(self):
        self.tasks = []
        self.taskId = 1

    def showTasks(self):
        if not self.tasks:
            print("No tasks currently.")
        else:
            print("To do tasks:")
            for task in self.tasks:
                print(task)

    def createTask(self,task, status="pending"):
        t = Task(self.taskId, task, status)
        self.taskId+=1
        self.tasks.append(t)

    def removeTask(self,id):
        self.tasks = [task for task in self.tasks if task.id != id]

todo = TodoList()
todo.createTask("dsa", "running")
todo.createTask("buy groceries")
todo.createTask("get a gym bag")
todo.showTasks()