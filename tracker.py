from expense import Expense

class ExpenseTracker:
    def __init__(self, db):
        self.db = db

    def add_expense(self, description, amount, category, date):
        expense = Expense(description, amount, category, date)
        self.db.insert(expense)

    def get_all(self):
        return self.db.fetch_all()

    def delete(self, expense_id):
        self.db.delete(expense_id)

    def get_total(self):
        expenses = self.db.fetch_all()
        return sum(e.amount for e in expenses)

    def get_month_total(self, month):
        expenses = self.db.fetch_all()
        return sum(e.amount for e in expenses if int(e.date.split("-")[1]) == month)

    def search(self, keyword):
        return self.db.search(keyword)

    def update_expense(self, expense_id, description, amount, category, date):
        updated = Expense(description, amount, category, date, expense_id)
        self.db.update(updated)
