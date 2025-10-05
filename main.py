import csv
import os
from datetime import datetime
from collections import defaultdict
FILENAME = 'expenses.csv'
FIELDS = ['id', 'amount', 'date', 'category', 'note']
CATEGORIES = ["Food", "Transport", "Bills", "Entertainment", "Other"]

def initialize_csv():
    """Creates the expenses.csv file with a header if it doesn't exist."""
    if not os.path.exists(FILENAME):
        with open(FILENAME, 'w', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=FIELDS)
            writer.writeheader()

def get_unique_id():
    """Generates a unique ID based on the current timestamp."""
    return int(datetime.now().timestamp())

def get_category_from_user():
    """Displays categories and gets a valid choice from the user."""
    print("Select a category:")
    for i, category in enumerate(CATEGORIES, 1):
        print(f"{i}. {category}")
    
    while True:
        try:
            choice = int(input(f"Enter choice (1-{len(CATEGORIES)}): "))
            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]
            else:
                print("Invalid choice. Please select a valid number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def add_expense():
    """Prompts the user for expense details and adds it to the CSV file."""
    print("\n Add New Expense ")
    
    while True:
        try:
            amount = float(input("Enter amount: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number for the amount.")

    while True:
        date_str = input("Enter date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date_str, '%Y-%m-%d')
            break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")
    
    category = get_category_from_user()
    note = input("Enter a  note: ")

    with open(FILENAME, 'a', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=FIELDS)
        writer.writerow({
            'id': get_unique_id(),
            'amount': f"{amount:.2f}",
            'date': date_str,
            'category': category,
            'note': note
        })
    print(" Expense added successfully!")

def get_all_expenses():
    """you can get the all expenses from the csv file"""
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        return list(reader)

def view_expenses(expenses=None, title=" All Expenses "):
    """Reads and displays a list of expenses from the CSV file."""
    print(f"\n{title}")
    if expenses is None:
        expenses = get_all_expenses()

    if not expenses:
        print("No expenses found.")
        return False
    print(f"{'ID':<15} | {'Date':<12} | {'Category':<15} | {'Amount':<10} | {'Note'}")
    print("-" * 75)
    for row in expenses:
        print(f"{row.get('id', 'N/A'):<15} | {row.get('date', 'N/A'):<12} | {row.get('category', 'N/A'):<15} | {row.get('amount', 'N/A'):<10} | {row.get('note', 'N/A')}")
    print("-" * 75)
    return True

def show_reports():
    """Displays a sub-menu for various summary reports."""
    expenses = get_all_expenses()
    if not expenses:
        print("\nNo expenses to generate reports from.")
        return

    while True:
        print("\n--- Summary Reports ---")
        print("1. Total spending")
        print("2. Spending by category")
        print("3. Spending by month")
        print("4. Back to main menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            total = sum(float(e['amount']) for e in expenses)
            print(f"\nTotal Spending: ₹{total:.2f}")
        elif choice == '2':
            by_category = defaultdict(float)
            for e in expenses:
                by_category[e.get('category', 'Uncategorized')] += float(e['amount'])
            print("\n--- Spending by Category ---")
            for category, total in by_category.items():
                print(f"{category:<15}: ₹{total:.2f}")
        elif choice == '3':
            by_month = defaultdict(float)
            for e in expenses:
                try:
                    month = datetime.strptime(e['date'], '%Y-%m-%d').strftime('%Y-%m')
                    by_month[month] += float(e['amount'])
                except ValueError:
                    continue 
            print("\n--- Spending by Month ---")
            for month, total in sorted(by_month.items()):
                print(f"{month:<15}: ₹{total:.2f}")
        elif choice == '4':
            break
        else:
            print("Invalid choice.")

def filter_expenses():
    """Displays a sub-menu to filter expenses."""
    expenses = get_all_expenses()
    if not expenses:
        print("\nNo expenses to filter.")
        return

    print("\n--- Filter Expenses ---")
    print("1. Filter by category")
    print("2. Filter by date range")
    print("3. Back to main menu")
    choice = input("Enter your choice: ")

    if choice == '1':
        category = get_category_from_user()
        filtered = [e for e in expenses if e.get('category') == category]
        view_expenses(filtered, title=f"--- Expenses in '{category}' ---")
    elif choice == '2':
        start_date_str = input("Enter start date (YYYY-MM-DD): ")
        end_date_str = input("Enter end date (YYYY-MM-DD): ")
        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()
            filtered = [
                e for e in expenses 
                if start_date <= datetime.strptime(e['date'], '%Y-%m-%d').date() <= end_date
            ]
            view_expenses(filtered, title=f"--- Expenses from {start_date_str} to {end_date_str} ---")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")
    elif choice == '3':
        return
    else:
        print("Invalid choice.")

def main():
    """The main function to run the application menu."""
    initialize_csv()
    
    while True:
        print("\n--- 💸 Personal Expense Tracker ---")
        print("1. Add a new expense")
        print("2. View all expenses")
        print("3. Show summary reports")
        print("4. Filter expenses")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            show_reports()
        elif choice == '4':
            filter_expenses()
        elif choice == '5':
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()