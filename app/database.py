import sqlite3

def init_db():
    conn = sqlite3.connect('freelance.db')
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            task_name TEXT,
            desired_budget TEXT,
            max_budget TEXT,
            task_text TEXT,
            link TEXT PRIMARY KEY,
            site_name TEXT
        )
    """)
    conn.commit()
    conn.close()

def new_task(task_name, task_text, desired_budget, max_budget, link, site_name):
    conn = sqlite3.connect('freelance.db')
    cursor = conn.cursor()
    cursor.execute("""
        INSERT OR IGNORE INTO tasks
        (task_name, task_text, desired_budget, max_budget, link, site_name)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (task_name, task_text, desired_budget, max_budget, link, site_name))
    if cursor.rowcount > 0:
        conn.commit()
        conn.close()
        return True
    conn.close()
    return False

