import sqlite3

def init_db():
    conn = sqlite3.connect("videos.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS videos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    code INTEGER UNIQUE,
                    file_id TEXT,
                    title TEXT,
                    admin_id INTEGER
                )""")
    conn.commit()
    conn.close()

def add_video(code, file_id, title, admin_id):
    conn = sqlite3.connect("videos.db")
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO videos (code, file_id, title, admin_id) VALUES (?, ?, ?, ?)",
              (code, file_id, title, admin_id))
    conn.commit()
    conn.close()

def get_video(code):
    conn = sqlite3.connect("videos.db")
    c = conn.cursor()
    c.execute("SELECT file_id FROM videos WHERE code=?", (code,))
    result = c.fetchone()
    conn.close()
    return result[0] if result else None

def get_all_videos():
    conn = sqlite3.connect("videos.db")
    c = conn.cursor()
    c.execute("SELECT code, title FROM videos ORDER BY code")
    result = c.fetchall()
    conn.close()
    return result
