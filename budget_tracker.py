import json
from datetime import datetime

DATA_FILE = "budget_data.json"


def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)



def add_transaction(data):
    amount = float(input("Enter amount (+ income / - expense): "))
    category = input("Enter category (food, transport, fun, etc): ")

    transaction = {
        "amount": amount,
        "category": category,
        "date": str(datetime.now())
    }

    data.append(transaction)
    save_data(data)
    print("Transaction added!")



def view_transactions(data):
    if not data:
        print("No transactions yet.")
        return

    for i, t in enumerate(data, start=1):
        print(f"{i}. {t['date']} | {t['category']} | {t['amount']}")



def monthly_summary(data):
    if not data:
        print("No data yet.")
        return

    current_month = datetime.now().month
    current_year = datetime.now().year

    total_income = 0
    total_expense = 0
    category_totals = {}

    for t in data:
        date = datetime.fromisoformat(t["date"])

        if date.month == current_month and date.year == current_year:
            amount = t["amount"]
            category = t["category"]

            if amount > 0:
                total_income += amount
            else:
                total_expense += amount

            if category not in category_totals:
                category_totals[category] = 0
            category_totals[category] += amount

    print("\n--- MONTHLY SUMMARY ---")
    print(f"Total Income: {total_income}")
    print(f"Total Expenses: {total_expense}")
    print(f"Net: {total_income + total_expense}")

    print("\n--- CATEGORY BREAKDOWN ---")
    for cat, total in category_totals.items():
        print(f"{cat}: {total}")



def main():
    data = load_data()

    while True:
        print("\n--- Budget Tracker ---")
        print("1. Add transaction")
        print("2. View transactions")
        print("3. Monthly summary")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_transaction(data)
        elif choice == "2":
            view_transactions(data)
        elif choice == "3":
            monthly_summary(data)
        elif choice == "4":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()