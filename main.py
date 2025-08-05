# expense_tracker.py
expenses = []

def add_expense():
    amount = float(input("Enter amount: ₹ "))
    category = input("Enter category (e.g., food, transport): ")
    date = input("Enter date (YYYY-MM-DD): ")
    expenses.append({"amount": amount, "category": category, "date": date})

def show_expenses():
    if not expenses:
        print("No expenses found.")
    for e in expenses:
        print(f"{e['date']} - {e['category']} - ₹{e['amount']}")

def total_by_category():
    totals = {}
    for e in expenses:
        cat = e['category']
        totals[cat] = totals.get(cat, 0) + e['amount']
    for cat, total in totals.items():
        print(f"{cat}: ₹{total}")

while True:
    print("\n1. Add Expense\n2. Show Expenses\n3. Total by Category\n4. Exit")
    choice = input("Choose option: ")
    if choice == '1':
        add_expense()
    elif choice == '2':
        show_expenses()
    elif choice == '3':
        total_by_category()
    elif choice == '4':
        break
    else:
        print("Invalid option")
