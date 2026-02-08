# RoutineBuddy (MVP)

A desktop task and routine manager built with Python, using a Tkinter GUI and SQLite for local persistence.  
RoutineBuddy allows users to create, view, update, and delete daily tasks stored locally on their machine.

This project was built end-to-end to practise structuring a real application with a clear separation between UI, business logic, and data access.

## Features
- Add tasks with title, date, time, category, and notes
- View tasks by selected day
- Mark tasks as completed
- Delete tasks
- Persistent local storage using SQLite

## Tech Stack
- Python
- Tkinter (desktop GUI)
- SQLite (local database)

## Screenshot

![RoutineBuddy UI](screenshot.png)

## Project Structure

app.py        – Tkinter UI and event handling  
models.py     – Application logic (business layer)  
db.py         – Database access and SQL operations  
data/         – SQLite database file  


## How to Run (Windows)

### 1. Create and activate a virtual environment
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
