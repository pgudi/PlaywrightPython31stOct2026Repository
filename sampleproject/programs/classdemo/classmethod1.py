class Task:
    task_name="Analysing the SRS Documents."

    @classmethod
    def display_taskname(cls):
        print("Task Name ",Task.task_name)

    @classmethod
    def display_task_desc(cls, description):
        print("Description :",description )

obj=Task()
obj.display_taskname()
obj.display_task_desc("It allows QA to analyse SRS and Write System Test cases.")
print("----")
Task.display_taskname()
Task.display_task_desc("It allows QA to analyse SRS and Write System Test cases.")
