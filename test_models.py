from db import create_tables
from models import create_task, list_tasks, list_tasks_by_date, complete_task

if __name__ == "__main__":
    create_tables()

    create_task(
        title="Gym",
        date="2026-02-02",
        time="18:00",
        repeat="daily",
        category="health",
        notes="Leg day"
    )

    print("All tasks:")
    for task in list_tasks():
        print(task)

    print("\nTasks on 2026-02-02:")
    for task in list_tasks_by_date("2026-02-02"):
        print(task)

    complete_task(3)

    print("\nAfter marking task 3 as done:")
    for task in list_tasks():
        print(task)
