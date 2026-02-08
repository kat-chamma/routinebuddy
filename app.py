import tkinter as tk
from tkinter import messagebox

from db import create_tables
from models import create_task, list_tasks_by_date, complete_task, remove_task


def refresh_list(listbox, date_str):
    listbox.delete(0, tk.END)

    tasks = list_tasks_by_date(date_str)
    for row in tasks:
        task_id, title, date, time, repeat, category, notes, done = row
        status = "✅" if done == 1 else "⬜"
        listbox.insert(
            tk.END,
            f"{task_id} | {status} {time} - {title} ({category})"
        )


def add_task_from_form(entries, listbox):
    title = entries["title"].get().strip()
    date = entries["date"].get().strip()
    time = entries["time"].get().strip()
    repeat = entries["repeat"].get().strip() or "none"
    category = entries["category"].get().strip() or "general"
    notes = entries["notes"].get().strip() or None

    if not title:
        messagebox.showerror("Error", "Title is required.")
        return
    if not date:
        messagebox.showerror("Error", "Date is required (YYYY-MM-DD).")
        return
    if not time:
        messagebox.showerror("Error", "Time is required (HH:MM).")
        return

    create_task(title, date, time, repeat, category, notes)
    refresh_list(listbox, date)

def delete_selected_task(listbox, date_entry):
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Select a task to delete.")
        return

    line = listbox.get(selected[0])
    task_id = int(line.split("|")[0].strip())

    if not messagebox.askyesno("Confirm", "Delete this task?"):
        return

    remove_task(task_id)
    refresh_list(listbox, date_entry.get().strip())


def mark_selected_done(listbox, date_entry):
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Select a task first.")
        return

    line = listbox.get(selected[0])
    task_id_str = line.split("|")[0].strip()

    try:
        task_id = int(task_id_str)
    except ValueError:
        messagebox.showerror("Error", "Could not read task id.")
        return

    complete_task(task_id)
    refresh_list(listbox, date_entry.get().strip())


def main():
    create_tables()

    root = tk.Tk()
    root.title("RoutineBuddy (MVP)")
    root.geometry("700x450")

    form = tk.Frame(root)
    form.pack(padx=10, pady=10, fill="x")

    entries = {}

    def add_row(label, key, default=""):
        row = tk.Frame(form)
        row.pack(fill="x", pady=2)
        tk.Label(row, text=label, width=12, anchor="w").pack(side="left")
        e = tk.Entry(row)
        e.pack(side="left", fill="x", expand=True)
        e.insert(0, default)
        entries[key] = e

    add_row("Title", "title")
    add_row("Date", "date", "2026-02-02")
    add_row("Time", "time", "18:00")
    add_row("Repeat", "repeat", "none")
    add_row("Category", "category", "general")
    add_row("Notes", "notes")

    buttons = tk.Frame(root)
    buttons.pack(padx=10, pady=5, fill="x")

    listbox = tk.Listbox(root, height=12)
    listbox.pack(padx=10, pady=10, fill="both", expand=True)

    tk.Button(
        buttons,
        text="Show Day",
        command=lambda: refresh_list(listbox, entries["date"].get().strip())
    ).pack(side="left", padx=5)

    tk.Button(
        buttons,
        text="Add Task",
        command=lambda: add_task_from_form(entries, listbox)
    ).pack(side="left", padx=5)

    tk.Button(
        buttons,
        text="Mark Done",
        command=lambda: mark_selected_done(listbox, entries["date"])
    ).pack(side="left", padx=5)
    
    tk.Button(
    buttons,
    text="Delete",
    command=lambda: delete_selected_task(listbox, entries["date"])
).pack(side="left", padx=5)


    refresh_list(listbox, entries["date"].get().strip())

    root.mainloop()


if __name__ == "__main__":
    main()
