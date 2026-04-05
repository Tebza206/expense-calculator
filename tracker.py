import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)

def add_expense(expenses):
    name = input("Expense name: ")
    category = input("Category: ")
    
    while True:
        try:
            amount = float(input("Amount: $"))
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")
            
    expenses.append({"name": name, "category": category, "amount": amount})
    save_expenses(expenses)
    print("Expense added.")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
        
    print("\n--- All Expenses ---")
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. {exp['name']} [{exp['category']}]: ${exp['amount']:.2f}")

def show_total(expenses):
    total = sum(exp["amount"] for exp in expenses)
    print(f"\nTotal spent: ${total:.2f}")

def main():
    expenses = load_expenses()
    
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Spent")
        print("4. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_total(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
