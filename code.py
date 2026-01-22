import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(
                ["expense_id", "date", "category", "amount", "description"]
            )


def generate_expense_id():
    return int(datetime.now().timestamp())


def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            [generate_expense_id(), date, category, amount, description]
        )

    print("Expense added successfully\n")


def view_expenses():
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)
        print("\n--- All Expenses ---")
        for row in reader:
            print(row)
        print()


def total_expenses():
    total = 0.0
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            total += float(row[3])

    print(f"Total Expenses: {total}\n")


def expenses_by_category():
    category = input("Enter category: ")
    total = 0.0

    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            if row[2].lower() == category.lower():
                total += float(row[3])

    print(f"Total for {category}: {total}\n")


def delete_expense():
    expense_id = input("Enter Expense ID to delete: ")
    rows = []
    deleted = False

    with open(FILE_NAME, mode="r") as file:
        rows = list(csv.reader(file))

    with open(FILE_NAME, mode="w", newline="") as file:
        writer = csv.writer(file)
        for row in rows:
            if row and row[0] == expense_id:
                deleted = True
                continue
            writer.writerow(row)

    if deleted:
        print("Expense deleted successfully\n")
    else:
        print("Expense ID not found\n")


def main_menu():
    initialize_file()

    while True:
        print("Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Expenses")
        print("4. View Expenses by Category")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            expenses_by_category()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Exiting Expense Tracker")
            break
        else:
            print("⚠ Invalid choice\n")


if __name__ == "__main__":
    main_menu()