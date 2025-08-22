import argparse
import sqlite3

DB_FILE = 'tasks.db'


def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT
        )
    ''')
    conn.commit()
    conn.close()


def add_task(title: str, description: str = None):
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute('INSERT INTO tasks (title, description) VALUES (?, ?)', (title, description,))
        task_id = c.lastrowid
        conn.commit()
        conn.close()
        return task_id, title, description
    except sqlite3.OperationalError as e:
        if "no such table" in str(e):
            print("Error: The database is not initialized. Please run 'init' first.")
            exit(1)
        else:
            raise


def remove_task(task_id):
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute('DELETE FROM tasks WHERE id=?', (task_id,))
        removed_count = c.rowcount
        conn.commit()
        conn.close()
        return removed_count
    except sqlite3.OperationalError as e:
        if "no such table" in str(e):
            print("Error: The database is not initialized. Please run 'init' first.")
            exit(1)
        else:
            raise


def list_tasks():
    try:
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()
        c.execute('SELECT id, title, description FROM tasks')
        tasks = c.fetchall()
        conn.close()
        return tasks
    except sqlite3.OperationalError as e:
        if "no such table" in str(e):
            print("Error: The database is not initialized. Please run 'init' first.")
            exit(1)
        else:
            raise


def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers(dest='command', required=True)

    # Init command
    parser_init = subparsers.add_parser('init', help="Init the task database")

    # Add command
    parser_add = subparsers.add_parser('add', help="Add a new task")
    parser_add.add_argument('title', type=str, help="Title")
    parser_add.add_argument('description', type=str, nargs='?', default=None, help="Description")

    # Remove command
    parser_remove = subparsers.add_parser('remove', help="Remove a task by id")
    parser_remove.add_argument('task_id', type=int, help="Task ID to remove")

    # List command
    parser_list = subparsers.add_parser('list', help="List all tasks")

    args = parser.parse_args()

    if args.command == 'init':
        init_db()
        print("Database initialized.")
    elif args.command == 'add':
        task_id, title, desc = add_task(args.title, args.description)
        print(f"Task added: {task_id} (id): {title} (title): {desc} (description)")
    elif args.command == 'remove':
        removed = remove_task(args.task_id)
        if not removed:
            print(f"Nothing to remove for id {args.task_id}")
        else:
            print(f"Task {args.task_id} successfully removed")
    elif args.command == 'list':
        tasks = list_tasks()
        for tid, title, desc in tasks:
            print(f"{tid} (id): {title} (title): {desc if desc else 'None'} (description)")


if __name__ == '__main__':
    main()
