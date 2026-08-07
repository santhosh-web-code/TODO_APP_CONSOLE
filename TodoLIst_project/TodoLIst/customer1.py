import Task

class Customer:
    def __init__(self, cid, cname, username, password):
        self.__cid = cid
        self.__cname = cname
        self.__username = username
        self.__password = password
        self.__tasks=[]

    def get_cid(self):
        return self.__cid

    def set_cid(self, cid):
        self.__cid = cid

    def get_cname(self):
        return self.__cname

    def set_cname(self, cname):
        self.__cname = cname

    def get_username(self):
        return self.__username

    def set_username(self, username):
        self.__username = username

    def get_password(self):
        return self.__password

    def set_password(self, password):
        self.__password = password

    def authenticate_customer(self, username, password):
        if self.__username == username and self.__password == password:
            return True
        else:
            return False

    def add_task(self, task):
        self.tasks.append(task) 

    def edit_task(self, task_id, new_task_name, new_task_description):
        for task in self.tasks:
            if task.get_task_id() == task_id:
                task.set_task_name(new_task_name)
                task.set_task_description(new_task_description)
                return True
        return False

    def delete_task(self, task_id):
        for task in self.tasks:
            if task.get_task_id() == task_id:
                self.tasks.remove(task)
                return True
        return False

    def view_tasks(self):
        return self.tasks

    def customer_choice(self):
        print("Customer Menu:")
        print("1. Add Task")
        print("2. Edit Task")
        print("3. Delete Task")
        print("4. View Tasks")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        match choice:
            case 1:
                taskid = int(input("Enter task ID: "))
                taskname = input("Enter task name: ")
                taskdescription = input("Enter task description: ")
                task = Task.Task(taskid, taskname, taskdescription, "Pending", self.cid)
                self.add_task(task)
                print(f"Task '{taskname}' added successfully.") 
            case 2:
                task_id = int(input("Enter the task ID to edit: "))
                new_task_name = input("Enter the new task name: ")
                new_task_description = input("Enter the new task description: ")
                if self.edit_task(task_id, new_task_name, new_task_description):
                    print(f"Task with ID {task_id} updated successfully.")
                else:
                    print(f"Task with ID {task_id} not found.") 
            case 3:
                task_id = int(input("Enter the task ID to delete: "))
                if self.delete_task(task_id):
                    print(f"Task with ID {task_id} deleted successfully.")
                else:
                    print(f"Task with ID {task_id} not found.")
            case 4:
                tasks = self.view_tasks()
                if tasks:
                    print("Your Tasks:")
                    for task in tasks:
                        print(f"- {task.get_task_name()} (ID: {task.get_task_id()}, Description: {task.get_task_description()}, Status: {task.get_task_status()})")
                else:
                    print("You have no tasks.")
            case 5:
                print("Exiting Customer Menu.")
                return False


