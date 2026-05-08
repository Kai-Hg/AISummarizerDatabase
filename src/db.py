import sqlite3 as sq
from datetime import datetime

database_path = "database/summaries.db"

def creat_table():
    connect = sq.connect(database_path)
    cursor = connect.cursor()

    cursor.execute("""
    CREAT A TABLE IF NOT EXIST summaries(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        file_name TEXT,
        orginal_text TEXT,
        summary TEXT
        created_at TEXT
                   )

""")
    connect.commit()
    connect.close()

def save_summaries(File_name,original_text,summary):
    connect = sq.connect(database_path)
    cursor = connect.cursor()

    cursor.execute("""
        INSERT INTO summaries(File_name,original_text,summary,created_at)
        values(?,?,?,?)
""",(
    File_name,
    original_text,
    summary,
    datetime.now().strftime("%Y-%m-%d %H:%M:%S")

))
    connect.commit()
    connect.close()

def get_history():
    conn = sq.connect(database_path)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, file_name, summary, created_at
        FROM summaries
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    return rows

