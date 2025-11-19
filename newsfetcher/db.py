import sqlite3
from typing import List, Dict

DB_PATH = "news.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY,
        userId INTEGER,
        title TEXT,
        body TEXT
    )
    """)
    conn.commit()
    conn.close()

def upsert_posts(posts: List[Dict]):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    for p in posts:
        cur.execute("""
        INSERT OR REPLACE INTO posts (id, userId, title, body)
        VALUES (?, ?, ?, ?)
        """, (p['id'], p['userId'], p['title'], p['body']))
    conn.commit()
    conn.close()

def get_posts(userId: int = None, limit: int = 50):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    if userId:
        cur.execute(
            "SELECT id, userId, title, body FROM posts WHERE userId = ? LIMIT ?",
            (userId, limit),
        )
    else:
        cur.execute("SELECT id, userId, title, body FROM posts LIMIT ?", (limit,))
    rows = cur.fetchall()
    conn.close()
    return [
        {"id": r[0], "userId": r[1], "title": r[2], "body": r[3]}
        for r in rows
    ]
