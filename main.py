import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# Create CSV file
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])


# Add Expense
def add_expense():
    print("\n--- ADD EXPENSE ---")

    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please enter in YYYY-MM-DD format.")

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero!")
            else:
                break

        except ValueError:
            print("Please enter a valid amount!")

    description = input("Enter description: ").strip()

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("\nExpense added successfully!")


# View Expenses
def view_expenses():
    print("\n--- ALL EXPENSES ---")

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        found = False

        for row in reader:
            print(row)
            found = True

        if not found:
            print("No expenses found.")


# Filter Expenses
def filter_expenses():
    print("\n--- FILTER EXPENSES ---")

    search_category = input("Enter category to search: ").strip().lower()

    found = False

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Category"].lower() == search_category:
                print(row)
                found = True

    if not found:
        print("No expenses found in this category.")


# Category Summary
def category_summary():
    print("\n--- CATEGORY SUMMARY ---")

    summary = {}

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

    if not summary:
        print("No expenses available.")
        return

    for category, total in summary.items():
        print(category, ":", "Rs.", round(total, 2))


# Main Menu
def main():
    create_file()

    while True:
        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


# Run Program
if __name__ == "__main__":
    main()
