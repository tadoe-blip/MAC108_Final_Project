# MAC 108 Final Project
# Personal Finance & Budget Tracker
# Author: Tadoe Oo
import requests
# Fixed categories using a tuple
CATEGORIES = (
    "Food", "Rent", "Freelance", "Utilities",
    "Entertainment", "Salary", "Transportation", "Other"
)
class Transaction:
    def __init__(self, amount, category, transaction_type, date):
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date


class BudgetManager:
    def __init__(self):
        self.transactions = []
        self.unique_categories = set()

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        self.unique_categories.add(transaction.category)

    def view_transactions(self):
        if not self.transactions:
            print("No transactions found.")
            return

        for transaction in self.transactions:
            print(
                f"{transaction.date} | "
                f"{transaction.transaction_type} | "
                f"{transaction.category} | "
                f"${transaction.amount:.2f}"
            )

    def filter_transactions(self, category):
        results = []

        for transaction in self.transactions:
            if transaction.category == category:
                results.append(transaction)

        return results

    def calculate_balance(self):
        total_income = 0
        total_expenses = 0

        for transaction in self.transactions:
            if transaction.transaction_type == "income":
                total_income += transaction.amount
            elif transaction.transaction_type == "expense":
                total_expenses += transaction.amount

        return total_income - total_expenses

    def show_categories(self):
        print("Categories used:", sorted(self.unique_categories))


# Fetch live exchange rates and convert the balance
def convert_currency(balance):
    currency = input("Enter currency code (JPY, EUR, GBP): ").strip().upper()
    url = "https://open.er-api.com/v6/latest/USD"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if data.get("result") != "success":
            print("Unable to retrieve exchange rates.")
            return

        rates = data["rates"]

        if currency in rates:
            rate = rates[currency]
            converted_balance = balance * rate

            print(f"Exchange rate: 1 USD = {rate} {currency}")
            print(f"Converted balance: {converted_balance:.2f} {currency}")
        else:
            print("Invalid currency code.")

    except requests.exceptions.RequestException:
        print("Connection error. Please try again.")

    except (KeyError, ValueError, TypeError):
        print("Unable to process exchange rate data.")
        
def main():
    manager = BudgetManager()

    print("Welcome to Personal Finance & Budget Tracker!")

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Calculate Net Balance")
        print("4. Currency Conversion")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            transaction_type = input(
                "Income or Expense: "
            ).strip().lower()

            if transaction_type not in ("income", "expense"):
                print("Invalid transaction type.")
                continue

            try:
                amount = float(input("Enter amount in USD: "))

                if not 0 < amount < float("inf"):
                    print("Amount must be positive and finite.")
                    continue

            except ValueError:
                print("Please enter a valid number.")
                continue

            print("Available categories:")
            for category in CATEGORIES:
                print(category)

            category = input("Enter category: ").strip().title()

            if category not in CATEGORIES:
                print("Invalid category.")
                continue

            date = input("Enter date (YYYY-MM-DD): ").strip()

            if not date:
                print("Date cannot be empty.")
                continue

            transaction = Transaction(
                amount, category, transaction_type, date
            )

            manager.add_transaction(transaction)
            print("Transaction added successfully!")

        elif choice == "2":
            manager.view_transactions()
            manager.show_categories()

        elif choice == "3":
            balance = manager.calculate_balance()
            print(f"Current net balance: ${balance:.2f}")

        elif choice == "4":
            balance = manager.calculate_balance()
            convert_currency(balance)

        elif choice == "5":
            print("Thank you for using Budget Tracker!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()