from config import expenses_collection


def add_expense():
    name = input("Enter expense name: ")
    category = input("Enter category (Food/Travel/Shopping/etc): ")
    amount = float(input("Enter amount: "))
    date = input("Enter date (YYYY-MM-DD): ")

    expense = {
        "name": name,
        "category": category,
        "amount": amount,
        "date": date
    }

    expenses_collection.insert_one(expense)
    print("✅ Expense added successfully!\n")


def view_expenses():
    print("\n===== All Expenses =====")
    for exp in expenses_collection.find():
        print(f"{exp['date']} | {exp['name']} ({exp['category']}) - ₹{exp['amount']}")
    print()


def total_expenses():
    pipeline = [
        {"$group": {"_id": None, "total": {"$sum": "$amount"}}}
    ]
    result = list(expenses_collection.aggregate(pipeline))
    total = result[0]['total'] if result else 0
    print(f"\n💰 Total Expenses: ₹{total}\n")


def delete_expense():
    name = input("Enter the expense name to delete: ")
    result = expenses_collection.delete_one({"name": name})
    if result.deleted_count:
        print("🗑️ Expense deleted successfully!\n")
    else:
        print("⚠️ Expense not found.\n")


def main():
    while True:
        print("===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Expenses")
        print("4. Delete Expense")
        print("5. Exit")

        choice = input("Enter your choice (1–5): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            total_expenses()
        elif choice == '4':
            delete_expense()
        elif choice == '5':
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice, please try again.\n")


if __name__ == "__main__":
    main()
