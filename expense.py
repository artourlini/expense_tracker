class Expense:
    def __init__(self, description, amount, category, date, id=None):
        self.id = id
        self.description = description
        self.amount = amount
        self.category = category
        self.date = date

    def __repr__(self):
        return f"{self.id} | {self.date} | {self.category} | {self.description} | {self.amount}"