import argparse
from datetime import datetime
from database import Database
from tracker import ExpenseTracker

db = Database()
tracker = ExpenseTracker(db)

parser = argparse.ArgumentParser()
parser.add_argument("command", choices=["add", "list", "delete", "summary"])
parser.add_argument("--description", type=str)
parser.add_argument("--month", type=int, help="Month number (1-12)")
parser.add_argument("--amount", type=float)
parser.add_argument("--id", type=int)

args = parser.parse_args()

if args.command == "add":
    tracker.add_expense(args.description, args.amount, datetime.now().strftime("%Y-%m-%d"))
elif args.command == "list":
    for e in tracker.get_all():
        print(e)
elif args.command == "delete":
    tracker.delete(args.id)
elif args.command == "summary":
    if args.month:
        if 1 <= args.month <= 12:
            print("Total: ", tracker.get_month_total(args.month))
        else:
            print("Month must be between 1 and 12")
    else:
        print("Total: ", tracker.get_total())


print(args)