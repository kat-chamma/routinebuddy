import sqlite3
from pathlib import Path

DB_PATH = Path("data") / "routinebuddy.db"


def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_tables():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                date TEXT NOT NULL,
                time TEXT NOT NULL,
                repeat TEXT NOT NULL DEFAULT 'none',
                category TEXT NOT NULL DEFAULT 'general',
                notes TEXT,
                done INTEGER NOT NULL DEFAULT 0
            );
        """)
        conn.commit()


def add_task(title, date, time, repeat="none", category="general", notes=None):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO tasks (title, date, time, repeat, category, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (title, date, time, repeat, category, notes)
        )
        conn.commit()

def get_all_tasks():
    with get_connection() as conn:
        cursor = conn.execute(
            "SELECT id, title, date, time, repeat, category, notes, done FROM tasks"
        )
        return cursor.fetchall()


def delete_all_tasks():
    with get_connection() as conn:
        conn.execute("DELETE FROM tasks")
        conn.commit()

    
def get_tasks_by_date(date):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            SELECT id, title, date, time, repeat, category, notes, done
            FROM tasks
            WHERE date = ?
            ORDER BY time
            """,
            (date,)
        )
        return cursor.fetchall()

def mark_task_done(task_id):
    with get_connection() as conn:
        conn.execute(
            "UPDATE tasks SET done = 1 WHERE id = ?",
            (task_id,)
        )
        conn.commit()


if __name__ == "__main__":
    create_tables()
    print("Database ready.")

def delete_task(task_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )
        conn.commit()
