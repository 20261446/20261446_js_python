
import sqlite3

conn = sqlite3.connect('school.db')
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS student (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    score INTEGER,
    address TEXT
);
""")

# 기존 테이블에 address 컬럼이 없으면 추가
cur.execute("PRAGMA table_info(student)")
columns = cur.fetchall()

if "address" not in [column[1] for column in columns]:
    cur.execute("ALTER TABLE student ADD COLUMN address TEXT")

conn.commit()
conn.close()
