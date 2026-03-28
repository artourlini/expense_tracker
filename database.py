import sqlite3
from expense import Expense

class Database:
    def __init__(self, db_name="expenses.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        description TEXT,
        amount REAL,
        category TEXT,
        date TEXT
        )
        """

        self.conn.execute(query)
        self.conn.commit()

    def insert(self, expense):
        query = "INSERT INTO expenses (description, amount, category, date) VALUES (?, ?, ?, ?)"
        self.conn.execute(query, (
            expense.description,
            expense.amount,
            expense.category,
            expense.date))
        self.conn.commit()

    def fetch_all(self):
        cursor = self.conn.execute("SELECT * FROM expenses")
        rows = cursor.fetchall()
        return [Expense(row[1], #description
                        row[2], #amount
                        row[3], #category
                        row[4], #date
                        row[0]  #id
                        ) for row in rows]

    def delete(self, expense_id):
        self.conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        self.conn.commit()

    def search(self, keyword):
        query = """
        SELECT * FROM expenses 
        WHERE description LIKE ? OR category LIKE ?
        """
        cursor = self.conn.execute(query, (f"%{keyword}%", f"%{keyword}%"))
        rows = cursor.fetchall()
        return [Expense(row[1], row[2], row[3], row[4], row[0]) for row in rows]

    def update(self, expense):
        query = """
        UPDATE expenses
        SET description=?, amount=?, category=?, date=?
        WHERE id = ?
        """
        self.conn.execute(query, (
            expense.description,
            expense.amount,
            expense.category,
            expense.date,
            expense.id,
        ))
        self.conn.commit()