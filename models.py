from db import add_task, get_all_tasks, get_tasks_by_date, mark_task_done


def create_task(title, date, time, repeat="none", category="general", notes=None):
    add_task(title, date, time, repeat, category, notes)


def list_tasks():
    return get_all_tasks()


def list_tasks_by_date(date):
    return get_tasks_by_date(date)


def complete_task(task_id):
    mark_task_done(task_id)

def remove_task(task_id):
    delete_task(task_id)
