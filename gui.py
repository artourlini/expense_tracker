import csv
import tkinter as tk
import matplotlib.pyplot as plt
from tkinter import messagebox, ttk
from datetime import datetime
from database import Database
from tracker import ExpenseTracker

BUDGET = 20000 #sample budget limit

db = Database()
tracker = ExpenseTracker(db)

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("1200x550")
root.configure(bg="#f5f6fa")

#----------- STYLE -----------
style = ttk.Style()
style.configure("TButton", padding=6, font=("Segoe UI", 10))
style.configure("TLabel", font=("Segoe UI", 10))

#----------- LABELS AND INPUTS -----------
top_frame = tk.Frame(root, bg="#f5f6fa")
top_frame.pack(pady=10)

tk.Label(top_frame, text="Description", bg="#f5f6fa").grid(row=0, column=0, padx=5)
desc_entry = ttk.Entry(top_frame)
desc_entry.grid(row=0, column=1, padx=5)

tk.Label(top_frame, text="Amount", bg="#f5f6fa").grid(row=0, column=2, padx=5)
amount_entry = ttk.Entry(top_frame)
amount_entry.grid(row=0, column=3, padx=5)

tk.Label(top_frame, text="Category", bg="#f5f6fa").grid(row=0, column=4, padx=5)
category_combo = ttk.Combobox(top_frame, values=["Food", "Bills", "Transport", "Personal", "Other",])
category_combo.grid(row=0, column=5, padx=5)

search_frame = tk.Frame(root, bg="#f5f6fa")
search_frame.pack(pady=5)
search_entry = ttk.Entry(search_frame, width=30)
search_entry.grid(row=0, column=0, padx=5, pady=10)
#----------- LISTBOX -----------
def load_selected(event):
    selected = tree.selection()
    if not selected:
        return

    item = tree.item(selected[0])
    values = item["values"]
    desc_entry.delete(0, tk.END)
    desc_entry.insert(0, values[3])
    amount_entry.delete(0, tk.END)
    amount_entry.insert(0, values[4])
    category_combo.set(values[2])

listbox = tk.Listbox(root)
listbox.pack(pady=10)

columns = ["ID", "Date", "Category", "Description", "Amount"]
tree = ttk.Treeview(listbox, columns=columns, show="headings", height=12)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center")

tree.pack()
tree.bind("<<TreeviewSelect>>", load_selected)
#----------- FUNCTIONS -----------
def clear_inputs():
    desc_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_combo.set("")

def export_csv(tracker):
    expenses = tracker.get_all()

    with open("expenses.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Date", "Category", "Description", "Amount"])

        for e in expenses:
            writer.writerow([e.id, e.date, e.category, e.description, e.amount])

    print("Exported to expenses.csv")

def search_expense():
    keyword = search_entry.get().strip()

    if not keyword:
        refresh_list()
        return

    results = tracker.search(keyword)

    #clear table
    for row in tree.get_children():
        tree.delete(row)

    #insert new values
    for e in results:
        tree.insert("", tk.END, values=(e.id, e.date, e.category, e.description, e.amount))

def show_category_pie_chart():
    expenses = tracker.get_all()
    category_totals = {}

    for e in expenses:
        category_totals[e.category] = category_totals.get(e.category, 0) + e.amount

    if not category_totals:
        return

    plt.figure()
    plt.pie(category_totals.values(), labels=category_totals.keys(), autopct='%1.1f%%')
    plt.title("Category Breakdown")
    plt.show()

def show_monthly_chart():
    expenses = tracker.get_all()
    monthly = {}

    for e in expenses:
        month = e.date[:7] #YYYY-MM
        monthly[month] = monthly.get(month, 0) + e.amount

    if not monthly:
        return

    months = list(monthly.keys())
    totals = list(monthly.values())

    plt.figure()
    plt.bar(months, totals)
    plt.xlabel("Month")
    plt.ylabel("Total ₱")
    plt.title("Monthly Expenses")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def check_budget(tracker):
    current_month = datetime.now().strftime("%Y-%m")
    expenses = tracker.get_all()

    total = 0
    for e in expenses:
        if e.date.startswith(current_month):
            total += e.amount

    if total > BUDGET:
        messagebox.showwarning("Warning", "Budget exceeded!")

def refresh_list():
    for row in tree.get_children():
        tree.delete(row)

    for e in tracker.get_all():
        tree.insert("", tk.END, values=(e.id, e.date, e.category, e.description, e.amount))

def add_expense():
    try:
        #get values from textboxes
        desc = desc_entry.get()
        amount = float(amount_entry.get())
        category = category_combo.get()

        tracker.add_expense(desc, amount, category, datetime.now().strftime("%Y-%m-%d"))
        check_budget(tracker)
        refresh_list()
        clear_inputs()
    except:
        messagebox.showerror("Error", "Invalid input")

def delete_expense():
    selected = tree.selection()
    if not selected:
        return

    item = tree.item(selected[0])
    expense_id = item["values"][0]

    tracker.delete(expense_id)
    refresh_list()
    clear_inputs()

def update():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select an item to update")
        return

    item = tree.item(selected[0])
    expense_id = item["values"][0]

    try:
        desc = desc_entry.get()
        amount = float(amount_entry.get())
        category = category_combo.get()
        date = datetime.now().strftime("%Y-%m-%d")
        tracker.update_expense(expense_id, desc, amount, category, date)
        refresh_list()
        clear_inputs()
    except:
        messagebox.showerror("Error", "Invalid Input")
#----------- BUTTONS -----------
ttk.Button(search_frame, text="Search", command=search_expense).grid(row=0, column=1, padx=5)
ttk.Button(search_frame, text="Refresh", command=refresh_list).grid(row=0, column=2, padx=5)

btn_frame = tk.Frame(root, bg="#f5f6fa")
btn_frame.pack(pady=10)
ttk.Button(btn_frame, text="Add", command=add_expense).grid(row=0, column=0, padx=5)
ttk.Button(btn_frame, text="Delete", command=delete_expense).grid(row=0, column=1, padx=5)
ttk.Button(btn_frame, text="Update", command=update).grid(row=0, column=2, padx=5)

csv_chart_frame = tk.Frame(root, bg="#f5f6fa")
csv_chart_frame.pack(pady=10)
ttk.Button(csv_chart_frame, text="Show Monthly Expenses", command=show_monthly_chart).grid(row=0, column=0, padx=5)
ttk.Button(csv_chart_frame, text="Show Pie Chart", command=show_category_pie_chart).grid(row=0, column=1, padx=5)
ttk.Button(csv_chart_frame, text="Export CSV", command=lambda: export_csv(tracker)).grid(row=0, column=2, padx=5)

refresh_list()
root.mainloop()