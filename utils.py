import calendar
import json
import os
from datetime import datetime

FILE = "data.json"

def load_data():
    if not os.path.exists(FILE): return []
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_expense(description, amount):
    data = load_data()
    new_id = len(data) + 1

    expense = {
        "id": new_id,
        "date": datetime.now().strftime("%Y-%m-%d"),
        "description": description,
        "amount": amount
    }

    data.append(expense)
    save_data(data)

    print(f"Added expense (ID: {new_id})")

def list_expenses():
    data = load_data()
    for e in data:
        print(f"{e['id']} | {e['date']} | {e['description']} | ₱{e['amount']}")

def delete_expense(expense_id):
    data = load_data()
    data = [e for e in data if e["id"] != expense_id]
    save_data(data)
    print("Deleted successfully!")

def summary():
    data = load_data()
    total = sum(e["amount"] for e in data)
    print(f"Total: ₱{total}")

def summary_by_month(month):
    data = load_data()
    total = 0

    for e in data:
        if int(e["date"].split("-")[1]) == month:
            total += e["amount"]

    print(f"{calendar.month_name[month]} total: ₱{total}")