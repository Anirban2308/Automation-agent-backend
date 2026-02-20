import sqlite3

def init_db():
    conn = sqlite3.connect("content.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS content (
            id INTEGER PRIMARY KEY,
            platform TEXT,
            content TEXT,
            engagement_score INTEGER
        )
    """)
    conn.commit()
    conn.close()