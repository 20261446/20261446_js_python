
import sqlite3
conn = sqlite3.connect("school.db")
cur = conn.cursor()

sql = "INSERT INTO student (name, score, address) VALUES (?, ?, ?)"
cur.execute(sql, ("김하늘", 85, "고양시"))

students = [
    ("이바다", 92, "화성시"),
    ("박구름", 78, "수원시"),
    ("이강산", 66, "서울시"),
    ("저하늘", 58, "오산시")
]

cur.executemany(sql, students)

conn.commit()
