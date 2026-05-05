import sqlite3
import datetime
from pathlib import Path

DB_PATH = Path(__file__).parent / "expenses.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            category TEXT NOT NULL,
            amount INTEGER NOT NULL,
            date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_expense(user_id: int, category: str, amount: int):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute('''
        INSERT INTO expenses (user_id, category, amount, date)
        VALUES (?, ?, ?, ?)
    ''', (user_id, category, amount, date_str))
    conn.commit()
    conn.close()

def get_today_expenses(user_id: int):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    today_prefix = datetime.datetime.now().strftime("%Y-%m-%d") + "%"
    
    cursor.execute('''
        SELECT category, amount FROM expenses 
        WHERE user_id = ? AND date LIKE ?
    ''', (user_id, today_prefix))
    
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_all_expenses(user_id: int):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT date, category, amount FROM expenses 
        WHERE user_id = ? 
        ORDER BY date DESC
    ''', (user_id,))
    
    rows = cursor.fetchall()
    conn.close()
    

    return rows
