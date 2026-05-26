import sqlite3

DB_PASSWORD = "admin123"        # bug 1

def get_user(user_id):
    conn = sqlite3.connect("app.db")
    query = "SELECT * FROM users WHERE id = " + user_id  # bug 2
    cursor = conn.execute(query)
    result = cursor.fetchall()
    return result                # bug 3 — connection never closed