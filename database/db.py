import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('bookings.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            date TEXT,
            time TEXT,
            people INTEGER,
            name TEXT,
            created_at TEXT
        )               
    ''')
    conn.commit()
    conn.close()
    
def save_booking(user_id: int, date: str, time: str, people: int, name: str):
    conn = sqlite3.connect('bookings.db')
    cursor = conn.cursor()
    cursor.execute('''
            INSERT INTO bookings (user_id, date, time, people, name, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, date, time, people, name, datetime.now().isoformat()))
    conn.commit()
    conn.close()
    
# Initialize database on import
init_db()
        